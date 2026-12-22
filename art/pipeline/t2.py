import json,re
from cast import C,PET
J=[]
D=[('S',0),('SW',-45),('W',-90),('NW',-135),('N',180)]
for n,p in C.items():
    for d,r in D:
        for f in (0,1,2):J.append(dict(id=f'{n}_{d}{f}',prop='person',p=p,f=f,rot=r,px=20,pitch=20,noshadow=True,box=[26,48,13,44]))
for n,p in PET.items():
    for d,r in D:
        for f in (0,1,2,3):J.append(dict(id=f'{n}_{d}{f}',prop='quad',p=p,f=f,rot=r,px=24,pitch=32,noshadow=True,box=[40,42,20,30]))
for d,r in D:
    for f in (0,1,2):J.append(dict(id=f'gull_{d}{f}',prop='gull',f=f,rot=r,px=22,pitch=35,noshadow=True,box=[36,32,18,22]))
for d,r in D:
    for tag,kw in (('c0',dict(pose='carry',f=0)),('c1',dict(pose='carry',f=1)),('c2',dict(pose='carry',f=2)),('r1',dict(run=1,f=1)),('r2',dict(run=1,f=2)),('w1',dict(pose='work',f=0)),('w2',dict(pose='work',f=0,run=1))):
        J.append(dict(id=f'lauren_{d}{tag}',prop='person',p=C['lauren'],rot=r,px=20,pitch=20,noshadow=True,box=[30,50,15,45],**kw))
J.append(dict(id='lauren_Sy',prop='person',p=C['lauren'],pose='cheer',rot=0,px=20,pitch=20,noshadow=True,box=[30,50,15,45]))
json.dump(J,open('t2.json','w'))
names=re.findall(r"^P\('(\w+)'",open('props.js').read(),re.M)
json.dump([dict(id=n,prop=n) for n in names],open('t3.json','w'));print(len(J),len(names))
