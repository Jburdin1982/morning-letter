from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def chest(x,y,s=1,locked=True):
    return (f'<g transform="translate({x},{y}) scale({s})" {ST}>'
      f'<rect x="-36" y="-32" width="72" height="32" fill="url(#h3)"/><path d="M-36,-32 q0,-22,36,-22 q36,0,36,22 Z" fill="{PAPER}"/>'
      f'<path d="M-22,-49 V0 M22,-49 V0" fill="none" stroke-width="3"/>'
      + (f'<path d="M-6,-30 v-6 q0,-8,6,-8 q6,0,6,8 v6" fill="none"/><rect x="-10" y="-31" width="20" height="17" rx="2" fill="{PAPER}"/><circle cx="0" cy="-24" r="2.4" fill="{INK}"/><path d="M0,-24 v6" stroke-width="2"/>' if locked else '')+'</g>')
def key(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}><path d="M8,0 H34 M26,0 v8 M33,0 v8" fill="none" stroke-width="4"/><circle cx="0" cy="0" r="8" fill="{PAPER}"/><circle cx="0" cy="0" r="2.5" fill="{INK}"/></g>')
fs=lambda b,n: b.replace('class="s"',f'class="s" style="font-size:{n}px"')
# 1: the gift
p1=sun(290,130,14)+hills(250)+ground(300)+alien(50,300,.85,True,"flat")+alien(126,302,.7,False,"happy",arms="point")+chest(226,300,1.15)+key(284,292,.9,0)
p1+=fs(bubble(8,34,304,62,["GIFT: THE LOCK AND KEY.","KEEP YOUR VALUABLES SAFE!"],(140,92,160,93),(126,214)),14)
# 2: Grog, puzzled, holding the key
p2=cloud(230,90,1)+hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+key(158,240,1,-20)+chest(250,300,1.15)
p2+='<text x="108" y="168" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog proud, chest locked
p3=cloud(250,140,.9)+hills(250)+ground(300)+caveman(90,300,1.0,look="up",mood="happy")+chest(232,300,1.3)
p3+='<text x="236" y="216" class="big" text-anchor="middle" transform="rotate(-8 236 216)">CLICK!</text>'
p3+=fs(bubble(14,36,302,70,["GROG LOCK UP BEST","SHINY THING! VERY SAFE!"],(80,102,102,104),(92,174)),14.5)
# 4: the aliens realise
p4=stars(16,8,150,200)+moon(296,56,13)+hills(250)+ground(300)+chest(60,300,1.0)+caveman(130,300,.8,look="side",mood="confused",flip=False)+alien(292,300,.62,True,"flat")+alien(226,302,.52,False,"worried")
p4+=fs(bubble(10,30,190,40,["WHAT DID HE LOCK UP?"],(160,67,174,64),(222,232)),12)
p4+=fs(bubble(206,92,108,40,["THE KEY."],(276,131,290,129),(292,184)),13)
p4+=fs(bubble(12,100,146,58,["SAFE FROM","GROG TOO!"],(98,156,114,153),(124,190)),13)
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 2,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4,"THAT NIGHT")]))
