from pathlib import Path as P
import hashlib,json,zipfile,sys,io,urllib.request
name='dct-short-1000-100000-1'
root=P(__file__).resolve().parent
f=root/'data'/'instances'/'json'/(name+'.zip')
url='https://raw.githubusercontent.com/ScheduleOpt/benchmarks/68e5de6ecf1627425f3e3cbf896341aa053c4846/jobshop/instances/json/'+name+'.zip'
if sys.flags.optimize:raise SystemExit('Run Python without -O')
with zipfile.ZipFile(f if f.exists() else io.BytesIO(urllib.request.urlopen(url,timeout=60).read())) as z:raw=z.read(z.namelist()[0])
assert hashlib.sha256(raw).hexdigest()=='0a15ddd525687e4f43f113cc7635e2945ad50fd5ee6bff3ecf340a7211839c27'
D=json.loads(raw);op=D['operations'];edges=D['precedences']
assert D['instance']==name and len(op)==100000 and D['jobs']==21280 and len(edges)==78720
R=[list(map(int,s.split())) for s in (root/'boost-order.txt').read_text().splitlines()]
assert len(R)==D['machines']==1000
assert sorted(i for row in R for i in row)==list(range(len(op)))
start=[-1]*len(op);end=start.copy()
for machine,r in enumerate(R):
 clock=0
 for i in r:
  a=op[i];assert (a['operation'],a['machine'],a['option'])==(i,machine,0) and a['duration']>0
  start[i]=clock;clock+=a['duration'];end[i]=clock
 assert clock==600000
for arc in edges:assert end[arc['before']]<=start[arc['after']]
from collections import defaultdict
jobs=defaultdict(list)
for a in op:jobs[a['job']].append((a['step'],a['operation']))
assert len(jobs)==21280
for seq in jobs.values():
 ids=[i for _,i in sorted(seq)]
 assert all(end[i]<=start[j] for i,j in zip(ids,ids[1:]))
assert max(end)==600000
print('Verified 100000 operations, 21280 jobs, 78720 arcs, 1000 machines. Every machine load = makespan = 600000.')
if '--export' in sys.argv:
 with (root/'schedule.csv').open('w') as f:
  f.write('operation,job,step,machine,start,end\n')
  for i,a in enumerate(op):f.write(','.join(map(str,[i,a['job'],a['step'],a['machine'],start[i],end[i]]))+'\n')
import csv
with (root/'schedule.csv').open(newline='') as f:
 rows=csv.reader(f)
 assert next(rows)==['operation','job','step','machine','start','end']
 for i,a in enumerate(op):
  assert list(map(int,next(rows)))==[i,a['job'],a['step'],a['machine'],start[i],end[i]]
 assert next(rows,None) is None
print('All 100000 CSV rows match the reconstructed schedule.')
