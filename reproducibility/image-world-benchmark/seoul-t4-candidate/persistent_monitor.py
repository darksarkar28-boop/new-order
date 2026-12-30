"""Run the exact corrected Seoul candidate while preserving durable logs and GPU metrics."""
import argparse, hashlib, json, os, pathlib, subprocess, sys, threading, time, urllib.request
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=pathlib.Path,required=True)
    p.add_argument('--runner-url',required=True);p.add_argument('--runner-sha',required=True)
    p.add_argument('--phase',choices=('smoke',),default='smoke')
    args=p.parse_args(); args.root.mkdir(exist_ok=True,parents=True)
    evidence=pathlib.Path('/kaggle/working/seoul_t4_guarded/telemetry')
    evidence.mkdir(exist_ok=True,parents=True)
    stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())
    logfile=evidence/f'{stamp}.log';metrics=evidence/f'{stamp}.jsonl'
    print('SEOUL_PERSISTENT_LOG',logfile,flush=True)
    script=args.root/'run_smoke_vae4_hostcache_warp1_dit_observed.py'
    urllib.request.urlretrieve(args.runner_url,script)
    assert hashlib.sha256(script.read_bytes()).hexdigest()==args.runner_sha
    stop=threading.Event()
    def heartbeat():
        with metrics.open('a',buffering=1) as h:
            while not stop.is_set():
                row={'unix':time.time(),'process_running':proc.poll() is None}
                try:
                    r=subprocess.run(['nvidia-smi','--query-gpu=index,utilization.gpu,memory.used,memory.total','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=8,check=True)
                    row['gpu']=[list(map(int,line.split(','))) for line in r.stdout.strip().splitlines()]
                except Exception as e: row['metrics_error']=type(e).__name__
                h.write(json.dumps(row)+'\n');h.flush();os.fsync(h.fileno())
                print('SEOUL_HEARTBEAT',json.dumps(row),flush=True)
                stop.wait(30)
    with logfile.open('a',buffering=1) as f:
        f.write('RUNNER_SHA '+args.runner_sha+'\n')
        proc=subprocess.Popen([sys.executable,str(script),'--root',str(args.root),'--phase',args.phase],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace',bufsize=1,env=dict(os.environ,PYTHONUNBUFFERED='1'))
        t=threading.Thread(target=heartbeat,daemon=True);t.start()
        try:
            for line in proc.stdout:
                f.write(line);f.flush()
                print(line,end='',flush=True)
                if 'SEOUL_' in line: os.fsync(f.fileno())
            rc=proc.wait()
            f.write(f'\nSEOUL_MONITOR_EXIT {rc}\n');f.flush();os.fsync(f.fileno())
        finally:
            stop.set();t.join(timeout=10)
            if proc.poll() is None: proc.terminate();proc.wait()
        if rc: raise subprocess.CalledProcessError(rc,proc.args)
if __name__=='__main__':main()
