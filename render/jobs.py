import json,sys
d=json.load(open('/home/claude/duplex/nodes.json'))['nodes']; mode=sys.argv[1]; J=[]
if mode=='low':
    V=[(k,m) for m in('day','night') for k in d]; n=20
    for m in('day','night'):
        K=list(d)
        for i in range(10): J.append(dict(id=f'{m}{i}',cmd=f'python3 pano.py 1024 6 {m} '+' '.join(K[i::10])))
if mode=='full':
    J=[dict(id='s0',cmd='python3 view.py 2400 1600 18 day drawing2 sitview mirror void4 door7'),dict(id='s1',cmd='python3 view.py 2400 1600 18 day living terrace master dining walk'),dict(id='s2',cmd='python3 view.py 2400 1600 18 day living4 bed2 namaz kitchen arrive facade'),dict(id='s3',cmd='python3 view.py 2400 1600 18 night drawing2 terrace sitview living4 facade master')]
    M=[(k,m) for k in d if d[k]['t']==1 for m in('day','night')]; T=[(k,m) for k in d if d[k]['t']==2 for m in('day','night')]
    for m in('day','night'):
        a=[k for k,q in M if q==m]; b=[k for k,q in T if q==m]; n=20
        for i in range(n): J.append(dict(id=f'{m}{i:02d}',cmd=f'TIER2W=3072 python3 pano.py 4096 10 {m} '+' '.join(a[i::n]+b[i::n])))
json.dump(J,open('/home/claude/luxury-duplex/render/jobs.json','w')); print(len(J))
