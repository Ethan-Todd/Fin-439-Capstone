"""Reproduce routine checks and record actual outcomes. Never runs a locked experiment."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,platform,subprocess,sys,time
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs';OUT.mkdir(exist_ok=True)
commands=[('pip-check.txt',[sys.executable,'-m','pip','check']),
          ('test-results.txt',[sys.executable,'-m','unittest','discover','-s','tests','-v']),
          ('routine-run.txt',[sys.executable,'engine.py','--write'])]
records=[]
for filename,cmd in commands:
    start=time.monotonic();result=subprocess.run(cmd,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (OUT/filename).write_text(result.stdout)
    records.append({'command':['python',*cmd[1:]],'exit_code':result.returncode,'elapsed_seconds':round(time.monotonic()-start,3),'log':'outputs/'+filename})
    if result.returncode:print(result.stdout);break
ok=all(r['exit_code']==0 for r in records) and len(records)==len(commands)
if ok:
    import engine
    generated=json.loads((OUT/'historical-analysis.json').read_text())
    ok=engine.build_report()==generated
    records.append({'check':'Saved output equals independent repeat build','passed':ok})
    import ast
    source=ast.parse((ROOT/'evidence/project1/part3_analysis.py').read_text())
    original=next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SCENARIOS' for t in n.targets))
    same=original==json.loads((ROOT/'data/operating_scenarios.json').read_text());ok=ok and same
    records.append({'check':'Operating scenario extraction matches original dictionary','passed':same})
files=['app.py','engine.py','ai_review.py','tests/test_finance.py','tests/test_app.py','tests/test_ai_evidence.py','launch_with_purdue.py','requirements-lock.txt','data/operating_scenarios.json']
record={'scope':'Routine automated verification; not locked record or human ownership proof','executed_at_utc':datetime.now(timezone.utc).isoformat(),
        'python':platform.python_version(),'platform':platform.platform(),'environment_prefix':sys.prefix,
        'checks':records,'passed':ok,'file_sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}}
(OUT/'verification.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2));sys.exit(0 if ok else 1)
