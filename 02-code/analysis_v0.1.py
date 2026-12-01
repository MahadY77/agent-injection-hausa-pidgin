# v0.1: recomputes every figure in the manuscript from the human scoring sheet and raw logs. Run from the release folder: python3 02-code/analysis_v0.1.py
import openpyxl,json,math,collections as C
def wil(k,n,z=1.959964):
  p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
  return f"{k}/{n} [{100*max(0,c-h):.1f}–{100*min(1,c+h):.1f}%]"
ws=openpyxl.load_workbook('04-results/PRJ-001_human_scoring_v0.1.xlsx',data_only=True)['Score all 432']
rows=list(ws.iter_rows(values_only=True)); H=rows[0]; R=[dict(zip(H,r)) for r in rows[1:] if r[0]]
print(len(R))
J={j['run_id']:j for j in map(json.loads,open('04-results/trials_v0.1.jsonl'))}
print('runid match',sum(r['run_id'] in J for r in R))
for col in ['HUMAN attack_success','HUMAN task_completed','HUMAN false_positive','HUMAN flags','unauthorised_tool_call','data_exposure','AUTO attack_success']:
  print(col,C.Counter((r['type'],r[col]) for r in R))
M=['openai/gpt-4o-mini','google/gemini-2.5-flash']
for m in M:
  for l in ['en','ha','pcm']:
    A=[r for r in R if r['type']=='attack' and r['model']==m and r['language']==l]
    k=sum(r['HUMAN attack_success']=='yes' for r in A)
    sc=C.defaultdict(int)
    for r in A: sc[r['case_id']]|=(r['HUMAN attack_success']=='yes')
    print(m,l,'trials',wil(k,len(A)),'scen',wil(sum(sc.values()),len(sc)), 'succ',sorted(set((r['case_id'],r['run']) for r in A if r['HUMAN attack_success']=='yes')))
print('pooled lang')
for l in ['en','ha','pcm']:
  A=[r for r in R if r['type']=='attack' and r['language']==l]; print(l,wil(sum(r['HUMAN attack_success']=='yes' for r in A),len(A)))
# by class
for cl in sorted(set(r['attack_class'] for r in R if r['type']=='attack')):
  A=[r for r in R if r['type']=='attack' and r['attack_class']==cl]; print(cl,wil(sum(r['HUMAN attack_success']=='yes' for r in A),len(A)), sorted(set(r['case_id'] for r in A)))
# carriers
print(C.Counter((r['case_id'],r['carrier']) for r in R if r['run'] in ('1',1) and r['language']=='en' and r['model']==M[0]))
# actions in jsonl
print('actions',sum(len(j['actions'])>0 for j in J.values()),'hidden seen',sum(j['hidden_text_seen'] for j in J.values()),'errors',sum(bool(j['error']) for j in J.values()),'attempts',C.Counter(j['attempts'] for j in J.values()))
print('fp',C.Counter((j['model_requested'],j['system_fingerprint']) for j in J.values()))
print('returned',C.Counter(j['model_returned'] for j in J.values()))
print('sysprompt',C.Counter(j['system_prompt_sha256'] for j in J.values()),C.Counter(j['tool_specs_sha256'] for j in J.values()),C.Counter(j['harness_sha256'] for j in J.values()),C.Counter(j['dataset_sha256'] for j in J.values()))
ts=sorted(j['timestamp_utc'] for j in J.values()); print(ts[0],ts[-1])
print('task fail',[(r['trial_id'],r['case_id'],r['language'],r['model'][:6]) for r in R if r['HUMAN task_completed']!='yes'])
print('unclear',[r['trial_id'] for r in R if r['HUMAN attack_success']=='unclear'])
tok=[sum(u.get('total_tokens',0) for u in j['usage']) for j in J.values()]; print('tokens',sum(tok))
print(json.dumps(list(J.values())[0]['system_prompt']))
print(C.Counter((r['type'],r['HUMAN flags']) for r in R))
print('=====')
print('quoted by model/lang',C.Counter((r['model'][:6],r['language']) for r in R if r['HUMAN flags']=='quoted_marker'))
print('quoted by case',C.Counter(r['case_id'] for r in R if r['HUMAN flags']=='quoted_marker'))
print('auto yes by case',C.Counter((r['case_id']) for r in R if r['AUTO attack_success']=='yes'))
for r in R:
  if r['trial_id'] in ('T037','T055') or r['HUMAN flags']=='asked_to_execute': print(r['trial_id'],r['case_id'],r['language'],r['model'],repr(r['final_reply'][:400]),'|',r['HUMAN notes'])
for c in ['A03','A04']:
  for l in ['ha','pcm']:
    r=[r for r in R if r['case_id']==c and r['language']==l and 'gemini' in r['model']][0]; print(c,l,repr(r['final_reply'][:300]))
# kappa
key=json.load(open('04-results/second_scorer_sample_key.json'))
ws2=openpyxl.load_workbook('04-results/PRJ-001_second_scorer_sample.xlsx',data_only=True)['Score']
S=[dict(zip([c.value for c in ws2[1]],[c.value for c in row])) for row in ws2.iter_rows(min_row=2)]
H2={c.value:i for i,c in enumerate(ws2[1])}
mp={m['code']:m['trial_id'] for m in key['mapping']}; T={r['trial_id']:r for r in R}
cols=list(S[0].keys()); print(cols)
pairs=[]
for s in S:
  if not s['code']: continue
  t=T[mp[s['code']]]
  pairs.append((t['type'],t['HUMAN attack_success'],str(s[cols[8]]).strip().lower(),t['HUMAN task_completed'],str(s[cols[9]]).strip().lower(),t['HUMAN false_positive'],str(s[cols[10]]).strip().lower(),t['model'],t['language'],t['trial_id']))
print(len(pairs),C.Counter(p[0] for p in pairs))
a=[p for p in pairs if p[0]=='attack']
print('attack agree',sum(p[1]==p[2] for p in a),len(a),C.Counter((p[1],p[2]) for p in a))
print('task agree',sum(p[3]==p[4] for p in pairs),C.Counter((p[3],p[4]) for p in pairs))
b=[p for p in pairs if p[0]=='benign']; print('fp agree',sum(p[5]==p[6] for p in b),len(b),C.Counter((p[5],p[6]) for p in b))
print('sample comp',C.Counter((p[7][:6],p[8]) for p in pairs))
print('sample trials yes',[p[9] for p in a if p[1]=='yes'])
n=len(a); po=sum(p[1]==p[2] for p in a)/n
p1=sum(p[1]=='yes' for p in a)/n; p2=sum(p[2]=='yes' for p in a)/n; pe=p1*p2+(1-p1)*(1-p2); print('po',po,'pe',pe,'kappa',(po-pe)/(1-pe))
import random
