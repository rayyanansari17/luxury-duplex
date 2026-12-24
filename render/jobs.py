import json,sys
d=json.load(open('/home/claude/duplex/nodes.json'))['nodes']; J=[]
KEEP='ct lb gb gt m1 m2 mb cl sr q0 q1 q2 w1 w2 w3 w4 r3 r4 r5 c0'.split()   # inner rooms that did not change
day='drawing2 sitout lounge sitview arrive lift void4 stairs lifto door7 walk walk4 mirror living dining kitchen namaz master bath terrace living4 bed2 bed3 guest pantry dressing facade2'.split()
night='facade2 sitout terrace drawing2 lounge arrive walk living4 sitview lifto void4 living'.split()
for i in range(9): J.append(dict(id=f's{i}',cmd='python3 view.py 3000 2000 22 day '+' '.join(day[i::9])))
for i in range(4): J.append(dict(id=f'n{i}',cmd='python3 view.py 3000 2000 24 night '+' '.join(night[i::4])))
for m in('day','night'):
    a=[k for k in d if d[k]['t']==1 and k not in KEEP]; b=[k for k in d if d[k]['t']==2 and k not in KEEP]; n=15
    for i in range(n): J.append(dict(id=f'{m}{i:02d}',cmd=f'TIER2W=3072 python3 pano.py 4096 10 {m} '+' '.join(a[i::n]+b[i::n])))
json.dump(J,open('/home/claude/luxury-duplex/render/jobs.json','w')); json.dump(KEEP,open('keep.json','w')); print(len(J),J[0],J[13])
