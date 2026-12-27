import re,json,os,shutil,sys
X='/home/claude/xrismas/'; D=X+'2027/'; os.makedirs(D+'img',exist_ok=True); os.makedirs(D+'capas',exist_ok=True)
BUILD=sys.argv[1] if len(sys.argv)>1 else 'n20261228-0000'
s=open(X+'index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def corte(a,b,new=''):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
J=lambda o:json.dumps(o,ensure_ascii=False)
# ---- identidad
R('<title>Xrismas Party</title>','<title>¡Feliz 2027!</title>')
s=s.replace('"xrismas-','"n27-').replace('sb.channel("n27-','sb.channel("n27-'); R('  sb.channel("xrismas")\n','  (window.canal27 = sb.channel("n27"))\n    .on("broadcast", { event: "palabra" }, p => window.palabraCel && window.palabraCel(p.payload))\n    .on("broadcast", { event: "vista" }, p => window.palabraVista && window.palabraVista(p.payload))\n')
s=s.replace('<h1 class="cartel"><span>Xrismas Party</span><i class="nieveTop" aria-hidden="true"></i></h1>','<h1 class="cartel"><span>¡Feliz 2027!</span></h1>')
R('<h1 class="cartel"><span>Fotos</span><i class="nieveTop" aria-hidden="true"></i></h1>','<h1 class="cartel"><span>Fotos</span></h1>')
R('CFG.clave || "XMAS2026"','CFG.clave || "FELIZ2027"')
corte('{ const q = new URLSearchParams(location.search).get("modo");','const ARBOL','const FAMILIA = true;   // version familia; la de adultos va aparte\n'); corte('const ARBOL','\n')
R('(FAMILIA ? "?modo=familia" : "?modo=adultos") + ','')
corte('    <div class="modo" role="group"','\n'); corte('document.querySelectorAll(".modo button")','const joinUrl')
R('<a href="./">🏠 Portada</a><a href="#sala">🎄 Sala</a>','<a href="./">🏠 Portada</a><a href="#sala">🎆 Sala</a>'); R('<a href="#torneo">🏆 Torneo</a>','<a href="#torneo">🏆 Juegos en equipos</a>')
corte('  <button class="btn big" id="irFotos"','\n'); corte('$("irFotos").onclick','\n')
# ---- sin Touch ni torneo
i=s.index('<!-- ===== JUEGOS DE TOUCH'); s=s[:i]+'<script src="torneo.js?v=2"></script>\n</body>\n</html>\n'
R('<button class="btn main big" id="start" type="button" disabled>¡Empezar el juego!</button>','<button class="btn main big" id="start" type="button" disabled>¡Empezar el juego!</button>\n      <button class="btn" type="button" style="width:100%;margin-top:14px" onclick="location.hash=\'#torneo\'">🏆 Juegos en equipos</button>')
# ---- ropa
arr=[["60_arriba_remera_2027","Remera 2027"],["61_arriba_hawaiana_rosa","Camisa hawaiana rosa"],["62_arriba_hawaiana_mar","Camisa hawaiana azul"],["64_arriba_remera_mendoza","Remera Mendoza"],["63_arriba_remera_fuegos","Remera de fuegos"],["65_arriba_lino_blanco","Camisa de lino"],["66_arriba_musculosa_uvas","Musculosa de uvas"],["67_arriba_musculosa_verano","Musculosa sol"],["68_arriba_musculosa_flores","Musculosa de flores"],["69_arriba_malla_rayas","Malla a rayas"],["6a_arriba_top_celeste","Top a rayas"],["1e_arriba_top_brillos","Top de brillos"],["1d_arriba_traje_moño","Traje con moño"],["10_arriba_remera_rayas","Remera a rayas"],["1l_arriba_camiseta_argentina","Camiseta Argentina"],["1m_arriba_camiseta_boca","Camiseta de Boca"],["1n_arriba_camiseta_river","Camiseta de River"],["1o_arriba_camiseta_barca","Camiseta del Barça"],["1p_arriba_camiseta_madrid","Camiseta del Madrid"],["1q_arriba_musculosa_lakers","Musculosa amarilla 23"],["1r_arriba_musculosa_bulls","Musculosa roja 23"]]
aba=[["70_abajo_malla_flores","Malla de flores"],["71_abajo_malla_rayas","Malla a rayas"],["72_abajo_malla_uvas","Malla de uvas"],["73_abajo_bermuda_beige","Bermuda"],["74_abajo_short_jean","Short de jean"],["75_abajo_pollera_flores","Pollera de flores"],["76_abajo_pollera_volados","Pollera con volados"],["77_abajo_pareo","Pareo"],["22_abajo_pollera_jean","Pollera de jean"],["20_abajo_jean_doblado","Jean doblado"],["2c_abajo_jean_baggy","Jean ancho"]]
cal=[["84_calzado_ojotas_p#","Ojotas celestes"],["85_calzado_ojotas_rosa_p#","Ojotas rosas"],["80_calzado_alpargatas","Alpargatas rojas"],["81_calzado_alpargatas_azules","Alpargatas azules"],["82_calzado_gomones","Gomones"],["83_calzado_patas_rana","Patas de rana"],["30_calzado_zapatillas","Zapatillas"],["37_calzado_zapatillas_blancas","Zapatillas blancas"]]
acc=[[None,"Ninguno"],["91_acc_gorrito_fiesta","Gorrito de fiesta"],["92_acc_tiara_2027","Vincha 2027"],["93_acc_lentes_2027","Lentes 2027"],["90_acc_sombrero_paja","Sombrero de paja"],["94_acc_vincha_estrellas","Vincha de estrellas"],["95_acc_corona_flores","Corona de flores"],["97_acc_collar_flores","Collar de flores"],["96_acc_gorra_2027","Gorra 2027"],["48_acc_boina","Boina"],["49_acc_piluso","Piluso"],["56_acc_corona","Corona"],["47_acc_vaquero","Sombrero vaquero"],["57_acc_gorra_atras","Gorra para atrás"],["58_acc_cadena_oro","Cadena de oro"]]
for k,n,l in (('arriba','Arriba',arr),('abajo','Abajo',aba),('calzado','Calzado',cal),('acc','Accesorio',acc)):
    s,c=re.subn(r'  %s:\{name:"%s", items:\[\[.*?\]\]\}'%(k,n),lambda m:'  %s:{name:"%s", items:%s}'%(k,n,J(l)),s,count=1); assert c==1,k
    for f,_ in l:
        if f:
            for g in ([f.replace('#',q) for q in '1234'] if '#' in f else [f]): assert os.path.exists(('capas/' if g[0] in '6789' else X+'capas/')+g+'.png'),g
R('const LAYER = {','// las capas nuevas (6 a 9) viven aca; las del juego original, en la carpeta de arriba. "#" = tono de piel\nconst CAPA = (n, piel) => ("6789".includes(n[0]) ? "capas/" : "../capas/") + n.replace("#", piel || "1") + ".png?v=4";\nconst CUELLO = ["97_acc_collar_flores", "58_acc_cadena_oro"];\nconst LAYER = {')
R('i.src = `capas/${n}.png?v=3`;','i.src = CAPA(n, pk);'); R('img.src = `capas/${it[0]}.png?v=3`;','img.src = CAPA(it[0], skin);')
R('`capas/01_base_arriba_piel${skin}.png`','`../capas/01_base_arriba_piel${skin}.png`'); R('`capas/02_base_abajo_piel${skin}.png`','`../capas/02_base_abajo_piel${skin}.png`')
R('(a.acc === "40_acc_bufanda" || a.acc === "58_acc_cadena_oro")','CUELLO.includes(a.acc)'); R('a.acc !== "40_acc_bufanda" && a.acc !== "58_acc_cadena_oro"','!CUELLO.includes(a.acc)'); R('(it[0] === "40_acc_bufanda" || it[0] === "58_acc_cadena_oro")','CUELLO.includes(it[0])')
R('const sel = { pelo:0, arriba:0, abajo:0, calzado:0, acc:2 };','const sel = { pelo:0, arriba:0, abajo:0, calzado:0, acc:1 };')
# ---- pruebas
P=["🎙️ Hacé la cuenta regresiva del 10 al 0 con voz de locutor de tele. ¡Todos gritan «feliz año»!",
"🥂 Brindo por…: decí por qué brindás este 2027 ¡y todos chocan los vasos!",
"😴 Encontrá al señor que se quedó dormido. ¡Tenés 10 segundos!",
"⛰️ Trivia de Mendoza y Argentina","🐶 Encontrá al perro que robó el chorizo. ¡Tenés 10 segundos!","💦 Encontrá al chico que se cae a la pileta. ¡Tenés 10 segundos!","👑 Encontrá a la nena con el 2027 en la cabeza. ¡Tenés 10 segundos!",
"🍽️ Mozo por un ratito: servile algo rico a quien vaya ganando.","🎬 Adiviná las pelis con emojis: decí todas las que reconozcas.","🧠 Trivia de Año Nuevo","🧠 Trivia de Año Nuevo",
"💃 ¡Coreografía! Inventá un paso de baile y todos lo copian. ¡Tenés 10 segundos!",
"🌬️ ¡Llegó el viento Zonda! Qué calor… te derretís y perdés el próximo turno.",
"🥩 ¡Está listo el asado! Volvés 2 casillas a buscar tu choripán, o traé algo para picar para todos.",
"😂 Decí rápido tres veces «tres tristes tigres tragaban trigo en un trigal» sin reírte. Si te reís, ¡todos te aplauden igual!",
"💤 ¡Siesta mendocina! Todo va muuuy leeento… perdés el próximo turno.",
"🎆 ¡Te subiste a una cañita voladora! Avanzás 3 casillas volando."]
TM=[["¿Cuál es la montaña más alta de América y está en Mendoza?","El Aconcagua"],["¿Qué uva es la más famosa de Mendoza?","El Malbec"],["¿Cómo se llama el viento caliente y seco que baja de los Andes?","El Zonda"],["¿Cómo se llama la gran fiesta de Mendoza que celebra la cosecha de la uva?","La Fiesta Nacional de la Vendimia"],["¿Con qué país limita Mendoza al oeste?","Chile"],["¿Cómo se llaman los canales de riego que corren al lado de las veredas en Mendoza?","Acequias"],["¿Qué general preparó en Mendoza el Ejército de los Andes?","José de San Martín"],["¿Qué cerro mendocino tiene un monumento al Ejército de los Andes en la cima?","El Cerro de la Gloria"],["¿Qué ave enorme vuela sobre la cordillera de los Andes?","El cóndor"],["¿En qué año ganó Argentina su tercer Mundial de fútbol?","2022"],["¿Cómo se llama la cueva-puente natural de Mendoza, de color amarillo y naranja?","Puente del Inca"],["¿De qué animal se saca la leche del dulce de leche más común?","De la vaca"],["¿Quién escribió y dibujó a Mafalda, y nació en Mendoza?","Quino"],["¿Qué ciudad del sur de Mendoza está cerca del Cañón del Atuel?","San Rafael"],["¿Cuántas provincias tiene Argentina?","23 (más la Ciudad de Buenos Aires)"]]
TA=[["¿Cuántas uvas se comen a la medianoche en España?","12, una por cada campanada"],["¿Cuántos segundos tiene un minuto?","60"],["¿Cuántos días va a tener el 2027?","365: no es bisiesto"],["¿En qué país baja una bola gigante en Times Square para recibir el año?","Estados Unidos"],["¿Qué país inventó los fuegos artificiales?","China"],["¿Qué se come a la medianoche en Italia para atraer la plata?","Lentejas"],["Si acá es verano en Año Nuevo, ¿qué estación es en España?","Invierno"],["¿Cuál es la fruta seca más típica del pan dulce, además de las nueces?","Las pasas de uva"],["¿Qué día de la semana cae el 1 de enero de 2027?","Viernes"],["¿Cuál va a ser el próximo año bisiesto?","2028"],["¿Cómo se dice «feliz año nuevo» en inglés?","Happy New Year"],["¿Cuántos meses tienen 31 días?","Siete"],["¿Qué mes tiene menos días?","Febrero"],["¿Cuántas horas faltan para que termine el año si son las 8 de la noche del 31?","Cuatro"],["¿Cómo se dice «feliz año nuevo» en portugués?","Feliz ano novo"],["¿Con qué bebida con burbujas hecha de manzana se brinda mucho en Argentina?","Sidra"],["¿Qué color de ropa interior se regala para Año Nuevo en Argentina, según la tradición navideña?","Rosa"]]
EM=[["🦁👑","El rey león"],["🐠🔍","Buscando a Nemo"],["👻🚫","Los cazafantasmas"],["🧸🤠🚀","Toy Story"],["🐀👨‍🍳","Ratatouille"],["🏠🎈🎈👴","Up"],["🕷️🧑","El Hombre Araña"],["🦖🏝️","Jurassic Park"],["👧🏽🌊🐔","Moana"],["🚢🧊💔","Titanic"],["😀😢😡","Intensamente"],["🐼🥋","Kung Fu Panda"]]
for t in (TM,TA): assert len(t)%7 and len(t)
corte('const PRUEBAS = [','const C2 =','const PRUEBAS = '+J(P)+';\n')
corte('const C2 =','const TRIVIA_PELIS','const PRUEBA_IMG = { 2: "duerme", 4: "perro", 5: "cae", 6: "nena" };   // dos escenas que se alternan\nconst EMOJIS = '+J(EM)+';\n')
corte('const TRIVIA_PELIS','const myId','const TRIVIA_MZA = '+J(TM)+';\nconst TRIVIA = '+J(TA)+';\n')
corte('    else if (k === 8) {','    else if (k === 3 ||','    else if (k === 8) { await show("★ Prueba para " + nm, "🎬 ¿Qué pelis son? Mirá los emojis y decí los nombres en voz alta. ¡Tenés 25 segundos!", 3500); await emojis(seq); }\n')
s=re.sub(r'(else if \(k === 3 \|\| k === 9 \|\| k === 10\) \{)[^\n]*',r'\1',s,count=1)
R('k === 3 ? TRIVIA_PELIS : TRIVIA','k === 3 ? TRIVIA_MZA : TRIVIA'); R('"🎬 Pelis navideñas para "','"⛰️ Trivia mendocina para "')
R('else if (k >= 12 && k !== 14)','else if (k === 11) { await show("★ Prueba para " + nm, PRUEBAS[k], 3500); await reto("💃", PRUEBAS[k], 10); }\n    else if (k >= 12 && k !== 14)')
R('{ bajon: "🍪🥛🍰🍩🍫🍬🧁", lento: "💤😴🌙", bueno: "🌈✨🦄⭐💫🎁" }','{ bajon: "🥩🌭🥖🍖🍅🥗🔥", lento: "💤😴🌞", bueno: "🎆✨🎇⭐💫🎉" }')
R('async function pelis(src, txt, seg, extra){','''async function emojis(seq){
  const w = document.createElement("div"); w.className = "wally"; const L = [0, 1, 2, 3, 4, 5].map(i => EMOJIS[(seq * 5 + i) % EMOJIS.length]);
  w.innerHTML = `<div class="emog">${L.map(() => "<div><b></b><span>?</span></div>").join("")}</div><b class="wt"></b><p>🎬 ¿Qué pelis son? ¡Decilas en voz alta!</p>`;
  [...w.querySelectorAll(".emog > div")].forEach((d, i) => { d.querySelector("b").textContent = L[i][0]; });
  $("track").appendChild(w); const wt = w.querySelector(".wt");
  for (let i = 25; i > 0; i--) { wt.textContent = i; await wait(1000); }
  wt.textContent = "✅"; [...w.querySelectorAll(".emog span")].forEach((d, i) => { d.textContent = L[i][1]; d.classList.add("si"); });
  await wait(8000); w.remove();
}
async function reto(ico, txt, seg){
  const w = document.createElement("div"); w.className = "wally"; w.innerHTML = `<b class="retoi"></b><b class="wt"></b><p></p>`;
  w.querySelector(".retoi").textContent = ico; w.querySelector("p").textContent = txt; $("track").appendChild(w); const wt = w.querySelector(".wt");
  for (let i = seg; i > 0; i--) { wt.textContent = i; await wait(1000); }
  wt.textContent = "👏"; await wait(2000); w.remove();
}
async function pelis(src, txt, seg, extra){''')
R('await wally(PRUEBA_IMG[k], PRUEBAS[k], PRUEBA_REF[k]);','{ const e = seq % 2 ? "2" : ""; await wally(`img/busca${e}.webp?v=1`, PRUEBAS[k], `img/ref${e}-${PRUEBA_IMG[k]}.webp?v=1`); }')
# ---- textos del tablero
R('campana: "una estrella", estrella: "una estrella", galleta: "una estrella"','campana: "un deseo", estrella: "un deseo", galleta: "un deseo"')
R('`¡Calabozo! Bajás de la ${m.mid} a la ${m.to}.`','`¡Tobogán! Bajás de la ${m.mid} a la ${m.to}.`'); R('"¡Al calabozo!", `${nm} baja de la','"🛝 ¡Tobogán!", `${nm} se desliza de la')
R('"☃️ Muñeco de nieve: te quedás congelado y perdés el próximo turno."','"💦 ¡A la pileta! Perdés el próximo turno mientras te secás."')
R('"☃️ ¡Muñeco de nieve!", `${nm} se queda congelado y pierde el próximo turno.`','"💦 ¡Chapuzón!", `${nm} se tiró a la pileta y pierde el próximo turno mientras se seca.`')
R('"☃️ Turno perdido", `${ns} sigue congelado y pierde este turno.`','"⏳ Turno perdido", `${ns} descansa este turno.`')
R('`💚 El Grinch te robó ${OBJ_ICON[m.lost]} ${OBJ_NAME[m.lost]}. ¡Tenés que volver a buscarla!` : "💚 El Grinch quiso robarte, pero no tenías estrellas."','`🦟 ¡Te picó el mosquito y te robó un deseo! Tenés que volver a buscarlo.` : "🦟 El mosquito quiso robarte, pero no tenías deseos."')
R('"💚 ¡El Grinch!"','"🦟 ¡El mosquito!"'); s,c=re.subn(r'm\.lost \? `Le robó [^`]*` : `Quiso robarle[^`]*`','m.lost ? `Picó a ${nm} y le robó un deseo. ¡A buscarlo de nuevo!` : `Picó a ${nm}, pero no tenía deseos para robarle.`',s); assert c==1
R('"⭐ Ya tenías esta estrella", `${nm} cayó en la ${m.to}, pero esa estrella ya era suya.`','"⭐ Ya tenías este deseo", `${nm} cayó en la ${m.to}, pero ese deseo ya era suyo.`')
R('"¡Estrella conseguida!"','"¡Deseo conseguido!"'); R('"¡Te faltan estrellas!"','"¡Te faltan deseos!"')
s,c=re.subn(r'`\$\{nm\} llegó a la meta sin \$\{falta\}[^`]*`','`${nm} llegó al 2027 sin ${falta}. Vuelve a buscar lo que le falta.`',s); assert c==1
R('Llegaste a la meta pero te faltan estrellas: volvés a buscar la que te falta.','Llegaste al 2027 pero te faltan deseos: volvés a buscar el que te falta.')
R('¡Llegaste a la meta con las 3 estrellas y ganaste!','¡Llegaste al 2027 con tus 3 deseos y ganaste!')
R('"Juntó las 3 estrellas y llegó a la meta. ¡Campeón o campeona de la Xrismas Party!"','"Llegó al 2027 con sus 3 deseos. ¡Que se cumplan todos! 🎆"')
R('tiene más estrellas (o va más adelante)','tiene más deseos (o va más adelante)'); R('" · Estrellas "','" · Deseos "'); R('" de 3 estrellas"','" de 3 deseos"'); R('Te pasaste de la meta y rebotaste. ','Te pasaste del 2027 y rebotaste. ')
corte('        <div class="rc gold">','      </div>\n      <div class="lobby-grid"','''        <div class="rc gold"><b>⭐⭐⭐</b><span>Juntá 3 deseos</span><small>6 · 14 · 21</small></div>
        <div class="rc"><b>🎆</b><span>Llegá al 2027</span><small>si te pasás, igual llegás</small></div>
        <div class="rc"><b>🪜</b><span>Escalera</span><small>¡subís!</small></div>
        <div class="rc"><b>🛝</b><span>Tobogán</span><small>¡bajás!</small></div>
        <div class="rc ice"><b>💦</b><span>Pileta · 10</span><small>perdés un turno mientras te secás</small></div>
        <div class="rc grinch"><b>🦟</b><span>Mosquito · 25</span><small>te pica y te roba un deseo</small></div>
        <div class="rc"><b>🎁</b><span>Sorpresa</span><small>te toca una prueba</small></div>
''')
# ---- tablero nuevo
piezas=json.load(open('piezas.json'))
i=s.index('  /* tablero en capas: fondo, árboles animados'); j=s.index('  const P = [[9,859]'); k=s.index('\n',s.index('  CELLPOS = {',j))
fin=s.index('const TOK = {};')
nuevo='''  /* fondo fijo + piezas recortadas que se mueven solo con transform/opacity (fluido en la tele) */
  const cap = $("tcapas"), im = (src, c, x, y, w, h, d) => { const e = new Image(); e.alt = ""; e.className = c; e.src = src; e.style.cssText = `left:${x}%;top:${y}%;width:${w}%;height:${h}%` + (d ? ";animation-delay:" + d : ""); cap.appendChild(e); };
  im("img/tablero.webp?v=1", "tbase", 0, 0, 100, 100);
  PIEZAS.forEach(([k, f, x, y, w, h, d]) => im("img/" + f + "?v=1", "mv " + k, x, y, w, h, d));
'''
esp='''
  /* sorpresas: regalito sobre los casilleros con prueba */
  TESTS.forEach((n, i) => { const { x, y } = CELLPOS[n]; el("circle", { cx: x, cy: y, r: 56, class: "giftGlow", style: `animation-delay:${-i * .37}s` }); });
  TESTS.forEach((n, i) => { const { x, y } = CELLPOS[n], o = el("g", { transform: `translate(${x + 40} ${y - 40})` }), g = el("g", { class: "gift", style: `animation-delay:${-i * .37}s` }, o);
    el("circle", { r: 24, fill: "#FFF6E3", stroke: INK, "stroke-width": 4 }, g); el("rect", { x: -12, y: -6, width: 24, height: 18, fill: "#7B3FA0", stroke: INK, "stroke-width": 3 }, g);
    el("rect", { x: -14, y: -12, width: 28, height: 7, fill: "#7B3FA0", stroke: INK, "stroke-width": 3 }, g); el("path", { d: "M0 -12 V12", stroke: "#FFC63B", "stroke-width": 4 }, g); });
}
'''
s=s[:i]+nuevo+s[j:k]+esp+s[fin:]
R('let CELLPOS = null,','const PIEZAS = '+J(piezas)+';\nlet CELLPOS = null,'); s=s.replace('const NS = "http://www.w3.org/2000/svg", INK = "#1E1E1E";','const NS = "http://www.w3.org/2000/svg", INK = "#2B2420";')
s,c=re.subn(r'const ROAD = "[^"]*";\n','',s); assert c==1
R('    <svg id="tsvg" viewBox="-320 -211 1920 1202" aria-hidden="true"></svg>\n    <canvas class="snowcv" id="snow" aria-hidden="true"></canvas>','    <div id="tcapas" aria-hidden="true"></div>\n    <svg id="tsvg" viewBox="-320 -211 1920 1202" aria-hidden="true"></svg>')
# ---- fondos: chispas en vez de nieve
corte('/* ---------- Nieve (canvas','/* ---------- Auto-actualización','''/* ---------- Chispas de fin de año en las otras pantallas ---------- */
(function(){
  const cv = $("snowbg"), cx = cv.getContext("2d"), COL = ["#FFC63B", "#FF8FB8", "#7FE0F5", "#FFF6E3"]; let W = 0, H = 0, F = [], on = false, last = 0;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const una = y => ({ x: Math.random() * W, y: y ?? Math.random() * H, r: 1.4 + Math.random() * 2.6, v: 12 + Math.random() * 26, s: Math.random() * 6.28, c: COL[Math.floor(Math.random() * 4)] });
  const size = () => { const d = Math.min(devicePixelRatio || 1, 1.5); W = innerWidth; H = innerHeight; cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0); F = Array.from({ length: Math.min(70, Math.round(W * H / 16000)) }, () => una()); };
  function tick(t){ if (!on) return; requestAnimationFrame(tick); if (t - last < 32) return; const dt = Math.min((t - last) / 1000, .06); last = t; cx.clearRect(0, 0, W, H);
    for (const f of F) { f.y -= f.v * dt; f.s += dt * 2; f.x += Math.sin(f.s) * .4; if (f.y < -4) Object.assign(f, una(H + 4)); cx.globalAlpha = .35 + .6 * Math.abs(Math.sin(f.s)); cx.fillStyle = f.c; cx.beginPath(); cx.arc(f.x, f.y, f.r, 0, 6.283); cx.fill(); } }
  function check(){ const want = view !== "tablero" && !document.hidden; cv.hidden = !want; if (want && !on) { on = true; if (!W) size(); last = 0; requestAnimationFrame(tick); } else if (!want) on = false; }
  addEventListener("resize", () => { if (on) size(); }); document.addEventListener("visibilitychange", check); addEventListener("hashchange", () => setTimeout(check, 50)); setInterval(check, 1000); check();
})();

''')
R('<div class="deco" id="deco" aria-hidden="true"></div><canvas','<canvas'); R('<div class="snow" aria-hidden="true"></div>\n','')
s,c=re.subn(r'const BUILD = "b2[^"]*"','const BUILD = "%s"'%BUILD,s); assert c==1
# ---- sala propia en la base (tablas y funciones terminadas en 27)
s=s.replace('sb.from("avatares")','sb.from("avatares27")').replace('sb.from("partida")','sb.from("partida27")').replace('table: "avatares"','table: "avatares27"').replace('table: "partida"','table: "partida27"')
for f in ('tirar','empezar','borrar_jugador','vaciar_sala'): assert 'sb.rpc("%s"'%f in s; s=s.replace('sb.rpc("%s"'%f,'sb.rpc("%s27"'%f)
# ---- el celu baja solo nombres; las selfies completas, solo la pantalla grande
R('const faltan = data.map(r => r.id).filter(id => !avCache.has(id));','const cel = view === "crear" || view === "jugar", faltan = data.map(r => r.id).filter(id => !avCache.has(id) || (!cel && avCache.get(id).corto));')
R('for (let k = 0; k < faltan.length; k += 4) {','for (let k = 0; k < faltan.length; k += cel ? 40 : 4) {')
R('.select("id,datos").in("id", faltan.slice(k, k + 4))','.select(cel ? "id,nombre:datos->>nombre" : "id,datos").in("id", faltan.slice(k, k + (cel ? 40 : 4)))')
R('{ ...(x.datos || {}), id: x.id }','cel ? { nombre: x.nombre, id: x.id, corto: true } : { ...(x.datos || {}), id: x.id }')
R('window.addEventListener("hashchange", route);','window.addEventListener("hashchange", route); window.addEventListener("hashchange", () => { if (view === "sala" || view === "tablero" || view === "torneo") loadPlayers(); });')
# ---- estilos
i=s.index('h1.cartel .nieveTop{'); j=s.index('@keyframes cartel{'); s=s[:i]+'h1.cartel::after{content:none}\n'+s[j:]
s=re.sub(r'@keyframes nieveTop\{[^\n]*\n','',s); s=s.replace('url("cartel.webp")','url("img/cartel271.webp")').replace('aspect-ratio:900/281','aspect-ratio:798/253')
s=re.sub(r'(?m)^#tsvg \.bnSnow\{[^\n]*\n','',s); i=s.index('/* Santa: ciclo'); j=s.index('/* Sala divertida */'); s=s[:i]+s[j:]
s=re.sub(r'body\{background:url\("fondo\.webp[^\n]*\n','body{background:url("img/fondo.webp?v=1") center top/cover no-repeat fixed #2F7A4C}\n',s); s=re.sub(r'html\.familia body\{[^\n]*\n','',s)
s=s.replace("torneo.css?v=1","torneo.css?v=2")
CSS='''
/* ===== Año Nuevo 2027 · verano en Mendoza ===== */
:root{--bg:#2A2263;--panel:#FFF6E3;--frame:#F0503F;--gold:#FFC63B;--gold-dk:#D99A1E;--snow:#4F9F5B}
.lights{filter:none;border-top-color:var(--ink);background:radial-gradient(circle at 10px 10px,#B98A1E 5px,transparent 6px) 0 0/60px 18px,radial-gradient(circle at 30px 10px,#B24D78 5px,transparent 6px) 0 0/60px 18px,radial-gradient(circle at 50px 10px,#3B93A8 5px,transparent 6px) 0 0/60px 18px}
.lights::before{background:radial-gradient(circle at 10px 10px,#FFE27A 6px,rgba(255,226,122,.35) 9px,transparent 11px) 0 0/60px 18px}
.lights::after{background:radial-gradient(circle at 30px 10px,#FF8FB8 6px,rgba(255,143,184,.35) 9px,transparent 11px) 0 0/60px 18px,radial-gradient(circle at 50px 10px,#7FE0F5 6px,rgba(127,224,245,.35) 9px,transparent 11px) 0 0/60px 18px}
.stage,.pl{background:linear-gradient(#1C1B52,#6B4097 58%,#F58C7E 76%,#4F9F5B 76.5%,#2F7A4C)}
.pedestal{background:radial-gradient(ellipse at 50% 35%,#FFF6E3 0,#FBE3B8 60%,#E3C38A 100%);box-shadow:0 7px 0 #B98F52}
.pl b{color:#fff;text-shadow:0 2px 0 var(--ink)}
.boardwrap{background:#15184A}
#tcapas,#tcapas img{position:absolute}#tcapas{inset:0;overflow:hidden}#tcapas img{display:block;max-width:none}
#tcapas .mv{will-change:transform;backface-visibility:hidden}
#tsvg{position:absolute;inset:0;width:100%;height:100%}
.mv.fg{animation:fg 5.2s ease-out infinite}@keyframes fg{0%{transform:scale(.05);opacity:0}8%{opacity:1}38%{transform:scale(1);opacity:1}62%{transform:scale(1.07);opacity:.85}78%,100%{transform:scale(1.12) translateY(3%);opacity:0}}
.mv.bl{animation:bl 2.4s ease-in-out infinite}@keyframes bl{50%{opacity:.15}}
.mv.cond{animation:cond 34s linear infinite}@keyframes cond{0%{transform:translate(-590%,30%)}25%{transform:translate(-375%,-8%)}50%{transform:translate(-160%,35%)}75%{transform:translate(55%,0)}100%{transform:translate(260%,22%)}}
.mv.flota{animation:flota 4.6s ease-in-out infinite}@keyframes flota{0%,100%{transform:translate(0,0) rotate(-2.5deg)}50%{transform:translate(8%,-6%) rotate(3deg)}}
.mv.mq{animation:mq 2.8s ease-in-out infinite}@keyframes mq{0%,100%{transform:translate(0,0)}20%{transform:translate(8%,-9%) rotate(7deg)}45%{transform:translate(-6%,-4%) rotate(-6deg)}70%{transform:translate(5%,5%) rotate(4deg)}}
.mv.humo{animation:humo 3.4s ease-in-out infinite}@keyframes humo{0%{transform:translateY(24%);opacity:0}35%{opacity:.8}100%{transform:translateY(-52%) scaleX(1.25);opacity:0}}
.mv.cabeza{transform-origin:45% 100%;animation:cab 6s ease-in-out infinite}@keyframes cab{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(5deg)}}
.mv.brindis{transform-origin:10% 90%;animation:bri 7s ease-in-out infinite}@keyframes bri{0%,58%,100%{transform:rotate(0)}68%,82%{transform:rotate(-9deg) translateY(-3%)}75%{transform:rotate(-4deg)}}
.mv.meta{animation:meta 2.6s ease-in-out infinite}@keyframes meta{50%{transform:scale(1.07) rotate(3deg)}}
.mv.deseo{animation:des 3.2s ease-in-out infinite}@keyframes des{50%{transform:scale(1.09)}}
.mv.cartel27{transform-origin:50% 0;animation:car 6.5s ease-in-out infinite}@keyframes car{0%,100%{transform:rotate(-.7deg)}50%{transform:rotate(.7deg)}}
@media (prefers-reduced-motion:reduce){.mv{animation:none!important}}
.emog{display:grid;grid-template-columns:repeat(3,1fr);gap:1.4vw;width:88%}.emog>div{background:#fff;border:.3vw solid var(--ink);border-radius:1.2vw;box-shadow:0 .5vw 0 var(--ink);padding:1.2vw .6vw;text-align:center}
.emog b{display:block;font-size:5.4vw;line-height:1.15;white-space:nowrap}.emog span{font:900 1.9vw Poppins,sans-serif;color:#CFC3AC}.emog span.si{color:var(--frame)}
.retoi{font-size:18vw;line-height:1.1;animation:bub 1s ease-in-out infinite}
#tsvg .giftGlow{fill:none!important;stroke:#FFF3A8;stroke-width:7}
.track.fx-bueno{animation:none!important;filter:none!important}
.hint{font-weight:500}
.gate{background:url("img/fondo.webp?v=1") center/cover no-repeat #2A2263!important}
.boardwrap{overflow:hidden}
.boardwrap::before,.boardwrap::after{content:"";position:absolute;top:50%;width:min(100vw,159.73vh);aspect-ratio:1920/1202;background:url("img/tablero.webp?v=1") center/100% 100%;transform:translateY(-50%) scaleX(-1)}
.boardwrap::before{right:calc(50% + min(50vw,79.865vh) - 1px)}.boardwrap::after{left:calc(50% + min(50vw,79.865vh) - 1px);transform:translateY(-50%)}
.track{z-index:1}
#gate h1.cartel{width:min(84%,400px)}
@media (max-width:700px){body{background-attachment:scroll}}
</style>
'''
i=s.index('</style>'); s=s[:i]+CSS.lstrip('\n')+s[i+len('</style>\n'):]
s=s.replace('/* Título: el cartel XMAS PARTY del tablero, colgando y con nieve encima */','/* Titulo: el cartel del tablero */').replace(',h1.cartel .nieveTop{animation:none}','{animation:none}').replace('nieve crema, madera','madera')
s=s.replace('repeating-linear-gradient(45deg,var(--frame) 0 14px,var(--white) 14px 28px)','repeating-linear-gradient(45deg,#FFC63B 0 14px,#74C7EF 14px 28px)')
open(D+'index.html','w',encoding='utf-8').write(s)
c=open(X+'config.js',encoding='utf-8').read().replace('CONFIGURACIÓN DE XRISMAS PARTY','CONFIGURACIÓN DE FELIZ 2027').replace('XMAS2026','FELIZ2027'); open(D+'config.js','w',encoding='utf-8').write(c)
for f in os.listdir('img'): shutil.copy('img/'+f,D+'img/'+f)
for f in os.listdir('capas'): shutil.copy('capas/'+f,D+'capas/'+f)
malas=[w for w in ('Xmas','XMAS','navide','Navide','Navidad','Santa','Papá Noel','Grinch','reno','nieve','Nieve','❄','🎄','🎅','☃','copo') if w in s]
print('quedan:',malas); [print(w,[s[max(0,m.start()-40):m.start()+40].replace('\n',' ') for m in re.finditer(w,s)][:4]) for w in malas]
