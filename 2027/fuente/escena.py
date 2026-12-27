import math,random,io,re
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('tablero.py').read()
G={}; exec(src[:src.index('# ---------- pileta')].replace("import math,random","import math,random"),G)
o=G['o']; a=G['a']; INK=G['INK']; S=G['S']; ROJO=G['ROJO']; SOL=G['SOL']; CREMA=G['CREMA']; T=G['T']
paisaje=''.join(o); n0=len(o)
ns=dict(G); i=src.index('def alamo'); j=src.index('# ---------- guirnaldas'); k=src.index('# ---------- cartel de turno')
exec(src[i:j],ns); viñas=''.join(o[n0:]); n1=len(o); exec(src[j:k],ns); luces=''.join(o[n1:])
CSS_OFF='*{animation:none!important}'
def svg(inner,vb,w,h): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{inner}</svg>'
random.seed(27)
PIEL=['#F6CFA8','#E8B48C','#D39B6E','#B07548','#7E5232']; PELO=['#2B1B12','#5A3420','#8A5A2E','#D9A441','#B5482A','#9C9C9C','#EDEDED']
ROPA=['#F0503F','#FFC63B','#3FA9E0','#7B3FA0','#FF8FB8','#3FC1B0','#FFFFFF','#54B86A','#FF8A5B','#1D2157']
def persona(x,y,h=1,pose='para',sexo=None,gorro=None,ropa=None,piel=None,pelo=None,nene=False,dorm=False,mira=1):
    c=random.choice; piel=piel or random.choices(PIEL,[4,5,4,2,1])[0]; pelo=pelo or c(PELO); ropa=ropa or c(ROPA); ab=c(ROPA); sexo=sexo or c('mh'); z=.72 if nene else 1
    b=[f'<g transform="translate({x:.0f} {y:.0f}) scale({h*z*mira:.3f} {h*z:.3f})" {S} stroke-width="3.4">']
    leg={'para':'M-9 -2V-34M9 -2V-34','baila':'M-20 -4L-7 -34M16 -12L20 -26L7 -36','corre':'M-26 -8L-10 -20L-4 -36M20 -2L14 -20L4 -36','salta':'M-20 -14L-22 -28L-6 -38M20 -14L22 -28L6 -38','sienta':'M-9 -2V-18H-4M9 -2V-18H4'}[pose]
    b.append(f'<path d="{leg}" fill="none" stroke-width="13"/><path d="{leg}" fill="none" stroke="{piel}" stroke-width="7"/>')
    if sexo=='m': b.append(f'<path d="M-13 -74H13L22 -26Q0 -18 -22 -26Z" fill="{ropa}"/>')
    else: b.append(f'<path d="M-15 -46H15L17 -26H2L0 -34L-2 -26H-17Z" fill="{ab}"/><path d="M-15 -74H15V-42H-15Z" fill="{ropa}"/>')
    if random.random()<.5: b.append(f'<path d="M-13 -60H13M-14 -50H14" stroke="#fff" stroke-width="4" stroke-linecap="butt"/>')
    br={'para':'M-15 -70L-22 -46M15 -70L23 -47','baila':'M-15 -70L-30 -96M15 -70L32 -90','corre':'M-15 -70L-30 -58M15 -70L30 -82','salta':'M-15 -70L-28 -100M15 -70L28 -100','sienta':'M-15 -68L-20 -48M15 -68L26 -60'}[pose]
    b.append(f'<path d="{br}" fill="none" stroke-width="12"/><path d="{br}" fill="none" stroke="{piel}" stroke-width="6.5"/>')
    if sexo=='m': b.append(f'<path d="M-18 -92Q-22 -120 0 -120T18 -92L20 -74H-20Z" fill="{pelo}"/>')
    b.append(f'<ellipse cx="0" cy="-94" rx="16" ry="18" fill="{piel}"/>')
    b.append(f'<path d="M-17 -98Q-16 -118 0 -118T17 -98Q6 -108 -17 -98Z" fill="{pelo}"/>')
    if dorm: b.append('<path d="M-10 -94q4 4 8 0M3 -94q4 4 8 0" fill="none" stroke-width="2.6"/>')
    else: b.append(f'<circle cx="-6" cy="-95" r="2.4" fill="{INK}" stroke="none"/><circle cx="6" cy="-95" r="2.4" fill="{INK}" stroke="none"/>')
    b.append(c(['<path d="M-6 -86Q0 -78 6 -86" fill="none" stroke-width="2.6"/>','<path d="M-6 -87H6Q5 -78 0 -78T-6 -87Z" fill="#fff" stroke-width="2.4"/>']))
    if not dorm and sexo=='h' and not nene and random.random()<.3: b.append(f'<path d="M-9 -88q9 -5 18 0l-2 4q-7 -3 -14 0Z" fill="{pelo}" stroke-width="2"/>')
    g=gorro
    if g=='cono': b.append(f'<path d="M-11 -112L1 -142L12 -111Z" fill="{c(ROPA)}"/><circle cx="1" cy="-142" r="4" fill="{SOL}"/>')
    if g=='paja': b.append(f'<path d="M-28 -108Q0 -98 28 -108Q18 -114 14 -114Q12 -130 0 -130T-14 -114Q-18 -114 -28 -108Z" fill="#F2CF7A"/>')
    if g=='gorra': b.append(f'<path d="M-17 -104Q-16 -122 0 -122T17 -104L30 -103Q28 -98 14 -101Q0 -104 -17 -104Z" fill="{c(ROPA)}"/>')
    if g=='2027': b.append(f'<path d="M-19 -106Q0 -98 19 -106L21 -118Q0 -110 -21 -118Z" fill="{SOL}"/><text x="0" y="-117" font-family="Poppins" font-weight="900" font-size="21" text-anchor="middle" fill="{ROJO}" stroke="{INK}" stroke-width="4" paint-order="stroke">2027</text>')
    if g=='lentes': b.append(f'<path d="M-13 -98H-2V-90H-12ZM2 -98H13L12 -90H2Z" fill="#23203A"/><path d="M-2 -97h4"/>')
    b.append('</g>'); return ''.join(b)
G2=[None,None,None,'cono','cono','paja','gorra','lentes']
def perro(x,y,c,s=1,chor=False): return f'<g transform="translate({x} {y}) scale({s} {abs(s)})" {S} stroke-width="3.6"><path d="M-22 -2V-18M-12 -2V-18M14 -2V-18M22 -2V-18" stroke-width="9"/><path d="M-30 -34Q-44 -46 -40 -56" fill="none" stroke-width="7"/><path d="M-30 -38Q0 -46 26 -40L28 -16Q0 -10 -30 -16Z" fill="{c}"/><path d="M18 -36Q14 -64 36 -64Q50 -62 54 -48Q50 -38 38 -36Z" fill="{c}"/><path d="M24 -60Q14 -58 16 -40Q24 -40 28 -54Z" fill="{INK}"/><circle cx="54" cy="-49" r="4" fill="{INK}"/><circle cx="40" cy="-53" r="2.6" fill="{INK}" stroke="none"/>'+('<path d="M44 -42q14 -4 22 4t20 2" fill="none" stroke-width="15"/><path d="M44 -42q14 -4 22 4t20 2" fill="none" stroke="#C4472F" stroke-width="9"/>' if chor else '')+'</g>'
def repo(x,y,c): return f'<g transform="translate({x} {y})" {S}><path d="M-74 -40L-42 -4H70M-34 -2V12M60 -2V12" fill="none" stroke-width="13"/><path d="M-74 -40L-42 -4H70" fill="none" stroke="{c}" stroke-width="7"/></g>'
def acostado(x,y,dorm,gorro,ropa,c): return repo(x,y,c)+f'<g transform="translate({x+52} {y-24}) rotate(-80)">'+persona(0,0,1,'para','h',gorro,ropa,dorm=dorm)+'</g>'
W=[]
w=W.append
# viñas al fondo
def viña(x,y): 
    return f'<g transform="translate({x} {y}) scale(.62)" {S} stroke-width="5"><path d="M0 0q-6 -20 2 -40" stroke="#5F3B20" stroke-width="9" fill="none"/><path d="M-42 -40q-6 -22 14 -24q4 -18 26 -12q18 -12 30 4q20 0 16 22q10 16 -12 20q-14 12 -30 2q-18 12 -30 0q-14 0 -14 -12Z" fill="#46A75C"/>'+''.join(f'<circle cx="{-14+i*12+k*32}" cy="{-34+j*10}" r="6.5" fill="#7B3FA0" stroke-width="2.4"/>' for k in(0,1) for j,n in enumerate((2,1)) for i in range(n))+'</g>'
for y in (268,312): 
    for x in range(-310,1610,64): w(viña(x+(y%3)*10,y))
# pileta abajo a la derecha
PIL='M720 560Q860 500 1060 520T1420 540Q1580 570 1560 690T1360 800Q1140 830 930 800T690 720Q650 620 720 560Z'
w(f'<path d="{PIL}" fill="none" stroke="{INK}" stroke-width="44"/><path d="{PIL}" fill="none" stroke="#FBE3B8" stroke-width="34"/><path d="{PIL}" fill="#3DB6DF" {S} stroke-width="5"/>')
for _ in range(26): x,y=random.randint(740,1480),random.randint(560,780); w(f'<path d="M{x} {y}q11 -9 22 0t22 0" stroke="#D9FAFF" stroke-width="4" fill="none"/>')
def flota(x,y,c): # nadando con salvavidas
    p=persona(0,46,.95,'salta' if random.random()<.5 else 'para',nene=random.random()<.5)
    return f'<g transform="translate({x} {y})"><clipPath id="f{x}{y}"><rect x="-60" y="-140" width="120" height="134"/></clipPath><g clip-path="url(#f{x}{y})">{p}</g><ellipse cx="0" cy="-2" rx="34" ry="13" fill="{c}" {S} stroke-width="4"/><ellipse cx="0" cy="-5" rx="17" ry="5" fill="#2E9CC6" {S} stroke-width="3"/></g>'
for x,y,c in ((800,640,'#FF8FB8'),(930,700,SOL),(1060,610,ROJO),(1270,770,'#FFF'),(1330,640,'#54B86A'),(1450,720,'#FF8A5B'),(1010,780,'#7B3FA0'),(1290,560,'#FFC63B')): w(flota(x,y,c))
# chico cayendo a la pileta (objetivo)
w('<g id="t-cae">'+f'<g transform="translate(1130 640) rotate(118) translate(0 40)">'+persona(0,0,.95,'salta','h','gorra','#FFC63B','#E8B48C','#5A3420')+'</g>'+''.join(f'<path d="M{1120+44*math.cos(q):.0f} {668+18*math.sin(q):.0f}l{20*math.cos(q):.0f} {-14-14*abs(math.cos(q)):.0f}" stroke="#EAFBFF" stroke-width="8" stroke-linecap="round"/>' for q in(3.3,3.9,4.7,5.5,6.1))+'</g>')
# mesa larga
w(f'<path d="M-250 560H470L510 628H-290Z" fill="#FFF6E3" {S} stroke-width="5"/><path d="M-290 628H510V656q-25 16 -50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0t-50 0Z" fill="#74C7EF" {S} stroke-width="4"/>')
fondo_mesa=[persona(x,556,.98,'sienta',gorro=random.choice(G2),nene=random.random()<.25) for x in range(-225,470,54)]
mesa=''.join(fondo_mesa)
cosas=''
for x in range(-240,470,58):
    t=random.choice('bpcuv')
    if t=='b': cosas+=f'<path d="M{x-6} 606V578Q{x-6} 570 {x-2} 566V552H{x+4}V566Q{x+8} 570 {x+8} 578V606Z" fill="#3A1F38" {S} stroke-width="3"/>'
    if t=='p': cosas+=f'<path d="M{x-14} 608L{x-11} 590H{x+13}L{x+16} 608Z" fill="{ROJO}" {S} stroke-width="3"/><path d="M{x-14} 590Q{x-14} 572 {x+1} 572T{x+16} 590Z" fill="#C98242" {S} stroke-width="3"/>'
    if t=='c': cosas+=f'<ellipse cx="{x}" cy="600" rx="22" ry="9" fill="#FFF" {S} stroke-width="3"/><path d="M{x-12} 598q12 -14 24 0Z" fill="#8E3B2E" {S} stroke-width="3"/>'
    if t=='u': cosas+=''.join(f'<circle cx="{x+(i-(n-1)/2)*9}" cy="{588+j*8}" r="5.5" fill="#7B3FA0" stroke="{INK}" stroke-width="2"/>' for j,n in enumerate((3,2,1)) for i in range(n))
    if t=='v': cosas+=f'<path d="M{x-8} 578H{x+8}L{x+5} 594H{x-5}ZM{x} 594V606M{x-7} 607H{x+7}" fill="#8C1D45" {S} stroke-width="3"/>'
W.insert(len(W)-1,mesa); w(cosas)
# parrilla
w(f'<g transform="translate(600 408) scale(.78)"><path d="M10 100L-16 158M150 100L176 158" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-14 56H174Q170 112 132 112H28Q-10 112 -14 56Z" fill="#4A4F5C" {S} stroke-width="5"/><path d="M16 78H146" stroke="#FF7A3B" stroke-width="13" stroke-dasharray="6 20" stroke-linecap="round"/><rect x="-24" y="44" width="208" height="16" rx="8" fill="#9AA4B2" {S} stroke-width="5"/>'+''.join(f'<path d="M{x} 40q4 -20 22 -18t20 18Z" fill="{c}" {S} stroke-width="4"/>' for x,c in((-8,'#B5533A'),(48,'#8E3B2E'),(104,'#D98A4A')))+'</g>')
w(persona(570,530,1.05,'para','h','gorra','#FFF')); w(persona(775,528,1.05,'para','h',None,'#F0503F'))
gente=[]
def pone(x,y,**k): gente.append((y,persona(x,y,random.uniform(.92,1.06),k.pop('pose',random.choice(['baila','baila','para','salta','corre'])),gorro=k.pop('gorro',random.choice(G2)),nene=k.pop('nene',random.random()<.33),mira=random.choice([1,-1]),**k)))
def zona(x0,x1,y0,y1,dx,dy):
    r=0
    for y in range(y0,y1,dy):
        for x in range(x0+(r%2)*dx//2,x1,dx):
            if random.random()<.93: pone(x+random.randint(-9,9),y+random.randint(-8,8))
        r+=1
zona(-300,560,462,470,74,60); zona(850,1600,452,500,70,46); zona(-300,640,760,985,66,74); zona(690,1290,905,985,68,64)
# objetivos
gente.append((612,'<g id="t-nena">'+persona(1462,486,1,'para','m','2027','#FFFFFF','#F6CFA8','#2B1B12',nene=True)+'</g>'))
gente=[q for q in gente if not(1425<float(re.search(r'translate\((-?\d+)',q[1]).group(1))<1498 and q[0]<520)]
for x,y,c,s,ch in ((-120,905,'#C98A4E',1,False),(330,985,'#FFF',-1,False),(910,985,'#8A7A84',1,False),(1010,470,'#D9A441',-1,False)): gente.append((y,perro(x,y,c,s)))
gente.append((842,'<g id="t-perro">'+perro(628,712,'#B07548',-1,True)+'</g>'))
for x,y,c,g,r in ((1380,905,'#3FA9E0','lentes','#FF8FB8'),(1530,905,'#FFC63B','lentes','#3FC1B0'),(1380,980,'#FF8FB8',None,'#FFC63B')): gente.append((y,acostado(x,y,False,g,r,c)))
gente.append((981,'<g id="t-duerme">'+acostado(1530,980,True,'paja','#54B86A','#F0503F')+'<g font-family="Poppins" font-weight="900" fill="#fff" stroke="'+INK+'" stroke-width="4" paint-order="stroke"><text x="1452" y="912" font-size="20">z</text><text x="1464" y="894" font-size="26">z</text></g></g>'))
gente.append((800,''))
gente=[q for q in gente]
gente.sort(key=lambda q:q[0])
esc=paisaje.replace('<g class="fg"','<g class="fg"')+luces+''.join(W)+''.join(q[1] for q in gente)
VB='-320 -90 1920 1080'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':1920,'height':1080},device_scale_factor=4/3); g=c.new_page()
    def r(inner,vb=VB,w=1920,h=1080): g.set_viewport_size({'width':w,'height':h}); g.set_content(f'<style>body{{margin:0}}{CSS_OFF}</style>'+svg(inner,vb,w,h)); g.wait_for_timeout(200); return Image.open(io.BytesIO(g.screenshot(omit_background=True)))
    r(esc).convert('RGB').save('img/busca.webp',quality=88,method=6)
    for t in ('t-cae','t-nena','t-perro','t-duerme'):
        bb=g.evaluate("t=>{const r=document.getElementById(t).getBoundingClientRect();return [r.x,r.y,r.width,r.height]}",t); print(t,[round(v) for v in bb])
        inner=re.search(r'',''); 
        h=g.evaluate("t=>document.getElementById(t).outerHTML",t); z=2.6; m=8
        vb=f'{bb[0]-320-m:.0f} {bb[1]-90-m:.0f} {bb[2]+2*m:.0f} {bb[3]+2*m:.0f}'
        r(h,vb,int((bb[2]+2*m)*z),int((bb[3]+2*m)*z)).convert('RGBA').save(f'img/ref-{t[2:]}.webp',quality=88); r(esc)
    # fondo para las demas pantallas
    r(paisaje+viñas+luces,'-320 -211 1920 1202',1920,1202).convert('RGB').save('img/fondo.webp',quality=86,method=6)
Image.open('img/busca.webp').resize((1600,900)).save('esc.jpg',quality=88); Image.open('img/fondo.webp').resize((960,601)).save('f.jpg')
