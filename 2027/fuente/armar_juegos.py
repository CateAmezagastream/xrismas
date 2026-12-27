import re
X='/home/claude/xrismas/'; s=open(X+'juegos.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def corte(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
R('Juegos de Xmas Party · Jugá con tu mano','Juegos de Año Nuevo 2027 · Jugá con tu mano'); R('content="Juegos de Xmas Party 🎄"','content="Juegos de Año Nuevo 2027 🎆"')
s=s.replace('Atrapá estrellas y repasá dibujos navideños','Atrapá deseos y repasá dibujos de Año Nuevo'); R('/xrismas/cartel.webp','/xrismas/2027/img/cartel271.webp'); R('content="#1E4A36"','content="#2A2263"')
R('src="cartel.webp" alt="Xmas Party" width="900" height="281"','src="img/cartel271.webp?v=1" alt="¡Feliz 2027!" width="798" height="253"')
s=s.replace('Fredoka:wght@500;600;700&family=DM+Sans:wght@500;700','Poppins:wght@500;600;700;800;900').replace('"Fredoka","Trebuchet MS"','"Poppins","Trebuchet MS"').replace('"DM Sans",system-ui','"Poppins",system-ui')
R('--bg:#1E4A36; --bg-dk:#0F2E20; --panel:#FFF6E6; --frame:#C8102E; --frame-dk:#8E0B21;','--bg:#2A2263; --bg-dk:#15184A; --panel:#FFF6E3; --frame:#F0503F; --frame-dk:#2B2420;'); R('--ink:#1F3B2C; --gold:#F2C14E;','--ink:#2B2420; --gold:#FFC63B;')
R('html{background:#0F2E20}','html{background:#15184A}'); R('radial-gradient(120% 90% at 50% 0%,#2A5E46 0%,var(--bg) 45%,var(--bg-dk) 100%) fixed','url("img/fondo.webp?v=1") center top/cover no-repeat fixed #2F7A4C')
s=s.replace('rgba(15,46,32','rgba(21,24,74').replace('#D6EBDD','#FFF6E3').replace('#A9C9B6','#FFF6E3').replace('rgba(31,59,44','rgba(43,36,32')
R('const C = { ink: "#1F3B2C", panel: "#FFF6E6", frame: "#C8102E", gold: "#F2C14E"','const C = { ink: "#2B2420", panel: "#FFF6E3", frame: "#F0503F", gold: "#FFC63B"'); R('"#2A5E46"); g.addColorStop(.5, "#1E4A36"); g.addColorStop(1, "#0F2E20")','"#6B4097"); g.addColorStop(.5, "#2A2263"); g.addColorStop(1, "#15184A")')
s=s.replace('font-weight:700;color:var(--frame);font-size:1.7rem','font-weight:900;color:var(--frame);font-size:1.6rem')
# juego 1: deseos, uvas y mosquitos
corte('      <h2>Atrapá estrellas</h2>','      <div class="seg"','''      <h2>Atrapá los deseos</h2>
      <ul>
        <li><span>⭐</span><span>Pellizcá los deseos antes de que se escapen: <b>+10</b>. Varios seguidos hacen <b>combo</b>.</span></li>
        <li><span>🍇</span><span>Las uvas de la suerte valen <b>doble</b>.</span></li>
        <li><span>🦟</span><span>¡No toques al mosquito! Te saca <b>15</b>. Cada deseo que se escapa: <b>−5</b>.</span></li>
      </ul>
''')
R('titulo: "⭐ Atrapá estrellas"','titulo: "⭐ Atrapá los deseos"'); s=s.replace('"⭐ Atrapá estrellas" :','"⭐ Atrapá los deseos" :').replace('"Atrapá estrellas" :','"Atrapá los deseos" :')
R('ang: Math.random() * 6, fuera: 0 });','ang: Math.random() * 6, fuera: 0, k: ((x) => x < .16 ? "mosco" : x < .34 ? "uva" : "deseo")(Math.random()) });')
R('      if (mejor) {\n','''      if (mejor && mejor.k === "mosco") {
        p.pts -= 15; p.picaduras = (p.picaduras || 0) + 1; p.combo = 0; flotar(mejor.x, mejor.y, "🦟 −15", C.red); explotar(mejor.x, mejor.y, "#8D6BC0", 14); p.est.splice(p.est.indexOf(mejor), 1);
      } else if (mejor) {
''')
R('const gana = EST.PUNTOS * p.combo;','const gana = EST.PUNTOS * p.combo * (mejor.k === "uva" ? 2 : 1);')
R('explotar(mejor.x, mejor.y, C.gold, 18);','explotar(mejor.x, mejor.y, mejor.k === "uva" ? "#A45BD0" : C.gold, 18);')
R('          e.fuera = .001; p.pts -= EST.ESCAPE;','          if (e.k === "mosco") { p.est.splice(i, 1); continue; }\n          e.fuera = .001; p.pts -= EST.ESCAPE;')
R('      estrella(e.x, e.y, e.r, e.ang, e.fuera ? C.red : C.gold, e.fuera ? 1 - e.fuera / .6 : 1);','      const al = e.fuera ? 1 - e.fuera / .6 : 1;\n      if (e.k === "uva") uva(e.x, e.y, e.r, Math.sin(e.fase) * .25, al); else if (e.k === "mosco") mosquito(e.x + Math.sin(t / 60) * 3, e.y + Math.cos(t / 47) * 3, e.r, t); else estrella(e.x, e.y, e.r, e.ang, e.fuera ? C.red : C.gold, al);')
R('[["Estrellas atrapadas", p.atrapadas], ["Se escaparon",','[["Atrapaste", p.atrapadas], ["Picaduras de mosquito", p.picaduras ? `${p.picaduras} (−${p.picaduras * 15})` : "0"], ["Se escaparon",')
R('function estrella(x, y, r, ang, color, alfa){','''function uva(x, y, r, ang, alfa){
  ctx.save(); ctx.globalAlpha = alfa; ctx.translate(x, y); ctx.rotate(ang); ctx.lineWidth = Math.max(2.5, r * .07); ctx.strokeStyle = C.ink; const q = r * .27;
  ctx.beginPath(); ctx.moveTo(0, -r * .5); ctx.quadraticCurveTo(-r * .05, -r * .85, r * .15, -r); ctx.lineWidth = r * .1; ctx.stroke(); ctx.lineWidth = Math.max(2.5, r * .07);
  ctx.fillStyle = "#54B86A"; ctx.beginPath(); ctx.moveTo(r * .05, -r * .7); ctx.quadraticCurveTo(r * .3, -r * 1.1, r * .75, -r * .8); ctx.quadraticCurveTo(r * .5, -r * .45, r * .05, -r * .7); ctx.fill(); ctx.stroke();
  [4, 3, 2, 1].forEach((n, j) => { for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * q * 1.75, b = -r * .42 + j * q * 1.5; ctx.fillStyle = "#8E4DBB"; ctx.beginPath(); ctx.arc(a, b, q, 0, 6.283); ctx.fill(); ctx.stroke(); ctx.fillStyle = "rgba(255,255,255,.55)"; ctx.beginPath(); ctx.arc(a - q * .3, b - q * .3, q * .25, 0, 6.283); ctx.fill(); } });
  ctx.restore();
}
function mosquito(x, y, r, t){
  ctx.save(); ctx.translate(x, y); ctx.scale(r / 34, r / 34); ctx.lineWidth = 4; ctx.strokeStyle = C.ink; ctx.lineJoin = ctx.lineCap = "round"; const al = Math.sin(t / 25) * .25;
  for (const g of [-.35 + al, .35 - al]) { ctx.save(); ctx.translate(4, -8); ctx.rotate(g); ctx.fillStyle = "rgba(240,250,255,.92)"; ctx.beginPath(); ctx.ellipse(0, -20, 11, 21, 0, 0, 6.283); ctx.fill(); ctx.stroke(); ctx.restore(); }
  ctx.fillStyle = "#7A5AA8"; ctx.beginPath(); ctx.ellipse(24, 6, 25, 10, .25, 0, 6.283); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(20, -2); ctx.lineTo(18, 14); ctx.moveTo(32, 0); ctx.lineTo(30, 18); ctx.moveTo(-2, 16); ctx.lineTo(-8, 32); ctx.moveTo(8, 16); ctx.lineTo(8, 34); ctx.moveTo(18, 16); ctx.lineTo(26, 32); ctx.stroke();
  ctx.strokeStyle = C.frame; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-22, 6); ctx.lineTo(-46, 20); ctx.stroke(); ctx.strokeStyle = C.ink; ctx.lineWidth = 4;
  ctx.fillStyle = "#8D6BC0"; ctx.beginPath(); ctx.arc(-8, 0, 18, 0, 6.283); ctx.fill(); ctx.stroke();
  for (const ex of [-15, 0]) { ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(ex, -5, 7, 0, 6.283); ctx.fill(); ctx.lineWidth = 2.5; ctx.stroke(); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(ex - 1, -3, 3, 0, 6.283); ctx.fill(); }
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-23, -15); ctx.lineTo(-11, -10); ctx.moveTo(6, -16); ctx.lineTo(-4, -10); ctx.stroke(); ctx.restore();
}
function estrella(x, y, r, ang, color, alfa){''')
# juego 2: dibujos nuevos
R('repasá el dibujo navideño','repasá el dibujo de Año Nuevo'); R('FORMAS: [[3, 5], [0, 2], [1, 4]]','FORMAS: [[0, 1, 2], [3, 4, 5], [6, 7]]')
corte('const NOMBRES_FORMA = [','\n','const NOMBRES_FORMA = ["la montaña", "la copa", "la estrella", "el cohete", "el sol", "la botella", "las uvas", "el 2027"];')
corte('function lineas(n){','function muestras(','''function lineas(n){            // dibujos de Año Nuevo, en unidades -1..1 con y hacia arriba
  if (n === 0) return [[[-1, -.6], [-.45, .45], [-.15, -.02], [.3, .85], [1, -.6], [-1, -.6]]];
  if (n === 1) { const p = [[-.5, .9], [.5, .9]]; for (let k = 1; k <= 24; k++) { const a = Math.PI * k / 24; p.push([.5 * Math.cos(a), .9 - .9 * Math.sin(a)]); } return [p, [[0, 0], [0, -.8]], [[-.4, -.8], [.4, -.8]]]; }
  if (n === 2) { const p = []; for (let k = 0; k < 11; k++) { const a = (90 + 36 * k) * Math.PI / 180, r = k % 2 ? .42 : 1; p.push([r * Math.cos(a), r * Math.sin(a)]); } return [p]; }
  if (n === 3) return [[[0, 1], [.16, .82], [.27, .5], [.27, -.3], [.6, -.72], [.2, -.58], [-.2, -.58], [-.6, -.72], [-.27, -.3], [-.27, .5], [-.16, .82], [0, 1]], circulo(0, .28, .13, 28), [[-.14, -.66], [0, -1], [.14, -.66]]];
  if (n === 4) { const r = [circulo(0, 0, .45)]; for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; r.push([[.64 * Math.cos(a), .64 * Math.sin(a)], [.95 * Math.cos(a), .95 * Math.sin(a)]]); } return r; }
  if (n === 5) return [[[-.13, 1], [.13, 1], [.13, .52], [.33, .28], [.33, -.98], [-.33, -.98], [-.33, .28], [-.13, .52], [-.13, 1]], [[-.33, .02], [.33, .02]], [[-.33, -.55], [.33, -.55]]];
  if (n === 6) { const r = []; [4, 3, 2, 1].forEach((c, j) => { for (let i = 0; i < c; i++) r.push(circulo((i - (c - 1) / 2) * .4, .35 - j * .37, .19, 26)); }); r.push([[0, .54], [.02, .8], [.14, 1]]); return r; }
  const dos = [[-.17, .24], [-.12, .37], [0, .43], [.12, .37], [.17, .22], [.12, .04], [-.18, -.42], [.19, -.42]], cero = circulo(0, 0, 1, 40).map(([x, y]) => [x * .18, y * .43]), siete = [[-.18, .42], [.19, .42], [-.05, -.43]];
  return [dos, cero, dos, siete].map((l, i) => l.map(([x, y]) => [x * 1.12 + (i - 1.5) * .53, y * 1.35]));
}
''')
R('Juegos de Xmas Party para la web: Atrapá estrellas y Repasá la línea','Juegos de Año Nuevo 2027 para la web: Atrapá los deseos y Repasá la línea'); R('title: "Juegos de Xmas Party"','title: "Juegos de Año Nuevo 2027"'); R('con mi mano! 🎄 ¿Me ganás?','con mi mano! 🎆 ¿Me ganás?'); R('`xmas-web-record-','`n27-record-')
s=s.replace('<p class="legal">','<p class="legal"><a href="./#sala" style="color:var(--gold);font-weight:800">← Volver a la sala</a><br>',1).replace('.legal{','.menu h1,.menu .sub{text-shadow:0 3px 0 var(--ink)}.legal{background:rgba(21,24,74,.8);border-radius:16px;padding:12px 18px;',1)
# modo torneo (lo maneja torneo.js desde la pantalla de equipos)
R('formas[Math.floor(Math.random() * formas.length)];','turno && turno.forma != null ? turno.forma : formas[Math.floor(Math.random() * formas.length)];')
R('[C.gold, REP.GROSOR * p.k]','[turno?.color || C.gold, REP.GROSOR * p.k]')
R('function terminar(p, det){\n  p.fase = "fin";','function terminar(p, det){\n  p.fase = "fin";\n  if (turno) { finTurno(p, det); return; }')
R('function salir(){\n','function salir(){\n  if (EN_TORNEO) { cancelAnimationFrame(raf); partida = null; $("fin").hidden = true; cerrarTurno(null); return; }\n')
R('/* ================= flujo ================= */','''/* ================= torneo por equipos ================= */
let turno = null, avisar = null, solo = 0;
const EN_TORNEO = new URLSearchParams(location.search).has("torneo");
if (EN_TORNEO) {
  $("menu").hidden = true; $("juego").hidden = false;
  document.querySelectorAll("#otra,#volver,#compartir").forEach(b => b.hidden = true);
  const b = document.createElement("button"); b.type = "button"; b.className = "play"; b.id = "seguir"; b.style.gridColumn = "1/-1"; b.textContent = "Seguir →"; b.onclick = () => cerrarTurno(partida?.ultimoPts ?? 0);
  $("otra").parentNode.append(b);
  window.torneoPreparar = async () => {
    ent.modo = "puntero";
    if (await prenderCamara()) { try { await prepararManos(); ent.modo = "mano"; } catch (e) {} }
    return ent.modo;
  };
  window.torneoTurno = o => new Promise(ok => { turno = o; avisar = ok; juegoAct = o.juego; dificultad[o.juego] = o.d; medir(); nuevaPartida(); partida.titulo = o.jugador + " · " + partida.titulo.replace(/^\\S+ /, ""); });
}
function cerrarTurno(pts){ clearTimeout(solo); const f = avisar; avisar = null; $("fin").hidden = true; if (f) f(pts); }
function finTurno(p, det){
  $("finTit").textContent = turno.jugador + " · " + turno.equipo; $("finPts").textContent = p.pts; $("finPts").classList.toggle("neg", p.pts < 0); $("finNuevo").hidden = true;
  const dl = $("finDet"); dl.replaceChildren();
  det.forEach(([a, b]) => { const dt = document.createElement("dt"), dd = document.createElement("dd"); dt.textContent = a; dd.textContent = b; dl.append(dt, dd); });
  p.ultimoPts = p.pts; $("fin").hidden = false; clearTimeout(solo); solo = setTimeout(() => cerrarTurno(p.pts), 9000);
}

/* ================= flujo ================= */''')
# ---- los seis juegos nuevos (juegos_mas.js)
R('/* ================= flujo ================= */',open('juegos_mas.js',encoding='utf-8').read()+'/* ================= flujo ================= */')
R('  const lm = r?.landmarks?.[0];','  crudas = r?.landmarks || [];\n  const lm = crudas[0];')
R('partida = juegoAct === "estrellas" ? nuevaEstrellas(dificultad.estrellas) : nuevaRepasa(dificultad.repasa);','crudas = []; mandos([]); $("album").hidden = true;\n  if (manos) manos.setOptions({ numHands: DOS_MANOS.includes(juegoAct) ? 2 : 1 });\n  partida = NUEVA[juegoAct]();')
R('(p.juego === "estrellas" ? "⭐ Atrapá los deseos" : "✏️ Repasá la línea")','TITULO[p.juego]'); R('juegoAct === "estrellas" ? "Atrapá los deseos" : "Repasá la línea"','TITULO[juegoAct]')
R('const dificultad = { estrellas: 0, repasa: 0 };','const dificultad = { estrellas: 0, repasa: 0, dibuja: 0, vidrio: 0 };')
R('const j = card.dataset.juego, d = dificultad[j];','const j = card.dataset.juego, d = dificultad[j]; if (d == null) return;')
R('function salir(){\n','function salir(){\n  mandos([]); $("album").hidden = true;\n')
R('window.torneoTurno = o =>','window.torneoVista = () => { if (partida) partida.vista = true; };\n  window.torneoTurno = o =>')
R('<div class="aviso" id="cargando" hidden>','<div class="mandos" id="mandos" hidden></div>\n  <div class="album" id="album" hidden><div class="fotos"></div><div class="abtn"><button type="button" class="play alt repetir">✕ Sacar otras</button><button type="button" class="play listo">Listo →</button></div></div>\n  <div class="aviso" id="cargando" hidden>')
def tarj(j,ico,tit,lis,niv):
    seg='      <div class="seg" role="group" aria-label="Dificultad"><button type="button" data-d="0" aria-pressed="true">Fácil</button><button type="button" data-d="1" aria-pressed="false">Media</button><button type="button" data-d="2" aria-pressed="false">Difícil</button></div>\n' if niv else ''
    return f'    <section class="card" data-juego="{j}">\n      <div class="ico">{ico}</div>\n      <h2>{tit}</h2>\n      <ul>\n'+''.join(f'        <li><span>{a}</span><span>{b}</span></li>\n' for a,b in lis)+'      </ul>\n'+seg+'      <button type="button" class="play">Jugar</button>\n'+('      <div class="record"></div>\n' if niv else '')+'    </section>\n'
mas=tarj('dibuja','🎨','Dibujá y que adivinen',[('🤫','Mirá la palabra secreta y dibujala en el aire con el pellizco.'),('🗣️','Tu equipo grita qué es. Más rápido, <b>más puntos</b>.')],1)
mas+=tarj('vidrio','🧽','Limpiá el vidrio',[('✋','Pasá la mano y desempañá el vidrio.'),('🤔','¿Qué hay atrás? Adivinen antes de que se acabe el tiempo.')],1)
mas+='  </div>\n  <h2 class="grupo">Para divertirse</h2>\n  <div class="cards chicas">\n'
mas+=tarj('foto','📸','Foto 2027',[('✌️','Hagan la V: salen <b>2 fotos</b>, una a color y una en blanco y negro.')],0)
mas+=tarj('matrix','🍇','Matrix 2027',[('✋','Uvas y estrellas que siguen tus manos.')],0)
mas+=tarj('pileta','🌊','La pileta',[('✋','Mové la mano y el agua hace ondas.')],0)
mas+=tarj('portal','🎆','Portal',[('🙌','Abrí las manos y aparecen los fuegos de Mendoza.')],0)
i=s.index('  </div>\n\n  <div class="como">'); s=s[:i]+mas+s[i:]
R('  <div class="cards">\n','  <h2 class="grupo">Con puntos <a href="./#torneo">🏆 Jugarlos en equipos</a></h2>\n  <div class="cards">\n')
R('/* ---------- juego ---------- */','.cards{width:min(1180px,100%)}.cards.chicas{grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}.cards .play{margin-top:auto}.seg+.play{margin-top:0}\n.grupo{width:min(1180px,100%);margin:6px 0 -6px;font-family:var(--pixel);font-weight:900;font-size:clamp(1.3rem,2.6vw,1.9rem);color:var(--panel);text-shadow:0 3px 0 var(--ink);display:flex;gap:16px;align-items:center;flex-wrap:wrap}\n.grupo a{font-size:1rem;font-weight:800;color:var(--ink);text-shadow:none;text-decoration:none;background:var(--gold);border:3px solid var(--ink);border-radius:999px;padding:6px 16px;box-shadow:0 4px 0 var(--ink)}\n/* ---------- juego ---------- */\n.mandos{position:absolute;right:max(18px,env(safe-area-inset-right));bottom:26px;z-index:3;display:flex;gap:12px;flex-wrap:wrap;justify-content:flex-end}.mandos[hidden],.album[hidden]{display:none}\n.mandos.medio{right:auto;left:50%;transform:translateX(-50%)}.play.alt{background:#fff;color:var(--ink)}.play.si{background:#54B86A}\n.album{position:absolute;inset:0;z-index:4;background:url("img/fondo.webp?v=1") center/cover;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3vh;padding:3vh 3vw}\n.album .fotos{display:flex;gap:2.4vw;flex-wrap:wrap;justify-content:center}.album figure{margin:0;display:flex;flex-direction:column;gap:14px;align-items:center;width:min(45vw,110vh)}.album img{width:100%;border:5px solid var(--ink);border-radius:18px;box-shadow:0 10px 0 var(--ink)}\n.album figure:nth-child(1){transform:rotate(-1.2deg)}.album figure:nth-child(2){transform:rotate(1.2deg)}.album a{text-decoration:none;background:var(--gold);color:var(--ink)}.abtn{display:flex;gap:14px}\n@media (max-width:700px){.album figure{width:80vw}}')
open(X+'2027/juegos.html','w',encoding='utf-8').write(s); print([w for w in('Xmas','navide','🎄','nieve','Navidad') if w in s])
