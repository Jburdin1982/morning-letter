from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
fs=lambda b,n: b.replace('class="s"',f'class="s" style="font-size:{n}px"')
def bow(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-3,4 L-16,24 L-9,23 L-6,29 L2,6 Z M3,4 L16,24 L9,23 L6,29 L-2,6 Z" fill="{PAPER}"/><path d="M0,0 C-10,-18,-32,-16,-30,0 C-32,14,-10,12,0,0 Z M0,0 C10,-18,32,-16,30,0 C32,14,10,12,0,0 Z" fill="{PAPER}"/><path d="M0,0 C-8,-8,-20,-8,-22,0 C-20,6,-8,6,0,0 Z M0,0 C8,-8,20,-8,22,0 C20,6,8,6,0,0 Z" fill="url(#h2)" stroke-width="1.6"/><circle r="6" fill="{INK}"/></g>'
def spool(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M12,10 q22,2,20,16 q-2,12,14,12" fill="none" stroke-width="5"/><path d="M12,10 q22,2,20,16 q-2,12,14,12" fill="none" stroke="{PAPER}" stroke-width="1.6"/><rect x="-12" y="-14" width="24" height="28" fill="url(#h1)"/><ellipse cx="0" cy="-15" rx="18" ry="5" fill="{PAPER}"/><ellipse cx="0" cy="15" rx="18" ry="5" fill="{PAPER}"/></g>'
def giftrock(x,y,s=1):
    return rock(x,y,1.7*s)+f'<path d="M{x-2*s:.0f},{y-41*s:.0f} V{y-2*s:.0f}" stroke="{PAPER}" stroke-width="{8*s:.1f}"/><path d="M{x-6*s:.0f},{y-40*s:.0f} V{y-2*s:.0f} M{x+2*s:.0f},{y-40*s:.0f} V{y-2*s:.0f}" stroke="{INK}" stroke-width="1.8"/>'+bow(x-2*s,y-43*s,.8*s)
p1=cloud(236,130,.8)+hills(250)+ground(300)+alien(52,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(236,300,1.6)+spool(234,244,1)
p1+=fs(bubble(10,34,310,62,["GIFT: THE RIBBON.","TIE UP THE GRAIN HARVEST!"],(130,94,150,95),(134,206)),14.5)
p2=sun(282,70,17)+hills(250)+ground(300)+caveman(118,300,1.05,look="side",mood="confused")+rock(236,300,1.5)+spool(234,246,1)
p2+='<text x="118" y="160" class="big" text-anchor="middle" style="font-size:40px">?</text>'
p3=stars(9,5,104,170)+hills(262)+ground(310)+caveman(84,306,.95,look="side",mood="happy")+giftrock(222,310,1.25)
p3+=fs(bubble(8,34,314,60,["GROG TIE BOW ON BEST ROCK!","LEAVE FOR SKY MEN."],(82,90,104,93),(94,186)),14)
p4=sun(290,56,14)+hills(262)+ground(310)+alien(70,308,.82,True,"worried")+alien(262,310,.74,False,"happy",arms="up")+giftrock(168,311,1)
p4+=fs(bubble(8,34,150,48,["IT IS A ROCK."],(60,80,78,82),(72,158)),13.5)
p4+=fs(bubble(166,92,156,48,["IT IS OUR ROCK."],(246,138,264,136),(262,194)),13.5)
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 10,000 B.C."),panel(1,p2),panel(2,p3,"CHRISTMAS EVE"),panel(3,p4,"CHRISTMAS MORNING")]))
