/* ===== TORNEO por equipos 2027: Atrapá los deseos / Repasá la línea =====
   Lo maneja la organizadora desde la compu en #torneo. Cada turno se juega en juegos.html?torneo, dentro de la misma pantalla. */
(function(){
  const KEY = "n27-torneo";
  const JUEGOS = {
    burbujas: { nombre: "Atrapá los deseos", ico: "⭐", reglas: [
      ["⭐", "<b>Pellizcá</b> (índice + pulgar) los deseos antes de que se escapen por arriba. Tenés <b>30 segundos</b>."],
      ["🔥", "Si atrapás varios seguidos hacés <b>combo</b> y valen más. Las <b>uvas</b> valen doble."],
      ["🦟", "¡No toques al mosquito! Te saca <b>15</b>. Cada deseo que se escapa: <b>−5</b>."]
    ]},
    repasa: { nombre: "Repasá la línea", ico: "✏️", reglas: [
      ["✏️", "<b>Pellizcá</b> y mantené para pintar arriba del dibujo. Los dos equipos repasan el mismo."],
      ["🔍", "Al final un <b>láser</b> revisa cuánto repasaste y qué tan prolijo. Si terminás antes, sumás por el tiempo que sobra."],
      ["❌", "Salirte de la línea resta. Si no terminás el dibujo: <b>−50</b>."]
    ]},
    dibuja: { nombre: "Dibujá y que adivinen", ico: "🎨", reglas: [
      ["📱", "A quien dibuja le llega la <b>palabra secreta a su celu</b>. ¡Que nadie la vea!"],
      ["🤏", "<b>Pellizcá</b> y mantené para dibujar en el aire. A la derecha elegís el color o borrás con la esponja 🧽."],
      ["🗣️", "Su equipo grita qué es. Cuando aciertan, tocá <b>¡Adivinaron!</b> (o Enter): <b>100</b> puntos y <b>3</b> más por cada segundo que sobra."]
    ]},
    vidrio: { nombre: "Limpiá el vidrio", ico: "🧽", reglas: [
      ["✋", "Pasá la mano para desempañar el vidrio. ¡Ojo, que se vuelve a empañar!"],
      ["🗣️", "Su equipo grita qué hay atrás. Cuando aciertan, tocá <b>¡Adivinaron!</b> (o Enter)."],
      ["⏱️", "<b>100</b> puntos y <b>3</b> más por cada segundo que sobra. Si no adivinan, 0."]
    ]}
  };
  const REGLAS_COMUNES = [
    ["🖐️", "Juega solo la mano que pellizca para empezar. El resto, ¡quietos y lejos!"],
    ["🔁", "Cada partido son <b>3 rondas</b>: juega una persona distinta de cada equipo, alternando."],
    ["📈", "Cada ronda es <b>más difícil</b>."],
    ["🏆", "El equipo con más puntos pasa de ronda en la llave hasta la gran final."]
  ];
  const FORMAS = [[0, 1, 2], [3, 4, 5], [6, 7]];   // dibujos de juegos.html por dificultad
  const DIFI = ["Fácil", "Media", "Difícil"];
  const COLORES = [["#E8352F", [.91, .21, .18]], ["#4CC38A", [.30, .76, .54]], ["#F2C14E", [.95, .76, .31]], ["#6FB6F2", [.44, .71, .95]],
                   ["#B07CE8", [.69, .49, .91]], ["#F28AC1", [.95, .54, .76]], ["#FF9F40", [1, .62, .25]], ["#2FB5B5", [.18, .71, .71]]];
  const NOMBRES = ["Uvas", "Cóndores", "Guanacos", "Flamencos", "Cañitas", "Asadores", "Mosquitos", "Pan Dulces"];
  const ORDEN = [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]];   // [equipo A/B, ronda]

  const $ = id => document.getElementById(id);
  const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  const jugadores = () => (typeof players !== "undefined" && players) ? players : [];
  const jug = id => jugadores().find(p => p.id === id);
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const nuevoT = juego => ({ fase: "armar", juego: juego || "burbujas", equipos: [], act: 0, llave: null, esperando: null, ultimo: null });
  let T; try { T = JSON.parse(localStorage.getItem(KEY)) || nuevoT(); } catch (e) { T = nuevoT(); }
  const guardar = () => { try { localStorage.setItem(KEY, JSON.stringify(T)); } catch (e) {} };
  const visible = () => location.hash.replace("#", "") === "torneo";

  /* ---------- pantalla de juego: juegos.html adentro, y arriba el personaje de quien juega ---------- */
  const espera = ms => new Promise(r => setTimeout(r, ms));
  let caja = null, marco = null, persona = null, prep = null;
  function pantalla(){
    if (caja) return;
    caja = el("div", "tjuego"); marco = el("iframe"); marco.allow = "camera"; marco.title = "Juego"; marco.src = "juegos.html?torneo=1&v=4";
    persona = el("div", "tpersona"); caja.append(marco, persona); document.body.appendChild(caja);
  }
  function preparar(){                                  // cámara y detector de manos quedan listos para todo el torneo
    if (!prep) prep = (async () => {
      pantalla();
      for (let i = 0; i < 100 && !(marco.contentWindow && marco.contentWindow.torneoTurno); i++) await espera(150);
      if (!marco.contentWindow.torneoTurno) throw new Error("no cargó");
      return marco.contentWindow.torneoPreparar();
    })().catch(e => { prep = null; soltar(); throw e; });
    return prep;
  }
  function soltar(){ if (caja) caja.remove(); caja = marco = persona = null; prep = null; }   // apaga la cámara

  /* ---------- armar equipos ---------- */
  function usados(){ const s = new Set(); T.equipos.forEach(e => e.miembros.forEach(id => s.add(id))); return s; }
  function nuevoEquipo(){
    const i = T.equipos.length;
    T.equipos.push({ id: "e" + Date.now().toString(36) + i, nombre: NOMBRES[i % NOMBRES.length] + (i >= NOMBRES.length ? " " + (1 + Math.floor(i / NOMBRES.length)) : ""), color: i % COLORES.length, miembros: [] });
    T.act = i;
  }
  function agregar(id){
    let e = T.equipos[T.act];
    if (!e || e.miembros.length >= 3) { const libre = T.equipos.findIndex(x => x.miembros.length < 3); if (libre >= 0) T.act = libre; else nuevoEquipo(); e = T.equipos[T.act]; }
    e.miembros.push(id);
    if (e.miembros.length >= 3) { const libre = T.equipos.findIndex(x => x.miembros.length < 3); if (libre >= 0) T.act = libre; }
    guardar(); render();
  }
  function alAzar(){
    const ids = shuffle(jugadores().map(p => p.id)); const n = Math.max(2, Math.ceil(ids.length / 3));
    const viejos = T.equipos; T.equipos = [];
    for (let i = 0; i < n; i++) { nuevoEquipo(); if (viejos[i]) T.equipos[i].nombre = viejos[i].nombre; }
    ids.forEach((id, k) => T.equipos[k % n].miembros.push(id));
    T.act = 0; guardar(); render();
  }
  function tarjeta(p, onclick){
    const b = el("button", "tpl"); b.type = "button";
    if (p) { b.appendChild(mini(p)); b.appendChild(el("b", null, p.nombre || "Jugador")); }
    else b.appendChild(el("b", null, "¿?"));
    b.onclick = onclick; return b;
  }
  function vistaArmar(root){
    const top = el("div", "tor-top"), t = el("div");
    t.appendChild(el("h2", null, "🏆 Torneo por equipos"));
    t.appendChild(el("div", "sub", "Elegí el juego y armá equipos de hasta 3 con los personajes de la Sala"));
    top.appendChild(t);
    const seg = el("div", "tbtns");
    Object.keys(JUEGOS).forEach(k => { const b = el("button", "btn" + (T.juego === k ? " main" : ""), JUEGOS[k].ico + " " + JUEGOS[k].nombre); b.type = "button";
      b.onclick = () => { T.juego = k; guardar(); render(); }; seg.appendChild(b); });
    top.appendChild(seg); root.appendChild(top);

    const g = el("div", "tarmar");
    const izq = el("div", "tpanel");
    izq.appendChild(el("h3", null, "Jugadores"));
    const u = usados(), libres = jugadores().filter(p => !u.has(p.id));
    izq.appendChild(el("p", "hint", libres.length ? "Tocá un jugador para sumarlo al equipo marcado." : (jugadores().length ? "¡Todos tienen equipo!" : "Todavía no hay avatares. Que se sumen desde el celular con el QR de la Sala.")));
    const pool = el("div", "tpool");
    libres.forEach(p => pool.appendChild(tarjeta(p, () => agregar(p.id))));
    izq.appendChild(pool); g.appendChild(izq);

    const der = el("div", "tpanel");
    der.appendChild(el("h3", null, "Equipos"));
    der.appendChild(el("p", "hint", "Escribí el nombre con el teclado. Tocá un jugador del equipo para sacarlo."));
    const lista = el("div", "tteams");
    T.equipos.forEach((e, i) => {
      const c = el("div", "tteam" + (i === T.act ? " act" : ""));
      c.onclick = ev => { if (ev.target.closest("input,.x,.tpl")) return; T.act = i; guardar(); render(); };
      const row = el("div", "row"), dot = el("span", "dot"); dot.style.background = COLORES[e.color][0];
      dot.title = "Cambiar color"; dot.style.cursor = "pointer";
      dot.onclick = () => { e.color = (e.color + 1) % COLORES.length; guardar(); render(); };
      const inp = el("input"); inp.value = e.nombre; inp.maxLength = 18; inp.setAttribute("aria-label", "Nombre del equipo");
      inp.oninput = () => { e.nombre = inp.value; guardar(); };
      inp.onfocus = () => { if (T.act !== i) { T.act = i; guardar(); lista.querySelectorAll(".tteam").forEach((x, k) => x.classList.toggle("act", k === i)); } };
      const x = el("button", "x", "✕"); x.type = "button"; x.setAttribute("aria-label", "Borrar equipo");
      x.onclick = () => { T.equipos.splice(i, 1); T.act = Math.max(0, Math.min(T.act, T.equipos.length - 1)); guardar(); render(); };
      row.append(dot, inp, x); c.appendChild(row);
      const sl = el("div", "tslots");
      for (let k = 0; k < 3; k++) {
        const s = el("div", "tslot"), id = e.miembros[k];
        if (id) s.appendChild(tarjeta(jug(id), () => { e.miembros.splice(k, 1); T.act = i; guardar(); render(); }));
        else s.textContent = "libre";
        sl.appendChild(s);
      }
      c.appendChild(sl); lista.appendChild(c);
    });
    const bt = el("div", "tbtns"); bt.style.margin = "0 0 14px";
    const b1 = el("button", "btn", "+ Equipo"); b1.type = "button"; b1.onclick = () => { nuevoEquipo(); guardar(); render(); };
    const b2 = el("button", "btn", "🎲 Armar al azar"); b2.type = "button"; b2.disabled = !jugadores().length; b2.onclick = alAzar;
    const listos = T.equipos.filter(e => e.miembros.length);
    const b3 = el("button", "btn main", "Empezar torneo →"); b3.type = "button"; b3.disabled = listos.length < 2;
    b3.onclick = empezar;
    bt.append(b1, b2, b3);
    if (listos.length < 2) bt.appendChild(el("span", "hint", "Hacen falta al menos 2 equipos."));
    der.append(bt, lista); g.appendChild(der);
    root.appendChild(g);

  }

  /* ---------- llave ---------- */
  function crearLlave(){
    const eqs = shuffle(T.equipos.map((e, i) => i).filter(i => T.equipos[i].miembros.length));
    let size = 2; while (size < eqs.length) size *= 2;
    const orden = eqs.concat(Array(size - eqs.length).fill(null));
    const rondas = [];
    let n = size / 2, r0 = [];
    for (let i = 0; i < n; i++) r0.push(partido(orden[i], orden[size - 1 - i]));
    rondas.push(r0);
    while (n > 1) { n /= 2; const r = []; for (let i = 0; i < n; i++) r.push(partido(null, null)); rondas.push(r); }
    T.llave = rondas;
    rondas[0].forEach((m, i) => { if (m.eq[0] == null || m.eq[1] == null) { m.bye = true; m.ganador = m.eq[0] == null ? 1 : 0; pasar(0, i); } });
  }
  function partido(a, b){ return { eq: [a, b], formas: FORMAS.map(f => f[Math.floor(Math.random() * f.length)]), pts: [[null, null, null], [null, null, null]], ganador: null, bye: false, moneda: false }; }
  function pasar(r, i){
    const m = T.llave[r][i]; if (r + 1 >= T.llave.length) return;
    T.llave[r + 1][Math.floor(i / 2)].eq[i % 2] = m.eq[m.ganador];
  }
  const total = (m, s) => m.pts[s].reduce((a, b) => a + (b || 0), 0);
  function actual(){
    if (!T.llave) return null;
    for (let r = 0; r < T.llave.length; r++) for (let i = 0; i < T.llave[r].length; i++) {
      const m = T.llave[r][i];
      if (m.ganador != null || m.eq[0] == null || m.eq[1] == null) continue;
      const t = ORDEN.findIndex(([s, k]) => m.pts[s][k] == null);
      return { r, i, m, t };
    }
    return null;
  }
  function turnoDe(c){
    const [s, k] = ORDEN[c.t], e = T.equipos[c.m.eq[s]];
    const id = e.miembros[k % e.miembros.length];
    return { s, k, e, p: jug(id), id };
  }
  function nombreRonda(r){
    const faltan = T.llave.length - r;
    return faltan === 1 ? "Final" : faltan === 2 ? "Semifinal" : faltan === 3 ? "Cuartos" : faltan === 4 ? "Octavos" : "Ronda " + (r + 1);
  }
  function cerrarPartido(c){
    const m = c.m, a = total(m, 0), b = total(m, 1);
    if (a !== b) m.ganador = a > b ? 0 : 1;
    else { const ma = Math.max(...m.pts[0]), mb = Math.max(...m.pts[1]);
      if (ma !== mb) m.ganador = ma > mb ? 0 : 1; else { m.ganador = Math.random() < .5 ? 0 : 1; m.moneda = true; } }
    pasar(c.r, c.i);
    if (typeof confetti === "function") confetti(c.r === T.llave.length - 1 ? 220 : 90);
    if (c.r === T.llave.length - 1) setTimeout(() => { T.fase = "podio"; guardar(); render(); }, 2500);
  }

  let msgAhora = "", latido = null;
  function elegir(k){                                     // no se repite ninguna en toda la noche
    const b = marco.contentWindow.bolsa27[T.juego]; if (!b) return null;
    let us; try { us = JSON.parse(localStorage.getItem("n27-usadas")) || []; } catch (e) { us = []; }
    const nom = x => Array.isArray(x) ? x[1] : x; let libres = b[k].filter(x => !us.includes(nom(x)));
    if (!libres.length) { us = us.filter(u => !b[k].some(x => nom(x) === u)); libres = b[k]; }
    const x = libres[Math.floor(Math.random() * libres.length)]; us.push(nom(x)); try { localStorage.setItem("n27-usadas", JSON.stringify(us)); } catch (e) {}
    return x;
  }
  async function fotoEquipo(e){
    const id = T.fase; try { await preparar(); } catch (x) { return; }
    if (T.fase !== id) return;
    persona.textContent = ""; caja.classList.add("ver");
    await marco.contentWindow.torneoTurno({ juego: "foto", foto: true, d: 0, equipo: e.nombre, color: COLORES[e.color][0], jugador: "", nombres: e.miembros.map(i => (jug(i) || {}).nombre || "").filter(Boolean).join(" · ") });
    if (caja) caja.classList.remove("ver");
  }
  async function jugarTurno(){
    const c = actual(); if (!c || T.esperando) return;
    const t = turnoDe(c), nombre = t.p ? t.p.nombre : "Jugador";
    T.esperando = { r: c.r, i: c.i, s: t.s, k: t.k }; T.ultimo = null; msgAhora = "Preparando la cámara…"; render();
    try { await preparar(); } catch (e) { T.esperando = null; msgAhora = "⚠️ No pude abrir el juego. Probá otra vez."; render(); return; }
    if (!T.esperando) return;
    msgAhora = "";
    persona.textContent = "";
    if (t.p) persona.appendChild(mini(t.p));
    const inf = el("div", "inf"), eq = el("span", "eq", t.e.nombre); eq.style.background = COLORES[t.e.color][0];
    inf.append(el("b", null, nombre), eq);
    [0, 1].forEach(s => { const e = T.equipos[c.m.eq[s]], l = el("span", "ln"), d = el("i"); d.style.background = COLORES[e.color][0]; l.append(d, el("span", null, e.nombre), el("em", null, String(total(c.m, s)))); inf.appendChild(l); });
    persona.appendChild(inf); caja.classList.add("ver");
    let antes = 0; clearInterval(latido);
    latido = setInterval(() => { let p = 0; try { const x = marco.contentWindow.xmasPartida(); p = x ? x.pts : 0; } catch (e) {}
      if (p !== antes) { const cl = p > antes ? "salta" : "sacude"; persona.classList.remove("salta", "sacude"); void persona.offsetWidth; persona.classList.add(cl); antes = p; } }, 120);
    const palabra = elegir(t.k); let aviso = null;
    if (T.juego === "dibuja" && t.id) {                    // la palabra viaja al celu de quien dibuja
      const mandar = () => { if (window.canal27) window.canal27.send({ type: "broadcast", event: "palabra", payload: { id: t.id, palabra, color: COLORES[t.e.color][0] } }); };
      window.palabraVista = d => { if (d && d.id === t.id && marco) { clearInterval(aviso); marco.contentWindow.torneoVista(); } };
      setTimeout(mandar, 60); aviso = setInterval(mandar, 1500);
    }
    const pts = await marco.contentWindow.torneoTurno({ palabra, juego: T.juego === "burbujas" ? "estrellas" : T.juego, d: t.k, forma: c.m.formas[t.k], color: COLORES[t.e.color][0], jugador: nombre, equipo: t.e.nombre });
    clearInterval(latido); clearInterval(aviso); window.palabraVista = null; if (caja) caja.classList.remove("ver");
    if (T.juego === "dibuja" && window.canal27) window.canal27.send({ type: "broadcast", event: "palabra", payload: { id: t.id, fin: true } });
    if (pts == null) { T.esperando = null; guardar(); render(); return; }    // salió con la ✕: el turno se vuelve a jugar
    anotar(Math.round(pts), 0);
  }
  function anotar(pts, salidas){
    const w = T.esperando; if (!w) return;
    const m = T.llave[w.r][w.i]; m.pts[w.s][w.k] = pts;
    T.ultimo = { r: w.r, i: w.i, s: w.s, k: w.k, pts, salidas };
    T.esperando = null;
    if (ORDEN.every(([s, k]) => m.pts[s][k] != null)) cerrarPartido({ r: w.r, i: w.i, m });
    guardar(); render();
  }
  function repetir(){
    const u = T.ultimo; if (!u) return;
    const m = T.llave[u.r][u.i]; if (m.ganador != null) return;
    m.pts[u.s][u.k] = null; T.ultimo = null; guardar(); render();
  }
  function pintarMsg(){ const e = $("torMsg"); if (e) e.textContent = msgAhora; }

  function tarjetaPartido(m, r, i, c){
    const d = el("div", "tmatch" + (c && c.r === r && c.i === i ? " now" : ""));
    [0, 1].forEach(s => {
      const e = m.eq[s] != null ? T.equipos[m.eq[s]] : null;
      const ln = el("div", "ln" + (!e ? " tbd" : m.ganador == null ? "" : m.ganador === s ? " win" : " lose"));
      const dot = el("span", "dot"); dot.style.background = e ? COLORES[e.color][0] : "transparent";
      const jugado = m.pts[s].some(v => v != null);
      ln.append(dot, el("span", null, e ? e.nombre : (m.bye || (r === 0) ? "—" : "Por definir")), el("em", null, m.bye ? (e ? "pasa" : "") : jugado ? String(total(m, s)) : ""));
      d.appendChild(ln);
    });
    return d;
  }
  let seguro = false;
  function vistaLlave(root){
    const c = actual();
    const top = el("div", "tor-top"), t = el("div");
    t.appendChild(el("h2", null, JUEGOS[T.juego].ico + " " + JUEGOS[T.juego].nombre));
    t.appendChild(el("div", "sub", c ? nombreRonda(c.r) + " · Partido " + (c.i + 1) + " de " + T.llave[c.r].length : "¡Torneo terminado!"));
    top.appendChild(t); root.appendChild(top);

    const g = el("div", "tllave");
    const izq = el("div", "tpanel"), br = el("div", "tbracket");
    T.llave.forEach((ronda, r) => {
      const col = el("div", "tcol"); col.appendChild(el("h4", null, nombreRonda(r)));
      ronda.forEach((m, i) => col.appendChild(tarjetaPartido(m, r, i, c)));
      br.appendChild(col);
    });
    izq.appendChild(br); g.appendChild(izq);

    const der = el("div", "tpanel tahora");
    if (c) {
      const t2 = turnoDe(c), A = T.equipos[c.m.eq[0]], B = T.equipos[c.m.eq[1]];
      if (T.ultimo && T.ultimo.r === c.r && T.ultimo.i === c.i) {
        const u = T.ultimo, ue = T.equipos[c.m.eq[u.s]];
        der.appendChild(el("div", "meta", "Último turno · " + ue.nombre));
        der.appendChild(el("div", "pts", (u.pts >= 0 ? "+" : "−") + Math.abs(u.pts)));
      }
      der.appendChild(el("div", "meta", T.esperando ? "Jugando ahora" : "Le toca a"));
      if (t2.p) der.appendChild(mini(t2.p));
      der.appendChild(el("div", "who", t2.p ? t2.p.nombre : "Jugador"));
      const pill = el("div", "pill"); const pd = el("span", "dot"); pd.style.cssText = "width:14px;height:14px;border-radius:50%;border:2px solid var(--ink);background:" + COLORES[t2.e.color][0];
      pill.append(pd, el("span", null, t2.e.nombre)); der.appendChild(pill);
      der.appendChild(el("div", "meta", "Ronda " + (t2.k + 1) + " de 3 · " + DIFI[t2.k]));
      const b = el("button", "btn main big", T.esperando ? "Preparando…" : "¡A jugar! ▶"); b.type = "button"; b.disabled = !!T.esperando;
      b.onclick = jugarTurno; der.appendChild(b);
      der.appendChild(el("div", "meta", msgAhora)).id = "torMsg";
      const tb = el("table", "trondas"), hd = el("tr");
      hd.append(el("th", null, "Ronda"), el("th", null, A.nombre), el("th", null, B.nombre)); tb.appendChild(hd);
      [0, 1, 2].forEach(k => { const tr = el("tr"); tr.append(el("td", null, (k + 1) + " · " + DIFI[k]), el("td", null, c.m.pts[0][k] ?? "·"), el("td", null, c.m.pts[1][k] ?? "·")); tb.appendChild(tr); });
      const tr = el("tr"); tr.append(el("td", null, "Total"), el("td", null, String(total(c.m, 0))), el("td", null, String(total(c.m, 1)))); tr.style.fontWeight = "700"; tb.appendChild(tr);
      der.appendChild(tb);
    } else {
      der.appendChild(el("div", "who", "¡Terminó!"));
      const b = el("button", "btn main big", "Ver el podio 🏆"); b.type = "button"; b.onclick = () => { T.fase = "podio"; guardar(); render(); }; der.appendChild(b);
    }
    g.appendChild(der); root.appendChild(g);

    const pie = el("div", "tor-foot");
    const bts = [
      ["↺ Repetir turno", repetir, !(T.esperando || (T.ultimo && c && T.ultimo.r === c.r && T.ultimo.i === c.i))],
      ["⏭ Saltar turno (0 pts)", () => { if (T.esperando) anotar(0, 0); else if (c) { T.esperando = { id: "x", r: c.r, i: c.i, s: ORDEN[c.t][0], k: ORDEN[c.t][1] }; anotar(0, 0); } }, !c],
      ["Ver reglas", () => { T.fase = "reglas"; guardar(); render(); }, false],
      [seguro ? "¿Seguro? Se pierde la llave" : "Volver a armar equipos", () => { if (!seguro) { seguro = true; render(); setTimeout(() => { seguro = false; if (visible() && T.fase === "llave") render(); }, 4000); } else { seguro = false; T.fase = "armar"; T.llave = null; T.esperando = null; T.ultimo = null; guardar(); render(); } }, false]
    ];
    bts.forEach(([txt, fn, dis]) => { const b = el("button", "btn", txt); b.type = "button"; b.disabled = dis; b.onclick = fn; pie.appendChild(b); });
    root.appendChild(pie);
  }

  /* ---------- reglas ---------- */
  let carga = "";
  function empezar(){
    T.equipos = T.equipos.filter(e => e.miembros.length);
    crearLlave(); T.fase = "reglas"; T.esperando = null; T.ultimo = null; guardar(); render(); prepararCam();
  }
  async function prepararCam(){
    carga = "cargando"; render();
    try { carga = (await preparar()) === "mano" ? "ok" : "mouse"; } catch (e) { carga = "error"; }
    if (visible() && T.fase === "reglas") render();
  }
  function vistaReglas(root){
    const J = JUEGOS[T.juego];
    const top = el("div", "tor-top"), t = el("div");
    t.appendChild(el("h2", null, J.ico + " " + J.nombre));
    t.appendChild(el("div", "sub", "Torneo por equipos · ¡así se juega!"));
    top.appendChild(t); root.appendChild(top);
    const p = el("div", "tpanel treglas");
    const ol = el("ol");
    J.reglas.concat(REGLAS_COMUNES).forEach(([i, txt]) => { const li = el("li"); li.appendChild(el("b", "i", i)); const s = el("span"); s.innerHTML = txt; li.appendChild(s); ol.appendChild(li); });
    p.appendChild(ol);
    const res = el("div"); res.style.cssText = "display:flex;flex-direction:column;gap:16px";
    res.appendChild(el("h3", null, "Resumen"));
    const nEq = T.equipos.length, nPart = T.llave ? T.llave.reduce((a, r) => a + r.filter(m => !m.bye).length, 0) : 0;
    [["👥", nEq + " equipos de hasta 3"], ["⚔️", nPart + " partidos hasta la final"], ["🥇", "Podio para 1.º, 2.º y 3.º"]].forEach(([i, txt]) => {
      const d = el("div", "tload"); d.style.gap = "14px"; d.append(el("b", null, i), el("span", null, txt)); res.appendChild(d); });
    const ld = el("div", "tload" + (carga === "ok" || carga === "mouse" ? " ok" : ""));
    ld.append(el("i"), el("span", null, carga === "ok" ? "Cámara lista" : carga === "mouse" ? "Sin cámara: se juega con el mouse" : carga === "error" ? "No pude abrir el juego" : "Preparando la cámara… si pregunta, dale permiso"));
    if (carga === "error") { ld.querySelector("i").style.animation = "none"; ld.querySelector("i").style.borderTopColor = "rgba(31,59,44,.2)"; }
    res.appendChild(ld);
    const bt = el("div", "tbtns");
    if (carga === "error" || carga === "mouse") { const r = el("button", "btn", "Reintentar"); r.type = "button"; r.onclick = () => { soltar(); prepararCam(); }; bt.appendChild(r); }
    const go = el("button", "btn main big", "Ver la llave →"); go.type = "button"; go.onclick = () => { T.fase = "llave"; guardar(); render(); };
    bt.appendChild(go); res.appendChild(bt);
    p.appendChild(res); root.appendChild(p);
    const pie = el("div", "tor-foot"); const v = el("button", "btn", "← Volver a los equipos"); v.type = "button";
    v.onclick = () => { T.fase = "armar"; T.llave = null; guardar(); render(); }; pie.appendChild(v); root.appendChild(pie);
  }

  /* ---------- podio ---------- */
  function puestos(){
    const L = T.llave, fin = L[L.length - 1][0];
    if (fin.ganador == null) return [];
    const out = [fin.eq[fin.ganador], fin.eq[1 - fin.ganador]];
    if (L.length >= 2) {
      const semis = L[L.length - 2].filter(m => !m.bye && m.ganador != null).map(m => ({ e: m.eq[1 - m.ganador], p: total(m, 1 - m.ganador) }));
      semis.sort((a, b) => b.p - a.p); if (semis[0]) out.push(semis[0].e);
    }
    return out;
  }
  function vistaPodio(root){
    const top = el("div", "tor-top"), t = el("div");
    t.appendChild(el("h2", null, "🏆 ¡Podio!"));
    t.appendChild(el("div", "sub", JUEGOS[T.juego].nombre + " · ¡Feliz 2027!"));
    top.appendChild(t); root.appendChild(top);
    const pos = puestos(), pod = el("div", "tpodio");
    [[1, "p2", "2"], [0, "p1", "1"], [2, "p3", "3"]].forEach(([k, cls, num]) => {
      const st = el("div", "tstep " + cls), ei = pos[k];
      if (ei != null) {
        const e = T.equipos[ei], avs = el("div", "avs");
        e.miembros.forEach(id => { const p = jug(id); if (p) avs.appendChild(mini(p)); });
        const lbl = el("div", "lbl"); lbl.append(el("div", "team", e.nombre), el("div", "names", e.miembros.map(id => (jug(id) || {}).nombre || "").filter(Boolean).join(" · ")));
        st.append(avs, lbl);
      } else st.style.visibility = k === 2 ? "hidden" : "";
      st.appendChild(el("div", "base", num)); pod.appendChild(st);
    });
    root.appendChild(pod);
    const pie = el("div", "tor-foot");
    if (pos[0] != null) { const b = el("button", "btn main", "📸 Foto de los campeones"); b.type = "button"; b.onclick = () => fotoEquipo(T.equipos[pos[0]]); pie.appendChild(b); }
    [["Revancha (mismos equipos)", () => { crearLlave(); T.fase = "reglas"; T.ultimo = null; guardar(); render(); prepararCam(); }],
     ["Armar equipos nuevos", () => { T.fase = "armar"; T.llave = null; guardar(); render(); }],
     ["Volver a la Sala", () => { location.hash = "#sala"; }]]
      .forEach(([txt, fn]) => { const b = el("button", "btn", txt); b.type = "button"; b.onclick = fn; pie.appendChild(b); });
    root.appendChild(pie);
    if (typeof confetti === "function" && !vistaPodio.hecho) { vistaPodio.hecho = true; confetti(240); setTimeout(() => { vistaPodio.hecho = false; }, 8000); }
  }

  /* ---------- en el celu: palabra secreta ---------- */
  let papel = null;
  window.palabraCel = d => {
    if (!d || typeof myId !== "function" || d.id !== myId() || visible()) return;
    if (d.fin) { if (papel) papel.remove(); papel = null; return; }
    if (!papel) { papel = el("div", "tpapel"); document.body.appendChild(papel); if (navigator.vibrate) navigator.vibrate([120, 60, 120]); }
    if (papel.dataset.p !== d.palabra) { papel.dataset.p = d.palabra; papel.textContent = ""; const c = el("div", "hoja"); c.append(el("small", null, "🤫 Tu palabra secreta"), el("b", null, String(d.palabra)), el("p", null, "Dibujala en el aire con la mano. ¡No hables y que nadie la vea!")); papel.appendChild(c); }
    if (window.canal27) window.canal27.send({ type: "broadcast", event: "vista", payload: { id: d.id } });
  };

  /* ---------- pintar ---------- */
  let nPlayers = -1;
  function render(){
    const root = $("torRoot"); if (!root || !visible()) return;
    root.textContent = "";
    if (T.fase !== "armar" && !T.llave) T.fase = "armar";
    ({ armar: vistaArmar, reglas: vistaReglas, llave: vistaLlave, podio: vistaPodio }[T.fase] || vistaArmar)(root);
    nPlayers = jugadores().length;
  }
  // si entran avatares nuevos mientras se arman los equipos, se ven solos
  setInterval(() => { if (visible() && T.fase === "armar" && jugadores().length !== nPlayers && !document.activeElement.matches("input")) render(); }, 1500);
  window.torneoRender = () => { render(); if (T.fase === "reglas" && carga !== "ok" && carga !== "mouse") prepararCam(); };
  if (T.esperando) T.esperando = null;
  addEventListener("hashchange", () => { if (!visible() && caja) { T.esperando = null; soltar(); carga = ""; } });
  window.torneoIr = juego => {
    if (JUEGOS[juego] && T.juego !== juego) { const eq = (T.equipos || []).map(e => ({ id: e.id, nombre: e.nombre, color: e.color, miembros: e.miembros }));
      T = nuevoT(juego); T.equipos = eq; carga = ""; guardar(); }
    if (location.hash === "#torneo") render(); else location.hash = "#torneo";
  };
})();
