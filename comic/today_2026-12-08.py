from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def sundial(x,y,s=1,shadow=True):
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<path d="M-14,0 v-30 h28 v30 Z" fill="url(#h2)"/>'
    g+=f'<ellipse cx="0" cy="-34" rx="40" ry="12" fill="{PAPER}"/>'
    for a in range(-60,61,20):
        import math
        g+=f'<path d="M{34*math.sin(math.radians(a)):.1f},{-34-10*math.cos(math.radians(a)):.1f} l{-4*math.sin(math.radians(a)):.1f},{2*math.cos(math.radians(a)):.1f}" stroke-width="1.4" fill="none"/>'
    if shadow: g+=f'<path d="M0,-34 L26,-28 L24,-26 Z" fill="{INK}" stroke-width="1"/>'
    g+=f'<path d="M-2,-34 L0,-58 L16,-34 Z" fill="url(#h1)"/>'
    return g+'</g>'
def zz(x,y): return f'<text x="{x}" y="{y}" class="big" style="font-size:22px">Z</text><text x="{x+18}" y="{y-16}" class="big" style="font-size:17px">z</text><text x="{x+32}" y="{y-30}" class="big" style="font-size:13px">z</text>'
# Panel 1: the gift, under a clear morning sun
p1=sky+sun(290,62,18)+hills(296)+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+sundial(258,300,1.0)
p1+=bubble(8,96,250,64,["GIFT: THE SUNDIAL. NOW","THEY CAN TELL TIME!"],(118,159,138,159),(140,218))
# Panel 2: Grog finds it
p2=sky+sun(290,62,18)+hills(296)+ground(300)+grass(272,300,2)+sundial(226,300,1.0)+caveman(110,300,1.0,look="side",mood="confused")
p2+=f'<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: noon, clouds roll in, the shadow is gone, Grog naps beside it
p3=sky+cloud(30,90,1.6)+cloud(150,70,1.9)+cloud(240,110,1.4)+ground(300)+sundial(282,300,0.9,shadow=False)
p3+=caveman(176,290,0.95,look="s",mood="happy",rot=-84)+zz(16,248)
p3+=bubble(40,128,200,58,["NO SHADOW...","NAP TIME!"],(120,185,138,185),(90,266))
# Panel 4: late gray afternoon; Grog still asleep
p4=sky+cloud(250,140,1.2)+ground(300)
p4+=alien(40,300,.75,True,"flat",arms="point")+alien(96,302,.62,False,"happy")
p4+=caveman(246,294,0.8,look="s",mood="happy",rot=-84)+zz(250,250)
p4+=bubble(4,34,222,60,["CLOUDY SINCE NOON.","NO SHADOW AT ALL."],(36,92,54,92),(40,196))
p4+=bubble(70,110,186,42,["SO WHAT TIME IS IT?"],(110,150,126,150),(100,226))
p4+=bubble(196,170,128,40,["NAP O'CLOCK."],(222,208,238,208),(166,272))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 6,000 B.C."),panel(1,p2),panel(2,p3,"NOON"),panel(3,p4,"LATE AFTERNOON")]))
