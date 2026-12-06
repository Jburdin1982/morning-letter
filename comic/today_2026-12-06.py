from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def kite(x,y,s=1,rot=0,tail=True):
    """Diamond kite centered at (x,y)."""
    g=f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
    g+=f'<path d="M0,-34 L24,-4 L0,40 L-24,-4 Z" fill="{PAPER}"/><path d="M0,-34 L24,-4 L0,-4 Z" fill="url(#h2)"/><path d="M0,40 L-24,-4 L0,-4 Z" fill="url(#h2)"/>'
    g+='<path d="M0,-34 V40 M-24,-4 H24" fill="none" stroke-width="1.6"/>'
    if tail: g+='<path d="M0,40 q-12,16,4,28 q16,12,2,28 q-12,12,0,24" fill="none" stroke-width="1.8"/><path d="M-6,62 l12,6 M-5,92 l12,-6 M-6,116 l12,4" stroke-width="3"/>'
    return g+'</g>'
def gusts(x,y): return f'<path d="M{x},{y} q30,-10,60,0 q14,6,22,-6 M{x+10},{y+20} q30,-8,70,2 M{x-6},{y+40} q26,-8,50,0 q10,4,16,-4" fill="none" stroke="{INK}" stroke-width="2"/>'
# Panel 1: the gift
p1=sky+hills(296)+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+kite(262,262,1.0,0,False)
p1+=bubble(8,34,314,64,["GIFT: THE KITE. STUDY THE WIND,","PREDICT THE WEATHER!"],(118,97,138,97),(138,212))
# Panel 2: Grog finds it, wind picking up
p2=sky+hills(296)+ground(300)+grass(270,300,2)+kite(228,272,0.9,-70,False)+caveman(110,300,1.0,look="side",mood="confused")+gusts(170,90)
p2+=f'<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: the cold front arrives, Grog lifted off
gx,gy=120,248
p3=sky+ground(312)+gusts(10,70)+gusts(20,140)
p3+=kite(270,90,1.0,25,False)
p3+=f'<path d="M{gx+22},{gy-58} Q{gx+90},{gy-120} {270-14},{90+36}" fill="none" stroke="{INK}" stroke-width="2"/>'
p3+=caveman(gx,gy,0.95,look="up",mood="happy",rot=-12)
p3+=f'<ellipse cx="{gx}" cy="318" rx="30" ry="4" fill="url(#h2)" stroke="none"/>'
p3+=f'<path d="M{gx-30},{gy+18} l-8,10 M{gx-12},{gy+22} l-4,12 M{gx+8},{gy+22} l2,12" stroke="{INK}" stroke-width="2"/>'
p3+=bubble(16,36,140,50,["WHEEEE!"],(70,84,90,84),(105,150))
# Panel 4: verdict, Grog a dot in the sky
p4=sky+hills(296)+ground(300)+alien(80,300,.85,True,"flat",arms="point")+alien(180,302,.7,False,"shocked",arms="up")
p4+=kite(282,62,0.42,30,False)+f'<path d="M276,80 q-4,14,-10,22" fill="none" stroke="{INK}" stroke-width="1.4"/>'+caveman(264,128,0.32,look="up",mood="happy",rot=-10)
p4+=bubble(6,40,200,58,["WELL, HE IS STUDYING","THE WIND."],(64,96,84,96),(82,206))
p4+=bubble(150,150,120,42,["UP CLOSE."],(184,190,204,190),(184,224))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 7,000 B.C."),panel(1,p2),panel(2,p3,"THE COLD FRONT ARRIVES"),panel(3,p4)]))
