import json; q=.3048
N={}
def n(k,x,y,label,look,t=1,z=0): N[k]=dict(p=[round(x*q,3),round(y*q,3),round(z+1.55,3)],label=label,look=[round(look[0]*q,3),round(look[1]*q,3)],t=t,f=1)
n('g0',45.5,27.85,'Garden entrance',(36,27.6)); n('e0',38.6,27.85,'Garden entrance',(30,27.6),1); n('p0',33.6,27.85,'Entrance and lift',(28,31)); n('p1',28.45,27.9,'Stairs',(28.4,36),2)
n('h0',33.7,23.2,'Hall',(28,14)); n('h1',28.0,22.2,'Hall',(31,13)); n('h2',24.6,14.9,'Hall',(32,21)); n('ps',24.6,27.6,'Passage',(15,31),2); n('bt',24.3,34.6,'Powder room',(24.6,38),2)
n('lv1',19.8,27.3,'Living room',(13,35)); n('lv2',14.2,27.6,'Living room',(18,36)); n('lv3',9.1,28.3,'Living room',(20,32),2); n('lv4',9.05,34.7,'Balcony door',(4,35.5),2); n('bal',5.6,35.6,'Balcony',(2,38))
n('d1',22.1,15.3,'Dining',(16,11)); n('d2',21.9,9.6,'Dining',(16,14.5)); n('d4',14.5,9.6,'Dining',(20,15)); n('d5',14.5,15.9,'Dining',(21,10.5),2)
n('k0',21.2,18.9,'Kitchen',(14,23)); n('k1',18.6,20.9,'Kitchen',(13.5,20.5))
n('b0',11.3,14.7,'Bedroom with green tones',(3,21)); n('b2',10.0,19.4,'Bedroom with green tones',(0,19.4),2); n('b3',6.6,24.3,'Bedroom with green tones',(9,15)); n('bb',4.1,28.5,'Large bathroom',(5.5,32.9))
n('a0',11.5,10.1,'Bedroom with blue tones',(4,2),2); n('a1',10.2,9.75,'Bedroom with blue tones',(5,2)); n('a2',1.5,9.75,'Bedroom with blue tones',(8,3)); n('a3',11.5,4.0,'Bedroom with blue tones',(3,8),2)
n('m0',24.8,10.0,'Master bedroom',(31,2),2); n('m1',25.0,5.6,'Master bedroom',(34,7)); n('m2',34.6,9.75,'Master bedroom',(27,2))
n('ba',16.55,5.9,'Bathroom',(15,.5)); n('dr',20.6,5.3,'Dressing room',(21.6,.5))
E_='g0-e0 e0-p0 p0-p1 p0-h0 h0-h1 h1-h2 h1-ps ps-bt ps-lv1 lv1-lv2 lv2-lv3 lv3-lv4 lv4-bal h2-d1 d1-d2 d2-d4 d4-d5 d5-d1 d1-k0 k0-k1 d5-b0 b0-b2 b2-b3 b3-bb d4-a0 a0-a1 a1-a2 a1-a3 d2-m0 m0-m1 m0-m2 d4-ba d2-dr'.split()
ED=[e.split('-') for e in E_]
for a,b in ED: assert a in N and b in N,(a,b)
json.dump(dict(nodes=N,edges=ED),open('nodes.json','w'))
if __name__=='__main__': print(len(N),len(ED))
