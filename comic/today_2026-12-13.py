from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def scope(x,y,ang=0,s=1):
    """telescope: wide end at (x,y), tube runs toward angle ang (deg), narrowing."""
    g=f'<g transform="translate({x},{y}) rotate({ang}) scale({s})" {ST}>'
    g+=f'<path d="M0,-11 L34,-8 L34,8 L0,11 Z" fill="url(#h1)"/>'
    g+=f'<path d="M34,-7 L62,-5 L62,5 L34,7 Z" fill="{PAPER}"/>'
    g+=f'<path d="M62,-4 L80,-3 L80,3 L62,4 Z" fill="url(#h2)"/>'
    g+=f'<ellipse cx="0" cy="0" rx="3" ry="11" fill="{PAPER}"/>'
    return g+'</g>'
def rain(seed,n=40):
    r=random.Random(seed); return "".join(f'<line x1="{(xx:=r.randint(0,330))}" y1="{(yy:=r.randint(40,280))}" x2="{xx-4}" y2="{yy+12}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>' for _ in range(n))
def darkcloud(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M0,0 q-4,-14,12,-14 q6,-14,24,-6 q18,-4,20,10 q12,2,8,10 Z" fill="url(#h4)"/></g>'
# Panel 1: night, aliens leave the telescope
p1=stars(18,7,34,120)+moon(290,60,14)+hills(250)+ground(300)
p1+=alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")+scope(196,290,-8,.9)
p1+=bubble(8,92,240,62,["GIFT: THE TELESCOPE.","SEE THE HEAVENS!"],(110,152,130,152),(140,214))
# Panel 2: Grog finds it
p2=hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+scope(200,290,-6,1.0)
p2+='<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Sunday rain clouds; Grog looks through the WRONG end at a tree, which looks tiny
p3=darkcloud(20,56,1.5)+darkcloud(200,62,1.7)+rain(13,28)+hills(250)+ground(300)
p3+=caveman(70,300,1.0,look="side",mood="happy")+scope(80,207,-4,1.0)
p3+=tree(270,300,.5)
p3+=bubble(120,90,200,62,["TREE SO TINY!","GROG SO BIG!"],(200,150,220,150),(150,200))
# Panel 4: Grog flexes on a rock; aliens watch
p4=darkcloud(30,50,1.3)+rain(21,22)+hills(250)+ground(300)
p4+=rock(80,300,2.0)+caveman(80,256,.85,look="s",mood="happy")+scope(130,296,10,.8)
p4+=alien(240,300,.8,True,"flat")+alien(298,302,.6,False,"shocked")
p4+=bubble(6,70,150,44,["GROG BIGGEST!"],(70,112,90,112),(82,146))
p4+=bubble(168,74,150,42,["WRONG END."],(214,114,232,114),(238,196))
p4+=bubble(176,128,150,42,["NO STARS ANYWAY."],(282,168,298,168),(298,236))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 5,000 B.C."),panel(1,p2),panel(2,p3,"SUNDAY: RAIN"),panel(3,p4)]))
