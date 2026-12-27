# Torneo por equipos 2027: sale del torneo de Navidad, pero cada turno se juega en juegos.html (navegador, sin Touch)
X='/home/claude/xrismas/'; s=open(X+'torneo.js',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def corte(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
corte('/* ===== TORNEO','(function(){','/* ===== TORNEO por equipos 2027: Atrapá los deseos / Repasá la línea =====\n   Lo maneja la organizadora desde la compu en #torneo. Cada turno se juega en juegos.html?torneo, dentro de la misma pantalla. */\n')
R('  const TD = "http://localhost:9980";\n',''); R('"xrismas-torneo"','"n27-torneo"')
corte('    repasa: { nombre: "Repasá la línea"','  const REGLAS_COMUNES','''    burbujas: { nombre: "Atrapá los deseos", ico: "⭐", reglas: [
      ["⭐", "<b>Pellizcá</b> (índice + pulgar) los deseos antes de que se escapen por arriba. Tenés <b>30 segundos</b>."],
      ["🔥", "Si atrapás varios seguidos hacés <b>combo</b> y valen más. Las <b>uvas</b> valen doble."],
      ["🦟", "¡No toques al mosquito! Te saca <b>15</b>. Cada deseo que se escapa: <b>−5</b>."]
    ]},
    repasa: { nombre: "Repasá la línea", ico: "✏️", reglas: [
      ["✏️", "<b>Pellizcá</b> y mantené para pintar arriba del dibujo. Los dos equipos repasan el mismo."],
      ["🔍", "Al final un <b>láser</b> revisa cuánto repasaste y qué tan prolijo. Si terminás antes, sumás por el tiempo que sobra."],
      ["❌", "Salirte de la línea resta. Si no terminás el dibujo: <b>−50</b>."]
    ]}
  };
''')
R('repasaste y qué tan prolijo. Si terminás antes, sumás por el tiempo que sobra."],\n      ["❌", "Salirte de la línea resta. Si no terminás el dibujo: <b>−50</b>."]\n    ]}\n','repasaste y qué tan prolijo. Si terminás antes, sumás por el tiempo que sobra."],\n      ["❌", "Salirte de la línea resta. Si no terminás el dibujo: <b>−50</b>."]\n    ]},\n    dibuja: { nombre: "Dibujá y que adivinen", ico: "🎨", reglas: [\n      ["📱", "A quien dibuja le llega la <b>palabra secreta a su celu</b>. ¡Que nadie la vea!"],\n      ["🤏", "<b>Pellizcá</b> y mantené para dibujar en el aire. A la derecha elegís el color o borrás con la esponja 🧽."],\n      ["🗣️", "Su equipo grita qué es. Cuando aciertan, tocá <b>¡Adivinaron!</b> (o Enter): <b>100</b> puntos y <b>3</b> más por cada segundo que sobra."]\n    ]},\n    vidrio: { nombre: "Limpiá el vidrio", ico: "🧽", reglas: [\n      ["✋", "Pasá la mano para desempañar el vidrio. ¡Ojo, que se vuelve a empañar!"],\n      ["🗣️", "Su equipo grita qué hay atrás. Cuando aciertan, tocá <b>¡Adivinaron!</b> (o Enter)."],\n      ["⏱️", "<b>100</b> puntos y <b>3</b> más por cada segundo que sobra. Si no adivinan, 0."]\n    ]}\n')
R('fase: "armar", juego: juego || "repasa"','fase: "armar", juego: juego || "burbujas"')
corte('  // formas de Repasá','  const DIFI','  const FORMAS = [[0, 1, 2], [3, 4, 5], [6, 7]];   // dibujos de juegos.html por dificultad\n')
corte('  const NOMBRES = [','\n','  const NOMBRES = ["Uvas", "Cóndores", "Guanacos", "Flamencos", "Cañitas", "Asadores", "Mosquitos", "Pan Dulces"];')
corte('  async function pedir(ruta){','  /* ---------- armar equipos','''  /* ---------- pantalla de juego: juegos.html adentro, y arriba el personaje de quien juega ---------- */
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

''')
corte('    const pie = el("div", "tor-foot");\n    const libre','  }\n\n  /* ---------- llave','')
corte('  let sondeo = null, msgAhora = "";','  function anotar(','''  let msgAhora = "", latido = null;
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
''')
R('T.esperando = null; clearInterval(sondeo);','T.esperando = null;')
R('    if (T.esperando) { T.esperando = null; guardar(); jugarTurno(); return; }\n','')
R('Jugando… mirá el proyector','Preparando…'); R('''      ["Volver a armar equipos", () => { if (confirm("¿Volver a armar equipos? Se pierde la llave.")) {''','''      [seguro ? "¿Seguro? Se pierde la llave" : "Volver a armar equipos", () => { if (!seguro) { seguro = true; render(); setTimeout(() => { seguro = false; if (visible() && T.fase === "llave") render(); }, 4000); } else { seguro = false;''')
R('false],\n      ["Cerrar Touch", () => pedir("/cerrar").catch(() => {}), false]\n','false]\n')
R('    if (T.esperando) esperarResultado();\n',''); R('  function vistaLlave(root){','  let seguro = false;\n  function vistaLlave(root){')
corte('    cargaTouch = "cargando"; render();','    if (visible()','''    cargaTouch = "cargando"; render();
    try { cargaTouch = (await preparar()) === "mano" ? "ok" : "mouse"; } catch (e) { cargaTouch = "error"; }
''')
R('(cargaTouch === "ok" ? " ok" : "")','(cargaTouch === "ok" || cargaTouch === "mouse" ? " ok" : "")')
R('cargaTouch === "ok" ? "Touch listo" : cargaTouch === "error" ? "No encuentro Touch: abrí botonera.toe" : "Preparando " + J.nombre + " en Touch…"','cargaTouch === "ok" ? "Cámara lista" : cargaTouch === "mouse" ? "Sin cámara: se juega con el mouse" : cargaTouch === "error" ? "No pude abrir el juego" : "Preparando la cámara… si pregunta, dale permiso"')
R('if (cargaTouch === "error") { const r','if (cargaTouch === "error" || cargaTouch === "mouse") { const r'); R('r.onclick = prepararTouch','r.onclick = () => { soltar(); prepararTouch(); }')
R('JUEGOS[T.juego].nombre + " · Xrismas Party"','JUEGOS[T.juego].nombre + " · ¡Feliz 2027!"')
R('pedir("/cerrar").catch(() => {}); location.hash = "#sala";','location.hash = "#sala";')
R('cargaTouch !== "ok") prepararTouch(); };','cargaTouch !== "ok" && cargaTouch !== "mouse") prepararTouch(); };\n  if (T.esperando) T.esperando = null;\n  addEventListener("hashchange", () => { if (!visible() && caja) { T.esperando = null; soltar(); cargaTouch = ""; } });')
s=s.replace('prepararTouch','prepararCam').replace('cargaTouch','carga')
R('Elegí el juego y armá equipos de 3 con los jugadores de la Sala','Elegí el juego y armá equipos de hasta 3 con los personajes de la Sala')
R('    der.appendChild(lista);\n    const bt = el("div", "tbtns"); bt.style.marginTop = "14px";','    const bt = el("div", "tbtns"); bt.style.margin = "0 0 14px";')
R('    der.appendChild(bt); g.appendChild(der);\n    root.appendChild(g);\n','    der.append(bt, lista); g.appendChild(der);\n    root.appendChild(g);\n')
R('    [["Revancha (mismos equipos)"','    if (pos[0] != null) { const b = el("button", "btn main", "📸 Foto de los campeones"); b.type = "button"; b.onclick = () => fotoEquipo(T.equipos[pos[0]]); pie.appendChild(b); }\n    [["Revancha (mismos equipos)"')
# en el celu de quien dibuja: la palabra secreta
R('  /* ---------- pintar ---------- */','  /* ---------- en el celu: palabra secreta ---------- */\n  let papel = null;\n  window.palabraCel = d => {\n    if (!d || typeof myId !== "function" || d.id !== myId() || visible()) return;\n    if (d.fin) { if (papel) papel.remove(); papel = null; return; }\n    if (!papel) { papel = el("div", "tpapel"); document.body.appendChild(papel); if (navigator.vibrate) navigator.vibrate([120, 60, 120]); }\n    if (papel.dataset.p !== d.palabra) { papel.dataset.p = d.palabra; papel.textContent = ""; const c = el("div", "hoja"); c.append(el("small", null, "🤫 Tu palabra secreta"), el("b", null, String(d.palabra)), el("p", null, "Dibujala en el aire con la mano. ¡No hables y que nadie la vea!")); papel.appendChild(c); }\n    if (window.canal27) window.canal27.send({ type: "broadcast", event: "vista", payload: { id: d.id } });\n  };\n\n  /* ---------- pintar ---------- */')
print([w for w in ('Touch','navide','copos','Xris','pedir(','sondeo','confirm(','alert(') if w in s])
open(X+'2027/torneo.js','w',encoding='utf-8').write(s)
c=open(X+'torneo.css',encoding='utf-8').read()
c=c.replace('linear-gradient(#2A5E46 74%,var(--snow) 74%)','linear-gradient(#2A2263,#C8688F 72%,#4F9F5B 73%)').replace('.tpl b{','.tpl b{color:#fff;text-shadow:0 2px 0 var(--ink);').replace('rgba(31,59,44','rgba(43,36,32').replace('rgba(15,46,32','rgba(21,24,74').replace('(proyector + moderadora en la Mac)','2027')
c+='''.tpapel{position:fixed;inset:0;z-index:95;background:#2A2263;display:grid;place-items:center;padding:20px}
.tpapel .hoja{background:var(--panel);border:5px solid var(--ink);border-radius:26px;box-shadow:0 12px 0 var(--ink);padding:30px 22px;text-align:center;max-width:420px;width:100%;color:var(--ink);font-family:var(--pixel)}
.tpapel small{font-size:1.1rem;font-weight:700}.tpapel b{display:block;font-weight:900;font-size:clamp(2.2rem,12vw,3.6rem);line-height:1.08;color:var(--frame);margin:18px 0;text-transform:uppercase;overflow-wrap:anywhere}.tpapel p{margin:0;font-weight:600}
/* pantalla de juego */
.tor-top{background:var(--panel);border:5px solid var(--ink);border-radius:26px;box-shadow:0 8px 0 var(--ink);padding:10px 22px;margin-bottom:8px}
.tor-top h2{color:var(--frame);text-shadow:none;font-size:clamp(1.5rem,2.6vw,2.8rem);line-height:1.15}.tor-top .sub{color:var(--ink);text-shadow:none;font-size:clamp(.95rem,1.25vw,1.3rem)}
.tor-foot{opacity:1;padding-bottom:10px}
.tjuego{position:fixed;inset:0;z-index:80;background:#15184A;visibility:hidden;pointer-events:none}
.tjuego.ver{visibility:visible;pointer-events:auto}
.tjuego iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.tpersona{position:absolute;left:1.6vw;bottom:2.4vh;display:flex;align-items:flex-end;gap:1vw;pointer-events:none}
.tpersona .mini{width:clamp(84px,9.5vw,190px);filter:drop-shadow(0 6px 0 rgba(43,36,32,.45));transform-origin:50% 100%;animation:tbaila 1.1s ease-in-out infinite alternate}
.tpersona.salta .mini{animation:tsalta .5s ease-out,tbaila 1.1s .5s ease-in-out infinite alternate}
.tpersona.sacude .mini{animation:tsacude .45s linear,tbaila 1.1s .45s ease-in-out infinite alternate}
.tpersona .inf{background:var(--panel);border:4px solid var(--ink);border-radius:18px;box-shadow:0 6px 0 var(--ink);padding:10px 14px;display:flex;flex-direction:column;gap:4px;margin-bottom:1vh;color:var(--ink);font-family:var(--pixel);font-weight:700;font-size:clamp(.85rem,1.05vw,1.25rem)}
.tpersona .inf b{font-size:1.5em;line-height:1.05}
.tpersona .eq{align-self:flex-start;border:3px solid var(--ink);border-radius:999px;padding:1px 12px;margin-bottom:4px}
.tpersona .ln{display:flex;align-items:center;gap:8px}.tpersona .ln i{width:12px;height:12px;border-radius:50%;border:2px solid var(--ink)}.tpersona .ln em{font-style:normal;margin-left:auto;padding-left:14px}
@keyframes tbaila{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
@keyframes tsalta{0%,100%{transform:translateY(0)}20%{transform:scale(1.08,.9)}50%{transform:translateY(-16%) scale(.96,1.05)}}
@keyframes tsacude{0%,100%{transform:translateX(0)}20%,60%{transform:translateX(-7%)}40%,80%{transform:translateX(7%)}}
@media (prefers-reduced-motion:reduce){.tpersona .mini{animation:none!important}}
'''
open(X+'2027/torneo.css','w',encoding='utf-8').write(c)
