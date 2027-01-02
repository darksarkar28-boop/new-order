"""Detached, bounded Seoul benchmark watchdog. Only sanitized metrics leave VM."""
import argparse,base64,datetime,json,os,pathlib,re,signal,subprocess,sys,time
import urllib.request,urllib.error,urllib.parse
import psutil
p=argparse.ArgumentParser();p.add_argument('--runner',required=True);p.add_argument('--root',required=True);p.add_argument('--out',required=True);p.add_argument('--steps',type=int,default=12);a=p.parse_args()
out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
log=out/'one_clip.log';status=out/'live_status.json';started=time.monotonic()
# Fixed approved destination; do not upload raw logs, paths, PIDs, references, latents or secrets.
API='https://api.github.com/repos/darksarkar28-boop/new-order/contents/reports/seoul-live-status.json'
BRANCH='seoul-live-20270102'
token=None
try:
    from kaggle_secrets import UserSecretsClient
    token=UserSecretsClient().get_secret('GITHUB_TOKEN')
except Exception: pass
headers={'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'seoul-benchmark-monitor'}
if token:headers['Authorization']='Bearer '+token
def request(method,url,data=None,timeout=8):
    h=dict(headers)
    if data is not None:h['Content-Type']='application/json'
    req=urllib.request.Request(url,data=None if data is None else json.dumps(data).encode(),headers=h,method=method)
    try:
        with urllib.request.urlopen(req,timeout=timeout) as r:return r.status,json.loads(r.read())
    except urllib.error.HTTPError as e:return e.code,{}
last_push=-1e9;backoff_until=0;last_key=None;last_remote='not_attempted'
def upload(row,force=False):
    global last_push,backoff_until,last_key,last_remote
    if not token:return 'secret_unavailable'
    now=time.monotonic();key=(row['stage'],row['completed_steps'],row['state'])
    if now<backoff_until:return last_remote
    if not force and now-last_push<120 and (key==last_key or now-last_push<30):return last_remote
    last_push=now;last_key=key
    try:
        status_code,response=request('GET',API+'?'+urllib.parse.urlencode({'ref':BRANCH}),timeout=8)
        if status_code!=200: last_remote='read_http_'+str(status_code)
        else:
            body={'message':'[skip ci] Update Seoul benchmark status','branch':BRANCH,'sha':response['sha'],'content':base64.b64encode((json.dumps(row,indent=2)+'\n').encode()).decode()}
            status_code,_=request('PUT',API,body,timeout=10)
            last_remote='ok' if status_code in (200,201) else 'write_http_'+str(status_code)
        if last_remote!='ok':backoff_until=time.monotonic()+300
    except Exception:
        last_remote='request_failed';backoff_until=time.monotonic()+300
    return last_remote
def readnum(path):
    try:
        x=pathlib.Path(path).read_text().strip()
        return int(x) if x.isdecimal() else None
    except OSError:return None
def oom_events():
    try:
        v=dict(line.split() for line in pathlib.Path('/sys/fs/cgroup/memory.events').read_text().splitlines())
        return int(v.get('oom_kill',0))
    except (OSError,ValueError):return None
base_oom=oom_events()
def atomic(path, obj):
    tmp=path.with_suffix('.tmp')
    with tmp.open('w') as f:
        json.dump(obj,f,indent=2);f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)
def latest():
    try:
        with log.open('rb') as f:
            f.seek(max(0,log.stat().st_size-262144));return f.read().decode(errors='replace')
    except OSError:return ''
def metrics(child,rc,stage_override=None):
    raw=latest()
    marks=[
        ('SEOUL_SW01_CANDIDATE_REVIEW_REQUIRED','guarded_video_candidate'),
        ('SEOUL_ALL_DENOISE_STEPS_DONE_VAE_RESTORED','decode_and_guardrail'),
        ('SEOUL_DENOISE_STEP','denoising'),
        ('SEOUL_RESIDENT_BLOCK','denoising_blocks'),
        ('SEOUL_SERIAL_COND_DONE','denoising_conditional'),
        ('SEOUL_CAMERA_ACTUAL_PASS','camera_pass'),
        ('SEOUL_CAMERA_ACTUAL_INPUT','camera_encoding'),
        ('SEOUL_CAMERA_MICROBATCH_PARITY','camera_parity'),
        ('SEOUL_SERIAL_CFG_RESIDENT','serial_cfg_resident'),
        ('SEOUL_WARP_MICROBATCH_COMPLETE','warp_complete'),
        ('SEOUL_STRICT_DIT_LOAD_OK','dit_loaded'),
        ('SEOUL_REAL_NATIVE_CACHE_VALIDATED','native_cache_validated'),
        ('SEOUL_SERIAL_CAMERA_PATCH_STATIC_OK','patches_applied'),
        ('SEOUL_REAL_TEXT_GUARD_PASSED','text_guard_passed'),
        ('SEOUL_REAL_WAN_HOSTCACHE_GPU_PARITY_OK','vae_parity'),
        ('T4_EFFICIENT_SDPA_OK','gpu_preflight'),
    ]
    stage=stage_override or next((v for k,v in marks if k in raw),'setup')
    steps=max([int(x) for x in re.findall(r'SEOUL_DENOISE_STEP\s+(\d+)',raw)]+[0])
    old={}
    try:old=json.loads(status.read_text())
    except Exception:pass
    steps=max(steps,int(old.get('completed_steps',0))) if old.get('run')=='seoul-camera-watchdog-20270102-b' else steps
    pair=re.findall(r'SEOUL_SERIAL_CFG_PAIRED_SECONDS\s+([0-9.]+)',raw)
    try:
        gpuout=subprocess.check_output(['nvidia-smi','--query-gpu=utilization.gpu,memory.used,memory.total','--format=csv,noheader,nounits'],text=True,timeout=4)
        gpu=[{'util_pct':int(x[0]),'used_mib':int(x[1]),'total_mib':int(x[2])} for line in gpuout.splitlines() if len(x:=line.strip().split(','))==3 and all(v.strip().isdigit() for v in x)]
    except Exception:gpu=[]
    rss=None
    if child is not None:
        try:
            proc=psutil.Process(child.pid);rss=sum(x.memory_info().rss for x in [proc]+proc.children(recursive=True) if x.is_running())//1048576
        except (psutil.NoSuchProcess,psutil.AccessDenied):pass
    oe=oom_events();oomdelta=oe-base_oom if oe is not None and base_oom is not None else None
    error_kind=None
    if 'CUDA error: an illegal memory access' in raw:error_kind='cuda_illegal_memory_access'
    elif 'CUDA out of memory' in raw or 'OutOfMemoryError' in raw:error_kind='cuda_out_of_memory'
    elif oomdelta and oomdelta>0:error_kind='cgroup_oom_kill_observed'
    elif rc in (-9,137):error_kind='sigkill_or_137_unconfirmed_cause'
    elif rc not in (None,0):error_kind='nonzero_exit'
    row={'run':'seoul-camera-watchdog-20270102-b','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsed_s':round(time.monotonic()-started,1),'state':'running' if rc is None else ('finished' if rc==0 else 'failed'),'stage':stage,'completed_steps':steps,'target_steps':a.steps,'rc':rc,'error_kind':error_kind,'cgroup_oom_kills_delta':oomdelta,'host_available_mib':psutil.virtual_memory().available//1048576,'child_tree_rss_mib':rss,'gpu':gpu,'last_pair_s':float(pair[-1]) if pair else old.get('last_pair_s'),'log_bytes':log.stat().st_size if log.exists() else 0,'video_ready':(out/'SWM01'/'output.mp4').is_file() and (out/'SWM01'/'result.json').is_file()}
    # No raw logs, private paths, PIDs or credentials enter the public branch.
    row['telemetry']=upload(row,force=rc is not None)
    atomic(status,row)
    return row
def smoke():
    target=out/'export_smoke.mp4'
    # 4 synthetic blank RGB frames; exact upstream streaming libx264 route.
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-s','1280x704','-pix_fmt','rgb24','-r','10','-i','-','-vcodec','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',str(target)],input=bytes(1280*704*3*4),check=True,timeout=45)
    stream=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=width,height,nb_read_frames','-of','json',str(target)],text=True,timeout=20))['streams'][0]
    assert (stream['width'],stream['height'],int(stream['nb_read_frames']))==(1280,704,4)
    target.unlink()
env=dict(os.environ,PYTHONUNBUFFERED='1',HF_HUB_DISABLE_PROGRESS_BARS='1',TQDM_DISABLE='1',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:False',TORCH_CUDNN_V8_API_DISABLED='1');env.pop('GITHUB_TOKEN',None)
# Never upload a raw log. Persist full output locally for owner-authorized inspection.
log.write_text('')
# Separate start record even if the primary kernel dies or export smoke fails.
metrics(None,None,'watchdog_started')
try:smoke()
except Exception:
    metrics(None,1,'export_smoke_failed');raise
with log.open('ab',buffering=0) as f:
    f.write(b'WATCHDOG_EXPORT_SMOKE_OK 4 frames 1280x704\n')
    child=subprocess.Popen([sys.executable,'-u',a.runner,'--root',a.root,'--phase','smoke','--steps',str(a.steps)],stdout=f,stderr=subprocess.STDOUT,env=env)
    try:
        while True:
            rc=child.poll();row=metrics(child,rc)
            if rc is not None:break
            if time.monotonic()-started>5*3600:
                child.terminate()
                try:child.wait(timeout=30)
                except subprocess.TimeoutExpired:child.kill();child.wait()
                metrics(child,child.returncode,'watchdog_timeout')
                sys.exit(124)
            time.sleep(20)
    finally:
        if child.poll() is None:child.terminate()
sys.exit(0 if rc==0 else 1)
