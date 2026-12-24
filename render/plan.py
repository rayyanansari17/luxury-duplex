"""small floor plans for the walkthrough map, drawn from the model's own walls"""
import re,json,sys,types
src=open('arch.py').read(); src=src.replace('from core import *','')
W=[];O=[]
env=dict(H=3.66,F4=3.96,TOP=7.62,DH=3.05,DI=2.75); import math
def wall(ax,c,a,b,z0,z1,t=.08,m=''): W.append((ax,c,min(a,b),max(a,b),z0,z1,t))
def op(ax,c,a,b,z0,z1,k): O.append((ax,c,min(a,b),max(a,b),z0,z1,k))
nil=lambda *a,**k:None
env.update(math=math,wall=wall,GRP=['x'],door=lambda ax,c,a,b,z,h=2.75,**k:op(ax,c,a,b,z,z+h,'d'),grand=lambda ax,c,a,b,z,h=3.05,**k:op(ax,c,a,b,z,z+h,'g'),glazing=lambda ax,c,a,b,z0,z1,*r,**k:op(ax,c,a,b,z0,z1,'w'),box=nil,rail=nil,line=nil,lift=nil,liftface=nil,glasslift=nil,downlight=nil,Matrix=None,quad=nil,cyl=nil,tread=nil,tube=nil,wb=nil)
body=src[src.index('# ================================================================= the plan'):]; body=re.sub(r'def lift\(.*?\n(?=# --- glass)','',body,flags=re.S); body=body.replace('GRP[0]=\'arch\'','')
exec(body.split('# slabs')[0],env)
def svg(z):
    s=[]; X=lambda x:round(x*10,1); Y=lambda y:round(-y*10,1); s.append(f'<path d="M17.2 -12.5H131V307.5H0V0H17.2Z" fill="#2c4a38"/><path d="M19 -4H88V10H19zM109 81H124V284H109zM27 288H107V300H27z" fill="#b9b8a6" opacity=".75"/><rect x="0" y="15.8" width="105.6" height="268" fill="#ece7dd"/>')
    s.append('<rect x="87.5" y="-8" width="39" height="88" fill="#%s"/>'%('6b4a34' if z<1 else '2c4a38'))
    if z>1: s.append('<rect x="95" y="-7" width="22" height="87" fill="#b9b8a6" opacity=".75"/>')
    if z>1: s.append('<rect x="13" y="16" width="73" height="64" fill="#c9bfae"/><path d="M13 16L86 80M86 16L13 80" stroke="#8c816e" stroke-width=".7"/>')
    for i in range(17): s.append(f'<path d="M1 {31.7+2.8*i:.1f}H13" stroke="#8a6a4a" stroke-width=".8"/>')
    for i in range(8): s.append(f'<path d="M{15+2.7*i:.1f} 80.5V93" stroke="#8a6a4a" stroke-width=".8"/>')
    s.append('<path d="'+''.join(f'M1.5 {246.6+2.7*i:.1f}H11.8M13.2 {246.6+2.7*i:.1f}H23.8' for i in range(12))+'M12.5 246V279" stroke="#8a6a4a" stroke-width=".8" fill="none"/>')
    for ax,c,a,b,z0,z1,t in W:
        if z0-.1<=z<z1-1.2 and z1>z+3: s.append(f'<rect x="{X(a) if ax=="x" else X(c-t)}" y="{Y(c+t) if ax=="x" else Y(b)}" width="{X(b-a) if ax=="x" else X(2*t)}" height="{X(2*t) if ax=="x" else X(b-a)}" fill="#1c2724"/>')
    for ax,c,a,b,z0,z1,k in O:
        if z-.05<=z0<z+1.95: 
            col={'w':'#8fb7bd','d':'#ece7dd','g':'#c79a52'}[k]; t=.11; s.append(f'<rect x="{X(a) if ax=="x" else X(c-t)}" y="{Y(c+t) if ax=="x" else Y(b)}" width="{X(b-a) if ax=="x" else X(2*t)}" height="{X(2*t) if ax=="x" else X(b-a)}" fill="{col}"/>')
    s.append('<rect x=".7" y=".7" width="15.8" height="14.2" fill="#8fb7bd" stroke="#1c2724" stroke-width="1.4"/><rect x="26.4" y="259" width="18" height="24" fill="#1c2724"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -15.5 137 326">'+''.join(s)+'</svg>'
open('web/f3.svg','w').write(svg(0)); open('web/f4.svg','w').write(svg(3.96)); print(len(W),len(O))
