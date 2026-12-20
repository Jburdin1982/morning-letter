from comiclib import *
import random
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def pillow(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<path d="M-30,-16 q30,-8,60,0 q8,16,0,32 q-30,8,-60,0 q-8,-16,0,-32 Z" fill="{PAPER}"/>'
            f'<path d="M-30,-16 l-6,-5 M30,-16 l6,-5 M-30,16 l-6,5 M30,16 l6,5" fill="none" stroke-width="2"/>'
            f'<path d="M-18,-4 q18,6,36,0" fill="none" stroke-width="1.4"/></g>')
def feathers(n,seed,x0,x1,y0,y1):
    r=random.Random(seed); o=[]
    for _ in range(n):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1); a=r.uniform(-60,60)
        o.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})" {ST}><path d="M-7,0 q7,-5,14,0 q-7,5,-14,0 Z" fill="{PAPER}" stroke-width="1.3"/><path d="M-9,0 h18" fill="none" stroke-width="1"/></g>')
    return ''.join(o)
# 1: aliens leave a pillow on a rock
p1=sun(290,150,16)+hills(250)+ground(300)+alien(56,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(240,300,1.4)+pillow(240,262,.8)
p1+=bubble(10,38,290,64,["GIFT: THE PILLOW. REST WELL,","WAKE UP READY TO WORK."],(70,102,90,102),(64,196))
# 2: Grog finds it, puzzled
p2=sun(290,120,16)+hills(250)+ground(300)+rock(250,300,1.4)+caveman(130,300,1.0,look="side",mood="confused")+pillow(176,236,.7,-15)
p2+='<text x="128" y="172" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog swings it, it bursts
p3=hills(250)+ground(300)+caveman(110,300,1.0,look="up",mood="happy")+pillow(190,180,.75,30)+feathers(18,3,150,320,100,250)+speedlines(150,200,4,22,40)
p3+='<text x="200" y="96" class="big" text-anchor="middle" transform="rotate(-8 200 96)">FWUMP!</text>'
# 4: feathers drift down like snow
p4=hills(250)+ground(300)+feathers(34,9,10,320,30,290)+caveman(70,300,.85,look="up",mood="happy")+alien(292,300,.6,True,"flat")+alien(232,302,.5,False,"happy")
p4+=bubble(8,26,190,56,["GROG MAKE SNOW!","WARM SNOW!"],(60,82,76,82),(70,170)).replace('class="s"','class="s" style="font-size:13px"')
p4+=bubble(150,96,172,40,["REST ACHIEVED: ZERO."],(280,136,292,136),(290,232)).replace('class="s"','class="s" style="font-size:11.5px"')
p4+=bubble(118,150,150,40,["WHITE CHRISTMAS?"],(220,190,232,190),(232,262)).replace('class="s"','class="s" style="font-size:11.5px"')
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 8,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4,"SUNDAY")]))
