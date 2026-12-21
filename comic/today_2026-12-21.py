from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def tablet(x,y,s=1,rot=0,txt=True):
    t=(f'<text x="0" y="-22" text-anchor="middle" style="font-family:serif;font-size:9px;font-weight:bold" fill="{INK}" stroke="none">WORK:</text>'
       f'<text x="0" y="-10" text-anchor="middle" style="font-family:serif;font-size:8px;font-weight:bold" fill="{INK}" stroke="none">SUNUP TO</text>'
       f'<text x="0" y="1" text-anchor="middle" style="font-family:serif;font-size:8px;font-weight:bold" fill="{INK}" stroke="none">SUNDOWN</text>') if txt else ''
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<path d="M-24,10 V-28 q0,-12,24,-12 q24,0,24,12 V10 Z" fill="{PAPER}"/>{t}</g>')
# 1: aliens leave the tablet on a rock
p1=sun(285,150,16)+hills(250)+ground(300)+alien(56,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(240,300,1.4)+tablet(240,266,1.15)
p1+=bubble(8,34,300,68,["GIFT: THE WORK SCHEDULE.","A FULL DAY'S WORK, EVERY DAY!"],(150,100,170,100),(134,214)).replace('class="s"','class="s" style="font-size:14px"')
# 2: Grog reads it, puzzled
p2=sun(285,130,16)+hills(250)+ground(300)+rock(240,300,1.4)+tablet(240,266,1.15)+caveman(120,300,1.0,look="side",mood="confused")
p2+='<text x="120" y="168" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: sun already setting; Grog delighted
p3=sun(262,262,18)+hills(262)+ground(300)+caveman(110,300,1.0,look="side",mood="happy")+tablet(196,300,0.9,8)
p3+=bubble(14,36,300,74,["SUNDOWN ALREADY?","WORK DONE! GROG","VERY GOOD WORKER!"],(90,108,112,108),(110,176)).replace('class="s"','class="s" style="font-size:14px"')
# 4: dusk, stars, Grog asleep against the rock; aliens comment
p4=stars(26,21,40,170)+moon(282,64,15)+hills(250)+ground(300)+caveman(170,292,.85,look="side",mood="happy",rot=-90)
p4+='<text x="40" y="214" class="big" style="font-size:22px">z z z</text>'
p4+=alien(300,300,.6,True,"flat")+alien(240,302,.5,False,"worried")
p4+=bubble(120,96,200,40,["SHORTEST DAY OF THE YEAR."],(282,136,294,136),(298,230)).replace('class="s"','class="s" style="font-size:11.5px"')
p4+=bubble(112,150,170,40,["HE'S GOING TO HATE JUNE."],(232,190,244,190),(240,262)).replace('class="s"','class="s" style="font-size:11px"')
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 3,000 B.C. \u2014 DEC. 21"),panel(1,p2),panel(2,p3),panel(3,p4,"4:52 P.M.")]))
