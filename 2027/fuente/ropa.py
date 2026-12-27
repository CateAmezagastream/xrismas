import math,random,io,numpy as np
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
K='/home/claude/xrismas/capas/'; INK='#1a1410'; random.seed(3)
S=f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
WOB='<filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter>'
def flor(x,y,r,c,m='#FFD23F'):
    return ''.join(f'<circle cx="{x+r*.75*math.cos(i*1.2566):.1f}" cy="{y+r*.75*math.sin(i*1.2566):.1f}" r="{r*.55:.1f}" fill="{c}"/>' for i in range(5))+f'<circle cx="{x}" cy="{y}" r="{r*.38:.1f}" fill="{m}"/>'
def hoja(x,y,a,c,l=34): return f'<path transform="translate({x} {y}) rotate({a})" d="M0 0Q{l*.5} {-l*.45} {l} 0Q{l*.5} {l*.45} 0 0Z" fill="{c}"/>'
def regado(f,paso=74,x0=90,x1=560,y0=400,y1=930):
    o='';k=0
    for j,y in enumerate(range(y0,y1,paso)):
        for x in range(x0+(j%2)*paso//2,x1,paso): o+=f(x+random.randint(-6,6),y+random.randint(-6,6),k);k+=1
    return o
def uva(x,y,k=0): return ''.join(f'<circle cx="{x+(i-(n-1)/2)*12}" cy="{y+j*11}" r="7" fill="#7B3FA0"/>' for j,n in enumerate((3,2,1)) for i in range(n))+hoja(x,y-7,-40,'#4BA052',22)
def fuego(x,y,k): 
    c=['#FFC63B','#FF8FB8','#7FE0F5','#FFFFFF'][k%4]; return ''.join(f'<path d="M{x+8*math.cos(i*.785):.1f} {y+8*math.sin(i*.785):.1f}L{x+25*math.cos(i*.785):.1f} {y+25*math.sin(i*.785):.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for i in range(8))
def T(t,y,s,c,x=320,b=INK,bw=0): return f'<text x="{x}" y="{y}" font-family="Poppins" font-weight="900" font-size="{s}" text-anchor="middle" fill="{c}" stroke="{b}" stroke-width="{bw}" paint-order="stroke" stroke-linejoin="round">{t}</text>'
F=lambda c:f'<rect width="640" height="1280" fill="{c}"/>'
rayV=lambda a,b,w:F(a)+''.join(f'<rect x="{x}" width="{w}" height="1280" fill="{b}"/>' for x in range(0,640,w*2))
rayH=lambda a,b,w:F(a)+''.join(f'<rect y="{y}" width="640" height="{w}" fill="{b}"/>' for y in range(0,1280,w*2))
hawai=lambda b,c1,c2,h:F(b)+regado(lambda x,y,k:hoja(x,y,random.randint(0,360),h)+hoja(x,y,random.randint(0,360),h)+(flor(x,y,20,[c1,c2][k%2])),66)
boton=f'<path d="M320 418V790" stroke="{INK}" stroke-width="5"/>'+''.join(f'<circle cx="332" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="3"/>' for y in range(470,780,62))+f'<path d="M282 408L320 452L268 474L256 416ZM358 408L320 452L372 474L384 416Z" fill="#FFF6E3" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
# --- arriba sobre molde: (molde, dibujo)
R='1p_arriba_camiseta_madrid'; M='1r_arriba_musculosa_bulls'; TB='1e_arriba_top_brillos'
ARR={'60_arriba_remera_2027':(R,F('#FFC63B')+T('2027',612,92,'#F0503F',bw=12)),
'61_arriba_hawaiana_rosa':(R,hawai('#FF8FB8','#FFF6E3','#FFC63B','#3FA35A')+boton),
'62_arriba_hawaiana_mar':(R,hawai('#1E9EC9','#FFFFFF','#FF8A5B','#0F6E8C')+boton),
'63_arriba_remera_fuegos':(R,F('#1D2157')+regado(fuego,82)),
'64_arriba_remera_mendoza':(R,F('#FFF6E3')+f'<path d="M225 650L280 560L312 604L350 530L418 650Z" fill="#6B4EA0" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M350 530l22 38l-14 14l20 22l-8 40" stroke="#F58C7E" stroke-width="9" fill="none"/><circle cx="268" cy="536" r="20" fill="#FFC63B"/>'+T('MENDOZA',706,38,'#8C1D45')),
'65_arriba_lino_blanco':(R,F('#FBF7EE')+boton),
'66_arriba_musculosa_uvas':(M,F('#E9F7D8')+regado(uva,66)),
'67_arriba_musculosa_verano':(M,F('#3FC1B0')+f'<circle cx="320" cy="600" r="44" fill="#FFC63B"/>'+''.join(f'<path d="M{320+56*math.cos(i*.5236):.0f} {600+56*math.sin(i*.5236):.0f}L{320+76*math.cos(i*.5236):.0f} {600+76*math.sin(i*.5236):.0f}" stroke="#FFC63B" stroke-width="12" stroke-linecap="round"/>' for i in range(12))),
'68_arriba_musculosa_flores':(M,hawai('#FFF1D6','#F0503F','#FF8FB8','#4BA052')),
'69_arriba_malla_rayas':(M,rayH('#FFFFFF','#2F6FD6',26)),
'6a_arriba_top_celeste':(TB,rayV('#FFFFFF','#74C7EF',30))}
# --- dibujos sueltos
SH='M188 764H452L470 912H336L320 846L304 912H170Z'; PO='M200 766H440L506 930H134Z'; MI='M200 766H440L494 880H146Z'
def prenda(d,fondo,extra=''): return f'<clipPath id="c"><path d="{d}"/></clipPath><g clip-path="url(#c)">{fondo}</g><path d="{d}" fill="none" {S}/>{extra}'
cord=f'<path d="M192 790H448" stroke="{INK}" stroke-width="5"/><path d="M314 790q-14 26 -6 46M326 790q14 24 8 42" stroke="#FFF" stroke-width="7" fill="none" stroke-linecap="round"/>'
def ojota(piel,c):
    def pie(x,s): return f'<g transform="translate({x} 0) scale({s} 1)"><path d="M-46 1112Q-50 1098 -30 1098H92Q112 1100 110 1114Q106 1126 60 1126H-30Q-46 1124 -46 1112Z" fill="{c}" {S}/><path d="M-32 1060Q-34 1100 -28 1106H70Q98 1106 96 1090Q92 1076 60 1072Q26 1066 24 1050L-32 1050Z" fill="{piel}" {S}/><path d="M66 1104q-4 -10 2 -16M80 1103q-2 -8 2 -13" stroke="{INK}" stroke-width="4" fill="none"/><path d="M10 1104Q24 1072 64 1082" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/><path d="M10 1104Q24 1072 64 1082" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></g>'
    return pie(254,-1)+pie(386,1)
def zap(c,suela,extra):
    def z(x,s): return f'<g transform="translate({x} 0) scale({s} 1)"><path d="M-36 1048H28Q32 1072 70 1078Q106 1084 104 1112H-38Z" fill="{c}" {S}/><path d="M-42 1110H108V1120Q106 1128 96 1128H-34Q-42 1128 -42 1120Z" fill="{suela}" {S}/>{extra}</g>'
    return z(254,-1)+z(386,1)
rana=''.join(f'<g transform="translate({x} 0) scale({s} 1)"><path d="M-34 1046H26Q30 1074 60 1082L150 1108Q160 1130 140 1130H-36Z" fill="#FFC63B" {S}/><path d="M46 1090L112 1118M70 1090L132 1116M20 1092L84 1118" stroke="{INK}" stroke-width="5"/></g>' for x,s in((258,-1),(382,1)))
paja='<path d="M96 186Q90 160 180 164Q196 44 320 44T460 164Q550 160 544 186Q520 222 320 222T96 186Z" fill="#F2CF7A" '+S+'/><path d="M182 160Q320 196 458 160L452 126Q320 158 188 126Z" fill="#F0503F" '+S+'/><path d="M226 74q16 30 10 52M288 54q8 40 4 84M352 54q-8 40 -4 84M414 74q-16 30 -10 52M130 188q190 28 380 0" stroke="#B98A35" stroke-width="5" fill="none"/>'
cono='<path d="M212 196L322 6L430 194Q320 220 212 196Z" fill="#7B3FA0" '+S+'/><path d="M246 140L390 126M280 82L356 76" stroke="#FFC63B" stroke-width="22"/><path d="M212 196L322 6L430 194Q320 220 212 196Z" fill="none" '+S+'/>'+''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#7FE0F5"/>' for x,y in((262,178),(320,186),(378,174),(320,108)))+'<circle cx="322" cy="22" r="22" fill="#F0503F" '+S+'/>'
def tiara():
    return f'<path d="M172 196Q320 232 468 196L474 132Q320 160 166 132Z" fill="#FFC63B" {S}/>'+T('2027',150,112,'#F0503F',bw=16)
ant=f'<path d="M182 200Q190 120 320 116T458 200" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/><path d="M182 200Q190 120 320 116T458 200" fill="none" stroke="#F0503F" stroke-width="12" stroke-linecap="round"/><path d="M262 124L226 54M378 124L414 54" stroke="{INK}" stroke-width="9"/>'+''.join('<path d="'+''.join(('L' if i else 'M')+f'{x+(17 if i%2 else 38)*math.cos(-1.5708+i*.62832):.1f} {50+(17 if i%2 else 38)*math.sin(-1.5708+i*.62832):.1f}' for i in range(10))+f'Z" fill="#FFC63B" {S}/>' for x in(222,418))
flores='<path d="M176 198Q200 122 320 118T464 198" fill="none" stroke="#3FA35A" stroke-width="24" stroke-linecap="round"/>'+''.join(f'<g stroke="{INK}" stroke-width="4">'+flor(x,y,27,c)+'</g>' for x,y,c in((184,190,'#FF8FB8'),(222,146,'#FFF6E3'),(278,124,'#F0503F'),(342,122,'#FF8FB8'),(402,138,'#FFF6E3'),(450,186,'#F0503F')))
def lentes():
    def l(x): return f'<rect x="{x}" y="196" width="104" height="72" rx="26" fill="#23203A" fill-opacity=".82" {S}/><path d="M{x+20} 218h26" stroke="#9FE3F7" stroke-width="9" stroke-linecap="round"/>'
    return f'<path d="M196 212H444" stroke="{INK}" stroke-width="16"/>'+l(204)+l(332)+T('2027',188,74,'#FFC63B',bw=14)
gorra=f'<path d="M190 176Q190 50 316 48Q440 48 446 172Q512 172 524 188Q500 204 440 194Q316 176 190 194Z" fill="#74C7EF" {S}/><path d="M440 194Q316 170 190 194V174Q316 152 446 172Z" fill="#2F6FD6" {S}/><circle cx="316" cy="48" r="10" fill="#2F6FD6" {S}/>'+T('2027',138,62,'#FFF6E3',x=312,bw=10)
lei=''.join(f'<g stroke="{INK}" stroke-width="3.5">'+flor(x,y,19,c)+'</g>' for x,y,c in [(320+92*math.cos(a)*(1-.12*math.sin(a)),430+132*math.sin(a) if a else 430,['#FF8FB8','#FFC63B','#FFF6E3','#F0503F'][i%4]) for i,a in enumerate([math.pi*k/11 for k in range(12)])])
PIEL={'1':'#F2C29A','2':'#DDA176','3':'#B07548','4':'#6E4429'}
SUEL={'70_abajo_malla_flores':prenda(SH,hawai('#F0503F','#FFF6E3','#FFC63B','#FF9C6B'),cord),'71_abajo_malla_rayas':prenda(SH,rayV('#FFFFFF','#3FA9E0',28),cord),'72_abajo_malla_uvas':prenda(SH,F('#FFE9A8')+regado(uva,64),cord),
'73_abajo_bermuda_beige':prenda('M188 764H452L464 960H334L320 850L306 960H176Z',F('#D9BE8C'),f'<path d="M190 792H450M320 792V850M208 800q4 40 -18 60M432 800q-4 40 18 60M180 936H306M334 936H462" stroke="{INK}" stroke-width="5" fill="none"/>'),
'74_abajo_short_jean':prenda('M188 764H452L462 872H334L320 836L306 872H178Z',F('#4F8FD0'),f'<path d="M190 792H450M320 792V836M206 798q6 32 -16 44M434 798q-6 32 16 44" stroke="{INK}" stroke-width="5" fill="none"/><path d="M180 872l4 12l10 -10l8 12l12 -12l10 12l12 -12l10 12l12 -12l10 12l12 -12l8 10M338 872l8 12l10 -12l10 12l12 -12l10 12l12 -12l10 12l12 -12l10 12l8 -10" stroke="#EAF3FF" stroke-width="5" fill="none"/>'),
'75_abajo_pollera_flores':prenda(PO,hawai('#FFC63B','#F0503F','#FFF6E3','#4BA052')),'76_abajo_pollera_volados':prenda(MI,F('#FFF6E3')+'<path d="M100 822q24 26 48 0t48 0t48 0t48 0t48 0t48 0t48 0t48 0t48 0V900H100Z" fill="#FF8FB8"/>',f'<path d="M172 822q22 24 44 0t44 0t44 0t44 0t44 0t44 0t28 0" stroke="{INK}" stroke-width="6" fill="none"/>'),
'77_abajo_pareo':prenda('M196 766H444L500 1000Q400 960 330 1006L300 980Q210 1006 140 980Z',hawai('#7B3FA0','#FF8FB8','#7FE0F5','#5A2D7A'),f'<path d="M400 770q30 40 -6 90t10 120" stroke="{INK}" stroke-width="6" fill="none"/><circle cx="408" cy="782" r="17" fill="#FFC63B" {S}/>'),
'80_calzado_alpargatas':zap('#F0503F','#E3C38A','<path d="M20 1070q14 14 40 14M-30 1119h130" stroke="#9A7434" stroke-width="4" fill="none" stroke-dasharray="7 7"/>'),'81_calzado_alpargatas_azules':zap('#2F6FD6','#E3C38A','<path d="M-30 1119h130" stroke="#9A7434" stroke-width="4" fill="none" stroke-dasharray="7 7"/>'),
'82_calzado_gomones':zap('#54B86A','#54B86A',''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="5" fill="#246340"/>' for x,y in((40,1090),(60,1094),(80,1100),(46,1104),(68,1108)))),'83_calzado_patas_rana':rana,
'90_acc_sombrero_paja':paja,'91_acc_gorrito_fiesta':cono,'92_acc_tiara_2027':tiara(),'93_acc_lentes_2027':lentes(),'94_acc_vincha_estrellas':ant,'95_acc_corona_flores':flores,'96_acc_gorra_2027':gorra,'97_acc_collar_flores':lei}
for k,c in PIEL.items(): SUEL['84_calzado_ojotas_p'+k]=ojota(c,'#3FA9E0'); SUEL['85_calzado_ojotas_rosa_p'+k]=ojota(c,'#FF6FA5')
def main():
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':640,'height':1280})
    def ren(d,w=True):
        g.set_content(f'<style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="640" height="1280" viewBox="0 0 640 1280">{WOB}<g {"filter=\'url(#w)\'" if w else ""}>{d}</g></svg>'); return Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
    for n,(m,d) in ARR.items():
        t=np.array(Image.open(K+m+'.png').convert('RGBA')).astype(int); pat=np.array(ren(d,False)).astype(int)
        rgb=t[...,:3]; osc=(rgb.max(2)<70)&(t[...,3]>40)
        if m!=TB: osc[505:700,235:405]=False     # borrar el numero del molde
        o=pat.copy(); o[...,3]=t[...,3]; o[osc,:3]=(26,20,16)
        Image.fromarray(o.astype('uint8')).save(f'capas/{n}.png',optimize=True)
    for n,d in SUEL.items(): ren(d).save(f'capas/{n}.png',optimize=True)
  from PIL import ImageDraw
  base=Image.new('RGBA',(640,1280))
  for n in('02_base_abajo_piel1','01_base_arriba_piel1'): base.alpha_composite(Image.open(K+n+'.png').convert('RGBA'))
  ns=[*ARR,*[n for n in SUEL if not n.endswith(('p2','p3'))]]; C=10; W,H=170,340; k=Image.new('RGB',(W*C,(H+14)*-(-len(ns)//C)),(120,150,160)); D=ImageDraw.Draw(k)
  for i,n in enumerate(ns):
    m=base.copy(); 
    if '_acc_' in n and 'collar' not in n: ImageDraw.Draw(m).ellipse((205,130,435,372),fill='#E8B48C',outline='#1a1410',width=6); ImageDraw.Draw(m).ellipse((268,222,284,238),fill='#000'); ImageDraw.Draw(m).ellipse((356,222,372,238),fill='#000')
    m.alpha_composite(Image.open(f'capas/{n}.png')); m=m.resize((W,H)); k.paste(m,(i%C*W,i//C*(H+14)),m); D.text((i%C*W+2,i//C*(H+14)+H),n[:26],fill=(0,0,0))
  k.save('ropa.jpg',quality=88)
main()
