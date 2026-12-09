from comiclib import *
night='<rect width="330" height="355" fill="url(#h4)" opacity=".55"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def star(x,y,r=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'
def chart(x,y,s=1,rot=0):
    g=f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
    g+='<rect x="-34" y="-24" width="68" height="48" fill="#fbf5e3"/>'
    g+='<rect x="-40" y="-28" width="8" height="56" rx="4" fill="url(#h2)"/><rect x="32" y="-28" width="8" height="56" rx="4" fill="url(#h2)"/>'
    for (a,b) in [(-20,-12),(-6,-4),(8,-14),(18,6),(-14,10),(4,14)]:
        g+=f'<circle cx="{a}" cy="{b}" r="2.2" fill="{INK}" stroke-width="1"/>'
    g+='<path d="M-20,-12 L-6,-4 L8,-14 M-6,-4 L4,14 L18,6" fill="none" stroke-width="1"/>'
    return g+'</g>'
# the constellation "Sky Grog": a face with shaggy hair and beard, joined dot to dot
pts=[(150,60),(180,46),(212,50),(238,68),(244,100),(232,130),(206,150),(176,152),(150,134),(140,102)]
eyes=[(176,92),(208,92)]
def skygrog(ox=0,oy=0,s=1):
    P=[(ox+x*s,oy+y*s) for x,y in pts]
    g='<path d="M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in P)+' Z" fill="none" stroke="'+INK+'" stroke-width="1.6" stroke-dasharray="5 3"/>'
    sm=[(ox+178*s,oy+120*s),(ox+192*s,oy+128*s),(ox+206*s,oy+120*s)]
    g+='<path d="M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in sm)+'" fill="none" stroke="'+INK+'" stroke-width="1.6" stroke-dasharray="5 3"/>'
    for x,y in P+sm: g+=star(x,y,3.6)
    for x,y in eyes: g+=star(ox+x*s,oy+y*s,4.6)
    return g
# Panel 1: dark of the new moon; the aliens drop the star chart
p1=night+stars(16,21,30,120)+saucer(220,70,.8,beam=True)+ground(300)+chart(222,286,.8)
p1+=alien(60,300,.85,True,"flat")+alien(130,302,.7,False,"happy",arms="point")
p1+=bubble(6,112,250,64,["GIFT: THE STAR CHART. NOW","THEY CAN FIND THEIR WAY!"],(112,175,132,175),(130,220))
# Panel 2: Grog finds it, "?"
p2=night+stars(18,5,30,140)+ground(300)+caveman(130,300,1.0,look="side",mood="confused")+chart(222,250,1.1,-8)
p2+='<text x="132" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Grog joins the dots... into himself
p3=night+stars(6,9,170,210)+skygrog(-90,-10,1.0)+ground(300)+caveman(250,300,0.95,look="up",mood="happy")
p3+=bubble(10,212,200,58,["GROG CONNECT DOTS...","GROG FACE!"],(160,262,178,258),(222,250))
# Panel 4: the aliens, the sky face, the last word to Grog
p4=night+skygrog(120,4,0.62)+ground(300)
p4+=alien(40,300,.75,True,"flat",arms="point")+alien(100,302,.62,False,"happy")
p4+=caveman(268,300,0.8,look="up",mood="happy")
p4+=bubble(4,52,170,46,["WAYS FOUND: ZERO."],(36,96,54,96),(40,196))
p4+=bubble(70,152,172,50,["BUT HE DID INVENT","THE CONSTELLATION."],(106,200,120,199),(104,232))
p4+=bubble(212,100,112,46,["NIGHT,","SKY GROG!"],(262,144,276,142),(270,206))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3,"NEW MOON"),panel(3,p4)]))
