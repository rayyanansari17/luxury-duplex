# ================= 4th floor =================
GRP[0]='f4'; Z=F4; H4=TOP-F4
line('y',8.62,-1,-7.96,-7.90,F4,TOP,'paint',None)
line('x',-8.11,-1,8.66,10.36,Z,TOP,'bois')
line('y',4.71,1,-17.35,-9.39,Z,TOP,'bois')
room(4.71,10.36,-8.11,-17.35,Z,H4,N=None,S=None,E='bois',W=None,ceil='tray',down=1.5,dl=26.) 
box(3.7,-9.31,Z-.02,4.72,-8.0,Z+.001,'calacatta','y'); box(4.7,-8.12,Z-.02,8.58,-8.0,Z+.0008,'calacatta','y'); box(3.6,-9.39,TOP-.02,8.6,-7.9,TOP+.05,'ceil') ; line('x',-17.35,1,8.05,10.36,Z,TOP,'marble:calawall','nero')
OX,OY=7.95,-12.6; rug(OX,OY,3.9,3.4,'rug_teal',Z); put('sofa',OX+1.15,OY,Z,-90,.96); put('curve',OX-.1,OY-2.15,Z,180,.95,{'*':'v_emerald'}); put('lounge',OX-.75,OY+1.85,Z,12,1.02,{'abric':'v_mustard','heen':'v_mustard'}); put('lounge',OX+.45,OY+1.85,Z,-12,1.02,{'abric':'v_mustard','heen':'v_mustard'}); drum(OX-.35,OY-.1,Z,.55,.36); drum(OX+.05,OY-.75,Z,.32,.45,'verde'); vasefl(OX-.4,OY,Z+.36,'goldp',.18,('p_peach','p_white'),.12); small_chandelier(OX-.2,OY,TOP-.02,Z+2.35,.70,3)
wb('y',4.72,4.80,-14.0,-11.2,Z+.06,Z+3.2,'emperador'); 
for y in(-14.02,-11.18): wb('y',4.72,4.815,y-.01,y+.01,Z,Z+3.2,'goldp')
tv('y',4.79,1,-12.6,Z+1.1,1.95); wb('y',4.80,5.20,-13.9,-11.3,Z+.30,Z+.58,'walnut','y'); box(4.85,-13.85,Z+.285,5.15,-11.35,Z+.298,'led'); vasefl(5.0,-11.6,Z+.58,'ceramic',.24,('p_white',),.13); put('vases',5.0,-13.5,Z+.58,0,.5)
floorlamp(9.85,-10.55,Z); bigpot(9.6,-14.85,Z,'oak_s',.66,.24,.48,'goldp'); bigpot(5.15,-10.15,Z,'oak_s',.62,.22,.46,'ceramic')
dress('y',10.20,-12.6,-8.80,Z+.02,Z+3.12,'drapeA',.5,side=-1); dress('y',10.20,-17.0,-13.15,Z+.02,Z+3.12,'drapeA',.5,side=-1)
put('royal',5.35,-16.6 if 0 else -16.55,Z,90,.0001,{'*':'royal_green'}); 
# mirror console by the main door
console('y',4.72+0,1,-9.9,1.1,Z,'nero') if 0 else None
frameart('y',4.73,1,-14.45,Z+1.2,.001,.001,'ink') if 0 else None
# pantry
room(4.71,10.36,-17.51,-20.36,Z,H4,N=None,S='bois',E='bois',W='bois',ceil='tray',dl=20.); line('x',-17.51,-1,8.05,10.36,Z,TOP,'paint'); box(4.71,-17.6,Z-.02,8.05,-17.3,Z+.0015,'calacatta','y')
def cab4(*a,**k): cab(*a,**k)
cab('y',10.35,-1,-20.3,-17.6,Z+.10,Z+.86,.60,'verde' if 0 else 'charcoal'); wb('y',9.80,10.35,-20.3,-17.6,Z,Z+.10,'black'); wb('y',9.72,10.355,-20.35,-17.53,Z+.86,Z+.90,'calawall'); wb('y',10.33,10.352,-20.35,-19.95,Z+.9,Z+2.0,'calawall')
cab('x',-17.52,-1,8.3,9.7,Z+2.05,Z+3.36,.36,'walnut'); cab('x',-17.52,-1,8.3,9.72,Z+.1,Z+.86,.6,'charcoal'); box(8.28,-18.15,Z+.86,9.74,-17.52,Z+.90,'calawall'); wb('x',-17.522,-17.545,8.3,10.3,Z+.9,Z+2.05,'calawall'); box(8.35,-17.8,Z+2.035,9.65,-17.75,Z+2.045,'led'); put('kettle',8.65,-17.85,Z+.9,30,.85); put('microwave',9.25,-17.82,Z+.9,-90,.7); tube([(10.27,-19.0,Z+.9),(10.27,-19.0,Z+1.22),(10.2,-19.0,Z+1.28),(10.05,-19.0,Z+1.25)],.013,'goldp',12); lathe((10.02,-19.0,Z+.90),[(.0,-.15),(.20,-.15),(.23,.0),(.25,.006)],'steel',32); vasefl(10.15,-18.25,Z+.9,'ceramic',.16,('p_yellow',),.09)
box(7.35,-19.35,Z,8.95,-18.75,Z+.98,'walnut','x'); 
for i in range(30): box(7.35+.0533*i+.008,-19.37,Z+.05,7.35+.0533*i+.045,-19.35,Z+.96,'walnut','z')
box(7.22,-19.68,Z+.98,9.08,-18.70,Z+1.03,'calawall')
for x in(7.6,8.15,8.7):
    M=L(x,-19.78,0,Z); lathe((0,0,0),[(.20,.0),(.20,.012),(.03,.03),(.018,.05),(.018,.62)],'goldp',32,M=M); rbox((0,0,.67),(.40,.38,.09),.04,'v_emerald',M); rbox((0,-.175,.82),(.40,.06,.24),.028,'v_emerald',M)
    lathe((x,-19.15,Z+1.95),[(.015,.20),(.085,.09),(.09,.0)],'goldp',32); lathe((x,-19.15,Z+1.95),[(0,.025),(.075,.015)],'bulb',24); tube([(x,-19.15,Z+2.14),(x,-19.15,TOP-.2)],.003,'black',6); light('SPOT',(x,-19.15,Z+1.94),16,.07,spot=110)
# bedroom 3, lobby, toilet
room(.10,4.55,-9.47,-14.39,Z,H4,N='paint:teal',S='bois',E='bois',W='bois',floor='oakfloor'); bed(2.2,-9.48,0,Z,'v_teal','v_mustard',1.,width=4.1); rug(2.2,-11.9,3.2,2.5,'rug_grey',Z); small_chandelier(2.2,-11.9,TOP-.02,Z+2.75,.46,2); dress('y',.27,-13.3,-10.95,Z+.02,Z+2.98,'drapeT',.42,side=1); tv('x',-14.37,1,1.35,Z+1.1,1.5); cab('x',-14.38,1,.35,2.35,Z+.35,Z+.6,.4,'walnut'); wardrobe('y',4.53,-1,-13.4,-11.9,Z,2.75,.55,seed=8); put('lounge',.85,-13.7,Z,150,.0001)
room(1.85,4.55,-14.55,-17.39,Z,H4,N='paint',S='paint',E='paint',W='paint',floor='oakfloor',ceil='flat',down=1.3,dl=18.); wardrobe('x',-17.37,1,1.9,4.5,Z,2.75,.58,seed=9)
room(.10,1.69,-14.55,-17.39,Z,H4,N='marble:calawall',S='marble:verde',E='tex:calawall',W='marble:calawall',floor='calacatta',skirt=None,ceil='flat',down=1.,dl=14.); vanity(.95,-14.56,0,Z,1.1); wc(.12,-16.25,90,Z) if 0 else None; shower(.12,1.67,-16.95,-17.37,Z,'N'); wc(.11,-16.05,90,Z)
master(F4,'v_navy','v_blush','rug_rose','tide','warmgrey','drapeT')
# bedroom 2
room(4.71,10.36,-20.52,-25.07,Z,H4,N='bois',S='bois',E='bois',W='paint:sage',floor='oakfloor'); bed(4.72,-22.85,90,Z,'v_blush','v_taupe',1.,width=4.1); rug(7.1,-22.85,2.6,3.3,'rug_rose',Z); small_chandelier(7.3,-22.85,TOP-.02,Z+2.6,.52,2); dress('y',10.2,-24.5,-21.15,Z+.02,Z+2.98,'drapeA',.5,side=-1); put('curve',9.35,-22.9,Z,-90,.72,{'*':'v_ivory'}); drum(8.62,-22.6,Z,.24,.44,'calawall'); vasefl(8.62,-22.6,Z+.44,'goldp',.12,('p_blush','p_white'),.07); put('dresser',9.0,-20.78,Z,180,.0001); cab('x',-20.54,-1,8.6,10.0,Z+.3,Z+.72,.42,'walnut'); frameart('x',-20.56,-1,9.3,Z+1.1,1.1,1.1,'blush'); lamp(8.85,-20.74,Z+.72,.5,'ceramic',12.); wardrobe('x',-25.05,1,5.1,7.9,Z,2.75,.0001,seed=1) if 0 else None; tv('x',-25.05,1,6.6,Z+1.1,1.5); cab('x',-25.06,1,5.6,7.6,Z+.35,Z+.6,.38,'walnut')
room(6.70,10.36,-25.23,-28.23,Z,H4,floor='oakfloor',ceil='tray',dl=18.); wardrobe('x',-28.21,1,6.8,10.3,Z,2.75,.58,seed=12); wardrobe('y',10.34,-1,-27.4,-25.4,Z,2.75,.55,seed=13); rbox((8.4,-26.6,Z+.22),(1.0,.55,.42),.09,'v_blush'); rug(8.4,-26.6,1.9,1.3,'rug_ivory',Z); small_chandelier(8.4,-26.6,TOP-.02,Z+2.8,.32,1)
room(4.71,6.54,-25.23,-28.23,Z,H4,N='marble:calawall',S='marble:emperador',E='tex:calawall',W='marble:calawall',floor='calacatta',skirt=None,ceil='flat',down=1.,dl=16.); put('tub',5.62,-27.72,Z,0,1.02,{'Foam':'ceramic'}); vanity(4.72,-25.95 if 0 else -26.1,-90 if 0 else 90,Z,1.05); wc(6.0,-25.24,0,Z) ; tube([(6.42,-27.4,Z),(6.42,-27.4,Z+.92),(6.30,-27.45,Z+1.0),(6.22,-27.5,Z+.90)],.014,'goldp',12)
# green entrance terrace
GRP[0]='o4'
for r in((1.72,-1.52,11.70,0.),(8.70,-8.01,11.70,-1.52),(10.56,-30.11,11.70,-8.01),(0,-30.11,10.56,-28.43)): box(r[0],r[1],Z-.021,r[2],r[3],Z-.001,'stone')
grass(1.78,9.0,-1.50,-.40,Z); hedge(1.78,11.62,-.06,-.38,Z,.52,.40,('p_blush','p_white'),fl=9)
for i in range(10): box(1.95+.74*i,-1.17,Z-.001,1.95+.74*i+.46,-.62,Z+.046,'stone','x')
grass(8.74,9.55,-1.5,-7.98,Z); grass(10.60,11.20,-.45,-7.98,Z)
for i in range(13): box(9.58,-.42-.585*i,Z-.001,10.57,-.42-.585*i-.545,Z+.016,'stone','x')
hedge(11.22,11.62,-.40,-7.9,Z,.62,.42,('p_magenta','p_magenta','p_blush'),fl=14,trees=((11.50,-1.3,'oak_s',.62),(11.50,-3.9,'oak_s',.70),(11.50,-6.6,'oak_s',.62)))
hedge(8.78,9.10,-1.7,-7.7,Z,.42,.34,('p_white','p_blush'),fl=8)
put('swing',10.15 if 0 else 10.9,-7.1,Z,-35,.0001)
for y in(-2.1,-4.2,-6.3): 
    for x in(9.32,10.86): cyl((x,y,Z),.035,.42,'nero',16); cyl((x,y,Z+.42),.05,.012,'goldp',20); cyl((x,y,Z+.36),.037,.05,'shade',16); light('POINT',(x,y,Z+.33),4.,.05,day=.15)
grass(10.58,11.36,-8.02,-30.05,Z); hedge(11.38,11.62,-8.0,-28.3,Z,.46,.34,('p_white','p_blush'),fl=7,dens=.85); grass(2.55,10.58,-28.47,-29.70,Z); hedge(.3,11.35,-29.74,-30.04,Z,.46,.34,('p_white',),fl=6,dens=.8); box(.05,-29.7,Z,2.55,-28.45,Z+.004,'stone')
for i in range(25): box(10.80,-8.45-.84*i,Z,11.22,-8.45-.84*i-.36,Z+.046,'stone')
for y in(-12.85,-17.5,-19.98,-24.85,-27.2): sconce('y',10.58,1,y,Z+2.05,day=.3)
for s_ in(8.68,): pass
sconce('x',-7.91,1,8.62+.0,Z+2.0,day=.3) if 0 else None
# timber and glass canopy over the terrace
box(8.62,-8.0,TOP-.22,8.78,-.05,TOP-.02,'bronze'); box(11.52,-8.0,TOP-.22,11.68,-.05,TOP-.02,'bronze'); 
for x,y in((11.60,-.13),(11.60,-7.92)): box(x-.06,y-.06,Z,x+.06,y+.06,TOP-.2,'bronze')
for i in range(44): box(8.7,-.15-.18*i,TOP-.16,11.6,-.15-.18*i-.05,TOP-.02,'walnut','x')
for r in((1.6,-1.2,8.7,.0),): box(r[0],r[1],TOP+.04,r[2],r[3],TOP+.2,'extw')
for p in((5.8,-24.3,3.1),(6.4,-27.2,3.1),(9.0,-27.0,3.1)): light('POINT',p,70.,.18,day=1.)
