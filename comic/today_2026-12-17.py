from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def wings(x,y,s=1,flap=0,bent=False):
    # a pair of feathered glider wings on a stick frame
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    for side in (-1,1):
        tipy=-40-flap if not bent else 18
        g+=(f'<path d="M0,0 L{side*110},{tipy} L{side*96},{tipy+22} L{side*76},{tipy+30} L{side*56},{tipy*0.6+34} L{side*36},{tipy*0.3+34} L0,24 Z" fill="{PAPER}"/>'
            f'<path d="M0,0 L{side*110},{tipy}" fill="none" stroke-width="3.2"/>'
            f'<path d="M{side*30},{tipy*0.27+6} L{side*36},{tipy*0.3+32} M{side*58},{tipy*0.53+4} L{side*56},{tipy*0.6+32} M{side*84},{tipy*0.76+2} L{side*76},{tipy+28}" fill="none" stroke-width="1.6"/>'
            f'<path d="M{side*14},10 L{side*96},{tipy+14} L{side*76},{tipy+26} L{side*36},{tipy*0.3+30} Z" fill="url(#h2)" stroke="none" opacity=".55"/>')
    return g+'</g>'
def cliff(x0,top,w):
    return f'<path d="M{x0},355 L{x0},{top+8} q{w*.3},-14,{w*.6},-6 q{w*.3},2,{w*.4},10 L{x0+w},355 Z" fill="url(#h5)" {ST}/>'
def puddle(cx,cy,rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.22}" fill="url(#h6)" {ST}/><path d="M{cx-rx-14},{cy-14} l-8,-10 M{cx+rx+10},{cy-12} l10,-10 M{cx-rx},{cy-22} l-4,-12" fill="none" stroke="#3a2a14" stroke-width="1.8" stroke-linecap="round"/>'
# 1: aliens leave a pair of wings
p1=cloud(230,90,.9)+hills(250)+ground(300)+alien(58,300,.85,True,"flat")+alien(136,302,.7,False,"happy",arms="point")+wings(250,268,.55)
p1+=bubble(10,38,262,62,["GIFT: WINGS. SOAR LIKE","THE BIRDS!"],(150,98,170,98),(136,214))
# 2: Grog finds them
p2=cloud(60,80,.8)+hills(250)+ground(300)+caveman(100,300,1.0,look="side",mood="confused")+wings(232,278,.6)
p2+='<text x="102" y="172" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog leaps off the rock, flapping
p3=cloud(270,250,.8)+ground(318)+cliff(0,240,120)+wings(196,150,.9,flap=22)+caveman(196,214,.9,look="up",mood="happy",rot=8)+speedlines(150,250,4,22,200)+'<path d="M120,236 q30,-40,60,-30" fill="none" stroke="#3a2a14" stroke-width="1.6" stroke-dasharray="5 5"/>'
p3+=bubble(10,36,156,56,["GROG BIRD!","FLAP! FLAP!"],(120,88,138,86),(170,130))
# 4: Grog sits happily in a puddle a little way off; aliens observe
p4=ground(300)+cliff(0,250,56)+puddle(124,312,58)+wings(124,304,.55,bent=True)+caveman(124,318,.72,look="s",mood="happy",rot=4)+alien(298,300,.6,True,"flat")+alien(240,302,.5,False,"happy")+timedial(262,334,.42)
p4+=bubble(6,30,136,48,["GROG FLY!"],(80,78,96,78),(118,226))
p4+=bubble(158,30,168,44,["TWELVE SECONDS."],(290,70,304,68),(300,186)).replace('class="s"','class="s" style="font-size:12px"')
p4+=bubble(132,96,146,48,["MARK THE DATE:","DECEMBER 17."],(222,140,236,140),(240,232)).replace('class="s"','class="s" style="font-size:11.5px"')
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4)]))
