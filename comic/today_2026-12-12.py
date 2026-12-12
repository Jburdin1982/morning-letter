from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
GL=f'<g fill="{PAPER}" fill-opacity=".35" stroke="{INK}" stroke-width="2.2"><circle cx="-8" cy="-93" r="8"/><circle cx="10" cy="-93" r="8"/><path d="M0,-94 h2 M-16,-94 l-8,-3 M18,-94 l6,-3" fill="none"/></g>'
def specs(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><circle cx="-10" cy="0" r="9" fill="{PAPER}"/><circle cx="10" cy="0" r="9" fill="{PAPER}"/><path d="M-1,0 h2 M-19,-1 l-10,8 M19,-1 l10,8" fill="none" stroke-width="2"/></g>'
def bush(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s},{s*0.62})" {ST}><path d="M-48,0 q-8,-34,20,-40 q10,-26,34,-14 q26,-14,36,12 q24,6,10,42 Z" fill="{PAPER}"/><path d="M-48,0 q-8,-34,20,-40 q10,-26,34,-14 q26,-14,36,12 q24,6,10,42 Z" fill="url(#h3)"/></g>'
gray=cloud(30,70,1.3)+cloud(190,58,1.6)
# Panel 1: aliens drop the spectacles
p1=gray+saucer(220,92,.7,beam=True)+hills(250)+ground(300)
p1+=alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")+specs(222,290,.9)
p1+=bubble(8,104,210,62,["GIFT: SPECTACLES.","SEE THE WORLD CLEARLY!"],(100,164,120,164),(140,214))
# Panel 2: Grog finds them
p2=gray+hills(250)+ground(300)+caveman(120,300,1.0,look="side",mood="confused")+specs(236,290,1.0)
p2+='<text x="122" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: Grog puts them on and spots the aliens behind the bush
p3=gray+hills(250)+ground(300)
p3+=alien(250,300,.62,True,"shocked")+alien(296,302,.58,False,"shocked")+bush(266,300,0.95)
p3+=caveman(80,300,1.0,look="side",mood="happy",hat=GL)
p3+=bubble(10,92,230,60,["GROG SEE...","TWO LITTLE SKY MEN!"],(90,150,110,150),(96,186))
# Panel 4: Glim rewinds
p4=gray+hills(250)+ground(300)+saucer(250,110,.6)
p4+=alien(80,300,.85,True,"flat",arms="point")+timedial(140,226,1.0)+alien(232,302,.7,False,"worried")
p4+=bubble(10,96,120,44,["Rewind."],(60,138,76,138),(74,184))
p4+=bubble(150,136,176,58,["NEXT TIME...","WEAKER LENSES."],(220,192,238,192),(234,218))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3,"A GRAY SATURDAY"),panel(3,p4)]))
