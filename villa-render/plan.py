import re
q=.3048; src=open('house.py').read(); W=[];O=[]; H=3.3; T2=6.5; EX=.33
def w(ax,c,a,b,t=.25,*r): W.append((ax,c*q,a*q,b*q,t*q))
for m in re.finditer(r"(?<![\w])W\(('[xy]',[^()]*)\)",src): exec('w('+m[1].replace('z1=','')+')')
for m in re.finditer(r"^(?:maindoor|g?door)\('([xy])',([\d.]+)\*q,([\d.]+)\*q,([\d.]+)\*q",src,re.M): O.append((m[1],*[float(v)*q for v in m.groups()[1:]],'d'))
exec(src[src.index('WIN=['):src.index('for ax,c,a,b,z0,z1,mu in WIN')]); O+=[(a,c*q,x*q,y*q,'w') for a,c,x,y,*_ in WIN]+[('y',40.53*q,27*q,37.4*q,'w'),('y',36.33*q,35.36*q,38.12*q,'d'),('y',7.83*q,33.95*q,37.6*q,'w'),('x',29.94*q,31.25*q,34.65*q,'g')]
r=lambda ax,c,a,b,t,f:f'<rect x="{(a if ax=="x" else c-t)*10:.1f}" y="{-(c+t if ax=="x" else b)*10:.1f}" width="{(b-a if ax=="x" else 2*t)*10:.1f}" height="{(2*t if ax=="x" else b-a)*10:.1f}" fill="{f}"/>'
r0=0
s=['<rect x="0" y="-117" width="110" height="117" fill="#eee6d8"/><rect x="110" y="-117" width="13" height="38" fill="#eee6d8"/>']
def R(x0,x1,y0,y1,f): s.append(f'<rect x="{x0*q*10:.1f}" y="{-y1*q*10:.1f}" width="{(x1-x0)*q*10:.1f}" height="{(y1-y0)*q*10:.1f}" fill="{f}"/>')
def C(x,y,d,f): s.append(f'<circle cx="{x*q*10:.1f}" cy="{-y*q*10:.1f}" r="{d*q*10:.1f}" fill="{f}"/>')
K='#c4ae88'; G='#d9cfbd'
for a in((0,7.58,33.6,38.2),(0,7.58,26,32.9),(22.2,26.4,32.6,38.2),(13.33,17.9,0,7.8)): R(*a,G)
for a in((10.5,19,35.2,37.8),(10.5,13.4,29.3,35.2),(25.5,35.2,13.1,16),(32.3,35.2,16,20.1),(.3,7.2,16.4,22.5),(3.2,9.3,.3,7),(27,33.1,.3,7),(11.2,12.8,16.6,24.9),(.1,9.3,10.9,12.5),(26.9,35.9,10.9,12.5),(13.33,15.3,17.7,25.5),(15.3,23.1,23.5,25.5),(21.5,23,.4,7.5),(14.75,19.5,15.6,17.17)): R(*a,K)
for a in((15.5,31.9,1.5),(29.9,17.55,1.4)): C(*a,'#8a6a45')
for i in range(8): y=29.69+.797*i; R(26.9,29.9,y,y+.12,'#a08a66')
for i in range(8): x=29.9+.87*i; R(x,x+.12,35.27,38.17,'#a08a66')
for x in W: s.append(r(*x,'#22302a'))
for ax,c,a,b,k in O: s.append(r(ax,c,a,b,.12,{'w':'#7fb3bd','d':'#eee6d8','g':'#c79a52'}[k]))
open('web/plan.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -122 132 127">'+''.join(s)+'</svg>'); print(len(W),len(O))
