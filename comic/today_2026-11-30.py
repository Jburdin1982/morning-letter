from comiclib import *
sky='<rect width="330" height="355" fill="url(#h6)"/>'
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def broom(x,y,rot=0,s=1):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" {ST}>'
            f'<line x1="0" y1="-110" x2="0" y2="-24" stroke-width="4"/>'
            f'<path d="M-6,-26 h12 l14,26 h-40 Z" fill="url(#h4)" stroke-width="2.2"/>'
            f'<path d="M-6,-18 h12" fill="none" stroke-width="2"/>'
            f'<path d="M-14,0 l-2,6 M-6,0 l-1,6 M2,0 l0,6 M10,0 l1,6 M18,0 l2,6" fill="none" stroke-width="1.4"/></g>')
def ice(y):
    return (f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M20,{y+14} l40,0 M90,{y+24} l60,0 M190,{y+12} l50,0 M260,{y+30} l46,0 M40,{y+38} l30,0" stroke="{INK}" stroke-width="1.4" fill="none"/>')
def stone(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" {ST}><ellipse cx="0" cy="-8" rx="20" ry="10" fill="url(#h2)"/><path d="M-4,-18 v-8 h12" fill="none" stroke-width="3"/></g>'
# Panel 1: the gift
p1=sky+ground(300)+grass(250,300,3)+alien(64,300,.85,True,"flat")+alien(176,302,.7,False,"happy",arms="up")+broom(250,300,8,.95)
p1+=bubble(8,30,300,66,["GIFT: THE BROOM.","A CLEAN CAVE!"],(150,95,170,95),(176,180))
# Panel 2: Grog finds it at the frozen pond
p2=sky+ice(300)+tree(40,300,.7)+broom(268,300,-24,.9)+caveman(170,300,1.0,look="s",mood="confused")
p2+=f'<text x="170" y="166" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# Panel 3: curling
p3=sky+ice(300)+stone(272,300,1.1)+speedlines(300,284,4,20,0)+caveman(100,300,1.0,look="side",mood="happy",rot=-6)+broom(196,304,-38,.85)
p3+=bubble(14,30,300,62,["SWEEP! SWEEP!","ROCK GO FAR!"],(110,92,128,92),(112,170))
# Panel 4: the verdict
p4=sky+ground(300)+grass(150,300,3)+alien(80,302,.7,False,"happy")+alien(246,300,.85,True,"flat")
p4+=bubble(6,34,160,56,["HE INVENTED","A SPORT."],(70,88,88,88),(80,196))
p4+=bubble(162,78,164,56,["ONE NOBODY WILL","UNDERSTAND."],(236,132,254,132),(246,146))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 9,000 B.C."),panel(1,p2,"A FROSTY MONDAY"),panel(2,p3,"MINUTES LATER"),panel(3,p4,"AT A SAFE DISTANCE")]))
