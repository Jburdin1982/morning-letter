from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
fs=lambda b,n: b.replace('class="s"',f'class="s" style="font-size:{n}px"')
def lantern(x,y,s=1,lit=True):
    r=''.join(f'<line x1="{math.cos(a)*24:.1f}" y1="{8+math.sin(a)*24:.1f}" x2="{math.cos(a)*34:.1f}" y2="{8+math.sin(a)*34:.1f}"/>' for a in [i*math.pi/5 for i in range(10)]) if lit else ''
    return (f'<g transform="translate({x},{y}) scale({s})" {ST}>{r}<path d="M-10,-14 q10,-16,20,0" fill="none"/><rect x="-13" y="-14" width="26" height="6" fill="url(#h2)"/><rect x="-11" y="-8" width="22" height="30" fill="{PAPER}"/><path d="M0,18 q-9,-8,0,-20 q9,12,0,20 Z" fill="{INK}"/><rect x="-14" y="22" width="28" height="6" fill="url(#h2)"/></g>')
def plate(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><ellipse cx="0" cy="0" rx="30" ry="7" fill="{PAPER}"/><circle cx="-12" cy="-7" r="8" fill="url(#h1)"/><circle cx="3" cy="-8" r="8" fill="url(#h3)"/><circle cx="15" cy="-6" r="7" fill="url(#h1)"/></g>'
# 1 gift
p1=stars(12,3,104,190)+hills(250)+ground(300)+alien(52,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(240,300,1.6)+lantern(238,240,1)
p1+=fs(bubble(10,34,310,62,["GIFT: THE LANTERN.","WALK SAFELY AFTER DARK!"],(130,94,150,95),(134,206)),14.5)
# 2 puzzled
p2=stars(14,8,40,130)+moon(280,66,20)+hills(250)+ground(300)+caveman(118,300,1.05,look="side",mood="confused")+rock(236,300,1.5)+lantern(234,240,1)
p2+='<text x="118" y="160" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3 on the roof: Grog waves lantern at saucer
p3=stars(12,21,104,190)+hills(262)+ground(310)+saucer(262,150,.8)+rock(84,310,2.6)+caveman(84,270,.8,look="up",mood="happy")+lantern(170,200,1)+f'<path d="M116,218 L160,196" stroke="{INK}" stroke-width="2.6"/>'
p3+=fs(bubble(8,34,250,60,["GROG SEE SKY SLED!","GROG LIGHT WAY DOWN!"],(76,91,96,93),(88,172)),13.5)
# 4 aliens in saucer look; Grog left snack
p4=stars(8,30,150,200)+hills(262)+ground(310)+rock(46,310,1.4)+lantern(44,256,.8)+plate(104,308,.9)+alien(180,308,.72,True,"worried")+alien(270,310,.66,False,"happy",arms="up")
p4+=fs(bubble(6,32,196,62,["WE HAVE BEEN SEEN.","HE LEFT US A SNACK."],(140,90,158,86),(176,188)),11.5)
p4+=fs(bubble(200,96,126,52,["CAN WE BE","SEEN YEARLY?"],(256,147,272,147),(270,206)),11.5)
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 10,000 B.C."),panel(1,p2),panel(2,p3,"LATE DECEMBER, MIDNIGHT"),panel(3,p4,"A LITTLE LATER")]))
