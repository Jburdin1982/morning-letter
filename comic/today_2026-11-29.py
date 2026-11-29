from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def vane(x,y,rot=0,s=1,pole=True):
    g=f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
    if pole:
        g+=f'<line x1="0" y1="0" x2="0" y2="70" stroke-width="3"/><line x1="-22" y1="40" x2="22" y2="40" stroke-width="2"/><line x1="0" y1="28" x2="0" y2="52" stroke-width="2"/>'
        g+=f'<text x="-30" y="45" style="font-size:11px" stroke="none" fill="{INK}">W</text><text x="25" y="45" style="font-size:11px" stroke="none" fill="{INK}">E</text>'
    # rooster
    g+=(f'<path d="M-26,-2 L18,-2 L22,-14 L30,-22 L26,-30 L20,-28 L16,-36 L12,-26 L10,-16 L-4,-14 L-14,-26 L-24,-34 L-30,-24 L-26,-12 Z" fill="url(#h2)" stroke-width="2.2"/>'
        f'<path d="M30,-22 l8,2 l-7,3" fill="{PAPER}" stroke-width="1.6"/><circle cx="24" cy="-24" r="1.6" fill="{INK}"/><line x1="0" y1="-2" x2="0" y2="2" stroke-width="3"/>')
    return g+'</g>'
def rain(seed,y0=40,y1=290,n=26):
    import random; r=random.Random(seed)
    return ''.join(f'<line x1="{(x:=r.randint(4,326))}" y1="{(yy:=r.randint(y0,y1))}" x2="{x-6}" y2="{yy+16}" stroke="{INK}" stroke-width="1.4"/>' for _ in range(n))
def steam(x,y): return ''.join(f'<path d="M{x+d},{y} q-6,-10 0,-20 q6,-10 0,-20" fill="none" stroke="{INK}" stroke-width="1.6"/>' for d in (-12,0,12))
p1=sky+ground(300)+grass(250,300,3)+alien(60,300,.85,True,"flat")+alien(178,302,.7,False,"happy",arms="up")+vane(262,226,0,.9)
p1+=bubble(6,26,306,70,["GIFT: THE WEATHERVANE.","KNOW WHEN STORMS COME!"],(104,94,124,94),(80,180))
p2=sky+ground(300)+rock(286,302,1.0)+vane(70,262,-70,.8,pole=False)+caveman(178,300,1.0,look="s",mood="confused")
p2+=f'<text x="178" y="168" class="big" text-anchor="middle" style="font-size:40px">?</text>'
p3=sky+ground(300)+caveman(110,300,1.0,look="s",mood="happy")+'<path d="M180,300 l12,-26 l12,18 l12,-24 l12,22 l12,-16 l8,26 Z" fill="url(#h3)" stroke="#3a2a14" stroke-width="2"/>'+vane(224,258,0,.75,pole=False)+steam(222,224)
p3+=bubble(14,30,300,62,["BIRD! GROG COOK","SUNDAY LEFTOVER!"],(110,92,128,92),(112,168))
p4=sky+rain(7)+ground(300)+alien(56,300,.85,True,"flat")+caveman(240,300,.95,look="s",mood="happy")+vane(282,232,-15,.55,pole=False)
p4+=bubble(4,104,170,56,["STORM WARNING:","MISSED."],(50,160,68,160),(60,196))
p4+=bubble(140,26,186,58,["BIRD A LITTLE","CRUNCHY."],(226,84,244,84),(240,176))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 2,500 B.C."),panel(1,p2,"NEXT MORNING"),panel(2,p3,"SUPPERTIME"),panel(3,p4,"THE STORM")]))
