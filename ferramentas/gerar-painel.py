import random,math
random.seed(7)
W,H,T=1200,1320,120
D,M,L,S,G='#142a86','#3358c4','#8fa9e6','#d3def8','#fafbff'
o=[]
def r(x,y,w,h,f,op=1,st=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" opacity="{op}" {st}/>'
def p(d,f='none',op=1,s='none',sw=3): return f'<path d="{d}" fill="{f}" opacity="{op}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def hatch(x,y,w,h,step=9,s=D,op=.35,sw=2):
    return ''.join(p(f'M{x} {yy} L{x+w} {yy-6}',s=s,op=op,sw=sw) for yy in range(int(y),int(y+h),step))
def house(x,y,w,h,f,n,rows,door=False,roof=True):
    a=r(x,y,w,h,f,1,f'stroke="{D}" stroke-width="3"')
    a+=r(x+w*.82,y,w*.18,h,M,.4)
    if roof: a+=p(f'M{x-8} {y} L{x+w*.12} {y-h*.0-24} H{x+w*.88} L{x+w+8} {y} Z',M,1,D,3)+''.join(p(f'M{x+w*.14+i*11} {y-20} l-4 17',s=D,op=.6,sw=2) for i in range(int(w*.72/11)))
    gw=w/n; gh=h/rows
    for j in range(rows):
        for i in range(n):
            wx=x+gw*i+gw*.28; ww=gw*.44; wy=y+gh*j+gh*.26; wh=gh*.56
            a+=p(f'M{wx} {wy+wh} V{wy+ww*.4} Q{wx+ww/2} {wy-ww*.35} {wx+ww} {wy+ww*.4} V{wy+wh} Z',D,1,G,2.5)
            a+=p(f'M{wx-4} {wy+wh+3} H{wx+ww+4}',s=D,sw=3)
    return a
def church(x,y,w,h):
    t=w*.26;a=''
    a+=r(x+t,y+h*.38,w-2*t,h*.62,G,1,f'stroke="{D}" stroke-width="3"')
    a+=p(f'M{x+t} {y+h*.38} q{w*.06} -4 {w*.08} -{h*.1} q{w*.16} -{h*.02} {w*.16} -{h*.12} q0 {h*.1} {w*.16} {h*.12} q{w*.02} {h*.096} {w*.08} {h*.1} Z',S,1,D,3)
    a+=p(f'M{x+w/2} {y+h*.16} v-30 m-10 11 h20',s=D,sw=4)
    for q in (x,x+w-t):
        a+=r(q,y+h*.2,t,h*.8,G,1,f'stroke="{D}" stroke-width="3"')+r(q+t*.72,y+h*.2,t*.28,h*.8,M,.45)
        a+=p(f'M{q-5} {y+h*.2} h{t+10} q-4 -{h*.06} -{t*.35} -{h*.1} q-{t*.1} -{h*.05} -{t*.15+5} -{h*.1} q-{t*.05} {h*.05} -{t*.15+5} {h*.1} q-{t*.3} {h*.04} -{t*.35} {h*.1} Z',M,1,D,3)
        a+=p(f'M{q+t*.28} {y+h*.42} v-{h*.09} q{t*.2} -{h*.06} {t*.4} 0 v{h*.09} Z',D)
        a+=p(f'M{q} {y+h*.48} h{t} M{q} {y+h*.5} h{t}',s=D,sw=2)
        a+=r(q+t*.32,y+h*.6,t*.36,h*.13,D)
    c=x+w/2
    a+=p(f'M{c-w*.07} {y+h} v-{h*.2} q{w*.07} -{h*.08} {w*.14} 0 v{h*.2} Z',D)
    a+=f'<circle cx="{c}" cy="{y+h*.5}" r="{w*.05}" fill="{D}"/>'
    for k in(-.12,.06): a+=r(c+k*w,y+h*.6,w*.06,h*.09,D)
    return a
def palm(x,y,h,s=1):
    a=p(f'M{x} {y} q{-8*s} {-h*.5} {6*s} {-h}',s=D,sw=9*s)
    cx,cy=x+6*s,y-h
    for an in range(-200,30,23):
        t=math.radians(an);l=75*s*(1+random.random()*.25)
        ex,ey=cx+math.cos(t)*l,cy+math.sin(t)*l*.75+26*s
        mx,my=cx+math.cos(t)*l*.55,cy+math.sin(t)*l*.75-18*s
        a+=p(f'M{cx} {cy} Q{mx} {my} {ex} {ey} Q{mx} {my+20*s} {cx} {cy} Z',M,1,D,2.5)
    return a
def boat(x,y,s):
    return p(f'M{x-52*s} {y} q{52*s} {26*s} {108*s} {-4*s} l{-12*s} {24*s} q{-40*s} {14*s} {-82*s} 0 Z',D)+p(f'M{x} {y+4*s} V{y-128*s}',s=D,sw=4*s)+p(f'M{x+5*s} {y-122*s} Q{x+66*s} {y-66*s} {x+50*s} {y-12*s} L{x+5*s} {y-8*s} Z',G,1,D,3)+p(f'M{x-6*s} {y-104*s} Q{x-36*s} {y-50*s} {x-46*s} {y-12*s} L{x-6*s} {y-10*s} Z',L,1,D,3)+''.join(p(f'M{x+(-40+i*22)*s} {y+(32+i%2*7)*s} h{26*s}',s=M,op=.6,sw=3) for i in range(5))
# sky washes
sky=r(0,0,W,H,G)
for x,y,w,h,op in[(150,90,520,90,.8),(620,60,700,70,.7),(60,300,420,60,.6),(260,470,560,70,.65),(0,620,700,90,.7),(500,200,500,60,.4)]:
    sky+=f'<ellipse cx="{x+w/2}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="{L}" opacity="{op}"/>'
clouds=''
for x,y,s in[(90,200,1.1),(330,110,.8),(140,480,.75),(640,170,.7)]:
    clouds+=p(f'M{x} {y} q{4*s} {-44*s} {50*s} {-34*s} q{26*s} {-56*s} {84*s} {-22*s} q{52*s} {-14*s} {54*s} {30*s} q{44*s} {-2*s} {40*s} {28*s} Z',G,1,M,3)+''.join(p(f'M{x+(30+i*46)*s} {y-9*s} q{16*s} {-12*s} {34*s} 0',s=M,op=.6,sw=2.5) for i in range(4))
# sea
sea=r(0,800,900,520,L,.55)+r(0,960,900,360,M,.35)
waves=''
for yy in range(822,1140,17):
    k=(yy-800)/340
    for i in range(int(16-8*k)):
        x=random.uniform(-20,800);l=random.uniform(14,40)*(1+1.6*k)
        waves+=p(f'M{x:.0f} {yy} q{l/2:.0f} {-5-7*k:.0f} {l:.0f} 0',s=D,op=.3+.35*k,sw=1.8+1.6*k)
isle=p('M0 800 V772 q70 -26 150 -14 q110 -34 210 4 q90 -10 180 38 Z',L,1,M,2.5)
fort=p('M120 912 V852 H350 V912 Q235 944 120 912Z',S,1,D,3)+r(290,855,58,62,M,.5)+p('M112 852 h246 v-12 h-246Z',G,1,D,3)+''.join(r(122+i*23,826,13,14,M) for i in range(10))+p('M186 826 V786 H286 V826 Z',S,1,D,3)+r(258,788,27,38,M,.5)+p('M236 786 V738',s=D,sw=3)+p('M238 738 q22 -8 42 4 v22 q-20 -10 -42 -2Z',M,1,D,2)+''.join(p(f'M{146+i*36} 892 v-14 q7 -9 14 0 v14Z',D) for i in range(6))
# cliff
cliff=p('M700 1180 Q742 1000 800 900 Q850 780 856 640 Q862 500 900 452 L1200 440 V1320 H700Z',M,1,D,4)
veg=''
for i in range(330):
    y=random.uniform(500,1130);xl=700+(1180-y)*.27+25; x=random.uniform(max(xl,0),1200);q=random.uniform(13,30)
    veg+=p(f'M{x-q:.0f} {y:.0f} q{q*.3:.0f} {-q:.0f} {q:.0f} {-q*.8:.0f} q{q*.8:.0f} {-q*.1:.0f} {q:.0f} {q*.8:.0f}',random.choice([M,M,L,D]),random.choice([.45,.6,.8]),D,2)
arches=''.join(p(f'M{880+i*62} 640 V560 q22 -34 44 0 V640Z',D,1,G,4) for i in range(6))
wall=r(862,500,340,150,S,1,f'stroke="{D}" stroke-width="3"')+hatch(862,510,340,40,10,M,.5)+arches+p('M850 500 H1200',s=D,sw=7)+''.join(p(f'M{862+i*17} 498 v-22',s=D,sw=3) for i in range(21))+p('M850 476 H1200',s=D,sw=5)
city=house(905,352,78,124,G,2,2)+church(984,150,200,326)
slope=house(930,772,96,120,S,2,2)+house(1030,742,104,150,G,2,3)+house(1138,786,84,106,L,2,2)
# elevator
def tower(x,y,w,h,k=5):
    a=r(x,y,w,h,G,1,f'stroke="{D}" stroke-width="4"')+r(x+w*.78,y,w*.22,h,M,.75)
    for i in range(k):
        a+=r(x+w*.1+i*w*.145,y+16,w*.06,h-30,D,.92)
    return a
elev=tower(806,400,72,420,4)
elev+=tower(520,300,124,900,5)
# bridge
elev+=p('M470 312 H930 V404 H470 Z',G,1,D,4)+p('M470 384 H930 V404 H470Z',M,1,D,3)+p('M456 296 H944 V314 H456Z',S,1,D,4)
elev+=''.join(r(484+i*24.6,328,15,42,D) for i in range(18))
elev+=p('M648 404 Q726 420 804 404 L804 424 Q726 436 648 424Z',M,1,D,3)
elev+=p('M500 296 V250 H664 V296Z',G,1,D,4)+r(628,252,34,42,M,.7)+p('M520 250 V222 H644 V250Z',S,1,D,4)+p('M582 222 V130',s=D,sw=5)+p('M585 132 q34 -12 62 6 v34 q-28 -16 -62 -4Z',M,1,D,3)
elev+=''.join(r(516+i*22,262,11,24,D) for i in range(5))
elev+=p('M496 1262 V1090 H668 V1262Z',G,1,D,4)+r(636,1092,30,168,M,.7)+''.join(p(f'M{514+i*42} 1262 v-112 q13 -20 26 0 v112Z',D) for i in range(3))
# lower city
low=house(-20,1090,130,230,S,3,3)+house(116,1060,122,260,G,3,3)+house(244,1110,110,210,L,2,2)+house(360,1080,126,240,G,3,3)+house(676,1066,128,254,S,3,3)+house(810,1036,130,284,G,3,4)+house(946,1076,118,244,L,2,3)+house(1070,1030,140,290,G,3,4)
low+=p('M0 1262 H1200 V1320 H0Z',S,1,D,4)+''.join(p(f'M{i*60-30} 1320 q30 -58 60 0 q30 58 60 0',s=M,sw=9,op=.9) for i in range(0,22,2))
low+=palm(505,1275,175,1.05)+palm(676,1278,135,.9)+palm(90,1275,150,.95)+palm(968,1278,165,1)
birds=''.join(p(f'M{x} {y} q{9*s} {-11*s} {17*s} 0 q{9*s} {-11*s} {18*s} 0',s=D,sw=3) for x,y,s in[(392,262,1),(350,300,.8),(430,318,.7),(740,232,.9),(780,262,.7)])
tiles='';ticks=''
for i in range(10):
    for j in range(11):
        c=random.choice(['#ffffff','#142a86','#e9ecd8','#6f8fe0']);tiles+=r(i*T,j*T,T,T,c,round(random.uniform(0,.10),3))
        tiles+=p(f'M{i*T+5} {j*T+T-5} V{j*T+5} H{i*T+T-5}',s='#fff',op=.55,sw=3)
for i in range(11): ticks+=p(f'M{i*T} 0 V{H}',s='#c3cbe2',sw=4)+p(f'M{i*T+2} 0 V{H}',s='#6a7bb0',sw=1,op=.7)
for j in range(12): ticks+=p(f'M0 {j*T} H{W}',s='#c3cbe2',sw=4)+p(f'M0 {j*T+2} H{W}',s='#6a7bb0',sw=1,op=.7)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>
<filter id="w" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="12" result="b"/><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="3"/><feDisplacementMap in="b" scale="90" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="k" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".035 .02" numOctaves="4" seed="21"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.6 0 0 0 -1.08" result="v"/><feComposite in="v" in2="d" operator="in" result="vv"/><feComponentTransfer in="vv" result="v2"><feFuncA type="linear" slope=".36"/></feComponentTransfer><feMerge><feMergeNode in="d"/><feMergeNode in="v2"/></feMerge></filter></defs>
{r(0,0,W,H,G)}<g filter="url(#w)">{sky}</g><g filter="url(#w)">{sea}</g><g filter="url(#k)">{birds}{isle}{waves}{fort}{boat(420,985,1)}{boat(70,960,.62)}{cliff}{veg}{wall}{city}{slope}{elev}{low}</g>{tiles}{ticks}</svg>'''
open('/tmp/panel.html','w').write('<body style="margin:0">'+svg)
from playwright.sync_api import sync_playwright
with sync_playwright() as q:
    b=q.chromium.launch();g=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=1.34);g.goto('file:///tmp/panel.html');g.screenshot(path='painel.jpg',type='jpeg',quality=82);b.close()
