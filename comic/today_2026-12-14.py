from comiclib import *
import random
ground=lambda y: f'<path d="M0,{y} H330 V355 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
def thermo(x,y,ang=0,s=1):
    g=f'<g transform="translate({x},{y}) rotate({ang}) scale({s})" {ST}>'
    g+=f'<rect x="-5" y="-60" width="10" height="56" rx="5" fill="{PAPER}"/>'
    g+=f'<circle cx="0" cy="4" r="9" fill="url(#h4)"/>'
    g+=f'<line x1="0" y1="-4" x2="0" y2="-30" stroke-width="4"/>'
    g+="".join(f'<line x1="5" y1="{-12-i*9}" x2="10" y2="{-12-i*9}" stroke-width="1.4"/>' for i in range(5))
    return g+'</g>'
def fire(x,y,s=1):
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<path d="M-26,0 l52,-8 M-26,-8 l52,8" stroke-width="6"/>'
    g+=f'<path d="M-18,-6 q-6,-26,8,-44 q0,16,10,20 q4,-18,14,-30 q8,26,4,54 Z" fill="url(#h2)"/>'
    g+=f'<path d="M-6,-8 q-2,-14,6,-22 q6,12,4,22 Z" fill="{PAPER}"/>'
    return g+'</g>'
def roast(x,y,s=1):
    g=f'<g transform="translate({x},{y}) scale({s})" {ST}>'
    g+=f'<line x1="-60" y1="0" x2="40" y2="0" stroke-width="3"/>'
    g+=f'<ellipse cx="0" cy="0" rx="24" ry="15" fill="url(#h1)"/>'
    return g+'</g>'
def rain(seed,n=30):
    r=random.Random(seed); return "".join(f'<line x1="{(xx:=r.randint(0,330))}" y1="{(yy:=r.randint(40,280))}" x2="{xx-4}" y2="{yy+12}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>' for _ in range(n))
def darkcloud(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})" {ST}><path d="M0,0 q-4,-14,12,-14 q6,-14,24,-6 q18,-4,20,10 q12,2,8,10 Z" fill="url(#h4)"/></g>'
def icicles(y,seed):
    r=random.Random(seed); return "".join(f'<path d="M{(xx:=r.randint(8,322))},{y} l4,{r.randint(10,22)} l4,-{0} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>' for _ in range(9))
def frost(seed,n=22):
    r=random.Random(seed); o=""
    for _ in range(n):
        x,y=r.randint(10,320),r.randint(40,240)
        o+=f'<path d="M{x-5},{y} h10 M{x},{y-5} v10 M{x-4},{y-4} l8,8 M{x+4},{y-4} l-8,8" stroke="{INK}" stroke-width="1"/>'
    return o
# 1: rainy night, aliens leave the gift
p1=darkcloud(30,56,1.4)+darkcloud(210,60,1.5)+rain(3,22)+hills(250)+ground(300)
p1+=alien(60,300,.85,True,"flat")+alien(140,302,.7,False,"happy",arms="up")+thermo(205,292,0,1)
p1+=bubble(10,86,250,64,["GIFT: THE THERMOMETER.","KNOW WHEN FROST COMES!"],(120,146,140,146),(140,214))
# 2: Grog finds it
p2=hills(250)+ground(300)+caveman(110,300,1.0,look="side",mood="confused")+thermo(215,292,-12,1.1)
p2+='<text x="112" y="170" class="big" text-anchor="middle" style="font-size:40px">?</text>'
# 3: Grog sticks it in the roast over the fire
p3=hills(250)+ground(300)+caveman(70,300,1.0,look="side",mood="happy")+fire(220,300,1.0)+roast(220,222,1.0)+thermo(226,214,20,.7)
p3+=bubble(110,70,190,56,["MEAT DONE!","GROG KNOW!"],(170,124,190,124),(110,190))
# 4: hard freeze; Bonk notes, Grog last word
p4=frost(9)+hills(250)+ground(300)
p4+=caveman(84,300,.95,look="s",mood="happy")+roast(172,250,.7)+thermo(176,244,20,.5)
p4+=alien(240,300,.8,True,"worried")+alien(296,302,.6,False,"shocked")
p4+=bubble(176,66,150,44,["FROST WARNINGS:","ZERO."],(236,108,252,108),(240,196))
p4+=bubble(6,58,160,58,["GROG COLD.","MEAT PERFECT!"],(70,114,92,114),(86,160))
open("today.svg","w").write(strip([panel(0,p1,"EARTH, 5,000 B.C."),panel(1,p2),panel(2,p3,"MONDAY NIGHT"),panel(3,p4,"TUESDAY: HARD FREEZE")]))
