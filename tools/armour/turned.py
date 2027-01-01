"""The nine sensors of a limb's piece, in line and with every three turned by 40 degrees; the figures are from
../../calc/ring.py.

python3 turned.py ../../suit/armour/turned.svg
"""

import math
import sys

import words

W,H=1420,900; o=[f'<rect width="{W}" height="{H}" fill="#fff"/>']
COL=["#2f6fd8","#f08a1f","#2fa84f"]
def T(x,y,s,z=15,w=400,c="#1f2328",a="middle"): o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{words.say(s)}</text>')
T(28,46,"Devět čidel na ruce: v řadách, nebo natočená",27,700,a="start")
T(28,74,"čidel je v obou případech devět, tři po obvodu a tři na délku; mění se jen natočení druhé a třetí trojice",15,400,"#57606a","start")
def half(x0,head,tw,l1,l2,good=False):
    T(x0+345,122,head,19,700)
    # the arm from the side
    x,y,w,h=x0+40,205,170,330
    o.append(f'<path d="M{x} {y} L{x+w} {y} L{x+w-25} {y+h} L{x+25} {y+h} Z" fill="#e6eaef" stroke="#1f2328" stroke-width="1.8"/>')
    T(x+w/2,y-30,"ruka zepředu",14.5,700); T(x+w/2,y-11,"plné čidlo je na naší straně",12.5,400,"#57606a")
    # the front is angle 0; the first three stand at 60, 180, 300, so that the front falls between two of them
    for i in range(3):
        yy=y+60+i*105; half_w=(w/2)-25*(yy-y)/h
        for j in range(3):
            a=math.radians(60+120*j+120*tw*i); xx=x+w/2+half_w*math.sin(a)*.97; f=math.cos(a)>0.02
            o.append(f'<circle cx="{xx:.0f}" cy="{yy}" r="10" fill="{COL[i] if f else "#fff"}" stroke="{COL[i]}" stroke-width="2.5"'+('' if f else ' stroke-dasharray="4 3"')+'/>')
        T(x+w+26,yy+5,f"{i+1}.",14,700,COL[i])
    # the arm cut across, looked at from the shoulder; the front is down
    cx,cy,r=x0+490,385,78
    for i in range(3):
        for j in range(3):
            a=math.radians(60+120*j+120*tw*i); L=62; g=math.radians(20)
            px,py=cx+r*math.sin(a),cy+r*math.cos(a)
            p=[(px+L*math.sin(a+q*g/6)*1.0,py+L*math.cos(a+q*g/6)) for q in range(-6,7)]
            off=0 if tw else (i-1)*0
            o.append(f'<path d="M{px:.1f} {py:.1f} L'+" L".join(f"{u:.1f} {v:.1f}" for u,v in p)+f' Z" fill="{COL[i]}" fill-opacity="{.38 if tw else .22}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e6eaef" stroke="#1f2328" stroke-width="1.8"/>')
    for i in range(3):
        for j in range(3):
            a=math.radians(60+120*j+120*tw*i); q=r-(0 if tw else 15*i)
            o.append(f'<circle cx="{cx+q*math.sin(a):.1f}" cy="{cy+q*math.cos(a):.1f}" r="7.5" fill="{COL[i]}" stroke="#fff" stroke-width="1.5"/>')
    T(cx,cy+5,"řez rukou",14,700); T(cx,175,"kam čidla koukají",14.5,700); T(cx,194,"barva je trojice",12.5,400,"#57606a")
    c="#2fa84f" if good else "#d6453d"
    o.append(f'<path d="M{cx} 590 L{cx} 512" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path d="M{cx-11} 526 L{cx} 506 L{cx+11} 526" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    T(cx,614,"střela zepředu",14.5,700,c)
    o.append(f'<rect x="{x0+20}" y="640" width="650" height="112" rx="10" fill="{"#eef6f0" if good else "#fdf0ef"}" stroke="{c}" stroke-width="1.6"/>')
    T(x0+345,680,l1,17,700); T(x0+345,716,l2,15.5)
half(20,"v řadách za sebou",0,"nejbližší čidlo je až 60° stranou, dosáhne na 35 %","na 20 m z téhle strany: ztracená každá rána")
half(710,"každá trojice pootočená o 40°",1/3,"nejbližší čidlo je nejvýš 20° stranou, dosáhne na 84 %","na 20 m z kterékoli strany: ztracená žádná",True)
o.append('<path d="M710 104 L710 760" stroke="#d0d7de" stroke-width="1.5"/>')
T(28,800,"Hlaveň se dvěma čočkami. Kreslené a počítané pro pušku s dosahem 50 m a ruku krytou dokola; nic není změřené. Do 10 m chytí skoro každou ránu obě uspořádání.",14.5,400,"#57606a","start")
open(sys.argv[1] if len(sys.argv) > 1 else "turned.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="830" viewBox="0 0 {W} 830" font-family="DejaVu Sans, Verdana, sans-serif">'+"".join(o)+"</svg>")
