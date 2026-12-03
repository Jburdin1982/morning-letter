from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def canoe(x,y,s=1,water=False):
    """Bottom center at (x,y)."""
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<path d="M-90,-34 q10,34,90,34 q80,0,90,-34 q-90,10,-180,0 Z" fill="{PAPER}"/><path d="M-90,-34 q10,34,90,34 q80,0,90,-34 q-90,10,-180,0 Z" fill="url(#h3)"/>'
    g+=f'<path d="M-90,-34 q90,10,180,0" fill="none"/>'
    if water: g+=f'<path d="M-80,-30 q80,8,160,0" fill="none" stroke-width="1.6" stroke-dasharray="6 4"/>'
    g+=f'<path d="M-90,-34 l-8,-10 M90,-34 l8,-10" fill="none"/>'
    return g+'</g>'
def rain(seed,n=40,y0=30,y1=290):
    import random
    r=random.Random(seed)
    return "".join(f'<line x1="{(x:=r.randint(0,340))}" y1="{(y:=r.randint(y0,y1))}" x2="{x-6}" y2="{y+16}" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>' for _ in range(n))
def bubbles(pts): return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' for x,y,r in pts)
# Panel 1: the gift
p1=sky+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")+canoe(250,300,.62)
p1+=bubble(8,30,314,66,["GIFT: THE CANOE. CROSS THE","RIVER, MEET OTHER TRIBES!"],(130,95,150,95),(140,180))
# Panel 2: Grog finds it in the rain
p2=sky+cloud(40,60,1.3)+cloud(210,72,1.1)+ground(300)+rain(2,34,90,295)+canoe(200,300,.72)+caveman(90,300,1.0,look="side",mood="confused")
p2+=f'<text x="92" y="168" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: the canoe fills with rain; Grog takes a bath
p3=sky+cloud(30,58,1.1)+cloud(240,50,1.0)+ground(300)+rain(3,26,80,240)
p3+=caveman(165,330,1.0,look="up",mood="happy")+ground(300)
p3+=canoe(165,302,.95,water=True)
p3+=f'<path d="M95,272 q70,10,140,0" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="7 4"/>'
p3+=bubbles([(120,262,7),(132,250,5),(214,258,8),(226,244,5),(236,232,3.5),(110,246,4)])
p3+=bubble(150,36,170,58,["AHHH.","GROG BATH!"],(200,92,220,92),(196,150))
# Panel 4: verdict
p4=sky+sun(276,62,16)+ground(300)+alien(60,300,.85,True,"tired")+alien(150,302,.7,False,"happy")+caveman(262,296,.55,look="s",mood="happy")+canoe(262,300,.5,water=True)
p4+=bubble(6,34,200,56,["RIVERS CROSSED:","ZERO."],(54,88,74,88),(62,180))
p4+=bubble(130,104,192,56,["BUT HE IS FINALLY","CLEAN."],(150,158,170,158),(152,224))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 6,000 B.C."),panel(1,p2,"A RAINY THURSDAY"),panel(2,p3,"THAT AFTERNOON"),panel(3,p4,"NEXT MORNING")]))
