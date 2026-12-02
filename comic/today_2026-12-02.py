from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def hourglass(x,y,s=1,rot=0,flow=True):
    """Base centered at (x,y)."""
    g=(f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
       f'<rect x="-26" y="-8" width="52" height="8" rx="2" fill="url(#h2)"/>'
       f'<rect x="-26" y="-84" width="52" height="8" rx="2" fill="url(#h2)"/>'
       f'<path d="M-18,-76 q0,26,15,34 q-15,8,-15,34 h36 q0,-26,-15,-34 q15,-8,15,-34 Z" fill="{PAPER}"/>'
       f'<path d="M-12,-58 q12,8,24,0 q-4,10,-12,14 q-8,-4,-12,-14 Z" fill="url(#h4)" stroke-width="1.4"/>'
       f'<path d="M-17,-8 q17,-16,34,0 Z" fill="url(#h4)" stroke-width="1.4"/>')
    if flow: g+=f'<path d="M0,-42 V-16" stroke-width="1.6" stroke-dasharray="2 3" fill="none"/>'
    g+=f'<path d="M-22,-76 V-8 M22,-76 V-8" fill="none" stroke-width="2"/>'
    return g+'</g>'
# Panel 1: the gift
p1=sky+ground(300)+grass(300,300,2)+alien(64,300,.85,True,"flat")+alien(176,302,.7,False,"happy",arms="up")+hourglass(262,300,1.0)
p1+=bubble(8,30,312,66,["GIFT: THE HOURGLASS. NOW","THEY CAN MEASURE TIME!"],(160,95,180,95),(176,180))
# Panel 2: Grog finds it
p2=sky+sun(272,70,18)+ground(300)+tree(40,300,.7)+hourglass(255,300,.9)+caveman(160,300,1.0,look="s",mood="confused")
p2+=f'<text x="160" y="166" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: hours later, flipping it
p3=sky+sun(50,150,16)+ground(300)+rock(290,300,1.1)+caveman(110,300,1.0,look="side",mood="happy")+hourglass(214,206,.85,rot=180)
p3+=f"<path d=\"M178,232 q-10,-24,4,-44 M250,232 q10,-24,-4,-44\" fill=\"none\" stroke=\"{INK}\" stroke-width=\"2\" stroke-linecap=\"round\"/>"
p3+=bubble(150,36,170,56,["FLIP!","...FLIP!"],(220,90,238,90),(140,176))
# Panel 4: sunset verdict
p4='<rect width="330" height="355" fill="url(#h1)"/>'+f'<circle cx="165" cy="300" r="40" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'+ground(300)
p4+=alien(72,300,.85,True,"tired")+caveman(250,300,.9,look="s",mood="happy")+hourglass(196,300,.6,flow=False)
p4+=bubble(6,34,210,62,["HE SPENT THE WHOLE DAY","WATCHING TIME GO BY."],(64,94,84,94),(72,178))
p4+=bubble(196,110,128,50,["GROG VERY","BUSY!"],(244,158,262,158),(252,196))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 3,000 B.C."),panel(1,p2,"THE NEXT MORNING"),panel(2,p3,"SIX HOURS LATER"),panel(3,p4,"SUNSET")]))
