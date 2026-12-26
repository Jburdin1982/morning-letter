from comiclib import *
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
fs=lambda b,n: b.replace('class="s"',f'class="s" style="font-size:{n}px"')
def hat(x,y,s=1,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}><path d="M-22,0 C-24,-34,-14,-42,0,-36 C14,-42,24,-34,22,0 Z" fill="url(#h2)"/><path d="M-22,-9 Q0,-3,22,-9 V0 H-22 Z" fill="{INK}"/><ellipse cx="0" cy="1" rx="38" ry="8" fill="{PAPER}"/></g>'
def bowl(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-22,0 C-24,34,-14,42,0,36 C14,42,24,34,22,0 Z" fill="url(#h2)"/><path d="M-22,9 Q0,15,22,9 V0 H-22 Z" fill="{INK}"/><ellipse cx="0" cy="0" rx="38" ry="8" fill="{PAPER}"/><ellipse cx="0" cy="0" rx="24" ry="4.5" fill="url(#h1)"/><path d="M-10,-12 q-7,-9,0,-17 q7,-8,0,-16 M8,-12 q-7,-9,0,-17 q7,-8,0,-16" fill="none" stroke-width="1.8"/></g>'
def drop(x,y,s=1): return f'<path d="M{x},{y} q{-6*s},{10*s},0,{13*s} q{6*s},{-3*s},0,{-13*s} Z" fill="{INK}"/>'
def bush(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M-84,0 q-12,-30,16,-34 q4,-26,34,-18 q18,-20,38,-2 q30,-10,38,18 q28,4,20,36 Z" fill="{PAPER}"/><path d="M-60,-10 q30,12,60,2 q34,8,56,-6" fill="none" stroke="url(#h2)" stroke-width="12"/></g>'
p1=cloud(236,128,.8)+hills(250)+ground(300)+alien(52,300,.85,True,"flat")+alien(134,302,.7,False,"happy",arms="point")+rock(246,300,1.6)+hat(242,268,.9)
p1+=fs(bubble(10,34,310,62,["GIFT: THE HAT.","WARM HEADS ALL WINTER!"],(130,94,150,95),(134,206)),14.5)
p2=sun(284,72,17)+hills(250)+ground(300)+caveman(104,300,1.05,look="side",mood="confused")+rock(242,300,1.6)+hat(238,268,.9)
p2+='<text x="104" y="160" class="big" text-anchor="middle" style="font-size:40px">?</text>'
p3=mountains(258)+ground(306)+caveman(80,304,.98,look="side",mood="shocked")+rock(236,308,1.35)+bowl(236,228,1.05)
p3+=drop(214,268)+drop(256,270)+drop(238,274)+f'<path d="M176,318 q30,-9,62,-5 q44,-3,60,7 q-34,11,-70,8 q-40,2,-52,-10 Z" fill="url(#h1)" stroke="{INK}" stroke-width="2"/>'
p3+=fs(bubble(8,36,314,66,["SOUP BOWL LEAK!","GROG BRING BACK."],(82,97,104,100),(92,184)),15)
p4=hills(256)+ground(306)+alien(48,296,.82,True,"tired")+alien(122,300,.76,False,"happy")+bush(88,326,.98)+rock(212,310,1.15)+hat(210,286,.72)+drop(192,290,.7)+drop(232,291,.7)+caveman(284,310,.8,look="side",mood="happy",flip=True)
p4+=fs(bubble(6,32,196,46,["NO RETURNS."],(44,74,62,77),(50,152)),14)
p4+=fs(bubble(112,86,212,50,["WE OWN A","TIME MACHINE."],(142,129,162,134),(126,196)),13)
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 10,000 B.C."),panel(1,p2),panel(2,p3,"LUNCHTIME"),panel(3,p4,"THE DAY AFTER CHRISTMAS")]))
