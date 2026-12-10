from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def leg(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<path d="M-4,-2 l-14,-4 q-6,-6,0,-10 q4,-2,6,3 l12,5 Z" fill="{PAPER}" stroke-width="1.8"/>'
            f'<ellipse cx="10" cy="0" rx="16" ry="11" fill="url(#h2)"/></g>')
def scale(x,y,s=1,tilt=0,left="",right=""):
    """base at (x,y); tilt in degrees (+ = right pan down)"""
    import math
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+='<path d="M-22,0 h44 l-8,-10 h-28 Z" fill="url(#h1)"/><rect x="-4" y="-120" width="8" height="110" fill="url(#h3)"/>'
    dx=60*math.cos(math.radians(tilt)); dy=60*math.sin(math.radians(tilt))
    g+=f'<line x1="{-dx:.1f}" y1="{-120-dy:.1f}" x2="{dx:.1f}" y2="{-120+dy:.1f}" stroke-width="4"/><circle cx="0" cy="-122" r="5" fill="{PAPER}"/>'
    for sx,sy,cont in ((-dx,-120-dy,left),(dx,-120+dy,right)):
        py=sy+44
        g+=f'<path d="M{sx:.1f},{sy:.1f} L{sx-20:.1f},{py:.1f} M{sx:.1f},{sy:.1f} L{sx+20:.1f},{py:.1f}" fill="none" stroke-width="1.6"/>'
        g+=f'<path d="M{sx-26:.1f},{py:.1f} q26,18,52,0 Z" fill="{PAPER}"/>'
        g+=cont.replace('PX',f'{sx:.1f}').replace('PY',f'{py:.1f}')
    return g+'</g>'
def legs_on(px,py): return leg(px,py-4,0.8)
# Panel 1: the aliens drop the gift
p1=cloud(30,60,.9)+saucer(230,70,.8,beam=True)+hills(250)+ground(300)
p1+=alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")
p1+=scale(240,300,.6)
p1+=bubble(8,108,240,62,["GIFT: THE BALANCE SCALE.","FAIR TRADE AT LAST!"],(126,168,146,168),(140,224))
# Panel 2: Grog finds it
p2=cloud(200,50,.8)+hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+scale(240,300,.85)
p2+='<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: one leg in each pan; perfectly even
lg='<g transform="translate(PX,PY)">'+leg(0,-6,0.9)+'</g>'
p3=hills(250)+ground(300)+scale(110,300,1.15,0,lg,lg)+caveman(260,300,0.95,look="side",mood="happy",flip=True)
p3+=bubble(130,40,196,72,["SAME SIZE! GROG","EAT BOTH...","TO BE FAIR!"],(250,108,266,106),(262,190))
# Panel 4: empty pans, a round Grog, the aliens
p4=hills(250)+ground(300)+scale(185,300,.65)
p4+=caveman(250,300,0.9,look="s",mood="happy")+'<path d="M226,262 q24,22,48,0" fill="none" stroke="'+INK+'" stroke-width="2.4"/>'
p4+=alien(112,300,.75,True,"flat")+alien(42,302,.62,False,"happy",arms="point")
p4+=bubble(4,40,196,50,["NOBODY GOT MORE","THAN ANYBODY."],(34,88,50,88),(42,238))
p4+=bubble(112,118,180,50,["NOBODY ELSE","GOT ANYTHING."],(132,166,150,166),(116,206))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 7,000 B.C."),panel(1,p2),panel(2,p3,"LUNCHTIME"),panel(3,p4)]))
