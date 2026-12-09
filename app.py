"""Historical HD corporate-to-investment paper decision app."""
import json
import hashlib
from datetime import datetime,timezone
import streamlit as st
import engine
import ai_review
import committee_analysis
import development_stress

st.set_page_config(page_title='HD historical committee review',layout='wide')
st.caption('I used OpenAI Codex for coding, testing and documentation, and Purdue GenAI Studio with Gemma for qualitative review. The analysis and final decisions are mine. — Ethan Todd')
st.caption('Educational analysis, not investment advice.')
st.title('HD: watch or open paper research?')
st.write('For a simulated buy-side investment committee • Historical September 1, 2026, after US market close • Direct HD weight: **0%**')
st.warning('My system verdict: DEFER approval for decision use. Historical paper validation only; current price and mandate gates are shown below.')

with st.sidebar:
    st.header('Routine scenario controls')
    st.caption('These are ordinary engineering scenarios, not the designated locked experiment.')
    hypothetical=st.checkbox('Use hypothetical HD price',value=False)
    price=st.number_input('Hypothetical HD price (USD/share)',min_value=.01,max_value=10000.,value=180.,step=1.,disabled=not hypothetical)
    cost=st.number_input('Additional annual ETF cost (basis points)',min_value=0,max_value=1000,value=0,step=25)
    return_shift=st.slider('ETF return estimate shift (percentage points)',-3.,3.,0.,.25)
    wacc_shift=st.slider('DCF WACC shift (percentage points)',-2.,2.,0.,.25)
    growth_shift=st.slider('Operating growth shift (percentage points)',-2.,2.,0.,.25)
    last36=st.checkbox('Use last 36 completed monthly returns',value=False)
    st.caption('Reference stays 85% SGOV / 15% VOO. Benchmark stays 100% SGOV. No direct HD allocation control.')

try:
    report=engine.build_report(price=price if hypothetical else None,cost=cost/10000,return_shift=return_shift/100,wacc_shift=wacc_shift/100,growth_shift=growth_shift/100,last_36=last36)
except (ValueError,KeyError,OSError) as exc:
    st.error('Analysis stopped: '+str(exc));st.stop()

cols=st.columns(3)
cols[0].metric('Downside DCF / diluted share',f"${report['transfer']['value']:.2f}")
cols[1].metric('Proposed paper-review ceiling',f"${report['decision']['review_ceiling']:.2f}")
cols[2].metric('HD case price',f"${report['hd_price']:.2f}")
st.caption('Ceiling = 85% × downside DCF value per diluted share. The 15% margin of safety is my proposed policy assumption, not an original Lab 13 rule.')
st.write(report['price_basis'])
st.write(f"Current controls: additional annual cost **{report['controls']['annual_cost']*10000:.0f} bp**; estimation window **{report['sample_returns_used']} returns**. Baseline uses **0 bp additional annual cost**, not a claim of free implementation.")
st.write(f"Current price gate: **{'PASS' if report['decision']['price_qualifies'] else 'FAIL'}**; ETF mandate: **{'PASS' if report['decision']['mandate_passes'] else 'FAIL'}**. Final action below also requires accepted current qualitative evidence.")

st.subheader('Corporate valuation feeds the investment gate')
st.dataframe([{'Scenario':n,'DCF USD/diluted share':v['value_per_share'],'WACC':v['wacc'],'Terminal growth':v['terminal_growth'],'Terminal PV / EV':v['terminal_share']} for n,v in report['corporate_cases'].items()],hide_index=True)
with st.expander('Operating forecast and interface contract'):
    st.json(report['transfer'])
    st.json(report['corporate_cases'])
st.subheader('ETF reference and fixed comparisons')
st.dataframe([{'Portfolio':n,'Estimated annual return':f"{v['net_estimated_return']:.4%}",'Annualized volatility':f"{v['volatility']:.4%}",'SGOV reserve':f"{v['reserve_weight']:.2%}",'Verdict':v['verdict'],'Violated rules':'; '.join(v['violated_rules']) or 'None'} for n,v in report['portfolios'].items()],hide_index=True)
st.caption('PASS tests only 5% estimated return and 10% SGOV reserve. It does not establish suitability, full data-window compliance or adoption readiness. These are estimates, not realized performance.')

st.subheader('Reverse DCF — historical $319.77 price')
st.caption('Post-run development diagnostics. Fixed historical inputs; sidebar controls do not change these panels or their Base-scenario anchor.')
try:
    diagnostics=committee_analysis.build_diagnostics()
    reverse=diagnostics['reverse_dcf']
    st.write(f"Tested uniform growth shift: {reverse['tested_shift_range_percentage_points'][0]:+.2f} to {reverse['tested_shift_range_percentage_points'][1]:+.2f} percentage points; endpoint values ${reverse['endpoint_prices'][0]:.4f} and ${reverse['endpoint_prices'][1]:.4f} per diluted share.")
    paths=dict(reverse['original_growth_paths'])
    if reverse['implied_growth_path'] is not None:
        st.write(f"Implied uniform shift from Base: **{reverse['shift_percentage_points']:+.4f} percentage points**. Repriced HD: **${reverse['repriced_value']:.6f}**; tolerance ${reverse['price_tolerance_usd']:.4f}/share.")
        paths['Implied at $319.77 (Base other assumptions)']=reverse['implied_growth_path']
    else:
        st.warning('No solution in the tested range: '+reverse['status'])
    st.dataframe([{'Revenue growth path':name,**{str(year):f'{g:.4%}' for year,g in zip(reverse['years'],path)}} for name,path in paths.items()],hide_index=True)
    st.caption(f"WACC fixed at {reverse['fixed_wacc']:.4%}; terminal growth fixed at {reverse['fixed_terminal_growth']:.2%}. "+reverse['fixed_assumptions'])
    st.subheader('ETF annual cost headroom — fixed 85% SGOV / 15% VOO')
    st.dataframe([{'Sample':name,'Monthly returns':v['sample_returns'],'Zero-cost estimated annual return':f"{v['gross_estimated_return']:.4%}",'Additional annual cost headroom (bp)':v['cost_headroom_bps'],'Zero-cost shortfall (bp)':v['zero_cost_shortfall_bps'],'Zero-cost verdict':v['zero_cost_verdict']} for name,v in diagnostics['etf_cost_headroom'].items()],hide_index=True)
    st.caption(diagnostics['cost_convention'])
    st.download_button('Download post-run committee diagnostics',json.dumps(diagnostics,indent=2),'post-run-committee-diagnostics.json')
except (ValueError,KeyError,OSError) as exc:
    st.error('Committee diagnostics unavailable: '+str(exc))

st.subheader('Hypothetical downside stress — separate development check')
stress=development_stress.build_stress(cost=cost/10000)
st.dataframe([{'Scenario':name,'Portfolio scenario return':f"{v['net_scenario_return']:.2%}",'Loss per illustrative $100,000':v['loss_on_initial_100000_usd']} for name,v in stress['scenarios'].items()],hide_index=True)
st.caption(stress['assumptions']+' '+stress['shock_origin']+' '+stress['limitation'])
st.caption(f'Additional annual cost in this stress: {cost} bp, matching the current cost control. Historical sample/window does not change these assumed shocks.')

st.subheader('Historical data cutoff')
st.warning(f"Only {report['data']['return_count']} completed monthly returns are available in the reused file; 60 are needed for a full five-year sample. September 2026 is excluded. Current calculation uses {report['sample_returns_used']} returns.")
with st.expander('Timing, availability and stability evidence'):
    st.json(report['data']);st.json(report['stability'])
    st.write('Do not copy Project 2’s later-window results into this historical case. These comparisons are recalculated using eligible months only. VOO may contain indirect HD exposure.')

st.subheader('Qualitative evidence review — analyst gate')
st.write('The AI interprets causal risks in retained analyst assumptions and model limitations. Code checks its schema and citations; you must assess meaning. Missing, stale or rejected evidence cannot advance HD to paper research.')
prompt=ai_review.make_prompt(report)
with st.expander('Exact prompt and source cards'):
    st.code(prompt,language='text')
    st.download_button('Download exact prompt',prompt,'qualitative-review-prompt.txt')
st.info('Start with launch_with_purdue.py in your own Terminal to enter a hidden key. Each explicit request saves a local evidence file. No credentials are stored.')
if st.button('Request review from Purdue GenAI Studio'):
    try:
        with st.spinner('Waiting for Purdue (one request, no automatic retry)…'):
            st.session_state['ai_record']=ai_review.request_purdue(report)
        st.success('Original response and machine validation saved in evidence/ai/.')
    except ai_review.PurdueRequestFailure as exc:
        st.session_state['ai_record']=None
        st.error(str(exc))
        st.json({'record':exc.record['saved_filename'],'time':exc.record['completed_at_utc'],
                 'failure':exc.record['failure_category'],'http_status':exc.record.get('http_status')})
    except (ValueError,OSError) as exc:st.error(str(exc))
records=ai_review.saved_records()
current=[r for r in records if r.get('context_sha256')==report['context_sha256']]
responses=[r for r in current if r.get('status')=='response_received']
failures=[r for r in current if r.get('status')=='request_failed']
with st.expander('Manual protocol — only after an actual API failure'):
    if not failures:
        st.write('No saved API failure for this context. Missing credentials alone do not establish an API outage.')
    else:
        selected_failure=st.selectbox('Saved actual API failure',[r['saved_filename'] for r in failures])
        failure=next(r for r in failures if r['saved_filename']==selected_failure)
        st.write('Copy the exact prompt above to Purdue GenAI Studio. Preserve its original response, even if wrong. Do not change scenario controls during this process.')
        st.json({'time':failure['completed_at_utc'],'category':failure['failure_category'],'http_status':failure.get('http_status')})
        manual_model=st.text_input('Manual response model/version')
        manual_time=st.text_input('Actual manual interaction date/time and timezone')
        manual_raw=st.text_area('Paste original Purdue response (not an API key)',height=160)
        manual_attest=st.checkbox('I confirm this is the original Purdue manual response to the exact current prompt',value=False)
        if st.button('Save original manual response and validate'):
            try:
                ai_review.save_manual_response(report,manual_raw,manual_model,manual_time,failure,manual_attest)
                st.success('Original manual response preserved.');st.rerun()
            except (ValueError,OSError) as exc:st.error(str(exc))
record=None
if responses:
    selection=st.selectbox('Saved response for the current scenario',[r['saved_filename'] for r in responses])
    record=next(r for r in responses if r['saved_filename']==selection)
    st.caption('Requested model: '+record['model']+'; returned model: '+str(record.get('returned_model','manual provenance supplied by student')))
    check=ai_review.machine_validation(record['raw_response'],report)
    st.json(check)
    with st.expander('Exact prompt and unchanged raw response'):
        st.code(record['prompt'],language='text');st.code(record['raw_response'],language='json')
    st.download_button('Download original AI evidence',json.dumps(record,indent=2),'purdue-ai-evidence.json')
    if check['status']=='PASS':
        review=ai_review.validate_review(record['raw_response'],report)
        st.subheader('Two excerpts and the model’s interpretation')
        for c in review['concerns']:
            st.write('**'+c['source_id']+'**');st.text(c['quote']);st.write('Model interpretation: '+c['implication'])
        st.write('Model summary: '+review['summary'])
        st.subheader('Model-proposed KPI — not an observed result')
        for field,value in review['proposed_kpi'].items():st.write('**'+field.replace('_',' ').capitalize()+':** '+value)
        if review['assessment']=='hold_review':st.warning('Model assessment is hold_review; saving your critique does not override that hold.')
    else:
        st.error('Machine checks failed. Original output is preserved; accepting it cannot open paper research. You can still record your critique.')
else:
    st.write('No real response saved for these controls yet. Qualitative review remains pending.')

accepted=False
if record:
    st.subheader('Your judgment of the proposed KPI')
    st.write('Would this KPI actually distinguish the downside and upside scenarios? Explain why or why not in your own words. Machine validation does not answer this question.')
    disposition=st.selectbox('Your disposition',['Not reviewed','accepted','corrected','rejected'],key='disposition_'+record['evidence_id'])
    reasoning=st.text_area('Your own reasoning about whether the KPI distinguishes the scenarios',key='reasoning_'+record['evidence_id'])
    correction=st.text_area('Your correction, if you selected corrected',key='correction_'+record['evidence_id']) if disposition=='corrected' else ''
    confirmed=st.checkbox('I reviewed the evidence; this reasoning is my own',value=False,key='own_'+record['evidence_id'])
    judgment_hash=hashlib.sha256((record['evidence_id']+disposition+reasoning+correction+str(confirmed)).encode()).hexdigest()
    if st.button('Save my judgment verbatim to validation document',disabled=not confirmed or disposition=='Not reviewed'):
        try:
            saved=ai_review.save_human_review(record,report,disposition,reasoning,correction)
            st.session_state['saved_judgment']={'hash':judgment_hash,'record':saved}
            st.success('Your reasoning was appended verbatim to docs/validation-and-ai-use.md; original AI response preserved.')
        except (ValueError,OSError) as exc:st.error(str(exc))
    saved=st.session_state.get('saved_judgment')
    accepted=bool(saved and saved['hash']==judgment_hash and saved['record']['context_sha256']==report['context_sha256'] and saved['record']['qualitative_gate_accepted'])
decision=engine.decide(report['hd_price'],report['transfer'],report['portfolios']['85/15 paper reference'],accepted)
st.subheader('Committee decision')
st.write('**'+decision['action']+' — direct HD weight remains 0%.**')
for reason in decision['reasons']:st.write('- '+reason)
st.write('**System verdict: DEFER approval for decision use.**')
st.write('Committee ask: continue paper validation; no live HD position and no ETF reallocation. Reconsider paper research only when price qualifies, the ETF reference passes and qualitative evidence is accepted. Revoke advancement if any gate fails.')
st.subheader('What would change the decision?')
st.write(f'Financial action: open paper research only if HD price is at or below the current ceiling of ${decision["review_ceiling"]:.4f} (unrounded internally), the fixed ETF reference passes the 5% estimated return and 10% reserve rules, and a valid current qualitative review is accepted. A model hold cannot be overridden. Return to watch if any gate fails. Direct HD weight stays zero; paper research is not a purchase.')
st.write('System verdict: reconsider DEFER only after a complete and defensibly dated data window, resolved valuation assumptions, credible allocation stability or an explicitly justified policy revision, a resolved qualitative hold, and independent clean-user reproduction. Then bring the evidence back to committee; do not automatically approve. Stop use and consider REJECT if material errors cannot be repaired.')
with st.expander('Stopping conditions and limitations',expanded=True):
    st.write('Halt for invalid/missing data, insufficient comparison window, a nonpositive/invalid DCF, a mismatched transfer contract, or invalid portfolio inputs. Keep on watch for a failed price, mandate or qualitative gate. Defer system adoption for unresolved timing, sample, valuation and validation evidence.')
    for line in report['limitations']:
        if not line.startswith('No authenticated Purdue AI execution'):st.write('- '+line)
    st.write('- Actual failed API request, manual Gemma response, analyst correction and completed locked record are preserved in the repository. Older frozen outputs retain their original preparation-stage wording.')
export_report=dict(report)
export_report['decision']=decision
export_report['system_recommendation']='DEFER approval for decision use; historical paper validation only'
export_report['limitations']=[line for line in report['limitations'] if not line.startswith('No authenticated Purdue AI execution')]
export_report['presentation_note']='Current presentation export; engine context hash identifies original numerical/AI context, not this augmented export. Original locked records are unchanged.'
export_report['post_run_development_stress']=stress
st.download_button('Download current numerical analysis',json.dumps(export_report,indent=2),'historical-numerical-analysis.json')
