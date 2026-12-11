from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def bucket(x,y,s=1,full=False,up=False):
    """bottom-center at (x,y); up=True holds it mouth-up (normal)."""
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<path d="M-16,0 L-20,-34 H20 L16,0 Z" fill="url(#h1)"/><path d="M-19,-26 H19 M-17,-10 H17" fill="none" stroke-width="1.8"/>'
    g+=f'<ellipse cx="0" cy="-34" rx="20" ry="5" fill="{PAPER if not full else "url(#h6)"}"/>'
    g+=f'<path d="M-20,-34 q20,-30,40,0" fill="none" stroke-width="2"/>'
    return g+'</g>'
def sprouts(x,y,n=5,dry=False):
    out=""
    for i in range(n):
        xx=x+i*22
        if dry: out+=f'<path d="M{xx},{y} q2,-14,10,-18 M{xx},{y} q-4,-10,-10,-12" fill="none" {ST} stroke-width="1.8"/>'
        else: out+=f'<path d="M{xx},{y} v-22 M{xx},{y-14} q-10,-8,-14,-2 q6,6,14,2 M{xx},{y-18} q10,-10,14,-4 q-6,6,-14,4" fill="{PAPER}" {ST} stroke-width="1.8"/>'
    return out
def rain(seed,n=60):
    r=random.Random(seed); return "".join(f'<line x1="{(xx:=r.randint(0,330))}" y1="{(yy:=r.randint(30,330))}" x2="{xx-5}" y2="{yy+14}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>' for _ in range(n))
def darkcloud(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M0,0 q-4,-14,12,-14 q6,-14,24,-6 q18,-4,20,10 q12,2,8,10 Z" fill="url(#h4)"/></g>'
# Panel 1: aliens drop the bucket by a dry field
p1=sun(285,70,20)+saucer(200,80,.7,beam=True)+hills(250)+ground(300)+sprouts(196,300,5,dry=True)
p1+=alien(60,300,.85,True,"flat")+alien(138,302,.7,False,"happy",arms="up")+bucket(200,298,.9)
p1+=bubble(8,98,236,62,["GIFT: THE BUCKET.","WATER FOR THE CROPS!"],(110,158,130,158),(140,214))
# Panel 2: Grog finds it
p2=sun(60,70,18)+hills(250)+ground(300)+sprouts(196,300,5,dry=True)+caveman(110,300,1.0,look="side",mood="confused")+bucket(230,298,1.0)
p2+='<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Grog sits and holds the bucket up to the empty sky
p3=sun(270,72,20)+hills(250)+ground(300)+sprouts(200,300,5,dry=True)
p3+=caveman(110,300,1.0,look="up",mood="happy")
p3+=bucket(44,298,1.0)
p3+=bubble(140,96,180,66,["SKY FILL IT.","GROG WAIT."],(176,156,196,160),(132,192))
# Panel 4: Saturday: rain, full bucket, green sprouts
p4=darkcloud(10,52,1.6)+darkcloud(180,60,1.9)+rain(11,70)+hills(250)+ground(300)+sprouts(200,300,3)
p4+=caveman(120,300,0.95,look="s",mood="happy")+bucket(52,298,.85,full=True)
p4+=alien(292,302,.6,False,"shocked")
p4+=bubble(8,96,190,58,["SKY DO WORK!","GROG GENIUS FARMER!"],(90,152,110,152),(112,192))
p4+=bubble(188,166,138,44,["...HE'S NOT","WRONG."],(262,208,280,208),(282,228))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 6,000 B.C."),panel(1,p2),panel(2,p3,"FRIDAY: SUNNY"),panel(3,p4,"SATURDAY")]))
