"""Add the dual-CFG candidate after the static resident-only patch."""
import ast, hashlib, pathlib, sys
prior,dual,dest=map(pathlib.Path,sys.argv[1:])
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='bcb9477a2ce586bac20eafcbaa5d2442e9f1ee7cd4b1b9367e0176ebdc8bcce3'
s=prior.read_text();a='        marker.touch()\n    # Determine the exact negative prompt from pinned source, never replace a prompt.\n'
assert s.count(a)==1
b='''        marker.touch()
    dual_helper=root/"dual_cfg_patch.py"
    dual_helper.write_text('''+repr(dual.read_text())+''')
    dual_marker=root/"dual_cfg_profile_applied"
    if not dual_marker.exists():
        run([sys.executable,dual_helper,src],env=env,cwd=src)
        dual_marker.touch()
    # Determine the exact negative prompt from pinned source, never replace a prompt.
'''
s=s.replace(a,b);ast.parse(s);dest.write_text(s)
print('DUAL_CFG_RUNNER_STATIC_OK',hashlib.sha256(dest.read_bytes()).hexdigest())
