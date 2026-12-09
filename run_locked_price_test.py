"""Student-run locked HD-price-only experiment. Never run before prediction push.
--check-template validates fields only: no finance run or GitHub request.
"""
import argparse
from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,math,re,subprocess

ROOT=Path(__file__).resolve().parent
PREDICTION='docs/locked-price-prediction.json'
JUDGMENT='evidence/ai/review-0472fdf49e8b4adfbf9ad4f7cc69caf1.json'
RESPONSE='evidence/ai/review-14b6e5e53480422b9cf89ead69f193d9.json'
OUTPUT='outputs/locked-price-result.json'
ATTEMPT='outputs/locked-price-attempt.json'


def sha(data):return hashlib.sha256(data).hexdigest()

def git(*args):
    result=subprocess.run(['git',*args],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=45)
    if result.returncode:raise ValueError('Git prerequisite failed: '+args[0]+'. No experiment executed.')
    return result.stdout


def validate_prediction(p):
    if not isinstance(p,dict):raise ValueError('Prediction must be a JSON object')
    expected={'exercise','input_name','unit','old_value','new_value','expected_output_direction','expected_decision_effect','finance_reasoning','authored_at_utc','ai_off_authorship_attested','changed_case_not_previously_run_attested','fixed_conditions'}
    if set(p)!=expected:raise ValueError('Do not add or remove prediction fields')
    if p['input_name']!='HD price' or p['unit']!='USD per share' or p['old_value']!=319.77:raise ValueError('Keep the input name, unit and baseline price fixed')
    new=p['new_value']
    if isinstance(new,bool) or not isinstance(new,(int,float)) or not math.isfinite(new) or not .01<=new<=10000 or new==319.77:
        raise ValueError('Student must supply a finite, positive changed HD price within the app range, different from baseline')
    for key in ['expected_output_direction','expected_decision_effect','finance_reasoning','authored_at_utc']:
        if not isinstance(p[key],str) or not p[key].strip() or p[key].strip().lower() in ('todo','...','tbd'):
            raise ValueError('Student must fill '+key+' independently with AI closed')
    try:authored=datetime.fromisoformat(p['authored_at_utc'].replace('Z','+00:00'))
    except ValueError:raise ValueError('authored_at_utc needs an ISO timestamp with UTC offset') from None
    if authored.utcoffset() is None or authored.utcoffset().total_seconds()!=0:raise ValueError('Authored timestamp must include UTC offset')
    if p['ai_off_authorship_attested'] is not True or p['changed_case_not_previously_run_attested'] is not True:
        raise ValueError('Student must truthfully affirm AI-off authorship and unrun status')
    fixed={'decision_date':'2026-09-01','margin_of_safety':.15,'reference_weights':{'SGOV':.85,'IEF':0.,'LQD':0.,'VOO':.15},'direct_HD_weight':0.,'annual_cost':0.,'source_judgment':JUDGMENT,'qualitative_gate_accepted':False}
    if p['fixed_conditions']!=fixed:raise ValueError('This runner permits HD price only; all fixed conditions must remain unchanged')
    return authored


def preflight(p,precommit,attested):
    authored=validate_prediction(p)
    if not attested:raise ValueError('Run only with AI closed and explicitly supply --attest-ai-off')
    if not re.fullmatch(r'[0-9a-f]{40}',precommit or ''):raise ValueError('Provide the full pre-run Git commit SHA')
    if (ROOT/OUTPUT).exists() or (ROOT/ATTEMPT).exists():raise ValueError('A locked attempt/result already exists; runner will not repeat or overwrite it')
    if not (ROOT/'.git').exists():raise ValueError('No Capstone Git repository. Initialize and push your own prediction first')
    head=git('rev-parse','HEAD').decode().strip()
    if head!=precommit:raise ValueError('HEAD must equal the specified pre-run prediction commit')
    if git('status','--porcelain','--untracked-files=all').strip():raise ValueError('Working tree must be clean, including untracked evidence')
    if git('show',head+':'+PREDICTION)!=(ROOT/PREDICTION).read_bytes():raise ValueError('Prediction does not match the pre-run commit')
    commit_time=datetime.fromisoformat(git('show','-s','--format=%cI',head).decode().strip())
    now=datetime.now(timezone.utc)
    if not authored<=commit_time<=now:raise ValueError('Authored timestamp must precede commit, and commit must precede run; do not backdate evidence')
    remote=git('remote','get-url','origin').decode().strip()
    if not re.fullmatch(r'(?:https://github\.com/|git@github\.com:)[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?',remote):
        raise ValueError('Origin must be a credential-free GitHub repository URL')
    branch=git('symbolic-ref','--short','HEAD').decode().strip()
    remote_head=git('ls-remote','--exit-code','origin','refs/heads/'+branch).decode().split()
    if len(remote_head)!=2 or remote_head[0]!=head:raise ValueError('GitHub branch must already point to this exact prediction commit')
    tracked=git('ls-files','-z').decode().split('\0')
    required={PREDICTION,JUDGMENT,RESPONSE,'run_locked_price_test.py','engine.py','ai_review.py','vendor/hd_model.py','vendor/portfolio.py','data/operating_scenarios.json','data/etf_prices_original.csv','requirements-lock.txt'}
    if not required.issubset(set(tracked)):raise ValueError('All runner, prediction, source and evidence files must be tracked')
    hashes={f:sha((ROOT/f).read_bytes()) for f in tracked if f and (ROOT/f).is_file()}
    return {'precommit':head,'precommit_timestamp':commit_time.isoformat(),'origin':remote,'branch':branch,
            'remote_head_verified_before_execution':remote_head[0],'remote_check_at_utc':datetime.now(timezone.utc).isoformat(),
            'tracked_file_sha256_before':hashes}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--precommit');ap.add_argument('--attest-ai-off',action='store_true')
    ap.add_argument('--check-template',action='store_true',help='Validate fields only; no finance calculation, no GitHub request')
    args=ap.parse_args()
    try:
        prediction=json.loads((ROOT/PREDICTION).read_text())
        if args.check_template:
            validate_prediction(prediction);print('Template fields complete. No experiment run; no GitHub push verified.');return 0
        receipt=preflight(prediction,args.precommit,args.attest_ai_off)
        # Import finance only after all precommit and remote checks succeed.
        import engine,ai_review
        human=json.loads((ROOT/JUDGMENT).read_text());response=json.loads((ROOT/RESPONSE).read_text())
        if human['original_evidence']!=Path(RESPONSE).name or human['disposition']!='corrected' or human['qualitative_gate_accepted'] is not False:
            raise ValueError('Frozen original human judgment changed; stop and review the experiment design')
        before=engine.build_report()
        if before['context_sha256']!=human['context_sha256'] or before['hd_price']!=prediction['old_value']:
            raise ValueError('Baseline no longer matches the saved human review and declared old price')
        check=ai_review.machine_validation(response['raw_response'],before)
        if check['status']!='PASS':raise ValueError('Current validator no longer passes the original response')
        review=ai_review.validate_review(response['raw_response'],before)
        if review['assessment']!='hold_review':raise ValueError('Original model assessment changed')
        started=datetime.now(timezone.utc).isoformat()
        with (ROOT/ATTEMPT).open('x') as f:
            f.write(json.dumps({'scope':'Designated run start marker; preserve even if later execution fails','started_at_utc':started,
                'precommit':receipt['precommit'],'remote_head_verified_before_execution':receipt['remote_head_verified_before_execution'],
                'prediction_sha256':sha((ROOT/PREDICTION).read_bytes()),'ai_off_execution_attested':True},indent=2)+'\n')
        after=engine.build_report(price=prediction['new_value'])
        for key in ['data','corporate_cases','transfer','portfolios','controls','stability','sample_returns_used']:
            if before[key]!=after[key]:raise ValueError('More than HD price changed: '+key)
        for r in [before,after]:
            r['decision']=engine.decide(r['hd_price'],r['transfer'],r['portfolios']['85/15 paper reference'],False)
        unchanged=all(sha((ROOT/f).read_bytes())==h for f,h in receipt['tracked_file_sha256_before'].items())
        if not unchanged:raise ValueError('A frozen file changed during execution; no valid result recorded')
        result={'scope':'Designated student-run HD-price-only locked experiment','execution_started_at_utc':started,
            'execution_completed_at_utc':datetime.now(timezone.utc).isoformat(),**receipt,
            'ai_off_execution':'Student asserted --attest-ai-off; not independently observed',
            'prediction_verbatim':(ROOT/PREDICTION).read_text(),'before':before,'after':after,
            'only_material_input_changed':'HD price, USD/share; context/hash/price-basis labels update as derived metadata',
            'qualitative_gate':'Frozen closed from original saved judgment and model hold; no new acceptance or reuse of a stale accepted review',
            'current_original_response_validation':check,'frozen_files_unchanged':unchanged,
            'human_actual_decision_effect':None,'human_reconciliation':None,
            'status':'Measured output only; student reflection still required in a separate record'}
        with (ROOT/OUTPUT).open('x') as f:f.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print('Saved '+OUTPUT+'. Preserve it unchanged; write your reflection separately.')
        return 0
    except (ValueError,OSError,KeyError,subprocess.TimeoutExpired) as exc:
        print('STOP: '+str(exc));return 1

if __name__=='__main__':raise SystemExit(main())
