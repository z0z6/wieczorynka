// Odchudzanie modeli: node odchudz.mjs <folder z pełnymi GLB> <folder wynikowy> [nazwa,nazwa]
// 1. Siatka: trzy poziomy w jednym pliku na wspólnych wierzchołkach (pełny, telefon, cień). Granica błędu jest w metrach, a kolory i krągłość liczą się
//    do błędu tak samo jak kształt, więc wzory i błyski zostają na miejscu.
// 2. Animacje: jeden blok liczb zamiast tysięcy osobnych opisów; ścieżki, które nigdy się nie zmieniają, znikają.
// 3. Kompresja meshopt (EXT_meshopt_compression). Nazwy węzłów, kości i materiałów bez zmian.
import fs from 'node:fs'; import path from 'node:path'; import { MeshoptEncoder as ENC, MeshoptSimplifier as SIM } from 'meshoptimizer';
await ENC.ready; await SIM.ready; const [Z, DO, KTO] = process.argv.slice(2); fs.mkdirSync(DO, { recursive: true });
//             postać: błąd w metrach   arena
const POZIOMY = { postac: [.0012, .0040, .014], arena: [.0035, .016] }, WAGA_N = .03, WAGA_K = .4;   // ile metrów błędu „kosztuje” zmiana normalnej lub koloru o 1
const ILE = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }, TYP = { 5121: Uint8Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array, 5122: Int16Array };

function czytaj(f) {
  const d = fs.readFileSync(f), n = d.readUInt32LE(12), j = JSON.parse(d.subarray(20, 20 + n).toString()), bin = d.subarray(28 + n);
  const akc = i => { const a = j.accessors[i], v = j.bufferViews[a.bufferView], k = ILE[a.type], T = TYP[a.componentType], o = (v.byteOffset || 0) + (a.byteOffset || 0), st = v.byteStride || k * T.BYTES_PER_ELEMENT, out = new T(a.count * k); if (a.sparse) throw Error('sparse');
    const b = bin.buffer.slice(bin.byteOffset + o, bin.byteOffset + o + st * (a.count - 1) + k * T.BYTES_PER_ELEMENT), w = new T(b, 0, Math.floor(b.byteLength / T.BYTES_PER_ELEMENT)), s = st / T.BYTES_PER_ELEMENT; for (let q = 0; q < a.count; q++) for (let c = 0; c < k; c++) out[q * k + c] = w[q * s + c]; return { t: out, k, n: a.count, norm: !!a.normalized, ct: a.componentType }; };
  return { j, akc, obraz: i => { const v = j.bufferViews[j.images[i].bufferView]; return bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength); } };
}

class Zapis {
  constructor() { this.cz = []; this.n = 0; this.pelne = 0; this.bv = []; this.ac = []; }
  dopisz(b) { const o = this.n; this.cz.push(Buffer.from(b.buffer, b.byteOffset, b.byteLength)); this.n += b.byteLength; const r = (4 - this.n % 4) % 4; if (r) { this.cz.push(Buffer.alloc(r)); this.n += r; } return o; }
  surowy(b) { const o = this.dopisz(b); this.bv.push({ buffer: 0, byteOffset: o, byteLength: b.byteLength }); return this.bv.length - 1; }
  widok(src, ile, st, mode, filter) { const e = ENC.encodeGltfBuffer(new Uint8Array(src.buffer, src.byteOffset, src.byteLength), ile, st, mode), o = this.dopisz(e), x = { buffer: 0, byteOffset: o, byteLength: e.length, byteStride: st, count: ile, mode, ...(filter ? { filter } : {}) };
    this.bv.push({ buffer: 1, byteOffset: this.pelne, byteLength: ile * st, ...(mode === 'ATTRIBUTES' && st % 4 === 0 ? { byteStride: st } : {}), extensions: { EXT_meshopt_compression: x } }); this.pelne += ile * st + (4 - ile * st % 4) % 4; return this.bv.length - 1; }
  akcesor(bufferView, componentType, count, type, r = {}) { this.ac.push({ bufferView, componentType, count, type, ...r }); return this.ac.length - 1; }
  zlozGLB(j) { j.buffers = [{ byteLength: this.n }, { byteLength: this.pelne, extensions: { EXT_meshopt_compression: { fallback: true } } }]; j.bufferViews = this.bv; j.accessors = this.ac; let s = Buffer.from(JSON.stringify(j)); s = Buffer.concat([s, Buffer.alloc((4 - s.length % 4) % 4, 32)]); const b = Buffer.concat(this.cz), h = Buffer.alloc(20); h.write('glTF'); h.writeUInt32LE(2, 4); h.writeUInt32LE(28 + s.length + b.length, 8); h.writeUInt32LE(s.length, 12); h.write('JSON', 16); const g = Buffer.alloc(8); g.writeUInt32LE(b.length); g.write('BIN\0', 4, 'latin1'); return Buffer.concat([h, s, g, b]); }
}

function siatka(P, akc, W, poz, st) {
  const A = {}; for (const [k, i] of Object.entries(P.attributes)) A[k] = akc(i); let ix = Uint32Array.from(akc(P.indices).t); const n0 = A.POSITION.n, nazwy = Object.keys(A);
  { const m = new Map(), r = new Uint32Array(n0); let n = 0; const z = []; for (let i = 0; i < n0; i++) { let s = ''; for (const k of nazwy) { const a = A[k]; for (let c = 0; c < a.k; c++) s += (k === 'NORMAL' ? Math.round(a.t[i * a.k + c] * 1000) : a.t[i * a.k + c]) + ','; } let q = m.get(s); if (q == null) { m.set(s, q = n++); z.push(i); } r[i] = q; } ix = ix.map(i => r[i]); przerzuc(z); }
  function przerzuc(z) { for (const k of nazwy) { const a = A[k], t = new a.t.constructor(z.length * a.k); z.forEach((i, q) => { for (let c = 0; c < a.k; c++) t[q * a.k + c] = a.t[i * a.k + c]; }); a.t = t; a.n = z.length; } }
  const uprosc = (ix, blad) => { const n = A.POSITION.n, sk = SIM.getScale(A.POSITION.t, 3), kol = A.COLOR_0, uv = A.TEXCOORD_0, K = 3 + (kol ? 3 : 0) + (uv ? 2 : 0), at = new Float32Array(n * K); for (let i = 0; i < n; i++) { for (let c = 0; c < 3; c++) at[i * K + c] = A.NORMAL.t[i * 3 + c]; if (kol) for (let c = 0; c < 3; c++) { const v = kol.t[i * kol.k + c] / (kol.ct === 5126 ? 1 : kol.ct === 5123 ? 65535 : 255); at[i * K + 3 + c] = Math.sqrt(v); } if (uv) for (let c = 0; c < 2; c++) at[i * K + 3 + (kol ? 3 : 0) + c] = uv.t[i * 2 + c]; }
    const w = [WAGA_N, WAGA_N, WAGA_N, ...(kol ? [WAGA_K, WAGA_K, WAGA_K] : []), ...(uv ? [2, 2] : [])].map(x => x / sk); return SIM.simplifyWithAttributes(ix, A.POSITION.t, 3, at, K, w, null, 0, blad, ['ErrorAbsolute'])[0]; };
  let L = [uprosc(ix, poz[0])]; { const [r, n] = ENC.reorderMesh(L[0], true, true); const z = new Array(n); r.forEach((q, i) => { if (q < n) z[q] = i; }); przerzuc(z); }   // reorderMesh przepisuje też indeksy na nowe numery
  for (const b of poz.slice(1)) L.push(uprosc(L[0], b)); for (let i = 1; i < L.length; i++) if (L[i].length < 12) L[i] = L[i - 1];
  const n = A.POSITION.n, wsz = new Uint32Array(L.reduce((a, l) => a + l.length, 0)); let o = 0; for (const l of L) { wsz.set(l, o); o += l.length; } L.forEach((l, i) => st.tri[i] = (st.tri[i] || 0) + l.length / 3); st.bylo += ix.length / 3; st.w += n;
  const at = {}, f = (k, src, ile, S, ct, typ, filtr, r) => { at[k] = W.akcesor(W.widok(src, n, S, 'ATTRIBUTES', filtr), ct, n, typ, r); };
  const p = A.POSITION.t, mi = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i++) { mi[i % 3] = Math.min(mi[i % 3], p[i]); mx[i % 3] = Math.max(mx[i % 3], p[i]); }
  f('POSITION', ENC.encodeFilterExp(p, n, 12, 15, 'SharedComponent'), n, 12, 5126, 'VEC3', 'EXPONENTIAL', { min: mi.map(Math.fround), max: mx.map(Math.fround) });
  { const q = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const a = A.NORMAL.t, l = Math.hypot(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]) || 1; for (let c = 0; c < 3; c++) q[i * 4 + c] = a[i * 3 + c] / l; } f('NORMAL', ENC.encodeFilterOct(q, n, 8, 11), n, 8, 5122, 'VEC3', 'OCTAHEDRAL', { normalized: true }); }
  if (A.COLOR_0) { const a = A.COLOR_0, m = a.ct === 5126 ? 65535 : a.ct === 5123 ? 1 : 257, q = new Uint16Array(n * 4).fill(65535); for (let i = 0; i < n; i++) for (let c = 0; c < Math.min(a.k, 4); c++) { const v = Math.min(65535, a.t[i * a.k + c] * m); q[i * 4 + c] = c === 3 ? v : Math.min(65535, Math.round(v / 65535 * 4095) * 16.00366); } f('COLOR_0', q, n, 8, 5123, 'VEC4', null, { normalized: true }); }
  if (A.JOINTS_0) { f('JOINTS_0', Uint8Array.from(A.JOINTS_0.t), n, 4, 5121, 'VEC4'); const q = new Uint8Array(n * 4), a = A.WEIGHTS_0.t; for (let i = 0; i < n; i++) { const w = [0, 1, 2, 3].map(c => a[i * 4 + c]), s = w.reduce((x, y) => x + y) || 1, r = w.map(x => Math.round(x / s * 255)); r[w.indexOf(Math.max(...w))] += 255 - r.reduce((x, y) => x + y); q.set(r, i * 4); } f('WEIGHTS_0', q, n, 4, 5121, 'VEC4', null, { normalized: true }); }
  if (A.TEXCOORD_0) f('TEXCOORD_0', ENC.encodeFilterExp(A.TEXCOORD_0.t, n, 8, 15, 'Separate'), n, 8, 5126, 'VEC2', 'EXPONENTIAL');
  const maly = n < 65536, I = maly ? Uint16Array.from(wsz) : wsz, indices = W.akcesor(W.widok(I, I.length, maly ? 2 : 4, 'TRIANGLES'), maly ? 5123 : 5125, I.length, 'SCALAR'); return { attributes: at, indices, material: P.material, extras: { lod: L.map(l => l.length) } };
}

/** Wszystkie klipy w dwóch blokach: obroty (kwaterniony) i wektory. Klip: [nazwa, liczba klatek, które ścieżki się ruszają]. */
function ruch(j, akc, W) {
  if (!j.animations?.length) return; const wez = j.nodes, kan = new Map(), klipy = [], spocz = (n, p) => wez[n][p] || (p === 'rotation' ? [0, 0, 0, 1] : p === 'scale' ? [1, 1, 1] : [0, 0, 0]);
  for (const a of j.animations) { const K = { n: a.name, N: 1, s: new Map() }; for (const c of a.channels) { const s = a.samplers[c.sampler], t = akc(s.input), v = akc(s.output), k = v.k; if (Math.abs(t.t[0]) > 1e-4) throw Error('początek klipu ' + a.name); const kl = c.target.node + ' ' + c.target.path; if (!kan.has(kl)) kan.set(kl, { n: c.target.node, p: c.target.path }); let st = true; for (let i = k; i < v.t.length && st; i++) if (Math.abs(v.t[i] - v.t[i % k]) > 2e-5) st = false; K.s.set(kl, { t: t.t, v: v.t, k, st, sch: s.interpolation === 'STEP' }); K.N = Math.max(K.N, Math.round(t.t[t.n - 1] * 30) + 1); } klipy.push(K); }
  // ścieżka stała i równa pozycji spoczynkowej w każdym klipie nic nie wnosi; obroty zostają zawsze, bo gra dokłada do nich własny ruch
  const zost = [...kan].filter(([kl, c]) => c.p === 'rotation' || klipy.some(K => { const s = K.s.get(kl); return s && (!s.st || spocz(c.n, c.p).some((x, i) => Math.abs(x - s.v[i]) > 2e-4)); })).sort((a, b) => (a[1].p === 'rotation' ? 0 : 1) - (b[1].p === 'rotation' ? 0 : 1)), Q = [], V = [], tab = [];
  for (const K of klipy) { let m = ''; for (const [kl, c] of zost) { const s = K.s.get(kl), d = c.p === 'rotation' ? Q : V, k = c.p === 'rotation' ? 4 : 3; if (!s) { m += '0'; d.push(...spocz(c.n, c.p)); continue; } if (s.st) { m += '0'; for (let i = 0; i < k; i++) d.push(s.v[i]); continue; } m += '1'; const n = s.t.length; for (let f = 0, q = 0; f < K.N; f++) { const t = f / 30; while (q < n - 2 && s.t[q + 1] <= t + 1e-4) q++; const u = n < 2 || s.sch ? (s.t[Math.min(q + 1, n - 1)] <= t + 1e-4 ? 1 : 0) : Math.max(0, Math.min(1, (t - s.t[q]) / (s.t[q + 1] - s.t[q]))); for (let i = 0; i < k; i++) { const a = s.v[q * k + i], b = s.v[Math.min(q + 1, n - 1) * k + i]; d.push(Math.abs(u) < 1e-3 ? a : Math.abs(u - 1) < 1e-3 ? b : a + (b - a) * u); } } } tab.push([K.n, K.N, m]); }
  const q = new Float32Array(Q), nq = q.length / 4, v = new Float32Array(V), nv = v.length / 3; return { kanaly: zost.map(([, c]) => [wez[c.n].name, c.p[0]]), klipy: tab, q: W.akcesor(W.widok(ENC.encodeFilterQuat(q, nq, 8, 15), nq, 8, 'ATTRIBUTES', 'QUATERNION'), 5122, nq, 'VEC4', { normalized: true }), ...(nv ? { v: W.akcesor(W.widok(ENC.encodeFilterExp(v, nv, 12, 18, 'Separate'), nv, 12, 'ATTRIBUTES', 'EXPONENTIAL'), 5126, nv, 'VEC3') } : {}) };
}

let S0 = 0, S1 = 0; for (const f of fs.readdirSync(Z).filter(f => f.endsWith('.glb')).sort()) {
  const n = f.slice(0, -4); if (KTO && !KTO.split(',').includes(n)) continue; const { j, akc, obraz } = czytaj(path.join(Z, f)); if (j.extensionsRequired?.includes('EXT_meshopt_compression')) { console.log(n, 'już odchudzony'); continue; }
  const W = new Zapis(), st = { bylo: 0, w: 0, tri: [] }, poz = POZIOMY[j.skins ? 'postac' : 'arena'], out = { asset: { version: '2.0', generator: 'wieczorynka odchudz.mjs' }, extensionsUsed: ['EXT_meshopt_compression', 'KHR_mesh_quantization'], extensionsRequired: ['EXT_meshopt_compression', 'KHR_mesh_quantization'], scene: j.scene || 0, scenes: j.scenes, nodes: j.nodes, materials: j.materials };
  for (const k of ['textures', 'samplers']) if (j[k]) out[k] = j[k]; for (const e of j.extensionsUsed || []) if (!out.extensionsUsed.includes(e)) out.extensionsUsed.push(e);
  out.meshes = j.meshes.map(m => ({ name: m.name, primitives: m.primitives.map(p => siatka(p, akc, W, poz, st)) })); if (j.skins) out.skins = j.skins.map(s => ({ ...s, inverseBindMatrices: (b => W.akcesor(W.surowy(b.t), 5126, b.n, 'MAT4'))(akc(s.inverseBindMatrices)) })); if (j.images) out.images = j.images.map((im, i) => ({ ...im, bufferView: W.surowy(obraz(i)) }));
  const r = ruch(j, akc, W); if (r) out.extras = { ruch: r }; const g = W.zlozGLB(out); fs.writeFileSync(path.join(DO, f), g); const a = fs.statSync(path.join(Z, f)).size; S0 += a; S1 += g.length; console.log(n.padEnd(12), `${a >> 10} -> ${g.length >> 10} kB, trójkąty ${st.bylo} -> ${st.tri.join(' / ')}, wierzchołki ${st.w}${r ? `, ścieżek ${r.kanaly.length}` : ''}`);
}
console.log(`razem ${(S0 / 1e6).toFixed(1)} -> ${(S1 / 1e6).toFixed(1)} MB`);
