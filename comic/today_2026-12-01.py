from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def bell(x,y,rot=0,s=1,ring=False):
    g=(f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
       f'<path d="M0,-40 v-8" fill="none" stroke-width="3"/><circle cx="0" cy="-50" r="4" fill="{PAPER}"/>'
       f'<path d="M-6,-40 q-14,4,-16,22 q-2,12,-10,18 h52 q-8,-6,-10,-18 q-2,-18,-16,-22 Z" fill="url(#h2)"/>'
       f'<circle cx="0" cy="5" r="5" fill="{INK}"/>')
    if ring: g+=(f'<path d="M-36,-30 q-8,10,0,20 M-46,-36 q-12,16,0,32 M36,-30 q8,10,0,20 M46,-36 q12,16,0,32" fill="none" stroke-width="2"/>')
    return g+'</g>'
def notes(x,y):
    return (f'<text x="{x}" y="{y}" style="font-size:26px" fill="{INK}">&#9834;</text>'
            f'<text x="{x+34}" y="{y-22}" style="font-size:22px" fill="{INK}">&#9835;</text>'
            f'<text x="{x-10}" y="{y-40}" style="font-size:20px" fill="{INK}">&#9834;</text>')
# Panel 1: the gift
p1=sky+ground(300)+grass(310,300,2)+alien(64,300,.85,True,"flat")+alien(176,302,.7,False,"happy",arms="up")+bell(262,300,0,1.0)
p1+=bubble(8,30,312,66,["GIFT: THE BELL. RING IT","WHEN DANGER COMES!"],(150,95,170,95),(176,180))
# Panel 2: Grog finds it
p2=sky+ground(300)+tree(40,300,.7)+bell(262,300,-20,.95)+caveman(170,300,1.0,look="s",mood="confused")
p2+=f'<text x="170" y="166" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: all night, jingling
p3='<rect width="330" height="355" fill="url(#h1)"/>'+stars(9,3,40,130)+moon(282,62,16)+ground(300)+caveman(120,300,1.0,look="up",mood="happy",rot=-4)+bell(64,214,-24,.8,ring=True)+notes(222,180)
p3+=bubble(70,32,190,60,["JINGLE! JINGLE!","GROG SING!"],(140,90,160,90),(126,176))
# Panel 4: the verdict
p4=sky+ground(300)+grass(150,300,3)+alien(80,302,.7,False,"happy")+alien(246,300,.85,True,"tired")
p4+=bubble(150,30,174,56,["DANGER WARNINGS:","ZERO."],(236,84,254,84),(246,192))
p4+=bubble(6,96,174,56,["BUT IT DOES FEEL","FESTIVE."],(70,150,88,150),(80,212))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2,"THE FIRST DAY OF WINTER"),panel(2,p3,"ALL. NIGHT. LONG."),panel(3,p4,"AT A SAFE DISTANCE")]))
