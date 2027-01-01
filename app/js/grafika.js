// Renderowanie: materiały z teksturami, światło aren, cząstki, smugi, efekty.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ARENY, G } from './dane.js';
export { THREE };
export const V3 = THREE.Vector3, rnd = (a, b) => a + Math.random() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt)), wrap = a => { const r = Math.atan2(Math.sin(a), Math.cos(a)); return r < 1e-4 - Math.PI ? r + 2 * Math.PI : r; };   // dokładnie za plecami: zawsze w tę samą stronę, inaczej o obrocie decydowałby ostatni bit i gra przez internet by się rozjechała
const canvas = document.getElementById('gl');
export const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
export const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(36, 1, .1, 90);
{ const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; }
scene.background = new THREE.Color(0); scene.fog = new THREE.Fog(0, 10, 50);
const hemi = new THREE.HemisphereLight(), key = new THREE.DirectionalLight(), rim = new THREE.DirectionalLight(), pkt = new THREE.PointLight(0xffffff, 0, 24, 1.6); scene.add(hemi, key, rim, pkt);
key.castShadow = true; key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 32 }); key.shadow.bias = -.0006; key.shadow.normalBias = .02; key.shadow.radius = 4;
let pr = Math.min(devicePixelRatio || 1, 2), composer = null, bloom = null; const mobil = matchMedia('(pointer:coarse)').matches; if (mobil) { pr = Math.min(pr, 1.5); key.shadow.mapSize.set(1024, 1024); }
/** Poziom siatki modeli: 0 pełny, 1 na telefon. Wybór gracza w opcjach, domyślnie zależy od urządzenia. */
export const poziom = () => { const j = G.CFG?.jakosc; return j === 'wysoka' ? 0 : j === 'oszczedna' || mobil ? 1 : 0; };
export function resize() { const w = innerWidth, h = innerHeight; renderer.setPixelRatio(pr); renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); composer?.setPixelRatio(pr); composer?.setSize(w, h); } addEventListener('resize', resize); resize();
export function gorzej() { if (composer) { composer.dispose?.(); composer = null; G.bezPoswiaty = true; return true; } if (pr <= .7) return false; pr = Math.max(.7, pr * .8); if (pr <= 1 && key.shadow.mapSize.x > 1024) { key.shadow.mapSize.set(1024, 1024); key.shadow.map?.dispose(); key.shadow.map = null; } resize(); return true; }
export function rysuj() { if (composer) composer.render(); else renderer.render(scene, cam); }
export function poswiata(on) { if (on && !composer && !G.bezPoswiaty) { const rt = new THREE.WebGLRenderTarget(innerWidth * pr, innerHeight * pr, { type: THREE.HalfFloatType, samples: mobil ? 0 : 4 }); composer = new EffectComposer(renderer, rt); composer.addPass(new RenderPass(scene, cam)); bloom = new UnrealBloomPass(new THREE.Vector2(innerWidth / 2, innerHeight / 2), .38, .5, .93); composer.addPass(bloom); composer.addPass(new OutputPass()); resize(); } else if (!on && composer) { composer.dispose?.(); composer = null; } }

// ---------- materiały: kafelek nakładany z trzech stron w pozycji spoczynkowej, więc nie pływa w ruchu ----------
const loader = new THREE.TextureLoader(), texs = {}; const tex = n => texs[n] ||= (() => { const t = loader.load(`tex/${n}.jpg`); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; })();
// nazwa: [kafelek, powtórzeń na metr, szorstkość, metal, siła]
const MAT = { felt: ['felt', 2.6, .96, 0, .75], knit: ['knit', 4.2, .96, 0, 1], linen: ['linen', 4.6, .92, 0, .8], fur: ['fur', 3, .96, 0, .9], leather: ['leather', 3.2, .55, 0, .8], wood: ['wood', 2.2, .5, 0, .6], hammered: ['hammered', 3.6, .3, 1, .8], brushed: ['brushed', 2.4, .25, 1, .55], rust: ['rust', 3.4, .62, .8, .9], straw: ['straw', 2.6, .86, 0, 1], velvet: ['velvet', 3.6, .72, 0, .8], feather: ['feather', 2.6, .8, 0, .9], skin: ['skin', 3.6, .36, 0, .6], stone: ['stone', .55, .95, 0, 1], planks: ['planks', .5, .76, 0, 1], scale: ['scale', 3, .55, 0, .85] };
export const uMrok = { value: 0 };
const szum = (() => { const n = 32, d = new Uint8Array(n ** 3).map(() => Math.random() * 256), t = new THREE.Data3DTexture(d, n, n, n); t.format = THREE.RedFormat; t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = t.wrapT = t.wrapR = THREE.RepeatWrapping; t.unpackAlignment = 1; t.needsUpdate = true; return { value: t }; })();
const NOISE = `uniform highp sampler3D uSzum; float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return texture(uSzum,(i+f+.5)/32.).r;}\n`;   // szum z tekstury: jeden odczyt zamiast ośmiu obliczeń na piksel
function zTekstura(m, t, skala, sila, o = {}) {
  m.onBeforeCompile = s => {
    s.uniforms.uT = { value: tex(t) }; s.uniforms.uSzum = szum; s.uniforms.uMrok = o.scena ? { value: 0 } : uMrok; s.uniforms.uKam = o.kam || { value: 0 }; s.uniforms.uBlysk = o.blysk || { value: 0 };
    s.vertexShader = 'varying vec3 vRest; varying vec3 vRestN;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest=position; vRestN=normal;');
    s.fragmentShader = 'uniform sampler2D uT; uniform float uMrok; uniform float uKam; uniform float uBlysk; varying vec3 vRest; varying vec3 vRestN;\n' + NOISE + s.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
${o.alt ? 'diffuseColor.rgb=mix(diffuseColor.rbg,diffuseColor.gbr,.35);' : ''}
vec3 tp=vRest*${skala.toFixed(3)}, tw=pow(abs(normalize(vRestN)),vec3(4.)); tw/=tw.x+tw.y+tw.z;
vec3 ta=texture2D(uT,tp.zy).xyz, tb=texture2D(uT,tp.xz).xyz, tc=texture2D(uT,tp.xy).xyz; float th=dot(vec3(ta.z,tb.z,tc.z),tw);
diffuseColor.rgb*=.60+.62*th; float brud=0.;
if(uMrok>.01){ brud=smoothstep(.42,.78,n3(vRest*5.)*.62+n3(vRest*17.)*.38)*(1.25-th); float lu=dot(diffuseColor.rgb,vec3(.3,.59,.11)); diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(lu),diffuseColor.rgb,.70)*.74,uMrok); diffuseColor.rgb=mix(diffuseColor.rgb,${o.metal ? 'vec3(.16,.065,.03)' : 'vec3(.035,.026,.022)'},brud*uMrok*${o.metal ? '.75' : '.62'}); }
if(uKam>.01){ float lk=dot(diffuseColor.rgb,vec3(.3,.59,.11)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.93,.96,.92)*(.16+lk*.55)*(.75+.5*n3(vRest*22.)),uKam); }`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor*(1.18-.36*th)+brud*uMrok*.35,.05,1.);`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>\nmetalnessFactor*=1.-brud*uMrok*.7;`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{ vec3 q0=dFdx(-vViewPosition), q1=dFdy(-vViewPosition), qa=cross(q1,normal), qb=cross(normal,q0), dN=vec3(0.); vec3 dx=dFdx(tp), dy=dFdy(tp);
#define TB(uvx,uvy,nn,ww) { vec3 T=qa*uvx.x+qb*uvy.x, B=qa*uvx.y+qb*uvy.y; float d=max(dot(T,T),dot(B,B)); float k=d>0.?inversesqrt(d):0.; dN+=(T*(nn.x*2.-1.)+B*(nn.y*2.-1.))*k*ww; }
TB(dx.zy,dy.zy,ta,tw.x) TB(dx.xz,dy.xz,tb,tw.y) TB(dx.xy,dy.xy,tc,tw.z)
normal=normalize(normal+dN*${(sila * 1.5).toFixed(2)}); }`)
      .replace('#include <opaque_fragment>', `${o.metal ? '' : `float rimv=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.); outgoingLight+=diffuseColor.rgb*rimv*mix(.5,.9,uMrok)*mix(vec3(.8,1.,.98),vec3(1.1,.75,.7),uMrok);`}\nif(uBlysk>.01) outgoingLight=mix(outgoingLight,vec3(1.,.93,.82),uBlysk*.46);\n#include <opaque_fragment>`);
  }; m.customProgramCacheKey = () => ['t', t, skala, sila, o.metal, o.alt, o.scena].join(); return m;
}
// Materiały postaci należą do miejsca w walce (0–3) i służą kolejnym zawodnikom. Dzięki temu pamięć nie rośnie z każdą walką, a karta nie kompiluje shaderów od nowa.
const pule = {}, pula = k => pule[k] ||= { kam: { value: 0 }, blysk: { value: 0 }, mat: {} };
function odsun() { const d = this.geometry.userData.lod, g = this.geometry; g.setDrawRange(d[0] + d[1], d[2]); }
function przywroc() { zakres(this.geometry); }
/** Plik ma kilka poziomów siatki jeden za drugim; rysowany jest wybrany odcinek indeksów, a cień ma własny, najlżejszy. */
function zakres(g) { const d = g.userData.lod; if (!d) return; const p = Math.min(poziom(), d.length - 1); g.setDrawRange(p ? d[0] : 0, d[p]); }
/** Zmiana jakości w opcjach działa od razu, także w trwającej walce. */
export const przelacz = () => { for (const n in GLB) GLB[n].scene.traverse(o => { if (o.isMesh) zakres(o.geometry); }); };
export function ubierz(root, scena, alt, miejsce) {
  const P = scena ? { kam: { value: 0 }, blysk: { value: 0 }, mat: {} } : pula(miejsce + (alt ? 'b' : 'a')), S = p => new THREE.MeshStandardMaterial({ vertexColors: true, ...p }), cache = P.mat, kam = root.userData.kam = P.kam, blysk = root.userData.blysk = P.blysk; kam.value = blysk.value = 0;
  const zrob = n => { if (n === 'glow') return new THREE.MeshBasicMaterial({ vertexColors: true, fog: false }); if (n === 'sky') { const m = new THREE.MeshBasicMaterial({ vertexColors: true, fog: false }); m.color.setScalar(.72); return m; }
    if (n === 'metal') return S({ roughness: .27, metalness: 1, envMapIntensity: 3 }); if (n === 'gloss') return S({ roughness: scena ? .18 : .12, envMapIntensity: scena ? 1.1 : 2 });
    const d = MAT[n] || MAT.felt, me = d[3] > 0; return zTekstura(S({ roughness: d[2], metalness: d[3], envMapIntensity: me ? 2.8 : 1 }), d[0], d[1] * (scena && !['stone', 'planks'].includes(n) ? .3 : 1), d[4], { metal: me, alt, scena, kam, blysk }); };
  root.traverse(o => {
    if (!o.isMesh) return; const n = o.material.name; o.userData.mat = n; o.frustumCulled = !o.isSkinnedMesh; zakres(o.geometry); if (!scena && o.geometry.userData.lod?.length > 2) { o.onBeforeShadow = odsun; o.onAfterShadow = przywroc; } if (/zbroja/.test(o.name) || /zbroja/.test(o.parent?.name || '')) o.userData.zbroja = true;
    if (o.material.map && /^(plansza|tkanina|sciana)/.test(n)) { const t = o.material.map; t.anisotropy = 8; const k = n.split('_')[1]; o.material = new THREE.MeshStandardMaterial({ map: t, roughness: { gloss: .22, hammered: .42 }[k] ?? .92, metalness: k === 'hammered' ? .55 : 0, envMapIntensity: 1.2 }); if (MAT[k] && k !== 'gloss') zTekstura(o.material, MAT[k][0], MAT[k][1] * (k === 'stone' ? .7 : .22), .4, { scena: 1 }); }
    else o.material = cache[n] ||= zrob(n);
    if (!scena) { o.castShadow = n !== 'glow'; o.receiveShadow = true; } else if (n !== 'glow' && n !== 'sky') o.receiveShadow = true;
  });
}

// ---------- pliki ----------
export const GLB = {}; const trwa = {}, ostatnio = [];
const ladowarka = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
/** Animacje leżą w pliku jako dwa bloki liczb (blender/narzedzia/odchudz.mjs). Klipy pokazują wprost na ich kawałki. */
async function klipy(g) {
  const R = g.parser.json.extras?.ruch; if (!R) return; const [q, v] = await Promise.all([R.q, R.v].map(i => i == null ? null : g.parser.getDependency('accessor', i))), Q = new Float32Array(q.count * 4), V = v?.array, czasy = {}; for (let i = 0; i < Q.length; i++) Q[i] = q.array[i] / 32767; let a = 0, b = 0;
  g.animations = R.klipy.map(([nazwa, N, rusza]) => { const t = czasy[N] ||= Float32Array.from({ length: N }, (_, i) => i / 30), jeden = czasy[1] ||= new Float32Array(1); return new THREE.AnimationClip(nazwa, (N - 1) / 30, R.kanaly.map(([kosc, co], i) => { const n = rusza[i] === '1' ? N : 1, c = n > 1 ? t : jeden; if (co === 'r') return new THREE.QuaternionKeyframeTrack(kosc + '.quaternion', c, Q.subarray(a, a += n * 4)); return new THREE.VectorKeyframeTrack(kosc + (co === 't' ? '.position' : '.scale'), c, V.subarray(b, b += n * 3)); })); });
}
/** Zwalnia najdawniej używane modele, żeby długi turniej nie zapełnił pamięci telefonu. `trzymaj`: to, co jest teraz na scenie. */
export function sprzataj(trzymaj) {
  for (const n of trzymaj) { const i = ostatnio.indexOf(n); if (i >= 0) ostatnio.splice(i, 1); ostatnio.push(n); } for (const n in GLB) if (!ostatnio.includes(n)) ostatnio.unshift(n); let nad = ostatnio.length - (mobil ? 9 : 26);
  for (const n of [...ostatnio]) { if (nad <= 0) break; if (trzymaj.includes(n) || !GLB[n]) continue; GLB[n].scene.traverse(o => { if (!o.isMesh) return; o.geometry.dispose(); o.skeleton?.dispose(); if (!GLB[n].animations.length) { o.material.map?.dispose(); o.material.dispose(); } }); delete GLB[n]; ostatnio.splice(ostatnio.indexOf(n), 1); nad--; }
}
/** Kompiluje shadery sceny i efektów pod ekranem wczytywania, żeby pierwszy cios nie szarpnął obrazem. */
export async function rozgrzej(dodatki = []) { const g = new THREE.Group(); for (const o of dodatki) { o.position.set(0, -50, 0); o.scale.setScalar(.001); o.frustumCulled = false; g.add(o); } const ukryte = []; scene.add(g); scene.traverse(o => { if (!o.visible && o.parent === scene) { ukryte.push(o); o.visible = true; } }); const rt = renderer.getRenderTarget(); if (composer) renderer.setRenderTarget(composer.readBuffer); const p = renderer.compileAsync(scene, cam); renderer.setRenderTarget(rt); ukryte.forEach(o => o.visible = false); await Promise.race([p.catch(() => {}), new Promise(r => setTimeout(r, 4000))]); scene.remove(g); }
/** Wczytuje modele na żądanie. postep(0..1) dla paska. */
export async function wczytaj(nazwy, postep) {
  const braki = nazwy.filter(n => !GLB[n]), got = {}, tot = {}; const p = () => { const a = Object.values(got).reduce((x, y) => x + y, 0), b = Object.values(tot).reduce((x, y) => x + y, 0); postep?.(Math.min(1, a / Math.max(b, braki.length * .7e6))); };
  await Promise.all(braki.map(n => trwa[n] ||= (async () => {
    const r = await fetch(`models/${n}.glb`); if (!r.ok) throw new Error(n + ' ' + r.status); tot[n] = +r.headers.get('content-length') || .8e6; got[n] = 0; let buf;
    if (r.body?.getReader) { const rd = r.body.getReader(), ch = []; for (;;) { const { done, value } = await rd.read(); if (done) break; ch.push(value); got[n] += value.length; p(); } buf = await new Blob(ch).arrayBuffer(); } else buf = await r.arrayBuffer();
    const g = await ladowarka.parseAsync(buf, ''); await klipy(g); GLB[n] = g;
  })().finally(() => delete trwa[n]))); postep?.(1);
}

// ---------- arena ----------
let arena = null; const obroty = []; export const swiat = { A: null, blysk: 0, ciemno: 0 };
export function ustawArene(n) {
  const A = ARENY[n]; if (arena) scene.remove(arena); obroty.length = 0; const g = GLB[n].scene; if (!g.userData.ok) { ubierz(g, true); g.userData.ok = 1; } arena = g; scene.add(g); swiat.A = A; swiat.id = n;
  g.traverse(o => { const m = /^obrot_\d+_(z|-?\d+)_(-?\d+)/.exec(o.name); if (m) obroty.push({ o, os: m[1] === 'z' ? new V3(0, 1, 0) : new V3(-Math.cos(+m[1] * Math.PI / 180), 0, Math.sin(+m[1] * Math.PI / 180)), v: +m[2] * .16 }); });
  hemi.color.set(A.hemi[0]); hemi.groundColor.set(A.hemi[1]); key.color.set(A.key[0]); key.position.set(...A.key[2]); rim.color.set(A.rim[0]); rim.position.set(...A.rim[2]); scene.fog.color.set(A.mgla[0]); scene.background.set(A.mgla[0]); scene.fog.near = A.mgla[1]; scene.fog.far = A.mgla[2]; if (A.pkt) { pkt.color.set(A.pkt[0][0]); pkt.position.set(...A.pkt[0][2]); } swiatlo(0); pylStart(A.pyl); dymy.forEach(d => d.visible = !!A.dymy);
}
export function swiatlo(dt) { const A = swiat.A; if (!A) return; swiat.blysk = Math.max(0, swiat.blysk - dt * 3.2); if (A.blysk && Math.random() < dt * .10) { swiat.blysk = 1.2; G.grzmot?.(); } swiat.ciemno = Math.max(0, swiat.ciemno - dt); const c = swiat.ciemno > 0 ? Math.min(1, swiat.ciemno * 2) : 0, k = 1 - .86 * c, b = swiat.blysk > .7 || (swiat.blysk > .2 && swiat.blysk < .45) ? 1 : 0; hemi.intensity = A.hemi[2] * k + b * 1.6; key.intensity = A.key[1] * k + b * 2.5; rim.intensity = A.rim[1] * (1 - .5 * c); scene.environmentIntensity = A.env * k; renderer.toneMappingExposure = A.exp; pkt.intensity = A.pkt ? A.pkt[0][1] * (.85 + .15 * Math.sin(performance.now() / 90) * Math.sin(performance.now() / 37)) : 0; for (const o of obroty) o.o.rotateOnWorldAxis(o.os, o.v * dt); }
// pył w powietrzu
const PN = 260, pyl = { t: '', p: [] }, pGeo = new THREE.BufferGeometry(), pPos = new Float32Array(PN * 3); pGeo.setAttribute('position', new THREE.BufferAttribute(pPos, 3));
const kropka = (() => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), g = x.createRadialGradient(16, 16, 1, 16, 16, 15); g.addColorStop(0, '#fff'); g.addColorStop(.4, '#ffffffcc'); g.addColorStop(1, '#fff0'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c); })();
const pMat = new THREE.PointsMaterial({ map: kropka, size: .05, transparent: true, depthWrite: false, fog: false }), pPts = new THREE.Points(pGeo, pMat); pPts.frustumCulled = false; scene.add(pPts);
const PYL = { kurz: { c: 0xffe9c4, s: .035, o: .5, v: [.06, .02, .06], add: 0 }, swietliki: { c: 0xffe27a, s: .10, o: .9, v: [.3, .12, .3], add: 1 }, iskry: { c: 0xff8a2e, s: .075, o: 1, v: [.35, 1.5, .35], add: 1 }, deszcz: { c: 0xa8c4d8, s: .05, o: .55, v: [.6, -13, .2], add: 0 }, snieg: { c: 0xffffff, s: .075, o: .85, v: [.5, -.75, .4], add: 0 }, banki: { c: 0xe8fbff, s: .13, o: .55, v: [.3, .28, .3], add: 0 }, krople: { c: 0x9fe8e0, s: .05, o: .6, v: [.04, -7, .04], add: 0 }, ogniki: { c: 0x6affb0, s: .10, o: .85, v: [.4, .22, .4], add: 1 }, popiol: { c: 0xd8c0b4, s: .05, o: .55, v: [.3, -.35, .2], add: 0 } };
function pylStart(t) { const q = PYL[t]; pyl.t = t; pMat.color.set(q.c); pMat.size = q.s; pMat.opacity = q.o; pMat.blending = q.add ? THREE.AdditiveBlending : THREE.NormalBlending; pyl.p = Array.from({ length: PN }, () => ({ x: rnd(-9, 9), y: rnd(-3, 7), z: rnd(-9, 9), f: rnd(0, 6), k: rnd(.5, 1.4) })); }
export function pylTick(dt) { const q = PYL[pyl.t]; if (!q) return; const t = performance.now() / 1000; pyl.p.forEach((p, i) => { p.y += q.v[1] * p.k * dt; p.x += (Math.sin(t * .7 + p.f) * q.v[0] + (pyl.t === 'deszcz' ? 2 : 0)) * dt; p.z += Math.cos(t * .6 + p.f * 2) * q.v[2] * dt; if (p.y > 7) p.y = -3; if (p.y < -3.5) { p.y = 7; p.x = rnd(-9, 9); } if (p.x > 9) p.x = -9; pPos[i * 3] = p.x; pPos[i * 3 + 1] = p.y; pPos[i * 3 + 2] = p.z; }); if (pyl.t === 'swietliki' || pyl.t === 'ogniki') pMat.opacity = .65 + .35 * Math.sin(t * 2); pGeo.attributes.position.needsUpdate = true;
  dymy.forEach((d, i) => { if (!d.visible) return; const a = t * .035 * (i % 2 ? 1 : -1) + i * 1.05; d.position.set(Math.cos(a) * (7.5 + i % 3 * 2.4), -1.7 + .4 * Math.sin(t * .3 + i), Math.sin(a) * (7.5 + i % 3 * 2.4)); }); }
const dymTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); for (let i = 0; i < 26; i++) { const X = rnd(34, 94), Y = rnd(44, 84), r = rnd(12, 34), g = x.createRadialGradient(X, Y, 0, X, Y, r); g.addColorStop(0, 'rgba(255,255,255,.10)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); } return new THREE.CanvasTexture(c); })();
const dymy = Array.from({ length: 12 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dymTex, color: 0xa88a8c, transparent: true, opacity: .5, depthWrite: false })); s.scale.set(9, 4.2, 1); s.visible = false; scene.add(s); return s; });

// ---------- cząstki uderzeń ----------
const N = 320, parts = Array.from({ length: N }, () => ({ life: 0 })); let pi = 0;
const bryly = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ roughness: 1 }), N), swiecace = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ fog: false }), N);
for (const m of [bryly, swiecace]) { m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(m); for (let i = 0; i < N; i++) m.setColorAt(i, new THREE.Color(1, 1, 1)); }
export const WATA = [0xf8efd9, 0xf4e7cb, 0xffffff], ISKRA = [0xffd87a, 0xff8a2e, 0xffffff], KURZ = [0x6a5a50, 0x4a3e38, 0x8a7668];
export function burst(p, n, cols, sp = 3, size = .05, g = 5, typ = 0) { // typ: 0 kłaczek, 1 pióro, 2 iskra
  for (let i = 0; i < n; i++) { const q = parts[pi], a = rnd(0, 6.283), e = rnd(-.2, 1); q.p = p.clone(); q.v = new V3(Math.cos(a) * sp * rnd(.3, 1), e * sp, Math.sin(a) * sp * rnd(.3, 1)); q.life = q.max = rnd(.4, .9) * (typ === 1 ? 3 : typ === 2 ? .7 : 1); q.s = size * rnd(.5, 1.5); q.g = g; q.f = typ; q.ph = rnd(0, 6); (q.c ||= new THREE.Color()).set(cols[i % cols.length]); pi = (pi + 1) % N; } }
const dum = new THREE.Object3D(), kier = new V3();
const mkRing = () => { const m = new THREE.Mesh(new THREE.RingGeometry(.86, 1, 56), new THREE.MeshBasicMaterial({ transparent: true, side: 2, depthWrite: false, fog: false })); m.visible = false; scene.add(m); return m; }, rings = Array.from({ length: 8 }, mkRing); let ri = 0;
export function ringFx(p, flat, size = 1.2, col = 0xfff1d0, czas = .32) { const m = rings[ri++ % 8]; m.visible = true; m.position.copy(p); m.t = 0; m.size = size; m.czas = czas; m.material.color.set(col); if (flat) m.rotation.set(-Math.PI / 2, 0, 0); else m.quaternion.copy(cam.quaternion); }
export function efektyTick(dt, tarcie = 1) {
  bryly.count = swiecace.count = 0; for (const q of parts) { if (q.life > 0) { q.life -= dt; q.v.y -= q.g * dt; q.v.multiplyScalar(Math.exp(-(q.f === 1 ? 2.2 : q.f === 2 ? 1.6 : 3) * dt)); q.p.addScaledVector(q.v, dt); if (q.f === 1) q.p.x += Math.sin(q.life * 4 + q.ph) * dt * .5; const s = q.s * Math.min(1, q.life / q.max * 2.5); dum.position.copy(q.p); if (q.f === 2) { dum.lookAt(kier.copy(q.p).add(q.v)); dum.scale.set(s * .35, s * .35, s * (1 + q.v.length() * .55)); } else { dum.rotation.set(q.life * 3 + q.ph, q.ph, q.life * 2); q.f ? dum.scale.set(s * .5, s * .15, s * 1.7) : dum.scale.setScalar(s); } dum.updateMatrix(); const m = q.f === 2 ? swiecace : bryly; m.setMatrixAt(m.count, dum.matrix); m.setColorAt(m.count++, q.c); } } for (const m of [bryly, swiecace]) if (m.visible = m.count > 0) m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true;
  rings.forEach(m => { if (!m.visible) return; m.t += dt / m.czas; const k = 1 - (1 - Math.min(1, m.t)) ** 3; m.scale.setScalar(.15 + k * m.size); m.material.opacity = 1 - m.t; if (m.t >= 1) m.visible = false; });
}
export class Trail {
  constructor([a, b]) { this.N = 36; const g = this.g = new THREE.BufferGeometry(); this.pos = new Float32Array(this.N * 6); this.col = new Float32Array(this.N * 8); g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(this.col, 4)); const ix = []; for (let i = 0; i < this.N - 1; i++) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } g.setIndex(ix); this.m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, side: 2, depthWrite: false, fog: false })); this.m.frustumCulled = false; scene.add(this.m); this.pts = []; this.a = new THREE.Color(a); this.b = new THREE.Color(b); }
  add(p, q) { this.pts.unshift({ p, q, t: 0 }); if (this.pts.length > this.N) this.pts.pop(); }
  tick(dt) { const T = uMrok.value ? .15 : .2; for (const s of this.pts) s.t += dt; this.pts = this.pts.filter(s => s.t < T); const n = this.pts.length; this.m.visible = n > 1; if (n < 2) return; for (let i = 0; i < this.N; i++) { const s = this.pts[Math.min(i, n - 1)], al = Math.max(0, 1 - s.t / T) * .8; s.p.toArray(this.pos, i * 6); s.q.toArray(this.pos, i * 6 + 3); this.a.toArray(this.col, i * 8); this.col[i * 8 + 3] = 0; this.b.toArray(this.col, i * 8 + 4); this.col[i * 8 + 7] = al; } this.g.attributes.position.needsUpdate = this.g.attributes.color.needsUpdate = true; }
  dispose() { scene.remove(this.m); this.g.dispose(); this.m.material.dispose(); }
}
export const zTex = () => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.font = '56px Ranchers, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#f4e7cb'; x.strokeStyle = '#143a34'; x.lineWidth = 8; x.strokeText('Z', 32, 34); x.fillText('Z', 32, 34); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
