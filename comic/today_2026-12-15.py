from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def stick(x,y,ang=0,L=90,s=1):
    g=f'<g transform="translate({x},{y}) rotate({ang}) scale({s})" {ST}>'
    g+=f'<rect x="0" y="-6" width="{L}" height="12" fill="url(#h2)"/>'
    g+="".join(f'<line x1="{i*L/10:.1f}" y1="-6" x2="{i*L/10:.1f}" y2="{0 if i%5 else 4}" stroke-width="1.4"/>' for i in range(1,10))
    return g+'</g>'
def lowsun(x,y,r=18): return sun(x,y,r)
def shadow(x0,y0,x1,y1,w0=10,w1=26):
    # long winter shadow stretching from feet (x0,y0) toward (x1,y1); head blob at far end
    return (f'<path d="M{x0-w0/2},{y0} L{x1-6},{y1-w1/2} Q{x1+w1},{y1-w1/2} {x1+w1},{y1} Q{x1+w1},{y1+w1/2} {x1-6},{y1+w1/2} L{x0+w0/2},{y0+3} Z" fill="url(#h4)" stroke="{INK}" stroke-width="1.6"/>')
# 1: aliens leave the gift
p1=sun(268,92,22)+hills(250)+ground(300)
p1+=alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")+stick(170,296,0,100,1)
p1+=bubble(10,40,236,64,["GIFT: THE MEASURING STICK.","MEASURE FIELDS FAIRLY!"],(70,100,90,100),(66,212))
# 2: Grog finds it
p2=sun(268,92,22)+hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+stick(180,298,-8,110,1)
p2+='<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: late afternoon, low sun; Grog measures his long shadow
p3=sun(30,226,18)+hills(262)+ground(300)+shadow(98,312,300,334)+caveman(92,312,.9,look="side",mood="happy")+stick(140,326,4,90,.9)
p3+=bubble(120,46,200,62,["SHADOW TEN STICKS LONG!","GROG GIANT!"],(150,100,168,104),(110,226))
# 4: Grog proudly on a rock; aliens observe from behind a hill
p4=sun(26,236,16)+hills(262)+ground(300)+shadow(110,300,310,326,12,28)+rock(108,302,2.2)+caveman(108,262,.85,look="s",mood="happy")
p4+=alien(240,300,.75,True,"flat")+alien(290,302,.6,False,"worried")
p4+=bubble(106,34,220,60,["IT'S DECEMBER. EVERYONE'S","SHADOW IS LONG."],(214,92,232,92),(236,222)).replace('class="s"','class="s" style="font-size:11.5px"')
p4+=bubble(14,96,140,42,["DON'T TELL HIM."],(150,134,160,132),(286,232)) if False else bubble(146,120,150,40,["DON'T TELL HIM."],(270,156,284,154),(290,240))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 3,000 B.C."),panel(1,p2),panel(2,p3,"4 P.M., MID-DECEMBER"),panel(3,p4)]))
