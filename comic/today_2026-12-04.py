from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def drum(x,y,s=1):
    """Bottom center at (x,y)."""
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<path d="M-30,-56 L-26,0 Q0,8,26,0 L30,-56 Z" fill="url(#h3)"/>'
    g+=f'<path d="M-30,-56 L-26,0 Q0,8,26,0 L30,-56" fill="none"/>'
    g+=f'<path d="M-28,-50 L24,-4 M28,-50 L-24,-4" fill="none" stroke-width="1.6"/>'
    g+=f'<ellipse cx="0" cy="-56" rx="30" ry="9" fill="{PAPER}"/>'
    return g+'</g>'
def hill_far(): return f'<path d="M150,250 q80,-70,180,-40 V300 H150 Z" fill="url(#h5)" stroke="{INK}" stroke-width="2"/>'
def tiny(x,y): return f'<g {ST} stroke-width="1.6"><circle cx="{x}" cy="{y-16}" r="4" fill="{INK}"/><path d="M{x},{y-12} v8 M{x-4},{y} l4,-4 l4,4 M{x-5},{y-9} h10" fill="none"/></g>'
def boom(x,y,rot=0,size=18): return f'<text x="{x}" y="{y}" class="big" text-anchor="middle" style="font-size:{size}px" transform="rotate({rot} {x} {y})">BOOM!</text>'
# Panel 1: the gift
p1=sky+mountains(250)+ground(300)+grass(20,300,2)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+drum(262,300,.9)
p1+=bubble(8,32,314,66,["GIFT: THE DRUM. SEND SIGNALS","TO FARAWAY TRIBES!"],(118,97,138,97),(138,212))
# Panel 2: Grog finds it
p2=sky+mountains(256)+ground(300)+grass(290,300,2)+drum(215,300,1.0)+caveman(110,300,1.0,look="side",mood="confused")
p2+=f'<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Grog leads a parade
p3=sky+ground(300)+drum(120,300,.9)+caveman(70,300,.95,look="s",mood="happy")
p3+=caveman(205,300,.6,look="s",mood="happy")+caveman(262,300,.55,look="s",mood="happy")+caveman(310,300,.5,look="s",mood="happy")
p3+=boom(150,190,-12,20)+boom(250,160,10,16)
p3+=speedlines(126,232,3,14,-90)
p3+=bubble(10,36,196,58,["BOOM! BOOM!","GROG PARADE!"],(60,92,80,92),(74,188))
# Panel 4: an answer from far away
p4=sky+hill_far()+tiny(262,222)+tiny(282,218)+tiny(302,222)+ground(300)+alien(150,300,.85,True,"flat")+alien(60,302,.7,False,"happy",arms="up")
p4+=f'<text x="282" y="196" class="s" text-anchor="middle" style="font-size:11px">boom boom</text>'
p4+=bubble(6,34,206,56,["LOOK! A FARAWAY TRIBE","IS ANSWERING!"],(60,88,80,88),(62,210))
p4+=bubble(150,98,168,58,["THEY ARE ASKING","HIM TO STOP."],(178,154,198,154),(156,186))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 5,000 B.C."),panel(1,p2),panel(2,p3,"FRIDAY EVENING"),panel(3,p4,"MEANWHILE, ACROSS THE VALLEY")]))
