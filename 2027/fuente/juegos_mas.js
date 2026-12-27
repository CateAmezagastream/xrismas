/* ================= más juegos 2027 ================= */
let crudas = [];                                            // todas las manos que ve la cámara (hasta 2)
const aPx = p => { const R = rectVideo(); return { x: R.x + (1 - p.x) * R.w, y: R.y + p.y * R.h }; };
function puntas(){                                          // centro de cada mano en pantalla (o el mouse)
  if (ent.modo !== "mano") return ent.ve ? [{ x: ent.x, y: ent.y, r: Math.min(W, H) * .1 }] : [];
  return crudas.map(lm => { const a = aPx(lm[0]), b = aPx(lm[9]); return { x: a.x * .25 + b.x * .75, y: a.y * .25 + b.y * .75, r: Math.hypot(a.x - b.x, a.y - b.y) }; }).sort((a, b) => a.x - b.x);
}
const IMGS = {};
function foto27(n){ if (!IMGS[n]) { IMGS[n] = new Image(); IMGS[n].src = "img/" + n + ".webp?v=1"; } return IMGS[n]; }
const lista = im => im.complete && im.naturalWidth > 0;
function cubrirCon(c, im, w, h){ const e = Math.max(w / im.naturalWidth, h / im.naturalHeight); c.drawImage(im, (w - im.naturalWidth * e) / 2, (h - im.naturalHeight * e) / 2, im.naturalWidth * e, im.naturalHeight * e); }
function mandos(botones){
  const m = $("mandos"); m.replaceChildren();
  botones.forEach(([txt, fn, cls]) => { const b = document.createElement("button"); b.type = "button"; b.className = "play " + (cls || ""); b.textContent = txt; b.onclick = fn; m.append(b); });
  m.hidden = !botones.length; m.classList.toggle("medio", juegoAct === "foto");
}
const unoDe = a => a[Math.floor(Math.random() * a.length)];
const PALABRAS = [
  ["sol", "pelota", "casa", "árbol", "pileta", "copa", "estrella", "helado", "gato", "pez", "flor", "barco", "sombrilla", "reloj", "globo", "sandía", "torta", "luna", "corazón", "anteojos"],
  ["asado", "mate", "montaña", "mosquito", "botella", "uvas", "pan dulce", "cohete", "guitarra", "valija", "avión", "bicicleta", "ojotas", "fuegos artificiales", "flamenco", "empanada", "tobogán", "ventilador", "caracol", "camioneta"],
  ["cuenta regresiva", "brindis", "siesta", "baile", "final del mundo", "viento", "karaoke", "cordillera", "corte de luz", "embotellamiento", "medianoche", "tormenta de verano", "abuela", "vacaciones", "sobremesa", "truco", "quemadura de sol", "regalo sorpresa"]];
const VIDRIOS = [
  [["🍉", "la sandía"], ["🍇", "las uvas"], ["⚽", "la pelota"], ["🦩", "el flamenco"], ["🎈", "el globo"], ["🍦", "el helado"], ["🐶", "el perro"], ["🚗", "el auto"], ["🍕", "la pizza"]],
  [["🥂", "el brindis"], ["🧉", "el mate"], ["🚀", "el cohete"], ["🦙", "la llama"], ["🎸", "la guitarra"], ["🐧", "el pingüino"], ["🍍", "el ananá"], ["🚲", "la bicicleta"], ["🕶️", "los anteojos de sol"]],
  [["🧳", "la valija"], ["⛱️", "la sombrilla"], ["🕛", "la medianoche"], ["🦟", "el mosquito"], ["🥟", "la empanada"], ["💃", "la bailarina"], ["🩴", "la ojota"], ["🔥", "el fuego del asado"], ["🍾", "el espumante"]]];
window.bolsa27 = { dibuja: PALABRAS, vidrio: VIDRIOS };      // torneo.js saca de acá para no repetir

/* las dos de adivinar comparten reloj, botón ¡Adivinaron! y puntaje */
const ADI = { SEG: { dibuja: [75, 65, 60], vidrio: [40, 35, 30] }, BASE: 100, POR_SEG: 3 };
function adivinado(p, si, t){
  if (p.fase !== "juego") return;
  const quedan = Math.max(0, ADI.SEG[p.juego][dificultad[p.juego]] - (t - p.t0) / 1000);
  p.pts = si ? ADI.BASE + ADI.POR_SEG * Math.floor(quedan) : 0; p.adivino = si; mandos([]);
  if (si) for (let i = 0; i < 6; i++) explotar(W * (.2 + .12 * i), H * (.25 + Math.random() * .3), unoDe([C.gold, C.frame, "#74C7EF", "#fff"]), 22);
  p.fase = "festejo"; p.t0 = t; p.quedan = quedan;
}
function festejo(p, t, dt, era){
  dibujarChispas(dt); dibujarFlotantes(dt);
  const tam = Math.max(26, Math.min(W, H) * .07);
  pildora(W / 2, 18, p.adivino ? "🎉 ¡Adivinaron!" : "⏰ ¡Tiempo!", tam, { centro: true, fondo: p.adivino ? C.green : C.frame, color: "#fff" });
  pildora(W / 2, 30 + tam * 1.8, "Era: " + era, tam * .7, { centro: true });
  if (t - p.t0 > 2600) terminar(p, p.adivino ? [["Adivinaron", "+" + ADI.BASE], ["Tiempo que sobró (" + Math.floor(p.quedan) + " s)", "+" + ADI.POR_SEG * Math.floor(p.quedan)]] : [["Era", era]]);
}

/* ---------- Dibujá y que adivinen ---------- */
function nuevaDibuja(d){
  const palabra = (turno && turno.palabra) || unoDe(PALABRAS[d]);
  const p = { juego: "dibuja", titulo: "🎨 Dibujá y que adivinen", fase: "espera", pts: 0, trazos: [], color: turno?.color || C.gold, ver: 0 };
  const tintas = ["#FFFFFF", "#FFC63B", "#F0503F", "#74C7EF", "#54B86A", "goma"];
  let ultimo = null, abajo = false;
  const boton = i => { const r = Math.max(20, Math.min(W, H) * .042); return { x: W - r * 1.7, y: H * .5 + (i - 2.5) * r * 2.45, r }; };
  const ver = () => { p.ver = performance.now() + 4000; };
  const mandoEspera = () => mandos([[turno ? "👀 No le llegó al celu: mostrarla 4 s" : "👀 Mostrar la palabra 4 s", ver, "alt"]]);
  mandoEspera();
  p.paso = (t, dt) => {
    ctx.fillStyle = "rgba(21,24,74,.38)"; ctx.fillRect(0, 0, W, H);
    if (p.fase === "espera" && t < p.ver) {                  // plan B: se muestra en la pantalla mientras el resto cierra los ojos
      tarjeta(palabra.toUpperCase(), "🙈 ¡Los demás, ojos cerrados! " + Math.ceil((p.ver - t) / 1000)); p.vista = true; return; }
    if (p.fase === "espera") {
      const listo = p.vista;
      tarjeta(p.titulo, listo ? (ent.modo === "mano" ? "✅ Ya sabés la palabra · 🤏 pellizcá para empezar" : "✅ Ya sabés la palabra · tocá para empezar") : turno ? "📱 Mirá tu celu: ahí te llega la palabra secreta" : "👀 Primero mirá la palabra (botón de abajo)");
      sinManoAviso(); cursor(p.color);
      if (listo && pellizcoNuevo()) { p.fase = "cuenta"; p.t0 = t; mandos([]); }
      return;
    }
    if (p.fase === "cuenta") { const antes = p.fase; if (faseInicio(p, t)) return; if (antes !== p.fase) { ultimo = null; abajo = true;
      mandos([["✅ ¡Adivinaron!", () => adivinado(p, true, performance.now()), "si"], ["🧽 Borrar", () => { p.trazos = []; ultimo = null; }, "alt"]]); } }
    // trazos
    ctx.lineJoin = ctx.lineCap = "round"; const g = Math.max(9, Math.min(W, H) * .018);
    for (const [ancho, tinta] of [[g + 7, C.ink], [g, null]]) for (const tr of p.trazos) {
      ctx.lineWidth = ancho; ctx.strokeStyle = tinta || tr.c; ctx.beginPath();
      tr.p.forEach(([x, y], i) => { if (!i) ctx.moveTo(x * W, y * H); else { const [a, b] = tr.p[i - 1]; ctx.quadraticCurveTo(a * W, b * H, (a + x) / 2 * W, (b + y) / 2 * H); } });
      const [lx, ly] = tr.p[tr.p.length - 1]; ctx.lineTo(lx * W + .1, ly * H); ctx.stroke(); }
    if (p.fase === "festejo") { festejo(p, t, dt, palabra); return; }
    // tintas a la derecha: se eligen con el pellizco
    let sobre = -1;
    tintas.forEach((c, i) => { const b = boton(i), activa = c === p.color; if (ent.ve && Math.hypot(ent.x - b.x, ent.y - b.y) < b.r * 1.25) sobre = i;
      ctx.beginPath(); ctx.arc(b.x, b.y, b.r * (activa ? 1.15 : 1), 0, 6.283); ctx.fillStyle = c === "goma" ? C.panel : c; ctx.fill(); ctx.lineWidth = activa ? 7 : 4; ctx.strokeStyle = C.ink; ctx.stroke();
      if (c === "goma") { ctx.font = `${b.r}px ${FUENTE}`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillStyle = C.ink; ctx.fillText("🧽", b.x, b.y + 2); } });
    if (abajo && !ent.pinza) abajo = false;
    if (sobre >= 0 && pellizcoNuevo()) { if (tintas[sobre] === "goma") p.trazos = []; else p.color = tintas[sobre]; abajo = true; ultimo = null; }
    if (ent.ve && ent.pinza && !abajo) {
      const q = [ent.x / W, ent.y / H];
      if (!ultimo) p.trazos.push({ c: p.color, p: [q] }); else if (Math.hypot((q[0] - ultimo[0]) * W, (q[1] - ultimo[1]) * H) > 3) p.trazos[p.trazos.length - 1].p.push(q); else { cursor(p.color); reloj2(); return; }
      ultimo = q;
    } else if (!ent.pinza) ultimo = null;
    cursor(p.color); sinManoAviso(); reloj2();
    function reloj2(){ const q = ADI.SEG.dibuja[d] - (t - p.t0) / 1000; marcador("🎨 ¿Qué es?"); reloj(Math.max(0, q), ADI.SEG.dibuja[d]); if (q <= 0) adivinado(p, false, t); }
  };
  return p;
}

/* ---------- Limpiá el vidrio ---------- */
function nuevaVidrio(d){
  const [emo, nombre] = (turno && turno.palabra) || unoDe(VIDRIOS[d]);
  const p = { juego: "vidrio", titulo: "🧽 Limpiá el vidrio", fase: "espera", pts: 0 };
  const v = document.createElement("canvas"), x = v.getContext("2d"), giro = (Math.random() - .5) * .5 * d;
  const empanar = a => { x.globalCompositeOperation = "source-over"; const g = x.createLinearGradient(0, 0, 0, v.height); g.addColorStop(0, `rgba(226,240,247,${a})`); g.addColorStop(1, `rgba(190,215,230,${a})`); x.fillStyle = g; x.fillRect(0, 0, v.width, v.height); };
  p.alMedir = () => { v.width = Math.round(W / 2); v.height = Math.round(H / 2); empanar(1);
    for (let i = 0; i < 160; i++) { x.fillStyle = `rgba(255,255,255,${.15 + Math.random() * .3})`; x.beginPath(); x.arc(Math.random() * v.width, Math.random() * v.height, 1 + Math.random() * 3.5, 0, 6.283); x.fill(); } };
  p.alMedir();
  const gotas = []; let ant = null; mandos([]);
  p.paso = (t, dt) => {
    const f = foto27("fondo"); if (lista(f)) cubrirCon(ctx, f, W, H);
    const S = Math.min(W, H) * .62; ctx.save(); ctx.translate(W / 2, H * .52); ctx.rotate(p.fase === "festejo" ? 0 : giro);
    ctx.beginPath(); ctx.arc(0, 0, S * .62, 0, 6.283); ctx.fillStyle = C.panel; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = C.ink; ctx.stroke();
    ctx.font = `${S * .8}px "Apple Color Emoji","Noto Color Emoji",sans-serif`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillStyle = C.ink; ctx.fillText(emo, 0, S * .05); ctx.restore();
    if (p.fase === "festejo") { festejo(p, t, dt, nombre); return; }
    const era = p.fase;
    if (p.fase === "juego") {
      const r = Math.min(W, H) * [.062, .048, .038][d] / 2;
      if (ent.ve) { const q = { x: ent.x / 2, y: ent.y / 2 };
        x.globalCompositeOperation = "destination-out"; x.lineCap = "round"; x.lineWidth = r * 2; x.strokeStyle = "#000"; x.beginPath(); const a = ant && Math.hypot(a0(ant.x, q.x), a0(ant.y, q.y)) < v.width * .25 ? ant : q; x.moveTo(a.x, a.y); x.lineTo(q.x + .1, q.y); x.stroke();
        if (Math.random() < dt * 5) gotas.push({ x: q.x, y: q.y + r, v: 20 + Math.random() * 50, vida: 1 + Math.random() * 1.6 }); ant = q; } else ant = null;
      for (let i = gotas.length - 1; i >= 0; i--) { const g = gotas[i]; g.vida -= dt; if (g.vida < 0) { gotas.splice(i, 1); continue; } const y0 = g.y; g.y += g.v * dt; x.globalCompositeOperation = "destination-out"; x.lineWidth = 3; x.beginPath(); x.moveTo(g.x, y0); x.lineTo(g.x, g.y); x.stroke(); }
      p.niebla = (p.niebla || 0) + dt; if (p.niebla > .25) { p.niebla = 0; empanar([.012, .02, .03][d]); }   // se vuelve a empañar de a poco
    }
    ctx.drawImage(v, 0, 0, W, H);
    if (faseInicio(p, t)) { cursor(); return; }
    if (era !== "juego") mandos([["✅ ¡Adivinaron!", () => adivinado(p, true, performance.now()), "si"]]);
    const q = ADI.SEG.vidrio[d] - (t - p.t0) / 1000; marcador("🧽 ¿Qué hay atrás?"); reloj(Math.max(0, q), ADI.SEG.vidrio[d]); cursor(); sinManoAviso();
    if (q <= 0) adivinado(p, false, t);
  };
  const a0 = (a, b) => a - b;
  return p;
}
addEventListener("keydown", e => { if (!partida || (e.key !== "Enter" && e.key !== " ")) return; if (partida.juego === "dibuja" || partida.juego === "vidrio") { if (partida.fase === "juego") { e.preventDefault(); adivinado(partida, true, performance.now()); } } });

/* ---------- Foto con ✌️ ---------- */
function haceV(lm){
  const l = (a, b) => Math.hypot(lm[a].x - lm[b].x, (lm[a].y - lm[b].y) * .5625), est = (p, m) => l(p, 0) > l(m, 0) * 1.12;
  return est(8, 6) && est(12, 10) && !est(16, 14) && !est(20, 18) && l(8, 12) > l(5, 9) * 1.15;
}
function marcoFoto(c, w, h, o){
  const k = w / 1920, b = 26 * k;
  c.save(); c.lineJoin = "round";
  c.lineWidth = b * 2; c.strokeStyle = C.panel; c.strokeRect(0, 0, w, h); c.lineWidth = 5 * k; c.strokeStyle = C.ink; c.strokeRect(b, b, w - 2 * b, h - 2 * b);
  [["fg1", 40, 34, 210], ["fg4", w / k - 250, 34, 210]].forEach(([n, x, y, t]) => { const im = foto27(n); if (lista(im)) c.drawImage(im, x * k, y * k, t * k, t * k * im.naturalHeight / im.naturalWidth); });
  const ca = foto27("cartel271"); if (lista(ca)) { const cw = 470 * k, ch = cw * ca.naturalHeight / ca.naturalWidth; c.drawImage(ca, w - cw - 40 * k, h - ch - 44 * k, cw, ch); }
  if (o && o.equipo) {
    const T = 58 * k; c.font = `900 ${T}px ${FUENTE}`; const t1 = "🏆 " + o.equipo; c.font = `600 ${T * .5}px ${FUENTE}`; const w2 = c.measureText(o.nombres || "").width; c.font = `900 ${T}px ${FUENTE}`;
    const an = Math.max(c.measureText(t1).width, w2) + 70 * k, al = 140 * k, x = 56 * k, y = h - al - 60 * k;
    const caja = (dy, col) => { c.beginPath(); c.roundRect(x, y + dy, an, al, 28 * k); c.fillStyle = col; c.fill(); };
    caja(9 * k, C.ink); caja(0, o.color || C.gold); c.lineWidth = 6 * k; c.strokeStyle = C.ink; c.stroke();
    c.fillStyle = C.ink; c.textAlign = "left"; c.textBaseline = "middle"; c.fillText(t1, x + 34 * k, y + al * .36); c.font = `600 ${T * .5}px ${FUENTE}`; c.fillText(o.nombres || "", x + 36 * k, y + al * .75);
  }
  c.restore();
}
function nuevaFoto(){
  const o = turno && turno.foto ? turno : null;
  const p = { juego: "foto", titulo: "📸 Foto", fase: "listos", pts: 0, fotos: [], v: 0 };
  ["fg1", "fg4", "cartel271"].forEach(foto27);
  const sacar = bn => {
    const c = document.createElement("canvas"); c.width = 1920; c.height = 1080; const x = c.getContext("2d");
    if (bn) x.filter = "grayscale(1) contrast(1.12)";
    if (camaraOk && video.videoWidth) { x.save(); x.translate(1920, 0); x.scale(-1, 1); const e = Math.max(1920 / video.videoWidth, 1080 / video.videoHeight), w = video.videoWidth * e, h = video.videoHeight * e; x.drawImage(video, (1920 - w) / 2, (1080 - h) / 2, w, h); x.restore(); }
    else if (lista(foto27("fondo"))) cubrirCon(x, foto27("fondo"), 1920, 1080);
    x.filter = "none"; marcoFoto(x, 1920, 1080, o); return c.toDataURL("image/jpeg", .92);
  };
  const empezarCuenta = () => { if (p.fase === "listos") { p.fase = "cuenta1"; p.t0 = performance.now(); mandos([]); } };
  const otra = () => { $("album").hidden = true; p.fotos = []; p.fase = "listos"; p.v = 0; mandos([["📸 Sacar la foto", empezarCuenta, "si"]]); };
  p.cerrar = () => { $("album").hidden = true; };
  otra(); foto27("fondo");
  p.paso = t => {
    marcoFoto(ctx, W, H, o);
    if (p.fase === "listos") {
      const tam = Math.max(22, Math.min(W, H) * .05); pildora(W / 2, 30, ent.modo === "mano" ? "✌️ Hagan la V y salen 2 fotos" : "Tocá el botón para la foto", tam, { centro: true });
      p.v = ent.modo === "mano" && crudas.some(haceV) ? p.v + 1 : 0; if (p.v > 8) empezarCuenta();
    } else if (p.fase === "cuenta1" || p.fase === "cuenta2") {
      const e = (t - p.t0) / 900, n = 3 - Math.floor(e);
      if (n > 0) cuentaGrande(n, 1 - (e % 1)); else { p.fotos.push(sacar(p.fase === "cuenta2")); p.fase = p.fase === "cuenta1" ? "flash1" : "flash2"; p.t0 = t; }
    } else if (p.fase === "flash1" || p.fase === "flash2") {
      const f = (t - p.t0) / 700; ctx.fillStyle = `rgba(255,255,255,${Math.max(0, 1 - f)})`; ctx.fillRect(0, 0, W, H);
      if (f >= 1) { if (p.fase === "flash1") { p.fase = "cuenta2"; p.t0 = t; } else { p.fase = "album"; album(); } }
    }
  };
  function album(){
    const a = $("album"), g = a.querySelector(".fotos"); g.replaceChildren();
    p.fotos.forEach((src, i) => { const f = document.createElement("figure"), im = document.createElement("img"), l = document.createElement("a"); im.src = src; im.alt = i ? "Foto en blanco y negro" : "Foto a color";
      l.className = "play"; l.textContent = "⬇ Guardar"; l.href = src; l.download = "feliz-2027-" + ((o && o.equipo) || "foto").toLowerCase().replace(/[^a-z0-9]+/g, "-") + "-" + new Date().toTimeString().slice(0, 8).replace(/:/g, "") + (i ? "-byn" : "") + ".jpg"; f.append(im, l); g.append(f); });
    a.querySelector(".repetir").onclick = otra; a.querySelector(".listo").onclick = salir; a.hidden = false;
  }
  return p;
}

/* ---------- Matrix 2027: lluvia que sigue la mano ---------- */
function figuritas(){                                       // se dibujan una vez y se copian
  if (figuritas.l) return figuritas.l;
  const T = 120, hacer = fn => { const c = document.createElement("canvas"); c.width = c.height = T * 2; ctx.save(); ctx.clearRect(0, 0, T, T); fn(T / 2, T / 2, T * .4); ctx.restore(); c.getContext("2d").drawImage(lienzo, 0, 0, T * DPR, T * DPR, 0, 0, T * 2, T * 2); return c; };
  const texto = (s, col, k) => (x, y, r) => { ctx.font = `900 ${r * k}px ${FUENTE}`; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round"; ctx.lineWidth = r * .26; ctx.strokeStyle = C.ink; ctx.strokeText(s, x, y); ctx.fillStyle = col; ctx.fillText(s, x, y); };
  return figuritas.l = [hacer((x, y, r) => uva(x, y, r, 0, 1)), hacer((x, y, r) => estrella(x, y, r, 0, C.gold, 1)), hacer(texto("2027", C.frame, .82)), hacer((x, y, r) => estrella(x, y, r * .8, .3, "#74C7EF", 1)), hacer((x, y, r) => uva(x, y, r, .2, 1))];
}
function nuevaMatrix(){
  const F = figuritas(), p = { juego: "matrix", titulo: "", fase: "juego", pts: 0 }; mandos([]);
  const N = 150, gl = [], caidas = []; let ondaT = 0;
  for (let i = 0; i < N; i++) gl.push({ x: Math.random() * W, y: Math.random() * H, vx: 0, vy: 0, f: i % F.length, a: Math.random() * 6.283, w: (Math.random() < .5 ? -1 : 1) * (1.1 + Math.random() * 2), rad: .35 + Math.random() * 1.9, s: .5 + Math.random() * .6, k: 3 + Math.random() * 9 });
  p.alMedir = () => { caidas.length = 0; const paso = Math.max(52, W / 26); for (let x = paso / 2; x < W; x += paso) caidas.push({ x, y: Math.random() * H, v: H * (.12 + Math.random() * .22), n: 4 + Math.floor(Math.random() * 6), t: paso * .62, f: Math.floor(Math.random() * 5) }); };
  p.alMedir();
  p.paso = (t, dt) => {
    ctx.fillStyle = "rgba(21,24,74,.5)"; ctx.fillRect(0, 0, W, H);
    for (const c of caidas) { c.y += c.v * dt; if (c.y - c.n * c.t * 1.25 > H) { c.y = -c.t; c.v = H * (.12 + Math.random() * .22); }
      for (let j = 0; j < c.n; j++) { ctx.globalAlpha = .6 * (1 - j / c.n); ctx.drawImage(F[(c.f + j) % F.length], c.x - c.t / 2, c.y - j * c.t * 1.25 - c.t / 2, c.t, c.t); } }
    ctx.globalAlpha = 1;
    const m = puntas(), base = Math.min(W, H) * .085; ondaT += dt;
    gl.forEach((g, i) => {
      g.a += g.w * dt; let tx, ty;
      if (m.length) { const h = m[i % m.length], r = Math.max(h.r * .75, base) * g.rad; tx = h.x + Math.cos(g.a) * r; ty = h.y + Math.sin(g.a) * r; }
      else { tx = W / 2 + Math.cos(g.a * .3 + i) * W * .38 * (g.rad / 2.2); ty = H / 2 + Math.sin(g.a * .3 + i * 1.7) * H * .36 * (g.rad / 2.2); }
      g.vx += (tx - g.x) * g.k * dt * 3; g.vy += (ty - g.y) * g.k * dt * 3; const fr = Math.exp(-dt * 4.2); g.vx *= fr; g.vy *= fr; g.x += g.vx * dt; g.y += g.vy * dt;
      const s = base * g.s, inc = Math.max(-.6, Math.min(.6, g.vx / 1400)); ctx.save(); ctx.translate(g.x, g.y); ctx.rotate(inc); ctx.drawImage(F[g.f], -s / 2, -s / 2, s, s); ctx.restore();
    });
    if (!m.length) pildora(W / 2, 22, ent.modo === "mano" ? "✋ Mostrá las manos y te siguen" : "Mové el mouse y te siguen", Math.max(18, Math.min(W, H) * .038), { centro: true });
  };
  return p;
}

/* ---------- La pileta: ondas de agua sobre la cámara ---------- */
function nuevaPileta(){
  const p = { juego: "pileta", titulo: "", fase: "juego", pts: 0 }, nx = 256, ny = 144; mandos([]);
  let a = new Float32Array(nx * ny), b = new Float32Array(nx * ny); const ant = [];
  const gc = document.createElement("canvas"); gc.width = 1280; gc.height = 720; const gl = gc.getContext("webgl2", { premultipliedAlpha: false });
  const src = document.createElement("canvas"); src.width = 960; src.height = 540; const sx = src.getContext("2d");
  let U = null, tA, tH;
  if (gl) {
    const sh = (tipo, s) => { const o = gl.createShader(tipo); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); return o; };
    const pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, "#version 300 es\nout vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0,1);}"));
    gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, `#version 300 es
precision highp float;in vec2 u;out vec4 o;uniform sampler2D cam,alt;uniform float t;
void main(){vec2 e=vec2(1./${nx}.,1./${ny}.);
 float dx=texture(alt,u+vec2(e.x,0)).r-texture(alt,u-vec2(e.x,0)).r,dy=texture(alt,u+vec2(0,e.y)).r-texture(alt,u-vec2(0,e.y)).r;
 vec2 q=u*vec2(16,9);vec2 c=vec2(sin(q.y*1.3+t*1.1)+sin(q.x*.7+q.y*.9-t*.8),sin(q.x*1.2-t)+sin(q.x*.8-q.y*1.1+t*.7))*.0022;
 vec3 k=texture(cam,clamp(u+vec2(dx,dy)*.10+c,0.,1.)).rgb;
 k=mix(k,vec3(.30,.78,.95),.30+clamp((dx+dy)*.25,-.15,.2));
 float w=sin(q.x*1.7+sin(q.y*1.9+t)*1.2)+sin(q.y*1.8+sin(q.x*1.5-t*.9)*1.3);k+=smoothstep(.10,0.,abs(w))*.16;
 float s=max(0.,dx*-.7+dy*-.7);k+=pow(clamp(s*1.6,0.,1.),1.7)*.9;o=vec4(k,1);}`));
    gl.linkProgram(pr); gl.useProgram(pr); U = n => gl.getUniformLocation(pr, n);
    const tex = i => { const x = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, x); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return x; };
    tA = tex(0); tH = tex(1); gl.uniform1i(U("cam"), 0); gl.uniform1i(U("alt"), 1);
  }
  const gota = (x, y, r, f) => { const cx = x / W * nx, cy = y / H * ny; for (let j = Math.max(1, Math.floor(cy - r)); j < Math.min(ny - 1, cy + r); j++) for (let i = Math.max(1, Math.floor(cx - r)); i < Math.min(nx - 1, cx + r); i++) { const d = Math.hypot(i - cx, j - cy) / r; if (d < 1) a[j * nx + i] += f * (Math.cos(d * Math.PI) + 1) / 2; } };
  const alt = (x, y) => a[Math.max(1, Math.min(ny - 2, Math.round(y / H * ny))) * nx + Math.max(1, Math.min(nx - 2, Math.round(x / W * nx)))];
  const flo = [["flota2", .72, .62, .2], ["flota1", .26, .7, .15]].map(([n, x, y, s]) => ({ n, x: x * W, y: y * H, vx: 0, vy: 0, s, g: 0 })); let llueve = 0;
  p.gota = gota;
  p.paso = (t, dt) => {
    const m = puntas();
    m.forEach((h, i) => { const q = ant[i]; if (q) { const v = Math.hypot(h.x - q.x, h.y - q.y); if (v > 2 && v < W * .3) { const n = Math.min(8, Math.ceil(v / (W / nx * 4))); for (let k = 1; k <= n; k++) gota(q.x + (h.x - q.x) * k / n, q.y + (h.y - q.y) * k / n, 7, -Math.min(.55, v / W * 16) / Math.sqrt(n)); } } ant[i] = { x: h.x, y: h.y }; }); ant.length = m.length;
    if (ent.modo === "puntero" && pellizcoNuevo()) gota(ent.x, ent.y, 11, -1.6);
    llueve -= dt; if (llueve < 0) { llueve = .8 + Math.random(); gota(Math.random() * W, Math.random() * H, 5, -.5); }
    for (let v = 0; v < 2; v++) { for (let j = 1; j < ny - 1; j++) for (let i = 1, k = j * nx + 1; i < nx - 1; i++, k++) b[k] = ((a[k - 1] + a[k + 1] + a[k - nx] + a[k + nx]) * .5 - b[k]) * .985; const z = a; a = b; b = z; }
    if (camaraOk && video.readyState >= 2) { const e = Math.max(960 / video.videoWidth, 540 / video.videoHeight), R = rectVideo(); sx.save(); sx.translate(960, 0); sx.scale(-960 / W, 540 / H); sx.drawImage(video, R.x, R.y, R.w, R.h); sx.restore(); }
    else { sx.fillStyle = "#3FB4DE"; sx.fillRect(0, 0, 960, 540); sx.strokeStyle = "rgba(255,255,255,.28)"; sx.lineWidth = 3; for (let k = 0; k < 960; k += 60) { sx.beginPath(); sx.moveTo(k, 0); sx.lineTo(k, 540); sx.moveTo(0, k); sx.lineTo(960, k); sx.stroke(); } }
    if (U) { gl.viewport(0, 0, 1280, 720); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tA); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tH); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, nx, ny, 0, gl.RED, gl.FLOAT, a); gl.uniform1f(U("t"), t / 1000); gl.drawArrays(gl.TRIANGLES, 0, 3); ctx.drawImage(gc, 0, 0, W, H); }
    else ctx.drawImage(src, 0, 0, W, H);
    for (const f of flo) {
      const e = 14, S = f.s * Math.min(W, H * 1.6); f.vx -= (alt(f.x + e, f.y) - alt(f.x - e, f.y)) * 900 * dt; f.vy -= (alt(f.x, f.y + e) - alt(f.x, f.y - e)) * 900 * dt;
      for (const h of m) { const d = Math.hypot(f.x - h.x, f.y - h.y) || 1, al = S * .6; if (d < al) { f.vx += (f.x - h.x) / d * 1500 * dt; f.vy += (f.y - h.y) / d * 1500 * dt; } }
      const fr = Math.exp(-dt * 1.1); f.vx *= fr; f.vy *= fr; f.x += f.vx * dt; f.y += f.vy * dt; if (f.x < S / 2 || f.x > W - S / 2) { f.vx *= -.8; f.x = Math.max(S / 2, Math.min(W - S / 2, f.x)); } if (f.y < S / 2 || f.y > H - S / 2) { f.vy *= -.8; f.y = Math.max(S / 2, Math.min(H - S / 2, f.y)); }
      const im = foto27(f.n); if (lista(im)) { ctx.save(); ctx.translate(f.x, f.y + Math.sin(t / 700 + f.s * 40) * 5); ctx.rotate(Math.sin(t / 1100 + f.s * 60) * .08 + f.vx / 2600); const al = S * im.naturalHeight / im.naturalWidth; ctx.drawImage(im, -S / 2, -al / 2, S, al); ctx.restore(); } }
    if (!m.length) pildora(W / 2, 22, ent.modo === "mano" ? "✋ Metá la mano en la pileta" : "Mové el mouse sobre el agua", Math.max(18, Math.min(W, H) * .038), { centro: true });
  };
  return p;
}

/* ---------- Portal: entre las manos se abre la noche de Mendoza ---------- */
function nuevaPortal(){
  const p = { juego: "portal", titulo: "", fase: "juego", pts: 0 }, z = { x: W / 2, y: H / 2, r: 0 }, bombas = [], polvo = [], aro = []; let prox = 0; mandos([]);
  const COL = ["#FFC63B", "#F0503F", "#74C7EF", "#FFF6E3", "#FF7FB0", "#7BE08F"];
  p.paso = (t, dt) => {
    const m = puntas(), lado = Math.min(W, H); let obj = 0;
    if (m.length >= 2) { const [q, w] = [m[0], m[m.length - 1]]; obj = Math.min(lado * .62, Math.hypot(q.x - w.x, q.y - w.y) / 2); p.cx = (q.x + w.x) / 2; p.cy = (q.y + w.y) / 2; }
    else if (m.length === 1) { obj = lado * .2; p.cx = m[0].x; p.cy = m[0].y; }
    const s = 1 - Math.exp(-dt * 9); if (m.length) { if (z.r < 5) { z.x = p.cx; z.y = p.cy; } z.x += (p.cx - z.x) * s; z.y += (p.cy - z.y) * s; } z.r += (obj - z.r) * s;
    ctx.fillStyle = `rgba(15,14,50,${Math.min(.45, z.r / lado)})`; ctx.fillRect(0, 0, W, H);
    // fuegos (en pantalla entera; se ven solo por el portal)
    prox -= dt; if (prox < 0) { prox = .22 + Math.random() * .4; const bx = z.x + (Math.random() - .5) * z.r * 1.7, by = z.y - z.r * .2 + (Math.random() - .6) * z.r; const c = unoDe(COL), n = 46, v = lado * (.16 + Math.random() * .2); for (let i = 0; i < n; i++) { const a = i / n * 6.283, k = i % 2 ? 1 : .6; polvo.push({ x: bx, y: by, vx: Math.cos(a) * v * k, vy: Math.sin(a) * v * k, t: 0, d: .9 + Math.random() * .5, c: i % 2 ? c : "#fff" }); } }
    if (z.r > 6) {
      ctx.save(); ctx.beginPath(); ctx.arc(z.x, z.y, z.r, 0, 6.283); ctx.clip();
      const f = foto27("fondo"); if (lista(f)) { const an = Math.max(z.r * 4.2, H * 1.2), al = an * f.naturalHeight / f.naturalWidth; ctx.drawImage(f, z.x - an / 2 + (W / 2 - z.x) * .18, z.y - al * .32, an, al); }
      ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineWidth = Math.max(2.5, lado * .005);
      for (let i = polvo.length - 1; i >= 0; i--) { const q = polvo[i]; q.t += dt; if (q.t > q.d) { polvo.splice(i, 1); continue; } const fr = Math.exp(-dt * 1.6); q.vx *= fr; q.vy = q.vy * fr + 60 * dt; const x0 = q.x, y0 = q.y; q.x += q.vx * dt; q.y += q.vy * dt; ctx.globalAlpha = 1 - q.t / q.d; ctx.strokeStyle = q.c; ctx.beginPath(); ctx.moveTo(x0 - q.vx * .035, y0 - q.vy * .035); ctx.lineTo(q.x, q.y); ctx.stroke(); }
      ctx.restore();
      // aro de chispas
      const giro = t / 260;
      ctx.lineWidth = Math.max(10, z.r * .075); ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.arc(z.x, z.y, z.r, 0, 6.283); ctx.stroke();
      ctx.lineCap = "round"; for (let i = 0; i < 12; i++) { ctx.lineWidth = Math.max(5, z.r * .045); ctx.strokeStyle = COL[i % 3]; ctx.beginPath(); ctx.arc(z.x, z.y, z.r, giro * .5 + i * .5236, giro * .5 + i * .5236 + .36); ctx.stroke(); }
      for (let i = 0; i < 5; i++) { const a = giro + Math.random() * 6.283; aro.push({ x: z.x + Math.cos(a) * z.r, y: z.y + Math.sin(a) * z.r, vx: -Math.sin(a) * z.r * 2.2 + Math.cos(a) * 90, vy: Math.cos(a) * z.r * 2.2 + Math.sin(a) * 90, t: 0 }); }
    } else polvo.length = 0;
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 3; ctx.lineCap = "round";
    for (let i = aro.length - 1; i >= 0; i--) { const q = aro[i]; q.t += dt; if (q.t > .5) { aro.splice(i, 1); continue; } q.vy += 500 * dt; q.x += q.vx * dt; q.y += q.vy * dt; ctx.globalAlpha = 1 - q.t * 2; ctx.strokeStyle = i % 3 ? "#FFC63B" : "#FFF6E3"; ctx.beginPath(); ctx.moveTo(q.x, q.y); ctx.lineTo(q.x - q.vx * .03, q.y - q.vy * .03); ctx.stroke(); }
    ctx.restore();
    if (!m.length) pildora(W / 2, 22, ent.modo === "mano" ? "🙌 Mostrá las dos manos y abrilas" : "Mové el mouse para llevar el portal", Math.max(18, lado * .038), { centro: true });
    else if (m.length === 1 && ent.modo === "mano") pildora(W / 2, 22, "🙌 Sumá la otra mano y agrandalo", Math.max(18, lado * .038), { centro: true });
  };
  return p;
}
const NUEVA = { estrellas: () => nuevaEstrellas(dificultad.estrellas), repasa: () => nuevaRepasa(dificultad.repasa), dibuja: () => nuevaDibuja(dificultad.dibuja), vidrio: () => nuevaVidrio(dificultad.vidrio), foto: nuevaFoto, matrix: nuevaMatrix, pileta: nuevaPileta, portal: nuevaPortal };
const TITULO = { estrellas: "Atrapá los deseos", repasa: "Repasá la línea", dibuja: "Dibujá y que adivinen", vidrio: "Limpiá el vidrio" };
const DOS_MANOS = ["foto", "matrix", "pileta", "portal"];

