from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def coil(x,y,s=1):
    """Coiled rope, bottom center at (x,y)."""
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    for i,(rx,ry,dy) in enumerate([(34,11,-6),(30,10,-14),(26,9,-22),(22,8,-30)]):
        g+=f'<ellipse cx="0" cy="{dy}" rx="{rx}" ry="{ry}" fill="{PAPER}"/><path d="M-{rx-6},{dy+2} q{rx-6},{ry-2},{2*(rx-6)},0" fill="none" stroke-width="1.4"/>'
    g+=f'<path d="M22,-30 q18,-6,24,8 q4,10,14,10" fill="none" stroke-width="3"/>'
    return g+'</g>'
def stones(x,y): return rock(x,y,.8)+rock(x+34,y,.9)+rock(x+16,y-16,.7)
# Panel 1: the gift
p1=sky+mountains(250)+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+coil(270,300,1.0)+stones(190,330)
p1+=bubble(8,32,314,66,["GIFT: THE ROPE. HAUL STONES,","BUILD GREAT WALLS!"],(118,97,138,97),(138,212))
# Panel 2: Grog finds it
p2=sky+mountains(256)+ground(300)+grass(290,300,2)+coil(220,300,1.0)+caveman(110,300,1.0,look="side",mood="confused")
p2+=f'<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Grog skips rope
gx,gy,s=165,282,1.0
p3=sky+ground(300)+f'<ellipse cx="{gx}" cy="306" rx="34" ry="5" fill="url(#h2)" stroke="none"/>'
p3+=f'<path d="M{gx-40},{gy-26} Q{gx-70},{gy-200} {gx},{gy-205} Q{gx+70},{gy-200} {gx+42},{gy-34}" fill="none" stroke="{INK}" stroke-width="3"/>'
p3+=caveman(gx,gy,s,look="s",mood="happy")
p3+=f'<path d="M{gx-80},{gy-150} q-10,10,-4,22 M{gx+82},{gy-150} q10,10,4,22" fill="none" stroke="{INK}" stroke-width="2"/>'

p3+=bubble(8,34,150,58,["ONE! TWO!","THREE! FOUR!"],(60,90,80,90),(118,150))
p3+=f'<text x="275" y="80" class="big" text-anchor="middle" style="font-size:22px">...ONE!</text>'
# Panel 4: verdict
p4=sky+mountains(250)+ground(300)+alien(80,300,.85,True,"flat")+alien(180,302,.7,False,"happy",arms="up")+stones(255,300)
p4+=bubble(6,34,184,52,["STONES HAULED: ZERO."],(64,84,84,84),(82,170))
p4+=bubble(140,96,184,58,["BUT NOW HE CAN","COUNT TO FOUR!"],(184,152,204,152),(186,196))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3,"SATURDAY MORNING"),panel(3,p4)]))
