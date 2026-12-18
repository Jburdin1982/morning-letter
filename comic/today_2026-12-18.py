from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def crate(x,y,w=86,h=56,lid=True,label=None):
    # front face of a wooden crate, bottom-left at (x,y)
    g=f'<g {ST}><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{PAPER}"/>'
    for i in range(1,3): g+=f'<path d="M{x},{y-h+i*h/3} h{w}" fill="none" stroke-width="1.6"/>'
    g+=f'<path d="M{x+4},{y-4} L{x+w-4},{y-h+4}" fill="none" stroke-width="2"/>'
    g+=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="url(#h6)" stroke="none" opacity=".6"/>'
    if lid: g+=f'<path d="M{x-4},{y-h} h{w+8} l-10,-14 h{-(w-12)} Z" fill="url(#h2)"/>'
    if label: g+=f'<rect x="{x+w/2-30}" y="{y-h/2-10}" width="60" height="20" fill="{PAPER}" stroke-width="1.6"/><text x="{x+w/2}" y="{y-h/2+4}" text-anchor="middle" stroke="none" class="s" style="font-size:9px;letter-spacing:1px">{label}</text>'
    return g+'</g>'
def stove(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<path d="M-24,0 v-8 M24,0 v-8" fill="none"/><rect x="-28" y="-48" width="56" height="40" rx="4" fill="url(#h3)"/>'
            f'<rect x="-14" y="-38" width="28" height="20" rx="3" fill="{PAPER}"/><path d="M-8,-24 q4,-10,8,-2 q4,-8,8,2" fill="none" stroke-width="1.6"/>'
            f'<rect x="8" y="-82" width="12" height="34" fill="{PAPER}"/><path d="M6,-82 h16" fill="none" stroke-width="3"/></g>')
cold=""
# 1: aliens leave a crate with a stove
p1=cloud(262,140,.7)+hills(250)+ground(300)+alien(56,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+crate(206,300,92,56,True,"STOVE")
p1+=bubble(10,38,272,64,["GIFT: THE STOVE. WARM","CAVES ALL WINTER!"],(150,100,170,100),(134,214))
# 2: Grog lifts the stove out, puzzled
p2=cold+hills(250)+ground(300)+crate(196,300,92,56,False)+caveman(110,300,1.0,look="side",mood="confused")+stove(242,244,.8,0)
p2+='<text x="112" y="172" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: stove tossed aside, Grog climbs into the crate
p3=cold+ground(300)+stove(60,300,.7,-70)+speedlines(96,258,3,18,200)+caveman(206,292,.95,look="up",mood="happy")+crate(156,300,100,58,False)
p3+=bubble(14,34,196,58,["GROG HAVE BOX!","GROG KING OF BOX!"],(150,92,168,90),(192,170))
# 4: Grog content in the box; aliens observe
p4=cold+ground(300)+stove(40,300,.55,-70)+caveman(126,292,.78,look="s",mood="happy")+crate(86,300,82,48,False)+alien(300,300,.6,True,"flat")+alien(240,302,.5,False,"worried")+timedial(268,334,.42)
p4+=bubble(150,28,172,44,["HE KEPT THE BOX."],(290,70,304,68),(300,186)).replace('class="s"','class="s" style="font-size:12px"')
p4+=bubble(152,98,138,46,["...EVERY YEAR."],(232,140,246,140),(240,232)).replace('class="s"','class="s" style="font-size:12px"')
p4+=bubble(6,40,140,52,["BEST GIFT","EVER!"],(92,90,110,88),(122,196))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 8,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4)]))
