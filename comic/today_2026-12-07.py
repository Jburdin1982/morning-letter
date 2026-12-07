from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def blanket(x,y,w=70,h=46,rot=0):
    g=f'<g transform="translate({x},{y}) rotate({rot})" {ST}><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{PAPER}"/>'
    for i in range(1,4): g+=f'<path d="M{-w/2+i*w/4},{-h/2} v{h}" stroke-width="1.4" fill="none"/>'
    for i in range(1,3): g+=f'<path d="M{-w/2},{-h/2+i*h/3} h{w}" stroke-width="1.4" fill="none"/>'
    g+=f'<rect x="{-w/2}" y="{-h/2}" width="{w/4}" height="{h/3}" fill="url(#h2)" stroke="none"/><rect x="{w/4}" y="{h/6}" width="{w/4}" height="{h/3}" fill="url(#h2)" stroke="none"/><rect x="0" y="{-h/2}" width="{w/4}" height="{h/3}" fill="url(#h2)" stroke="none"/></g>'
    return g
def cape(x,y,s=1,flap=1):
    # behind the caveman: from shoulders sweeping to the left
    return (f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-18,-66 Q-50,-60,-{70*flap},-30 Q-{86*flap},-6,-{74*flap},10 L-{40*flap},4 Q-28,-20,-14,-30 Z" fill="url(#h2)"/>'
            f'<path d="M-{56*flap},-30 l-10,12 M-{44*flap},-14 l-12,10" stroke-width="1.4" fill="none"/></g>')
def frost(x,y): return f'<g {ST} stroke-width="1.6" fill="none"><path d="M{x-6},{y} h12 M{x},{y-6} v12 M{x-4},{y-4} l8,8 M{x+4},{y-4} l-8,8"/></g>'
# Panel 1: the gift
p1=sky+hills(296)+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+blanket(262,282)
p1+=bubble(8,34,314,64,["GIFT: THE BLANKET. WARM","NIGHTS ALL WINTER LONG!"],(118,97,138,97),(138,212))
# Panel 2: Grog finds it
p2=sky+hills(296)+ground(300)+grass(270,300,2)+blanket(220,284,80,40,-8)+caveman(110,300,1.0,look="side",mood="confused")
p2+=f'<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: the cape, on a rock
p3=sky+stars(14,7,100,230)+moon(286,120,16)+ground(300)+rock(175,300,1.7)
p3+=cape(175,266,1.0,1.0)+caveman(175,266,1.0,look="up",mood="happy")
p3+=bubble(14,30,200,58,["GROG... HERO!"],(150,88,170,88),(172,140))
# Panel 4: frosty dawn, Grog shivering in the cape
p4=sky+ground(300)
p4+=''.join(frost(x,y) for x,y in [(20,250),(300,220),(250,320),(40,330),(310,330),(150,330)])
p4+=alien(56,300,.8,True,"flat",arms="point")+alien(118,302,.66,False,"happy")
p4+=cape(236,300,0.85,0.8)+caveman(236,300,0.85,look="s",mood="shocked")
p4+=f'<path d="M206,236 l-6,-4 M206,246 l-8,0 M266,236 l6,-4 M266,246 l8,0" stroke="{INK}" stroke-width="2"/>'
p4+=bubble(6,30,190,58,["COLDEST MORNING","OF THE WEEK."],(48,86,62,86),(54,170))
p4+=bubble(150,104,172,44,["HERO... CHILLY."],(222,146,238,146),(236,190))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3,"THAT NIGHT"),panel(3,p4,"DAWN, 34 DEGREES")]))
