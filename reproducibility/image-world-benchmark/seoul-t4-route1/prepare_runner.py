"""Prepare a diagnostic original SWM01 run from exact attempt-six runner.
Run on Kaggle T4; intentionally terminates after the first original CFG step.
No model output is written or shared. Use a fresh root, not previous source.
"""
import ast, hashlib, pathlib, sys
PIN='59f719a28e524fcc40964e80f2399aa17e49549f5c7ab3f6ae8f4274cc983b2a'
source,patch,dest=map(pathlib.Path,sys.argv[1:])
assert hashlib.sha256(source.read_bytes()).hexdigest()==PIN
assert patch.is_file()
s=source.read_text()
a='    run([sys.executable,dit_helper,src,"--parity"],env=env,cwd=src)\n'
assert s.count(a)==1
s=s.replace(a,a+'''    resident_helper=root/"resident_patch.py"
    resident_helper.write_text('''+repr(patch.read_text())+''')
    marker=root/"resident_profile_applied"
    if not marker.exists():
        run([sys.executable,resident_helper,src],env=env,cwd=src)
        marker.touch()
''')
# The upstream exception path is deliberately nonzero, even when first step succeeded.
# Read the completion marker and actual scheduler-step lines, never manufacture native output.
ast.parse(s);dest.write_text(s)
print('RESIDENT_RUNNER_STATIC_OK',hashlib.sha256(dest.read_bytes()).hexdigest())
