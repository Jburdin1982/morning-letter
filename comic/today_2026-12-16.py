from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def pot(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-16,0 q-6,-22,0,-30 h32 q6,8,0,30 Z" fill="url(#h2)"/>'
            f'<ellipse cx="0" cy="-30" rx="16" ry="5" fill="{INK}"/></g>')
def brush(x,y,ang=0,s=1):
    return (f'<g transform="translate({x},{y}) rotate({ang}) scale({s})" {ST}><path d="M0,0 L0,-46" fill="none" stroke-width="3"/>'
            f'<path d="M-5,0 q5,16,10,0 Z" fill="{INK}"/></g>')
def wall(x0=0,x1=330,top=60,bot=300):
    return f'<path d="M{x0},{top} L{x1},{top} L{x1},{bot} L{x0},{bot} Z" fill="url(#h6)" stroke="none"/><path d="M{x0},{top} Q{(x0+x1)/2},{top-14} {x1},{top}" fill="none" {ST}/>'
def painting(x,y,s=1):
    # huge stick-figure Grog with spear and a crown of rays, tiny mammoth
    g=f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round">'
    g+='<circle cx="0" cy="-118" r="16"/>'+''.join(f'<line x1="0" y1="-140" x2="0" y2="-156" transform="rotate({a} 0 -118)"/>' for a in (-50,-25,0,25,50))
    g+='<path d="M0,-102 L0,-50 M0,-50 L-22,0 M0,-50 L22,0 M0,-90 L-30,-110 M0,-90 L30,-110"/>'
    g+='<path d="M-30,-110 q-10,-8,-4,-16 M30,-110 q10,-8,4,-16" stroke-width="3"/>'  # flexing
    g+='<path d="M44,-6 q-2,-18,16,-18 q16,0,16,14 q6,2,6,12 M50,-6 v8 M70,-6 v8 M76,-14 q-4,-4,-8,0" stroke-width="2.5"/><circle cx="72" cy="-14" r="1.5" fill="#3a2a14"/>'  # tiny mammoth
    return g+'</g>'
# 1: aliens leave paint and brush
p1=sun(272,92,20)+hills(250)+ground(300)+alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="point")+pot(200,300,1)+brush(226,300,18,1)
p1+=bubble(8,38,250,64,["GIFT: PAINT. RECORD YOUR","HISTORY FOR THE FUTURE!"],(160,100,178,100),(140,214))
# 2: Grog finds it
p2=sun(272,92,20)+hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+pot(200,300,1)+brush(224,300,14,1)
p2+='<text x="112" y="172" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog paints a giant self-portrait on the cave wall
p3=wall()+ground(300)+painting(110,272,1.25)+caveman(262,300,.85,look="up",mood="happy")
p3+=bubble(156,40,170,58,["GROG BIGGEST","HUNTER EVER!"],(240,96,256,94),(262,176))
# 4: Grog admires his work; aliens peek
p4=wall()+ground(300)+painting(48,272,.9)+caveman(176,300,.75,look="s",mood="happy")+alien(256,300,.62,True,"flat")+alien(304,302,.52,False,"worried")+timedial(290,330,.45)
p4+=bubble(110,30,214,48,["HISTORICAL ACCURACY: ZERO."],(244,76,258,76),(256,196)).replace('class="s"','class="s" style="font-size:11.5px"')
p4+=bubble(4,84,150,48,["GROG ADD","MORE MUSCLES!"],(120,126,134,126),(170,220))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 15,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4)]))
