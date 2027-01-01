// Dźwięk i muzyka: wszystko syntezowane w Web Audio, bez plików.
import { UTWORY, nuta } from './utwory.js';
let muzOn = true, dist = null, miekko = null; let ctx, master, music, noiseBuf, timer, mode = 'menu', step = 0, nextT = 0, on = true;
const hz = m => 440 * 2 ** ((m - 69) / 12);
function graf() {
  const comp = ctx.createDynamicsCompressor(); master = ctx.createGain(); master.gain.value = on ? .8 : 0; master.connect(comp).connect(ctx.destination);
  music = ctx.createGain(); music.gain.value = muzOn ? .42 : 0; music.connect(master); dist = ctx.createWaveShaper(); { const k = new Float32Array(512); for (let i = 0; i < 512; i++) { const x = i / 256 - 1; k[i] = Math.tanh(x * 5); } dist.curve = k; const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900; const g = ctx.createGain(); g.gain.value = .34; dist.connect(lp).connect(g).connect(music); } miekko = ctx.createBiquadFilter(); miekko.type = 'lowpass'; miekko.frequency.value = 2300; miekko.Q.value = .4; miekko.connect(music);
  noiseBuf = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
}
/** Nagranie melodii do bufora, szybciej niż w czasie rzeczywistym (test głośności i podgląd utworów). */
export async function nagraj(u, M, sek) { const st = [ctx, master, music, dist, miekko, noiseBuf]; const o = ctx = new OfflineAudioContext(1, 32000 * sek, 32000); graf(); const b = 60 / u.bpm / u.kr; for (let i = 0; i * b < sek - .05; i++) zagraj(u, .02 + i * b, i, b, M); [ctx, master, music, dist, miekko, noiseBuf] = st; return (await o.startRendering()).getChannelData(0); }
export function init() {
  if (ctx) { ctx.resume(); return; }
  try { ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch { return; }
  graf();
  window.Pad?.unlockAudio(ctx); nextT = ctx.currentTime + .1; timer = setInterval(schedule, 60);
}
export const setMusic = v => { muzOn = v; if (music) music.gain.setTargetAtTime(v ? .42 : 0, ctx.currentTime, .05); };
export const setOn = v => { on = v; if (master) master.gain.setTargetAtTime(v ? .8 : 0, ctx.currentTime, .03); };
export const setMode = m => { if (m !== mode || m.startsWith('fight')) { mode = m; step = 0; utwor = m.startsWith('fight') ? losuj(m) : null; if (ctx) nextT = Math.max(nextT, ctx.currentTime + .05); } };
// Kolejka melodii: tasowana osobno dla każdego trybu, bez powtórki, póki nie zagrają wszystkie. Pozycja null to dotychczasowy, pierwszy utwór.
let utwor = null, napiecie = false; const kolejka = { lalki: [], mrok: [] }, STARE = { lalki: 'Walc lampki nocnej', mrok: 'Zegar bije trzynastą' };
function losuj(m = mode) { const k = m.endsWith('M') ? 'mrok' : 'lalki', q = kolejka[k]; if (!q.length) { q.push(...[null, ...UTWORY[k]].sort(() => Math.random() - .5)); if (q[0] === utwor && q.length > 1) q.push(q.shift()); } return q.shift(); }
export const tytul = () => utwor?.n || STARE[mode.endsWith('M') ? 'mrok' : 'lalki'];
/** Następna melodia od razu; w menu gra ją na próbę. */
export const nastepna = () => { utwor = losuj(); if (!utwor && !mode.startsWith('fight')) utwor = losuj(); step = 0; if (ctx) nextT = ctx.currentTime + .05; return tytul(); };
/** Końcówka rundy: szybciej i z dodatkowym głosem. */
export const setNapiecie = v => { napiecie = v; };
function tone(t, f, dur, vol, type = 'sine', out = master, f2, att = .004) {
  const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + att); g.gain.exponentialRampToValueAtTime(.0005, t + dur); o.connect(g).connect(out); o.start(t); o.stop(t + dur + .02);
}
function noise(t, dur, vol, type, f, f2, q = 1, out = master) {
  const s = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = noiseBuf; s.loop = true; b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f, t); if (f2) b.frequency.exponentialRampToValueAtTime(f2, t + dur);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0005, t + dur); s.connect(b).connect(g).connect(out); s.start(t, Math.random()); s.stop(t + dur + .02);
}
const FX = {
  swishN: t => noise(t, .16, .30, 'bandpass', 2600, 6200, 2.5), swishP: t => noise(t, .30, .5, 'bandpass', 350, 1100, 1.6),
  hitN: t => { noise(t, .10, .5, 'bandpass', 1800, 500, 1); tone(t, 210, .16, .6, 'triangle', master, 70); },
  hitP: t => { [523, 841, 1307].forEach((f, i) => tone(t, f, .7 - i * .15, .16, 'sine')); tone(t, 130, .3, .9, 'sine', master, 42); noise(t, .14, .5, 'lowpass', 1500, 200); },
  kick: t => { tone(t, 170, .16, .8, 'sine', master, 55); noise(t, .07, .35, 'lowpass', 900); },
  block: t => { [1180, 1790].forEach(f => tone(t, f, .16, .14, 'triangle')); noise(t, .06, .3, 'highpass', 2500); },
  parry: t => { [1568, 2349, 3136, 4186].forEach((f, i) => tone(t + i * .012, f, .9, .15)); noise(t, .2, .35, 'highpass', 4000); },
  crush: t => { noise(t, .4, .6, 'lowpass', 2400, 150); tone(t, 95, .45, .8, 'sine', master, 35); },
  smash: t => { tone(t, 82, .6, 1, 'sine', master, 28); noise(t, .35, .55, 'lowpass', 700, 90); },
  super: t => { [62, 69, 74, 77, 81].forEach((m, i) => tone(t + i * .05, hz(m), 1.0, .14, 'sawtooth')); noise(t, .7, .2, 'bandpass', 400, 5000, 2); },
  fall: t => tone(t, 900, .9, .22, 'sine', master, 160), poof: t => { noise(t, .55, .8, 'lowpass', 900, 120); tone(t, 70, .4, .7, 'sine', master, 34); },
  sleep: t => [[74, 0], [70, .28], [67, .56], [62, .9]].forEach(([m, d]) => bell(t + d, m + 12, .3, master)),
  ui: t => bell(t, 81, .16, master), brak: t => tone(t, 150, .09, .12, 'square', master, 110),
  dodge: t => noise(t, .18, .28, 'bandpass', 900, 2600, 1.4), swishK: t => noise(t, .14, .3, 'bandpass', 700, 1900, 1.8), unik: t => { bell(t, 86, .22, master); bell(t + .06, 93, .22, master); noise(t, .5, .16, 'bandpass', 5200, 500, 2); },
  spec: t => { [69, 74, 81].forEach((m, i) => tone(t + i * .035, hz(m), .45, .13, 'triangle')); noise(t, .3, .14, 'bandpass', 600, 3800, 2); }, upadek: t => { tone(t, 92, .22, .7, 'sine', master, 40); noise(t, .16, .35, 'lowpass', 700, 120); },
  znik: t => noise(t, .4, .4, 'bandpass', 3200, 300, 1.2), rzut: t => noise(t, .16, .32, 'bandpass', 1500, 3400, 2), wrony: t => [0, .11, .2, .33].forEach((d, i) => { tone(t + d, 620 - i * 30, .13, .15, 'sawtooth', master, 430); noise(t + d, .1, .10, 'bandpass', 1500, 1000, 4); }),
  chlup: t => { noise(t, .28, .42, 'lowpass', 2600, 300); tone(t, 320, .16, .25, 'sine', master, 760); }, dzwon: t => { for (let i = 0; i < 9; i++) { tone(t + i * .055, i % 2 ? 1760 : 2093, .12, .2, 'square'); } [523, 1318, 1975].forEach(f => tone(t, f, 1.1, .14)); }, mlot: t => { [1244, 2217].forEach(f => tone(t, f, .5, .18, 'triangle')); tone(t, 120, .25, .8, 'sine', master, 45); },
  wiatr: t => noise(t, .7, .6, 'bandpass', 420, 1900, .8), kamien: t => { [180, 239, 322].forEach((f, i) => tone(t, f, .9, .16, 'sawtooth', master, f * .5, .03)); noise(t + .05, .5, .35, 'bandpass', 900, 240, 1.5); },
  ciemno: t => { tone(t, 220, 1.2, .3, 'sine', master, 52); noise(t, 1.0, .25, 'lowpass', 2200, 140); }, leczy: t => [62, 66, 69, 74].forEach((m, i) => bell(t + i * .08, m + 12, .2, master)),
  ciezki: t => { tone(t, 74, .24, .75, 'sine', master, 34); noise(t, .05, .35, 'highpass', 3000); }, plomien: t => noise(t, .6, .4, 'lowpass', 1800, 260), tik: t => tone(t, 1900, .03, .16, 'square'), bum: t => { noise(t, .7, .9, 'lowpass', 1600, 70); tone(t, 90, .7, 1, 'sine', master, 26); [1568, 2093, 2637].forEach((f, i) => tone(t + i * .03, f, .5, .10, 'triangle')); },
  grzmot: t => { noise(t + .25, 1.8, .5, 'lowpass', 420, 60, .8); tone(t + .25, 55, 1.4, .35, 'sine', master, 28); }, gong: t => { [98, 147.5, 233, 311].forEach((f, i) => tone(t, f, 2.4 - i * .4, .3 - i * .05)); noise(t, .3, .2, 'lowpass', 800, 100); }, koniec: t => { [50, 57, 62, 65].forEach(m => tone(t, hz(m - 12), 2.6, .2, 'sawtooth', master, null, .02)); FX.gong(t); }, go: t => { bell(t, 74, .3, master); bell(t + .02, 81, .3, master); tone(t, 65, .6, .7, 'sine', master, 40); }, step: t => noise(t, .05, .06, 'lowpass', 420),
};
export function sfx(n) { if (ctx && ctx.state === 'running') FX[n]?.(ctx.currentTime); }
function bell(t, m, v, out) { tone(t, hz(m), 1.1, v, 'sine', out); tone(t, hz(m) * 3.01, .35, v * .28, 'sine', out); tone(t, hz(m) * 5.4, .12, v * .12, 'sine', out); }
// 16 taktów na 3/4, d-moll. Akordy, basy, melodia pozytywki (własna).
const CH = [[62,65,69],[62,65,69],[58,62,65],[57,61,64],[62,65,69],[60,64,67],[58,62,65],[57,61,64],[65,69,72],[60,64,67],[55,58,62],[62,65,69],[58,62,65],[55,58,62],[57,61,64],[62,65,69]];
const MEL = '81,0,77,74,0,76,77,0,74,76,0,73,74,77,81,79,0,76,77,74,70,73,0,69,84,0,81,79,0,76,82,79,74,81,0,0,77,79,77,74,0,70,73,76,79,74,0,0'.split(',').map(Number);
// Styl mroczny: 4/4, d frygijskie, kotły, przesterowany bas, chór i dzwon. Też własne.
const MB = [38, 38, 39, 36, 38, 41, 39, 37], MM = '0,0,74,0,0,0,75,0,0,74,0,72,0,0,70,0,0,0,74,0,77,0,75,0,74,0,0,0,69,0,70,0'.split(',').map(Number);
function mrok(t, st, b, walka) {
  const bar = Math.floor(st / 16) % 8, q = st % 16, n = MB[bar], petla = Math.floor(st / 128) % 2;
  if (!walka) { if (q === 0) { [n + 12, n + 19, n + 24].forEach(m => { tone(t, hz(m), b * 17, .07, 'sawtooth', music, null, .6); }); tone(t, hz(n), b * 16, .32, 'sine', music, null, .2); } const m = MM[st % 32]; if (m && bar % 2 === 0) bell(t, m, .16, music); if (q === 8 && bar % 4 === 3) tone(t, 70, .9, .5, 'sine', music, 30); return; }
  if ([0, 3, 6, 10, 11, 14].includes(q)) { tone(t, hz(n), b * 1.5, .55, 'sawtooth', dist); }
  if (q === 0 || q === 6 || q === 10) { tone(t, 105, .32, 1.0, 'sine', music, 36); noise(t, .05, .25, 'lowpass', 600, null, 1, music); } if (q === 4 || q === 12) { noise(t, .17, .42, 'bandpass', 1700, 700, .8, music); tone(t, 180, .10, .3, 'triangle', music, 90); } if (q % 2 === 0) noise(t, .035, .10, 'highpass', 7000, null, 1, music); if (q === 14 && bar % 2) [820, 1230].forEach(f => tone(t, f, .22, .09, 'square', music));
  if (q === 0) [n + 24, n + 31, n + 36].forEach((m, i) => { tone(t, hz(m) * 1.004, b * 15, .05, 'sawtooth', music, null, .12); tone(t, hz(m) * .996, b * 15, .05, 'sawtooth', music, null, .12); }); const m = MM[st % 32]; if (m && (petla || bar > 3)) { tone(t, hz(m), b * 2.4, .11, 'sawtooth', music, null, .02); bell(t, m + 12, .07, music); } if (bar === 7 && q > 7) tone(t, 150 - q * 5, .14, .55, 'sine', music, 60);
}
const INS = {
  dzwonek: (t, m, d, v) => bell(t, m + 12, v * .8, music), dzwon: (t, m, d, v) => { bell(t, m, v, music); tone(t, hz(m - 12) * 1.19, 1.6, v * .3, 'sine', music); },
  akord: (t, m, d, v) => { for (const c of [.9965, 1.0035]) tone(t, hz(m) * c, d * 1.05, v * .30, 'square', miekko, null, .018); tone(t, hz(m - 12), d, v * .22, 'triangle', music, null, .02); },
  skubane: (t, m, d, v) => { tone(t, hz(m), .42, v * .85, 'triangle', music, null, .003); tone(t, hz(m + 12), .14, v * .25, 'sine', music, null, .002); },
  flet: (t, m, d, v) => { tone(t, hz(m + 12), d * 1.02, v * .55, 'sine', music, null, .03); tone(t, hz(m + 24), d * .8, v * .10, 'sine', music, null, .03); noise(t, .05, v * .12, 'bandpass', 3800, null, 2, music); },
  skrzypce: (t, m, d, v) => { for (const c of [.997, 1.003]) tone(t, hz(m) * c, d * 1.15, v * .36, 'sawtooth', miekko, null, .045); },
  organy: (t, m, d, v) => { for (const [k, w] of [[0, .32], [12, .2], [19, .09]]) tone(t, hz(m + k), d * 1.1, v * w, 'square', miekko, null, .015); },
  chor: (t, m, d, v) => { for (const c of [.994, 1.006]) tone(t, hz(m) * c, d * 1.3, v * .26, 'sawtooth', miekko, null, .09); },
  przester: (t, m, d, v) => { tone(t, hz(m), d * 1.1, v * .9, 'sawtooth', dist, null, .008); tone(t, hz(m), d, v * .22, 'sawtooth', music, null, .01); },
};
/** Jeden krok melodii z utwory.js. Forma: temat, temat z drugim głosem, temat oktawę wyżej, powrót. */
function zagraj(u, t, st, b, M) {
  const T = u.takt, nb = u.m.length, bar = Math.floor(st / T) % nb, q = st % T, raz = Math.floor(st / (T * nb)) % 4, ak = u.ak[bar], on = (w, z = 'x') => w[q] === z, g = [ak, ak + 2, ak + 4].map(x => nuta(u, x)), dol = g[0] - 24 + (g[0] > 66 ? -12 : 0) + (g[0] < 57 ? 12 : 0);
  const x = u.m[bar][q]; if (x !== '-' && x !== '0') { let d = 1; while (q + d < T && u.m[bar][q + d] === '-') d++; const m = nuta(u, +x) + (u.polt || 0); INS[u.gra](t, m, d * b, M ? .30 : .27); if (raz % 2) INS[u.wt](t, nuta(u, +x + 2), d * b, M ? .13 : .12); if (raz === 2 || napiecie) bell(t, m + 12, .07, music); }
  const B = u.bas[q]; if (B !== '.') { const n = { 1: 0, 3: g[1] - g[0], 5: 7, 8: 12 }[B]; if (M && u.meta) tone(t, hz(dol + n), b * 1.7, .5, 'sawtooth', dist); else { tone(t, hz(dol + n), b * (M ? 2.4 : 2.1), .46, 'triangle', music); if (M) tone(t, hz(dol + n), b * 1.6, .16, 'sawtooth', dist); } }
  if (on(u.st)) for (const n of g) tone(t, hz(n + (n > 69 ? -12 : 0)), b * 1.3, M ? .06 : .055, 'sawtooth', miekko, null, .008);
  if (M && q === 0) for (const n of [g[0] - 12, g[2] - 12]) tone(t, hz(n), b * T * .96, .045, 'sawtooth', miekko, null, .15);
  if (on(u.w) || (q === 0 && u.w[0] === '1')) { tone(t, M ? 108 : 98, M ? .30 : .24, M ? .95 : .7, 'sine', music, M ? 36 : 48); if (M) noise(t, .04, .2, 'lowpass', 700, null, 1, music); }
  if (on(u.ob)) { noise(t, M ? .17 : .07, M ? .36 : .15, 'bandpass', M ? 1700 : 2600, M ? 700 : 1800, .9, music); if (M) tone(t, 180, .1, .26, 'triangle', music, 90); }
  if (on(u.sz) && (raz > 0 || M)) noise(t, .03, M ? .085 : .06, 'highpass', 7000, null, 1, music); if (u.meta && q === T - 2 && bar % 2) for (const f of [820, 1230]) tone(t, f, .22, .07, 'square', music);
  if (bar % 8 === 7 && q >= T / 2 && q % 2 === 0) tone(t, 170 - q * 5, .14, M ? .45 : .28, 'sine', music, 70);
}
function schedule() {
  if (!ctx || ctx.state !== 'running') return; if (nextT < ctx.currentTime - .5) nextT = ctx.currentTime + .05;
  if (utwor && mode !== 'off') { const u = utwor, M = mode.endsWith('M'), b = 60 / u.bpm / u.kr / (napiecie ? 1.07 : 1); while (nextT < ctx.currentTime + .25) { zagraj(u, nextT, step, b, M); nextT += b; if (++step >= u.takt * u.m.length * 4) { step = 0; if (mode.startsWith('fight')) { utwor = losuj(); return; } } } return; }
  if (mode.endsWith('M')) { const w = mode === 'fightM', b = 60 / (w ? 168 : 84) / 4; while (nextT < ctx.currentTime + .25) { mrok(nextT, step, b, w); nextT += b; step++; } return; }
  const fight = mode === 'fight', beat = fight ? 60 / 168 : 60 / 96;
  while (nextT < ctx.currentTime + .25) {
    const bar = Math.floor(step / 3) % 16, b = step % 3, loop = Math.floor(step / 48) % 2, c = CH[bar], t = nextT, m = MEL[step % 48];
    if (mode !== 'off') {
      if (m) bell(t, m + (fight && loop ? 0 : 0), fight ? .24 : .26, music);
      if (!fight) { bell(t, c[b] , .10, music); }
      else {
        if (b === 0) { tone(t, hz(c[0] - 24), beat * 2.6, .5, 'triangle', music); tone(t, 98, .35, .8, 'sine', music, 48); c.forEach(n => tone(t, hz(n), beat * 3, .06, 'sawtooth', music, null, .09)); if (loop) tone(t, hz(m ? m - 12 : c[2]), beat * 2.8, .10, 'sawtooth', music, null, .05); }
        else { tone(t, hz(c[0] - 12), beat * .7, .2, 'triangle', music); noise(t, .06, .12, 'highpass', 3500, null, 1, music); }
        if (bar % 4 === 3) { tone(t, 140, .2, .5, 'sine', music, 70); tone(t + beat / 2, 120, .2, .4, 'sine', music, 60); }
        for (const h of [0, .5]) tone(t + h * beat, hz(c[(step + h * 2) % 3 | 0] + 12), beat * .4, .045, 'sawtooth', music);
      }
    }
    nextT += beat; step++;
  }
}
// Lektor: głos systemowy, tylko jeśli urządzenie ma polski.
let voiceOn = true; export const setVoice = v => { voiceOn = v; if (!v) try { speechSynthesis.cancel(); } catch {} };
export function say(txt) {
  if (!voiceOn || !on) return; try { const v = speechSynthesis.getVoices().find(v => /^pl/i.test(v.lang)); if (!v) return; speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(txt); u.voice = v; u.lang = v.lang; u.pitch = mode.endsWith('M') ? .1 : .45; u.rate = mode.endsWith('M') ? .72 : .82; speechSynthesis.speak(u); } catch {}
}
