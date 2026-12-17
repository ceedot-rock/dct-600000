from pathlib import Path
import zipfile,json
z=zipfile.ZipFile('data/instances/json/dct-short-1000-100000-1.zip')
a=json.loads(z.read(z.namelist()[0]))
with open('replay.in','w') as f:
 print(a['jobs'],a['machines'],file=f)
 for op in a['operations']:print(op['job'],op['machine'],op['duration'],file=f)
 print(-1,-1,-1,file=f)
