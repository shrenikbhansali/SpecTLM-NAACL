"""Operator rerun plus separate raw-counter/prompt-identity verification."""
import hashlib,json
from pathlib import Path
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from rebuttal.d61_watch import e8_report
ROOT=Path('/home/heck2/sbhansali8/ReFit'); OUT=Path(__file__).resolve().parent
read=lambda p:json.loads(Path(p).read_text())
rows=lambda p:[json.loads(s) for s in Path(p).read_text().splitlines()]
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
e8_report(OUT)
auto=Path(read(ROOT/'rebuttal/D61_controller_20261126_1722/latest.json')['path'])/'E8-lite-results.json'
data=read(OUT/'E8-lite-results.json');assert data==read(auto)
assert len(data['results'])==6
checks=[]
for r in data['results']:
 cfgs=[read(Path(r[k])/'config.json') for k in ['reference_source','candidate_source']]
 for c in cfgs:
  for k,v in {'seed':0,'max_new_tokens':512,'batch_size':8,'temperature':0,'K':4,'engine_version':'0.31.0','use_prompt_token_ids':True}.items():assert c[k]==v,(k,c[k])
  assert sha(c['prompts'])==c['prompt_sha256']
 identity=lambda c:[(p['prompt_id'],p['rendered_token_ids']) for p in rows(c['prompts'])]
 assert identity(cfgs[0])==identity(cfgs[1])
 raw=[{p['prompt_id']:p for p in rows(Path(r[k])/'per_prompt.jsonl')} for k in ['reference_source','candidate_source']]
 assert raw[0].keys()==raw[1].keys()
 ids=sorted(raw[0])
 if r['panel']=='multilingual12':ids=sorted(p['prompt_id'] for p in rows(ROOT/'rebuttal/E8_lite_inputs_20261126/speed-multilingual12.jsonl'))
 assert len(ids)==r['n']
 # Recompute both statistics directly, without the reducer's metric function.
 values=[]
 for arm in raw:
  a=[]
  for q in ids:
   p=arm[q]; accepted=p['per_step_accepted'];drafted=p['per_step_drafted']
   assert len(accepted)==len(drafted)==p['num_drafts']>0
   assert sum(accepted)==p['num_accepted_tokens'] and sum(drafted)==p['num_draft_tokens']
   assert all(0<=x<=y<=4 for x,y in zip(accepted,drafted))
   a.append([1+sum(accepted)/len(accepted),sum(x>=1 for x in accepted)/len(accepted)])
  values.append(a)
 x=np.array(values);delta=x[1]-x[0]
 rng=np.random.default_rng(0);rng.integers(1,size=(10000,1));indices=rng.integers(len(ids),size=(10000,len(ids)))
 for j,label in enumerate(['tau','p1']):
  np.testing.assert_allclose(delta[:,j].mean(),r['delta_'+label],rtol=0,atol=1e-14)
  np.testing.assert_allclose(np.quantile(delta[indices,j].mean(1),[.025,.975]),r['delta_'+label+'_ci95'],rtol=0,atol=1e-14)
 checks.append({'panel':r['panel'],'reference':r['reference'],'n':len(ids),'raw_counters_and_paired_ci':'PASS','identical_rendered_ids':True})
jobs=[]
for p in sorted((ROOT/'rebuttal/runs').glob('E8lite_*/metrics.json')):
 m=read(p);assert m['exit_code']==0 and m['status']=='completed'
 end=datetime.fromisoformat(m['started'])+timedelta(seconds=m['wall_s'])
 assert end<datetime(2026,11,28,23,59,tzinfo=ZoneInfo('America/New_York'))
 jobs.append({'name':p.parent.name,'gpu_h':m['gpu_hours'],'finished_et':end.isoformat(),'metrics_sha256':sha(p)})
assert len(jobs)==6 and sum(j['gpu_h'] for j in jobs)<12
scratch=read(ROOT/'rebuttal/runs/E3b_t0_scratch20ep_s0_gcc13/metrics.json')
assert scratch['status']=='deadline_stopped' and scratch['stop_reason']=='deadline'
result={'verified_at_et':datetime.now(ZoneInfo('America/New_York')).isoformat(),'status':'pass','automatic_snapshot':str(auto),'exact_raw_rerun_match':True,'checks':checks,'jobs':jobs,'total_incremental_gpu_h':sum(j['gpu_h'] for j in jobs),'generation_and_training_gpu_h':sum(j['gpu_h'] for j in jobs if 'generation' in j['name'] or 'full_mixed' in j['name']),'cost_scope':'New E8 work only; retained 12k English responses were reused, not generated again.','scratch_stop':scratch}
(OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
