from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
fs=lambda b,n: b.replace('class="s"',f'class="s" style="font-size:{n}px"')
def sock(x,y,s=1,rot=0,full=False):
    w=5 if full else 0
    g=f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
    if full: g+=''.join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="url(#h1)"/>' for cx,cy in ((-11,-9),(11,-9),(0,-10),(-5,-20),(6,-20)))
    g+=f'<path d="M{-13-w},0 V34 q0,20,20,20 h20 q12,-2,10,-13 q-2,-8,-14,-8 h{-8+w} V0 Z" fill="url(#h3)"/><rect x="{-17-w}" y="-4" width="{34+2*w}" height="12" rx="3" fill="{PAPER}"/></g>'
    return g
def fire(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-26,0 q-14,-26,2,-44 q2,14,10,16 q-4,-28,16,-46 q-2,24,12,32 q4,-6,4,-14 q18,26,4,56 Z" fill="{PAPER}"/><path d="M-10,0 q-6,-18,8,-32 q2,14,10,18 q4,8,0,14 Z" fill="url(#h1)"/><path d="M-38,4 L36,-6 M-36,-6 L38,4" stroke-width="7"/></g>')
line=lambda x1,x2,y: f'<path d="M{x1},300 V{y} M{x2},300 V{y} M{x1-6},{y} H{x2+6}" fill="none" {ST}/>'
# 1 the gift
p1=moon(292,140,20)+hills(250)+ground(300)+alien(52,300,.85,True,"flat")+alien(130,302,.7,False,"happy",arms="point")+rock(240,300,1.5)+sock(236,226,.9)
p1+=fs(bubble(10,36,300,60,["GIFT: THE SOCK.","WARM FEET ALL WINTER!"],(130,92,150,93),(130,204)),14.5)
# 2 Grog puzzled
p2=stars(14,5,40,130)+moon(290,64,18)+hills(250)+ground(300)+caveman(120,300,1.05,look="side",mood="confused")+sock(196,214,.9,-12)
p2+='<text x="118" y="160" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3 hangs it by the fire
p3=stars(10,9,110,170)+hills(250)+ground(300)+line(196,304,176)+sock(248,180,.85)+fire(250,300,.75)+caveman(84,300,1.0,look="up",mood="happy")
p3+=fs(bubble(12,34,300,62,["GROG HANG IT BY FIRE.","NOW GROG WAIT."],(80,92,102,94),(90,172)),14.5)
# 4 morning
p4=hills(250)+ground(300)+line(16,96,186)+sock(56,194,1,0,True)+caveman(140,300,.8,look="up",mood="happy")+alien(296,300,.6,True,"flat")+alien(232,302,.52,False,"worried")
p4+=fs(bubble(8,32,176,50,["SOCK GROW NUTS!"],(110,79,128,77),(136,196)),13.5)
p4+=fs(bubble(188,34,134,50,["DID YOU","FILL IT?"],(284,80,300,76),(296,196)),12.5)
p4+=fs(bubble(176,108,92,34,["...NO."],(218,141,232,141),(232,226)),13)
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 10,000 B.C."),panel(1,p2),panel(2,p3,"THAT NIGHT"),panel(3,p4,"NEXT MORNING")]))
