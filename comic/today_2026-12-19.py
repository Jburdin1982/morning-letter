from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def whistle(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<rect x="0" y="-6" width="30" height="12" rx="3" fill="url(#h3)"/><circle cx="34" cy="6" r="10" fill="{PAPER}"/>'
            f'<rect x="18" y="-9" width="7" height="4" fill="{INK}"/><path d="M34,-4 q14,-8,10,-20" fill="none" stroke-width="1.6"/></g>')
def notes(x,y):
    return (f'<g {ST}><text x="{x}" y="{y}" class="big" stroke="none" style="font-size:22px">TWEEET!</text>'
            f'<path d="M{x-14},{y-6} l-10,-4 M{x-14},{y+2} l-12,2 M{x-14},{y+10} l-10,8" fill="none" stroke-width="1.8"/></g>')
# 1: aliens leave the whistle on a rock at dawn
p1=sun(290,150,16)+hills(250)+ground(300)+alien(56,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(236,300,1.4)+whistle(214,266,.9)
p1+=bubble(10,38,280,64,["GIFT: THE WHISTLE. CALL FOR","HELP ACROSS THE VALLEY!"],(150,100,170,100),(134,214))
# 2: Grog finds it, puzzled
p2=sun(290,120,16)+hills(250)+ground(300)+rock(236,300,1.4)+caveman(130,300,1.0,look="side",mood="confused")+whistle(170,214,.8,-20)
p2+='<text x="132" y="172" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog blows it at sunrise, birds scatter
p3=sun(280,96,18)+hills(250)+ground(300)+caveman(120,300,1.0,look="up",mood="happy")+whistle(128,228,.7,-10)+notes(170,200)

p3+=bubble(14,30,240,58,["GROG WAKE WHOLE VALLEY!","GOOD MORNING, VALLEY!"],(120,88,136,88),(120,180))
# 4: aliens at the time dial, Grog still tweeting far off
p4=hills(250)+ground(300)+caveman(48,292,.55,look="up",mood="happy")+whistle(54,251,.4,-10)+alien(290,300,.6,True,"flat")+alien(220,302,.5,False,"tired")+timedial(256,334,.42)
p4+='<text x="70" y="214" class="big" style="font-size:15px">TWEET!</text>'
p4+=bubble(120,26,200,44,["HELP CALLED: ZERO."],(280,70,294,68),(290,186)).replace('class="s"','class="s" style="font-size:12px"')
p4+=bubble(70,96,200,56,["NEIGHBORS AWAKE:","ALL OF THEM."],(210,152,224,152),(222,232)).replace('class="s"','class="s" style="font-size:12px"')
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2),panel(2,p3),panel(3,p4,"SATURDAY, DAWN")]))
