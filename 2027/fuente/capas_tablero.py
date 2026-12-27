import math,random
CSS='''.fg,.flota,.mq,.cabeza,.brindis,.meta,.deseo,.humo,.cartel27{transform-box:fill-box;transform-origin:center}
.fg{animation:fg 5.2s ease-out infinite}@keyframes fg{0%{transform:scale(.05);opacity:0}8%{opacity:1}38%{transform:scale(1);opacity:1}62%{transform:scale(1.07);opacity:.85}78%,100%{transform:scale(1.12) translateY(10px);opacity:0}}
.bl{animation:bl 2.4s ease-in-out infinite}@keyframes bl{50%{opacity:.15}}
.cond{animation:cond 34s linear infinite}@keyframes cond{0%{transform:translate(-1650px,40px)}25%{transform:translate(-1050px,-10px)}50%{transform:translate(-450px,45px)}75%{transform:translate(150px,0)}100%{transform:translate(720px,30px)}}
.flota{animation:flota 4.6s ease-in-out infinite}@keyframes flota{0%,100%{transform:translate(0,0) rotate(-2.5deg)}50%{transform:translate(14px,-7px) rotate(3deg)}}
.agua{animation:agua .9s linear infinite}@keyframes agua{to{stroke-dashoffset:-50}}
.mq{animation:mq 2.8s ease-in-out infinite}@keyframes mq{0%,100%{transform:translate(0,0)}20%{transform:translate(9px,-9px) rotate(7deg)}45%{transform:translate(-7px,-4px) rotate(-6deg)}70%{transform:translate(6px,5px) rotate(4deg)}}
.brasas{animation:br 1.7s ease-in-out infinite}@keyframes br{50%{stroke:#FFC63B}}
.humo{animation:humo 3.4s ease-in-out infinite}@keyframes humo{0%{transform:translateY(16px);opacity:0}35%{opacity:.8}100%{transform:translateY(-34px) scaleX(1.25);opacity:0}}
.cabeza{transform-origin:45% 100%;animation:cab 6s ease-in-out infinite}@keyframes cab{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(5deg)}}
.brindis{transform-origin:10% 90%;animation:bri 7s ease-in-out infinite}@keyframes bri{0%,58%,100%{transform:rotate(0)}68%,82%{transform:rotate(-9deg) translateY(-5px)}75%{transform:rotate(-4deg) translateY(-3px)}}
.meta{animation:meta 2.6s ease-in-out infinite}@keyframes meta{50%{transform:scale(1.07) rotate(3deg)}}
.deseo{animation:des 3.2s ease-in-out infinite}@keyframes des{50%{transform:scale(1.09)}}
.cartel27{transform-origin:50% 0;animation:car 6.5s ease-in-out infinite}@keyframes car{0%,100%{transform:rotate(-.7deg)}50%{transform:rotate(.7deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''
random.seed(7)
INK='#2B2420'; CREMA='#FFF6E3'; CEL='#74C7EF'; SOL='#FFC63B'; ROJO='#F0503F'
P=[[-136,853],[9,859],[146,863],[282,866],[420,865],[566,863],[722,859],[865,853],[986,838],[1109,804],[1228,746],[1298,645],[1209,561],[1054,540],[893,555],[735,564],[575,564],[410,568],[254,549],[95,502],[3,413],[76,307],[203,258],[341,231],[479,213],[621,198],[770,192],[919,195],[1067,201],[1214,186],[1370,138]]
o=[]
def a(s): o.append(s)
def cr(p0,p1,p2,p3,t):
    return [0.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in(0,1)]
def pt(u):
    i=min(max(int(math.floor(u)),0),len(P)-2); t=u-i
    g=lambda k:P[min(max(k,0),len(P)-1)]
    return cr(g(i-1),g(i),g(i+1),g(i+2),t)
def nor(u):
    x1,y1=pt(max(u-.02,0)); x2,y2=pt(min(u+.02,30)); d=math.hypot(x2-x1,y2-y1) or 1
    return -(y2-y1)/d,(x2-x1)/d
AN=52
def borde(u,s): x,y=pt(u); n=nor(u); return x+n[0]*AN*s,y+n[1]*AN*s
def poli(u0,u1,n=10):
    us=[u0+(u1-u0)*i/n for i in range(n+1)]
    return ' '.join('%.1f,%.1f'%borde(u,-1) for u in us)+' '+' '.join('%.1f,%.1f'%borde(u,1) for u in us[::-1])
def T(x,y,t,s,f=INK,w=800,anc='middle',ex=''): a(f'<text x="{x:.0f}" y="{y:.0f}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{f}" text-anchor="{anc}" {ex}>{t}</text>')
S=f'stroke="{INK}" stroke-linejoin="round" stroke-linecap="round"'
def estrella(x,y,r,f=SOL,sw=5,k=.48):
    d=''.join(('L' if i else 'M')+'%.1f %.1f'%(x+(r*k if i%2 else r)*math.cos(-math.pi/2+i*math.pi/5),y+(r*k if i%2 else r)*math.sin(-math.pi/2+i*math.pi/5)) for i in range(10))
    a(f'<path d="{d}Z" fill="{f}" {S} stroke-width="{sw}"/>')
# ---------- cielo
a('''<defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#15184A"/><stop offset=".45" stop-color="#43307F"/><stop offset=".78" stop-color="#C2527E"/><stop offset="1" stop-color="#FF9D5C"/></linearGradient>
<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4F9F5B"/><stop offset="1" stop-color="#2F7A4C"/></linearGradient>
<linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#59D3E8"/><stop offset="1" stop-color="#2AA3D6"/></linearGradient>
<radialGradient id="luz"><stop offset="0" stop-color="#FFE9A0" stop-opacity=".9"/><stop offset="1" stop-color="#FFE9A0" stop-opacity="0"/></radialGradient></defs>''')
a('<rect x="-330" y="-220" width="1940" height="560" fill="url(#c)"/>')
for _ in range(110):
    x,y=random.uniform(-320,1600),random.uniform(-211,90); a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1.5,2,3])}" fill="#FFF3CF" opacity="{random.uniform(.4,1):.2f}"/>')
NF=[0]
def fuego(x,y,r,c1,c2,n=16):
    a(f'<g class="fg" style="animation-delay:{-NF[0]*1.3:.1f}s">'); NF[0]+=1
    a(f'<circle cx="{x}" cy="{y}" r="{r*1.15}" fill="{c1}" opacity=".13"/>')
    for i in range(n):
        an=i*2*math.pi/n; r0,r1=r*.28,r*(1 if i%2==0 else .72); cx,cy=math.cos(an),math.sin(an)
        a(f'<path d="M{x+cx*r0:.1f} {y+cy*r0:.1f} L{x+cx*r1:.1f} {y+cy*r1:.1f}" stroke="{c1 if i%2==0 else c2}" stroke-width="7" stroke-linecap="round"/>')
        a(f'<circle cx="{x+cx*(r1+15):.1f}" cy="{y+cy*(r1+15):.1f}" r="5.5" fill="{c2 if i%2==0 else c1}"/>')
    a(f'<circle cx="{x}" cy="{y}" r="7" fill="#FFF"/></g>')
fuego(-150,-70,105,'#FFC63B','#FF7A59'); fuego(120,-120,68,'#7FE0F5','#FFFFFF',14); fuego(1190,-95,82,'#FF8FB8','#FFE27A'); fuego(1465,-60,112,'#7FE0F5','#FFC63B'); fuego(-10,10,46,'#FF8FB8','#FFF',12); fuego(1310,-20,44,'#B8F27C','#FFF',12); fuego(225,-20,40,'#FFC63B','#FFF',12)
# los Andes al atardecer (sin nieve)
def cerro(pts,osc,luz,lado):
    d='M'+' L'.join('%d %d'%p for p in pts)+' L%d 330 L%d 330Z'%(pts[-1][0],pts[0][0])
    a(f'<path d="{d}" fill="{osc}" {S} stroke-width="5"/>')
    for (x,y,w,h) in lado:
        a(f'<path d="M{x} {y}L{x+w*.32:.0f} {y+h*.30:.0f}L{x+w*.22:.0f} {y+h*.46:.0f}L{x+w*.52:.0f} {y+h*.62:.0f}L{x+w*.42:.0f} {y+h:.0f}L{x+w*.12:.0f} {y+h*.70:.0f}L{x+w*.16:.0f} {y+h*.46:.0f}L{x-w*.04:.0f} {y+h*.30:.0f}Z" fill="{luz}"/>')
        a(f'<path d="M{x-w*.30:.0f} {y+h*.55:.0f}l{-w*.12:.0f} {h*.25:.0f}M{x-w*.10:.0f} {y+h*.60:.0f}l{-w*.08:.0f} {h*.28:.0f}M{x+w*.72:.0f} {y+h*.72:.0f}l{w*.10:.0f} {h*.22:.0f}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".55"/>')
cerro([(-340,190),(-250,96),(-190,132),(-60,-6),(20,70),(90,34),(210,150),(330,86),(430,150),(560,60),(640,96),(770,-30),(860,66),(930,30),(1050,140),(1160,40),(1230,92),(1330,20),(1440,120),(1530,60),(1620,150)],'#5A4796','#F58C7E',
 [(-250,96,130,120),(-60,-6,170,200),(90,34,120,150),(330,86,110,120),(560,60,120,150),(770,-30,190,220),(930,30,120,150),(1160,40,130,150),(1330,20,150,170),(1530,60,110,130)])
cerro([(-340,232),(-240,176),(-120,220),(40,160),(180,214),(330,176),(520,226),(700,168),(860,214),(1010,170),(1180,222),(1300,166),(1450,214),(1620,170)],'#7D4E93','#FFB07A',
 [(-240,176,120,60),(40,160,140,70),(700,168,140,60),(1010,170,130,60),(1300,166,130,60)])
a(f'<g class="cond"><g {S} stroke-width="5" transform="translate(1130 60) rotate(-8)"><path d="M-8 4Q-60 -40 -132 -22L-118 -10L-138 -2L-116 6L-130 18Q-70 22 -14 26ZM8 4Q60 -40 132 -22L118 -10L138 -2L116 6L130 18Q70 22 14 26Z" fill="#2E2A3F"/><path d="M-96 -8Q-56 -14 -20 8M96 -8Q56 -14 20 8" stroke="#FFF" stroke-width="8" fill="none"/><path d="M-14 6Q0 -8 14 6L10 40L0 54L-10 40Z" fill="#2E2A3F"/><path d="M-12 2Q0 14 12 2Q8 -8 0 -8T-12 2Z" fill="#FFF"/><circle cx="0" cy="-14" r="10" fill="#F2917A"/><path d="M-3 -23l3 -9l4 9Z" fill="#FFC63B" stroke-width="3"/></g></g>')
# pasto
a(f'<path d="M-330 232Q-60 190 260 226T860 214T1330 222T1610 200V1010H-330Z" fill="url(#p)" {S} stroke-width="5"/>')
for _ in range(150):
    x,y=random.uniform(-310,1590),random.uniform(290,980); a(f'<path d="M{x:.0f} {y:.0f}q-3 -13 -9 -17M{x:.0f} {y:.0f}q1 -15 3 -21M{x:.0f} {y:.0f}q5 -11 11 -14" stroke="#246340" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
a('<path d="M-330 700Q-150 640 60 690T420 660" stroke="#246340" stroke-width="4" fill="none"/><path d="M1150 930Q1350 880 1610 930" stroke="#246340" stroke-width="4" fill="none"/>')
# ---------- pileta
PIL='M430 330Q520 272 690 288T960 300Q1062 322 1040 402T900 484Q760 500 640 482T452 470Q362 408 430 330Z'
a(f'<path d="{PIL}" fill="#FBE3B8" stroke="{INK}" stroke-width="42" stroke-linejoin="round"/><path d="{PIL}" fill="#FBE3B8" stroke="#FBE3B8" stroke-width="32" stroke-linejoin="round"/><path d="{PIL}" fill="url(#ag)" {S} stroke-width="5"/>')
for (x,y,w) in ((470,350,70),(560,440,90),(720,325,80),(880,350,70),(930,430,60),(640,380,50),(500,410,50)):
    a(f'<path d="M{x} {y}q{w/4} -12 {w/2} 0t{w/2} 0" stroke="#D9FAFF" stroke-width="6" fill="none" stroke-linecap="round"/>')
# salvavidas
a('<g class="flota" style="animation-delay:-1.4s">')
a(f'<ellipse cx="560" cy="392" rx="62" ry="36" fill="#FFF" {S} stroke-width="5"/>')
for k in (0,90,180,270):
    a(f'<path d="M{560+62*math.cos(math.radians(k+22)):.1f} {392+36*math.sin(math.radians(k+22)):.1f}A62 36 0 0 1 {560+62*math.cos(math.radians(k+67)):.1f} {392+36*math.sin(math.radians(k+67)):.1f}L{560+26*math.cos(math.radians(k+67)):.1f} {392+14*math.sin(math.radians(k+67)):.1f}A26 14 0 0 0 {560+26*math.cos(math.radians(k+22)):.1f} {392+14*math.sin(math.radians(k+22)):.1f}Z" fill="{ROJO}" {S} stroke-width="4"/>')
a(f'<ellipse cx="560" cy="392" rx="26" ry="14" fill="#36B0DB" {S} stroke-width="5"/>')
a('</g>')
# flamenco inflable
a('<g class="flota">')
a(f'<path d="M752 420Q742 452 800 458H872Q932 456 926 412Q918 392 890 398Q872 404 850 402L812 402Q806 396 816 362Q828 326 796 318Q764 314 760 344Q742 346 738 366Q752 370 768 360Q782 354 780 376Q768 400 752 420Z" fill="#FF8FB8" {S} stroke-width="5"/><path d="M738 366Q742 346 760 344Q766 352 768 360Q752 372 738 366Z" fill="{INK}"/><circle cx="782" cy="338" r="5" fill="{INK}"/><path d="M850 424q22 14 46 -4M836 438q24 12 50 2" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
a('</g>')
# ---------- camino
a(f'<path d="{"M"+" L".join("%.1f %.1f"%tuple(pt(i/6)) for i in range(0,181))}" fill="none" stroke="#1F5538" stroke-width="{AN*2+10}" stroke-linecap="round" transform="translate(0 12)" opacity=".75"/>')
for i in range(1,30):
    a(f'<polygon points="{poli(i-.5,i+.5)}" fill="{CEL if i%2 else CREMA}" {S} stroke-width="5"/>')
a(f'<polygon points="{poli(29.5,29.95)}" fill="{CREMA}" {S} stroke-width="5"/>')
for i in range(1,30):
    if i in(6,14,21,10,25): continue
    dx,dy={28:(-34,0),12:(40,8),8:(-34,4),13:(-34,0),5:(-34,0),16:(-38,0),17:(34,6),22:(-26,0)}.get(i,(0,0)); T(P[i][0]+dx,P[i][1]+14+dy,i,40)
# deseos
for n in (6,14,21): a(f'<g class="deseo" style="animation-delay:{-n*.3:.1f}s">'); estrella(P[n][0],P[n][1]+2,49); T(P[n][0],P[n][1]+15,n,30); a('</g>')
# 10 pileta
a(f'<clipPath id="k10"><polygon points="{poli(9.5,10.5)}"/></clipPath><polygon points="{poli(9.5,10.5)}" fill="url(#ag)" {S} stroke-width="5"/><g clip-path="url(#k10)">')
x,y=P[10]
for dy in (-44,-16,18,46): a(f'<path d="M{x-80} {y+dy}q14 -12 28 0t28 0t28 0t28 0t28 0t28 0" stroke="#D9FAFF" stroke-width="5" fill="none" stroke-linecap="round"/>')
a('</g>'); a(f'<circle cx="{x}" cy="{y}" r="30" fill="#FFF" {S} stroke-width="5"/>'); T(x,y+12,10,32)
# 25 mosquito
a(f'<polygon points="{poli(24.5,25.5)}" fill="#B7E36A" {S} stroke-width="5"/>')
x,y=P[25]
a(f'<g class="mq"><g transform="translate({x-6} {y-4}) rotate(-12)"><path d="M6 -12Q-10 -52 26 -46Q40 -34 14 -8Z" fill="#EAF7FF" {S} stroke-width="4" opacity=".95"/><path d="M-4 -12Q-34 -46 -2 -54Q22 -46 8 -8Z" fill="#FFF" {S} stroke-width="4"/><path d="M8 -6Q50 -8 56 16Q30 22 6 10Z" fill="#7A5AA8" {S} stroke-width="4"/><path d="M24 -5l4 20M38 -3l3 19" stroke="{INK}" stroke-width="4"/><circle cx="-12" cy="0" r="19" fill="#8D6BC0" {S} stroke-width="4"/><path d="M-30 4L-56 20" stroke="{ROJO}" stroke-width="6" stroke-linecap="round"/><circle cx="-19" cy="-5" r="7.5" fill="#FFF" {S} stroke-width="3"/><circle cx="-5" cy="-5" r="7.5" fill="#FFF" {S} stroke-width="3"/><circle cx="-20" cy="-3" r="3" fill="{INK}"/><circle cx="-6" cy="-3" r="3" fill="{INK}"/><path d="M-26 -15l11 5M2 -16l-10 6" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M-2 18l-8 20M12 16l0 22M26 18l10 18" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g></g>')
T(x+46,y+42,25,24)
# ---------- toboganes (bajan)
def tobogan(d,c1,c2):
    a(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c1}" stroke-width="48" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/><path d="{d}" fill="none" class="agua" stroke="#E9FCFF" stroke-width="7" stroke-linecap="round" stroke-dasharray="26 24"/>')
tobogan('M1084 240C1130 300 1040 350 1100 410S1160 480 1192 520','#FFC63B','#59D3E8')
tobogan('M1070 584C1124 640 1040 680 1040 730S1020 780 1004 800','#FF8FB8','#59D3E8')
for (x,y) in ((1192,526),(1002,806)):
    for an in (-150,-110,-70,-30): 
        q=math.radians(an); a(f'<path d="M{x+34*math.cos(q):.0f} {y+18+26*math.sin(q):.0f}l{16*math.cos(q):.0f} {16*math.sin(q):.0f}" stroke="#E9FCFF" stroke-width="8" stroke-linecap="round"/>')
# escaleras de pileta (suben)
def escalera(x1,y1,x2,y2,w=27,n=8):
    d=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d; nx,ny=-uy*w,ux*w
    for i in range(n):
        t=(i+.7)/(n+.4); X,Y=x1+(x2-x1)*t,y1+(y2-y1)*t
        a(f'<path d="M{X-nx:.1f} {Y-ny:.1f}L{X+nx:.1f} {Y+ny:.1f}" stroke="{INK}" stroke-width="19" stroke-linecap="round"/><path d="M{X-nx:.1f} {Y-ny:.1f}L{X+nx:.1f} {Y+ny:.1f}" stroke="#E8EEF3" stroke-width="10" stroke-linecap="round"/>')
    for s in(-1,1):
        L=f'M{x1+nx*s:.1f} {y1+ny*s:.1f}L{x2+nx*s:.1f} {y2+ny*s:.1f}'
        a(f'<path d="{L}" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="{L}" stroke="#C7D5E0" stroke-width="12" stroke-linecap="round"/><path d="{L}" stroke="#FFF" stroke-width="4" stroke-linecap="round"/>')
escalera(578,822,590,606); escalera(394,528,232,292,n=9)
# ---------- parrilla
a(f'<g transform="translate(730 640)"><path d="M10 100L-16 158M150 100L176 158M80 104V158" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-14 56H174Q170 112 132 112H28Q-10 112 -14 56Z" fill="#4A4F5C" {S} stroke-width="5"/><path class="brasas" d="M16 76H146" stroke="#FF7A3B" stroke-width="13" stroke-linecap="round" stroke-dasharray="6 20"/><rect x="-24" y="44" width="208" height="16" rx="8" fill="#9AA4B2" {S} stroke-width="5"/><path d="M-10 40Q-8 18 18 22Q46 26 42 42Z" fill="#B5533A" {S} stroke-width="4.5"/><path d="M54 40q0 -17 17 -17h26q17 0 17 17Z" fill="#8E3B2E" {S} stroke-width="4.5"/><path d="M68 38v-12M84 38v-12M100 38v-12" stroke="{INK}" stroke-width="3.5"/><path d="M126 40q-2 -20 18 -20q26 0 26 20Z" fill="#D98A4A" {S} stroke-width="4.5"/>')
for (x,s) in ((20,1),(84,1.25),(146,.95)): a(f'<path class="humo" style="animation-delay:{-x/60:.1f}s" d="M{x} 6q-{13*s:.0f} -14 0 -28t0 -{26*s:.0f}" stroke="#FFF6E3" stroke-width="8" fill="none" stroke-linecap="round" opacity=".75"/>')
a('</g>')
# ---------- guanaco en la reposera
a(f'''<g {S} stroke-width="5.5">
<path d="M0 792L46 806M404 792L382 808" stroke-width="13"/>
<path d="M-40 690L30 786H440" fill="none" stroke-width="28"/><path d="M-40 690L30 786H440" fill="none" stroke="#FFF" stroke-width="17.5"/><path d="M-40 690L30 786H440" fill="none" stroke="{SOL}" stroke-width="17.5" stroke-dasharray="22 22" stroke-linecap="butt"/>
<path d="M286 726Q340 706 398 726Q424 712 434 728Q438 748 410 752Q350 760 300 762Z" fill="#B0743C"/><path d="M426 722Q446 720 446 738Q444 754 418 752L414 726Z" fill="#4A4149"/><path d="M430 726v22" stroke-width="3.5"/>
<path d="M36 742Q30 690 96 676Q200 658 296 690Q344 706 336 748Q328 774 270 774H84Q42 772 36 742Z" fill="#CF9150"/>
<path d="M78 772Q100 724 190 728T286 772Z" fill="#FBE9CC" stroke="none"/>
<path d="M212 676Q262 672 308 694Q342 694 340 714Q338 736 300 742H214Z" fill="#3FA9E0"/><path d="M240 676l-6 62M274 684l-4 56M306 696l-6 42" stroke="#FFF" stroke-width="8" stroke-linecap="butt"/>
<path d="M50 748Q-2 700 -56 640Q-104 588 -132 520L-84 500Q-54 560 -6 604Q58 656 122 684Q112 736 50 748Z" fill="#CF9150"/>
<path d="M56 742Q-2 692 -52 634Q-98 582 -124 520L-108 512Q-76 576 -30 622Q26 676 84 704Z" fill="#FBE9CC" stroke="none"/>
<path d="M-26 640q8 -8 6 -18M-60 600q10 -4 10 -16M8 672q8 -6 8 -16" stroke="#9A6430" stroke-width="4" fill="none"/>
<g class="cabeza"><g transform="translate(-112 476) rotate(-6)">
<path d="M-30 -30Q-58 -74 -44 -96Q-22 -84 -10 -40ZM30 -30Q58 -74 44 -96Q22 -84 10 -40Z" fill="#CF9150"/><path d="M-30 -46Q-42 -66 -38 -80M30 -46Q42 -66 38 -80" stroke="#F2B79A" stroke-width="7" fill="none"/>
<path d="M-42 -10Q-44 -52 0 -52T42 -10Q44 20 36 36Q30 62 0 62T-36 36Q-44 20 -42 -10Z" fill="#8A7A84"/>
<path d="M-32 26Q-30 2 0 2T32 26Q34 58 0 60T-32 26Z" fill="#E9DCD2"/>
<path d="M-12 14Q0 8 12 14Q8 24 0 25T-12 14Z" fill="{INK}" stroke-width="3"/><path d="M0 25V34M-20 34Q-8 46 0 35Q10 46 22 32" fill="none" stroke-width="4.5"/>
<path d="M20 38Q44 40 62 28" stroke="#4F9F5B" stroke-width="5" fill="none"/><path d="M60 30q4 -14 18 -14q-2 14 -18 14Z" fill="#54B86A" stroke-width="3.5"/>
<path d="M-46 -20H46" stroke-width="7"/><path d="M-42 -23H-4Q-4 6 -23 6T-42 -23ZM4 -23H42Q42 6 23 6T4 -23Z" fill="#23203A" stroke-width="5"/><path d="M-33 -14h11M13 -14h11" stroke="#9FE3F7" stroke-width="5"/>
<path d="M-19 -48L4 -112L24 -48Q2 -38 -19 -48Z" fill="{ROJO}"/><path d="M-9 -66L17 -70M-1 -88L10 -90" stroke="{SOL}" stroke-width="8" stroke-linecap="butt"/><path d="M-19 -48L4 -112L24 -48Q2 -38 -19 -48Z" fill="none"/><circle cx="4" cy="-114" r="10" fill="{SOL}"/></g></g>
<g class="brindis"><path d="M92 716Q150 742 178 700Q186 684 194 672" fill="none" stroke-width="34"/><path d="M92 716Q150 742 178 700Q186 684 194 672" fill="none" stroke="#CF9150" stroke-width="23"/>
<path d="M172 588H224Q226 634 198 638Q170 634 172 588Z" fill="#F3FBFF" fill-opacity=".92"/><path d="M175 606H221Q220 632 198 634Q176 632 175 606Z" fill="#8C1D45" stroke="none"/><path d="M198 638V674M178 676H218" fill="none"/><path d="M182 612q-1 10 5 16" stroke="#E58BA6" stroke-width="4" fill="none"/><ellipse cx="197" cy="664" rx="17" ry="13" fill="#4A4149"/></g></g>''')
# ---------- palmeras fuera: alamos y viñedo
def alamo(x,y,h,c):
    w=h*.17
    a(f'<g {S} stroke-width="5"><path d="M{x-6} {y}V{y-h*.25:.0f}H{x+6}V{y}Z" fill="#8A5A34"/><path d="M{x} {y-h}Q{x+w*1.25:.0f} {y-h*.62:.0f} {x+w:.0f} {y-h*.30:.0f}Q{x+w*.5:.0f} {y-h*.08:.0f} {x} {y-h*.10:.0f}Q{x-w*.6:.0f} {y-h*.08:.0f} {x-w:.0f} {y-h*.30:.0f}Q{x-w*1.2:.0f} {y-h*.62:.0f} {x} {y-h}Z" fill="{c}"/><path d="M{x} {y-h*.12:.0f}V{y-h*.74:.0f}M{x} {y-h*.34:.0f}l{w*.5:.0f} {-h*.10:.0f}M{x} {y-h*.48:.0f}l{-w*.5:.0f} {-h*.10:.0f}M{x} {y-h*.60:.0f}l{w*.4:.0f} {-h*.08:.0f}" stroke="#2C6B3C" stroke-width="4" fill="none"/></g>')
for (x,y,h,c) in ((-206,372,236,'#5DB05A'),(-262,398,268,'#4BA052'),(-314,430,300,'#6CBC5E'),(1590,470,250,'#4BA052')): alamo(x,y,h,c)
def racimo(x,y,k=1,c='#7B3FA0'):
    for j,fila in enumerate((4,3,2,1)):
        for i in range(fila): a(f'<circle cx="{x+(i-(fila-1)/2)*12*k:.1f}" cy="{y+j*10.5*k:.1f}" r="{7*k:.1f}" fill="{c}" stroke="{INK}" stroke-width="{2.6*k:.1f}"/>')
def vid(x,y,n):
    a(f'<path d="M{x} {y-46}H{x+n*92}" stroke="{INK}" stroke-width="4"/>')
    for i in range(n+1): a(f'<rect x="{x+i*92-5}" y="{y-66}" width="10" height="70" rx="3" fill="#8A5A34" {S} stroke-width="4"/>')
    for i in range(n):
        X=x+i*92+46; a(f'<path d="M{X} {y}q-8 -24 2 -44" stroke="#5F3B20" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{X-42} {y-42}q-6 -22 14 -24q4 -18 26 -12q18 -12 30 4q20 0 16 22q10 16 -12 20q-14 12 -30 2q-18 12 -30 0q-14 0 -14 -12Z" fill="{["#54B86A","#46A75C"][i%2]}" {S} stroke-width="4.5"/>')
        racimo(X-15,y-38,.8); racimo(X+18,y-34,.8)
vid(1330,560,3); vid(1370,662,3); vid(1410,772,2)
vid(-318,560,1); vid(-318,672,2)
# ---------- guirnaldas de luces + banderines
def lluvia(x1,y1,x2,y2,c,n):
    f=lambda t:((1-t)**2*x1+2*(1-t)*t*(x1+x2)/2+t*t*x2,(1-t)**2*y1+2*(1-t)*t*c+t*t*y2)
    a(f'<path d="M{x1} {y1}Q{(x1+x2)/2} {c} {x2} {y2}" stroke="{INK}" stroke-width="5" fill="none"/>')
    for i in range(1,n):
        x,y=f(i/n); a(f'<circle class="bl" data-f="{i%3}" cx="{x:.0f}" cy="{y+15:.0f}" r="30" fill="url(#luz)"/><rect x="{x-5:.0f}" y="{y-1:.0f}" width="10" height="9" fill="{INK}"/><circle cx="{x:.0f}" cy="{y+17:.0f}" r="10" fill="{["#FFE27A","#FF8FB8","#7FE0F5"][i%3]}" stroke="{INK}" stroke-width="3.5"/>')
lluvia(-330,-190,330,-196,20,11); lluvia(1010,-196,1610,-190,10,10)
# ---------- cartel de turno
a(f'<g {S} stroke-width="5"><rect x="1386" y="326" width="24" height="118" fill="#7E4F2C"/><path d="M1226 262L1558 234L1564 314L1230 342Z" fill="#9A6236"/><path d="M1240 288L1548 262M1250 320L1400 308M1440 280l80 -7" stroke="#6E4324" stroke-width="4" fill="none"/></g>')
# dado
a(f'<g transform="translate(1272 300) rotate(-6)"><rect x="-19" y="-19" width="38" height="38" rx="8" fill="#FFF" {S} stroke-width="4"/>'+''.join(f'<circle cx="{i}" cy="{j}" r="4" fill="{ROJO}"/>' for i,j in((-9,-9),(9,9),(0,0),(9,-9),(-9,9)))+'</g>')
# ---------- sidra y pan dulce
a(f'''<g {S} stroke-width="5" transform="translate(1326 985)"><path d="M-10 0V-140Q-10 -164 14 -174V-236H50V-174Q74 -164 74 -140V0Z" fill="#3A1F38"/><path d="M12 -262H52V-206H12Z" fill="#B3264E"/><rect x="-10" y="-118" width="84" height="70" fill="{CREMA}"/><path d="M4 -140V-10" stroke="#7A4A72" stroke-width="7"/>
<path d="M92 -8L102 -92H238L248 -8Q170 12 92 -8Z" fill="{ROJO}"/><path d="M114 -88l-6 82M142 -90l-3 90M170 -90v92M198 -90l3 90M226 -88l6 82" stroke="#C23A2D" stroke-width="5"/><path d="M92 -92Q78 -150 124 -162Q170 -196 216 -162Q262 -150 248 -92Q170 -72 92 -92Z" fill="#C98242"/><path d="M104 -128Q114 -164 170 -170Q226 -164 236 -128Q222 -116 210 -130Q194 -112 178 -128Q160 -110 146 -128Q124 -114 104 -128Z" fill="#FFF"/><circle cx="142" cy="-146" r="9" fill="{ROJO}"/><circle cx="184" cy="-152" r="9" fill="#54B86A"/><circle cx="212" cy="-138" r="8" fill="{ROJO}"/></g>''')
T(1358,913,'MALBEC',17); [racimo(X,Y,1.5) for X,Y in ((1252,934),)]; a(f'<path d="M1252 928q-4 -18 8 -28" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M1256 916q14 -26 40 -14q-8 26 -40 14Z" fill="#54B86A" stroke="{INK}" stroke-width="4"/>')
# ---------- INICIO 2026 y META 2027
x,y=P[0]; a(f'<circle cx="{x}" cy="{y}" r="78" fill="{ROJO}" {S} stroke-width="6"/><circle cx="{x}" cy="{y}" r="64" fill="none" stroke="#FFF6E3" stroke-width="4" stroke-dasharray="3 13" stroke-linecap="round"/>'); T(x,y-18,'CHAU',23,CREMA,800); T(x,y+24,'2026',45,CREMA,900)
x,y=P[30]; a('<g class="meta">'); estrella(x,y,108,SOL,7,.56); T(x,y+17,'2027',46,INK,900); a('</g>')
# ---------- cartel
a('<g class="cartel27">')
a(f'''<g {S} stroke-width="6"><path d="M352 -196V-150M976 -196V-150" stroke-width="7"/><path d="M286 -56L372 -96V26L268 50L304 0Z" fill="#E3B02B"/><path d="M1042 -56L956 -96V26L1060 50L1024 0Z" fill="#E3B02B"/><path d="M340 -134Q664 -196 988 -134V20Q664 -42 340 20Z" fill="{SOL}"/><path d="M356 -118Q664 -176 972 -118M356 0Q664 -58 972 0" fill="none" stroke="#FFF6E3" stroke-width="5"/></g>''')
a(f'<path id="cur" d="M350 -14Q664 -76 978 -14" fill="none"/><text font-family="Poppins" font-weight="900" font-size="103" letter-spacing="1" text-anchor="middle" fill="{ROJO}" stroke="{INK}" stroke-width="15" stroke-linejoin="round" paint-order="stroke"><textPath href="#cur" startOffset="50%">¡FELIZ 2027!</textPath></text>')
a('</g>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-320 -211 1920 1202" width="1920" height="1202"><style>{CSS}</style>{"".join(o)}</svg>'
open('tablero.svg','w').write(svg)

# ---- exporta: fondo fijo + piezas moviles recortadas (livianas para la tele)
import json,io
from PIL import Image
from playwright.sync_api import sync_playwright
Z=4/3; piezas=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':1920,'height':1202},device_scale_factor=Z); g=c.new_page()
    g.set_content('<style>body{margin:0;background:transparent}*{animation:none!important}.off{visibility:hidden!important}.on,.on *{visibility:visible!important}</style>'+svg); g.wait_for_timeout(300)
    def shot(): return Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
    MOV='.fg,.flota,.mq,.cabeza,.brindis,.meta,.deseo,.humo,.cartel27,.bl,.cond,.agua'
    g.evaluate("m=>document.querySelectorAll(m).forEach(e=>e.style.visibility='hidden')",MOV)
    # los cuerpos ocultos por herencia
    shot().convert('RGB').save('img/tablero.webp',quality=88,method=6)
    # solo paisaje (fondo de las otras pantallas)
    n=g.evaluate("m=>document.querySelectorAll(m).length",MOV)
    g.evaluate("document.querySelector('svg').style.visibility='hidden'")
    g.evaluate("document.querySelectorAll('svg *').forEach(e=>{if(!e.style.visibility)e.style.visibility='hidden'})")
    lista=g.evaluate("m=>[...document.querySelectorAll(m)].map(e=>[e.classList[0],e.dataset.f||'',e.style.animationDelay||''])",MOV)
    hechos=set(); cont={}
    for i,(k,f,d) in enumerate(lista):
        if k=='agua': continue
        if k=='bl':
            if f in hechos: continue
            hechos.add(f); idx=[j for j,q in enumerate(lista) if q[0]=='bl' and q[1]==f]; d='%.1fs'%(-int(f)*.8)
        else: idx=[i]
        ver="([m,ix,v])=>{const L=document.querySelectorAll(m);ix.forEach(j=>[L[j],...L[j].querySelectorAll('*')].forEach(e=>e.style.visibility=v))}"
        g.evaluate(ver,[MOV,idx,'visible']); im=shot(); g.evaluate(ver,[MOV,idx,'hidden'])
        bb=im.getbbox(); 
        if k=='cond': pass
        cont[k]=cont.get(k,0)+1; nom=f'{k}{cont[k]}.webp'; im.crop(bb).save('img/'+nom,quality=86,method=6)
        piezas.append([k,nom,round(bb[0]/Z/19.2,3),round(bb[1]/Z/12.02,3),round((bb[2]-bb[0])/Z/19.2,3),round((bb[3]-bb[1])/Z/12.02,3),d])
json.dump(piezas,open('piezas.json','w')); print(len(piezas)); [print(x) for x in piezas]
import re
print(re.findall(r'<path[^>]*class="agua"[^>]*>',svg))
