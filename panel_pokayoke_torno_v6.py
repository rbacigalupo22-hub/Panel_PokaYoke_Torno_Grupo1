import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Poka-Yoke · Torno CNC",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Oculta menús y márgenes de Streamlit para que solo se vea el display
st.markdown(
    """
    <style>
        #MainMenu, header, footer {visibility: hidden;}
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }
        iframe {
            display: block;
            width: 100vw;
            height: 100vh;
            border: none;
        }
    </style>
    """,
    unsafe_allow_html=True
)

PANEL = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Poka-Yoke Torno CNC</title>
<style>
:root{color-scheme:dark;
  --bg:#171A1D;--p1:#20252A;--p2:#2A3036;--line:#3A424A;--ink:#EEF1F3;--mut:#A3ADB6;
  --yel:#F2C200;--grn:#2FB466;--amb:#F59F00;--red:#E5383B;--steel:#8C969E;
  --sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.4 var(--sans);overflow-x:clip}
button{font:inherit;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
button:focus-visible{outline:3px solid var(--yel);outline-offset:2px}
.top{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:8px 14px;background:#0F1214;border-bottom:4px solid var(--yel)}
.brand{display:flex;flex-direction:column;margin-right:auto}
.brand b{font-size:20px;letter-spacing:.01em}.brand span{font-size:13px;color:var(--mut)}
.otbox{font:700 18px var(--mono);background:var(--p2);border:1px solid var(--line);border-radius:10px;padding:8px 14px}
.otbox small{display:block;font:600 11px var(--sans);color:var(--mut)}
.seg{display:flex;background:var(--p2);border-radius:12px;padding:4px;border:1px solid var(--line)}
.seg button{border:0;background:transparent;padding:9px 12px;border-radius:9px;font-weight:700;font-size:15px;min-height:46px}
.seg button[aria-pressed=true]{background:var(--yel);color:#111}
.tb{border:1px solid var(--line);background:var(--p2);border-radius:12px;padding:9px 12px;font-weight:700;font-size:15px;min-height:48px}
.tb .n{display:inline-block;min-width:24px;padding:0 6px;margin-left:6px;border-radius:999px;background:var(--yel);color:#111;font-size:13px}
.steps{display:flex;gap:6px;padding:8px 14px;background:#12161A;overflow-x:auto}
.st{flex:1 0 110px;display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:10px;background:var(--p1);border:1px solid var(--line);color:var(--mut);font-weight:700;font-size:14px;white-space:nowrap}
.st i{font-style:normal;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:var(--line);color:var(--ink);font-size:13px}
.st.now{border-color:var(--yel);color:var(--ink)}.st.now i{background:var(--yel);color:#111}
.st.done{color:var(--ink)}.st.done i{background:var(--grn)}
.st.bad{border-color:var(--red);color:var(--ink)}.st.bad i{background:var(--red)}
main{display:grid;grid-template-columns:210px minmax(0,1fr);gap:12px;padding:12px 14px 16px;max-width:1500px;margin:0 auto}
.tower{background:var(--p1);border:1px solid var(--line);border-radius:16px;padding:14px;display:flex;flex-direction:column;align-items:center;gap:12px}
.stack{background:#0B0D0F;border-radius:18px;padding:12px;display:flex;flex-direction:column;gap:10px;border:3px solid #2E343A}
.lp{width:116px;height:84px;border-radius:12px;position:relative;opacity:.22;transition:opacity .15s}
.lp.r{background:radial-gradient(circle at 50% 35%,#FF8A8C,#E5383B 55%,#7A1416)}
.lp.a{background:radial-gradient(circle at 50% 35%,#FFD27A,#F59F00 55%,#7A4C00)}
.lp.g{background:radial-gradient(circle at 50% 35%,#9BF2B9,#2FB466 55%,#0F5530)}
.lp.on{opacity:1;box-shadow:0 0 34px 6px var(--c)}
.lp.r{--c:rgba(229,56,59,.7)}.lp.a{--c:rgba(245,159,0,.6)}.lp.g{--c:rgba(47,180,102,.65)}
.lp.blink{animation:bl 1s steps(2) infinite}@keyframes bl{50%{opacity:.25}}
.pole{width:18px;height:22px;background:#2E343A;border-radius:0 0 4px 4px;margin-top:-12px}
.stt{width:100%;text-align:center;font-weight:900;font-size:20px;line-height:1.15;padding:12px 8px;border-radius:12px;background:var(--p2)}
.stt.ok{background:var(--grn);color:#06210F}.stt.err{background:var(--red)}.stt.amb{background:var(--amb);color:#231500}
.kp4{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%}
.kk{background:var(--p2);border-radius:10px;padding:8px}
.kk b{display:block;font:800 22px var(--mono)}.kk span{font-size:12px;color:var(--mut);line-height:1.2;display:block}
.work{display:flex;flex-direction:column;gap:12px}
.panel{background:var(--p1);border:1px solid var(--line);border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;gap:12px;min-height:500px}
.panel h2{margin:0;font-size:28px;line-height:1.1}
.panel .d{margin:0;color:var(--mut);font-size:17px}
.alarm{border-top:10px solid transparent;border-image:repeating-linear-gradient(45deg,var(--yel) 0 18px,#111 18px 36px) 10}
.btn{min-height:64px;border-radius:14px;border:0;background:var(--yel);color:#111;font-weight:900;font-size:21px;padding:14px 26px}
.btn.g{background:var(--grn);color:#06210F}.btn.r{background:var(--red);color:#fff}.btn.o{background:transparent;border:2px solid var(--line);color:var(--ink)}
.btn:disabled{opacity:.35;cursor:not-allowed}
.row{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.pad{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;align-items:start}
.disp{background:#05150C;border:2px solid #1F3A2A;color:#7CF0A6;border-radius:12px;padding:12px 16px;font:800 40px var(--mono);text-align:right;min-height:78px}
.disp small{display:block;text-align:left;font:600 13px var(--sans);color:#5FB283}
.disp .pre{color:#3F7A57}
.kp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.kp button{min-height:64px;border-radius:12px;border:1px solid var(--line);background:var(--p2);font:800 26px var(--mono)}
.kp button:active{background:var(--line)}
.kp .ok{grid-column:span 3;background:var(--yel);color:#111;border:0;font:900 21px var(--sans)}
.info{background:var(--p2);border-radius:12px;padding:14px;display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:16px}
.info dt{color:var(--mut)}.info dd{margin:0;font-weight:800}
.bars{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.bb{border:2px solid var(--line);background:var(--p2);border-radius:16px;padding:16px;text-align:left;display:flex;flex-direction:column;gap:12px;min-height:200px;justify-content:center}
.bb:hover{border-color:var(--yel)}
.tube{border-radius:9px;background:linear-gradient(#9CA4AA,#5D656B 55%,#33393E);position:relative}
.tube::after{content:"";position:absolute;right:0;top:0;bottom:0;width:20px;border-radius:0 9px 9px 0;background:var(--tip)}
.bb b{font-size:22px}.bb small{color:var(--mut);font-size:15px;line-height:1.3}
.scan{background:#0B0E10;border-radius:14px;display:grid;place-items:center;min-height:250px;padding:12px}
.why{margin:0;padding-left:22px;font-size:18px;line-height:1.5}
.cam{position:relative;height:400px;border-radius:14px;overflow:hidden;background:#000;border:2px solid #0B0D0F}
.cam canvas{position:absolute;inset:0;width:100%;height:100%}
.cam::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px)}
.hud{position:absolute;left:12px;right:12px;color:#E6FFF0;font:700 13px var(--mono);display:flex;justify-content:space-between;gap:10px;z-index:2;text-shadow:0 1px 2px #000}
.hud.t{top:10px}.hud.b{bottom:0;left:0;right:0;padding:8px 12px 10px;flex-direction:column;gap:6px;background:rgba(0,0,0,.62)}
.rec{color:#FF5560}
.prog{height:8px;border-radius:4px;background:rgba(255,255,255,.18);overflow:hidden}.prog i{display:block;height:100%;width:0;background:var(--grn)}
.chk{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.c{background:var(--p1);border:2px solid var(--line);border-radius:12px;padding:10px 12px}
.c small{display:block;color:var(--mut);font-size:12.5px;font-weight:700}
.c b{display:block;font:800 19px var(--mono);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.c.ok{border-color:var(--grn)}.c.ok b{color:var(--grn)}.c.err{border-color:var(--red)}.c.err b{color:var(--red)}
.c.skip b{color:var(--mut);font-size:14px}
.note{font-size:13px;color:var(--mut);margin:0}
.drawer{position:fixed;inset:0;background:rgba(0,0,0,.6);display:none;z-index:20}
.drawer.on{display:block}
.dbox{position:absolute;right:0;top:0;bottom:0;width:min(760px,100%);background:var(--p1);border-left:4px solid var(--yel);padding:18px;overflow:auto}
.dbox h3{margin:0 0 4px;font-size:24px}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:10px}
th,td{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{color:var(--mut);font-size:12px}
td.res{font-weight:800}.res.ok{color:var(--grn)}.res.err{color:var(--red)}.res.amb{color:var(--amb)}
@media (max-width:1300px){.brand span{display:none}.brand b{font-size:17px}}
@media (max-width:980px){main{grid-template-columns:1fr}.tower{flex-direction:row;flex-wrap:wrap;justify-content:center}.stack{flex-direction:row}.lp{width:80px;height:64px}.pole{display:none}.kp4{width:auto;flex:1}.chk{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:640px){.pad,.bars{grid-template-columns:1fr}.chk{grid-template-columns:1fr 1fr}.cam{height:300px}.panel h2{font-size:23px}}
@media (prefers-reduced-motion:reduce){.lp.blink{animation:none}}
</style>
</head>
<body>
<div class="top">
  <div class="brand"><b>Torno CNC · Poka-Yoke</b><span>Panel del operario · demostración con maqueta</span></div>
  <div class="otbox"><small>Orden de trabajo</small><span id="otv">— sin OT —</span></div>
  <div class="seg" role="group" aria-label="Modo"><button id="mOn" aria-pressed="true">Con Poka-Yoke</button><button id="mOff" aria-pressed="false">Sin Poka-Yoke</button></div>
  <button class="tb" id="logb">Registro<span class="n" id="logn">0</span></button>
  <button class="tb" id="snd" aria-pressed="true">Sonido: sí</button>
  <button class="tb" id="rst">Nueva demo</button>
</div>
<div class="steps" id="steps"></div>
<main>
  <aside class="tower" aria-live="polite">
    <div class="stack"><div class="lp r" id="lr"></div><div class="lp a" id="la"></div><div class="lp g" id="lg"></div></div><div class="pole"></div>
    <div class="stt" id="stt">Ingrese la OT</div>
    <div class="kp4">
      <div class="kk"><b id="kd">0</b><span>errores detectados antes del corte</span></div>
      <div class="kk"><b id="kl">0</b><span>errores descubiertos tarde</span></div>
      <div class="kk"><b id="kp">—</b><span>% antes del corte (meta ≥ 90 %)</span></div>
      <div class="kk"><b id="kk">0</b><span>kg de acero perdidos</span></div>
    </div>
  </aside>
  <section class="work">
    <div class="panel" id="pn" aria-live="polite"></div>
    <div class="chk" id="chk"></div>
    <p class="note">Maqueta: las lecturas del sensor de color, de la galga y la cámara interior se simulan en esta pantalla. Pérdidas por error según el escenario simulado del trabajo.</p>
  </section>
</main>
<div class="drawer" id="drw"><div class="dbox">
  <div class="row" style="justify-content:space-between"><div><h3>Registro de verificaciones</h3><p class="note">Se guarda en este dispositivo. Cada fila es una barra o una acción del operario.</p></div><button class="btn o" id="dcl" style="min-height:52px;font-size:17px">Cerrar</button></div>
  <div class="row" style="margin-top:10px"><button class="btn o" id="dcp" style="min-height:52px;font-size:16px">Copiar registro (CSV)</button><button class="btn o" id="ddel" style="min-height:52px;font-size:16px">Borrar registro</button><span class="note" id="dmsg"></span></div>
  <div style="overflow-x:auto"><table><thead><tr><th>Fecha y hora</th><th>OT</th><th>Modo</th><th>Barra</th><th>Colada</th><th>Llave 1</th><th>Ajuste</th><th>Resultado</th></tr></thead><tbody id="lgb"></tbody></table></div>
</div></div>
<script>
{
const $ = id => document.getElementById(id);
const BARS = {
  A: { tip: "AZUL", hex: "#2F6FDB", dia: 280, colada: "187", mat: "AISI 4140 VCL", hint: "correcta" },
  B: { tip: "ROJO", hex: "#D8343F", dia: 280, colada: "552", mat: "AISI 1045", hint: "material equivocado" },
  C: { tip: "AZUL", hex: "#2F6FDB", dia: 300, colada: "187", mat: "AISI 4140 VCL", hint: "medida equivocada" },
};
const COTAS = ["0.01", "0.02", "0.03", "0.05"];
function specFor(n) { const b = { 1: "A", 2: "B", 0: "C" }[n % 3], v = BARS[b]; return { pieza: "Brida", mat: v.mat, dia: v.dia, largo: 250, color: v.tip, colada: v.colada, ajuste: COTAS[n % 4], bar: b }; }
const LOSS = { B: 61, C: 17.9, PAR: 34 };
const CYCLE = 15, KEY = "pokayoke_registro_v1";
const STEPS = ["Orden", "Barra", "Colada", "Parámetro", "Guarda", "Ciclo"];
let S, K = { det: 0, late: 0, kg: 0 }, LOG = [], sound = true, raf = 0, OTD = null;
try { LOG = JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { LOG = []; }
const fresh = (mode, keepOT) => ({ mode, step: keepOT && OTD ? "bar" : "ot", bar: null, color: null, galga: null, colada: null, param: null, guard: false, entry: "", why: [], camT0: 0, result: null, lostKg: 0, lostWhy: "", fix: 0, err: "" });
S = fresh("on");
const fmt = n => (Math.round(n * 10) / 10).toLocaleString("es-PE");
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

// ---------- sonido ----------
const SILENT = (() => { const n = 4410, b = new Uint8Array(44 + n * 2), v = new DataView(b.buffer), w = (o, s) => [...s].forEach((c, i) => b[o + i] = c.charCodeAt(0));
  w(0, "RIFF"); v.setUint32(4, 36 + n * 2, true); w(8, "WAVEfmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 44100, true); v.setUint32(28, 88200, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, "data"); v.setUint32(40, n * 2, true);
  let s = ""; b.forEach(c => s += String.fromCharCode(c)); return "data:audio/wav;base64," + btoa(s); })();
const AU = {
  c: null, m: null, nb: null, M: null, unlocked: false, el: null,
  state() { return !this.c ? "sin iniciar" : this.c.state; },
  init() {
    try {
      if (!this.c) { const C = window.AudioContext || window.webkitAudioContext; this.c = new C(); this.m = this.c.createGain(); this.m.gain.value = 1; this.m.connect(this.c.destination);
        const n = this.c.sampleRate * 2, b = this.c.createBuffer(1, n, this.c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; this.nb = b; }
      if (this.c.state !== "running") { try { this.c.resume(); } catch (e) {} }
      if (!this.unlocked) {
        this.unlocked = true;
        try { if (navigator.audioSession) navigator.audioSession.type = "playback"; } catch (e) {}
        try { const s = this.c.createBufferSource(); s.buffer = this.c.createBuffer(1, 1, 22050); s.connect(this.c.destination); s.start(0); } catch (e) {}
        try { if (!this.el) { this.el = new Audio(SILENT); this.el.loop = true; this.el.volume = .01; this.el.setAttribute("playsinline", ""); } const pr = this.el.play(); if (pr && pr.catch) pr.catch(() => {}); } catch (e) {}
      }
      return true;
    } catch (e) { return false; }
  },
  tone(f, d, type, vol, at, f2) {
    const c = this.c, t = c.currentTime + (at || 0), o = c.createOscillator(), g = c.createGain();
    o.type = type || "sine"; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + d);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol || .15, t + .008); g.gain.exponentialRampToValueAtTime(.0001, t + d);
    o.connect(g); g.connect(this.m); o.start(t); o.stop(t + d + .02);
  },
  burst(d, freq, q, vol, type, at) {
    const c = this.c, t = c.currentTime + (at || 0), s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
    s.buffer = this.nb; f.type = type || "bandpass"; f.frequency.value = freq; f.Q.value = q || 1;
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + d);
    s.connect(f); f.connect(g); g.connect(this.m); s.start(t); s.stop(t + d + .02);
  },
  ui(k) {
    if (!sound || !this.init()) return;
    if (k === "key") { this.tone(1700, .05, "square", .08); this.burst(.02, 3000, 2, .05); }
    else if (k === "ok") { this.tone(880, .12, "sine", .16); this.tone(1320, .2, "sine", .16, .1); }
    else if (k === "ot") { [660, 880, 1100].forEach((f, i) => this.tone(f, .14, "triangle", .14, i * .09)); }
    else if (k === "err") { this.tone(230, .22, "square", .1); this.tone(175, .32, "square", .1, .22); }
    else if (k === "quar") { for (let i = 0; i < 3; i++) { this.tone(700, .22, "sawtooth", .07, i * .45); this.tone(480, .22, "sawtooth", .07, i * .45 + .22); } }
    else if (k === "scan") { this.tone(500, .9, "sine", .06, 0, 1900); for (let i = 0; i < 4; i++) this.tone(2400, .05, "square", .04, .2 + i * .3); }
    else if (k === "guard") { this.burst(.25, 180, .8, .5, "lowpass"); this.tone(85, .25, "sine", .25); this.tone(2600, .03, "square", .05, .18); }
    else if (k === "start") { this.tone(2200, .03, "square", .06); this.burst(.06, 900, 1, .2, "bandpass", .03); this.tone(400, .5, "sine", .05, .1, 1200); }
    else if (k === "chip") { this.tone(2800 + Math.random() * 3200, .05, "sine", .018); }
  },
  machineStart() {
    if (!sound || !this.init() || this.M) return;
    const c = this.c, t = c.currentTime, M = {};
    const osc = (type, f) => { const o = c.createOscillator(); o.type = type; o.frequency.value = f; o.start(t); return o; };
    const gain = (v, dst) => { const g = c.createGain(); g.gain.value = v; g.connect(dst || this.m); return g; };
    const noise = () => { const s = c.createBufferSource(); s.buffer = this.nb; s.loop = true; s.start(t, Math.random()); return s; };
    const flt = (type, f, q) => { const b = c.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q || .7; return b; };
    M.gm = gain(0); M.lpm = flt("lowpass", 520, 1); M.lpm.connect(M.gm);
    M.o1 = osc("sawtooth", 30); M.
// ---------- cabecera ----------
function setMode(m) { S = fresh(m, true); $("mOn").setAttribute("aria-pressed", m === "on"); $("mOff").setAttribute("aria-pressed", m === "off"); render(); }
$("mOn").onclick = () => setMode("on"); $("mOff").onclick = () => setMode("off");
$("rst").onclick = () => { K = { det: 0, late: 0, kg: 0 }; OTD = null; S = fresh(S.mode); render(); };
$("snd").onclick = () => { const was = AU.c && AU.c.state === "running"; if (sound && !was) { AU.unlocked = false; AU.init(); } else sound = !sound; $("snd").setAttribute("aria-pressed", sound); if (sound) { AU.init(); beep("ot"); if (S.step === "run") AU.machineStart(); } else AU.machineStop(); setTimeout(sndLabel, 150); };
render(); sndLabel();
}
</script>
</body>
</html>
'''

components.html(PANEL, height=900, scrolling=True)
