// Gra przez internet: pokój z kodem, połączenie wprost między dwoma graczami (WebRTC) i wymiana naciśnięć.
//
// Po sieci nie idzie obraz ani pozycje, tylko to, co kto nacisnął. Obie strony liczą tę samą walkę krok po kroku (60 na sekundę),
// a własny ruch działa z takim samym małym opóźnieniem jak ruch rywala, więc nikt nie jest uprzywilejowany.
// Żeby oba komputery policzyły to samo: krok jest stały, kostka wspólna (ziarno), a stan po każdym kroku zaokrąglany.
// Co pół sekundy strony porównują skrót stanu. Gdyby się różnił, gospodarz przysyła swój i walka idzie dalej.
import { G, POSTACIE, KOLEJNOSC, ARENY, ZASADY, TEMPA, LEVELS, RING, POPRAWKA } from './dane.js';
import { V3, clamp } from './grafika.js';
import { AI, E } from './walka.js';

/** Serwer, który tylko kojarzy graczy po kodzie (ruchy przez niego nie idą). Domyślnie publiczny PeerJS; własny: { host, port, path, secure }. */
const SERWER = window.__siecSerwer || {};
const STRONA = 'https://z0z6.github.io/wieczorynka/', PREFIKS = 'wieczorynka-', ZNAKI = 'ABCDEFGHJKLMNPRSTUWXYZ23456789';
export const KROK = 1 / 60;
const MIN_D = 2, MAX_D = 14, PAMIEC = 900, CISZA = 20000, CISZA_PAUZA = 120000;

/** Czy to naprawdę nazwa z naszych danych (a nie np. „constructor”, które ma każdy obiekt). */
const jest = (zbior, k) => typeof k === 'string' && Object.hasOwn(zbior, k);
const teraz = () => performance.now(), losowyKod = n => Array.from(crypto.getRandomValues(new Uint32Array(n)), x => ZNAKI[x % ZNAKI.length]).join('');
const skrotTekstu = s => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193); return (h >>> 0).toString(36); };
/** Obie strony muszą mieć te same liczby, inaczej walka by się rozjechała. Liczone z danych, a cyfrę z przodu trzeba podnieść przy zmianie zasad w walka.js. */
let wersja = null; const mojaWersja = () => wersja ||= skrotTekstu('2' + JSON.stringify([POSTACIE, ZASADY, TEMPA, LEVELS, RING, POPRAWKA]));

// ---------- wspólna kostka (mulberry32) ----------
const kostka = { s: 0 }, rzut = () => { kostka.s = kostka.s + 0x6D2B79F5 | 0; let t = Math.imul(kostka.s ^ kostka.s >>> 15, 1 | kostka.s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------- stan walki: zaokrąglanie, skrót, zapis i odczyt ----------
const SIATKA = 2 ** 18, zao = v => Math.round(v * SIATKA) / SIATKA;   // sin i cos różnią się między przeglądarkami na ostatnim bicie; to je zrównuje
const LICZBY = ['hp', 'max', 'guard', 'combo', 'comboT', 't', 'dur', 'vy', 'yaw', 'meter', 'jug', 'cd', 'ghost', 'poUniku', 'seria', 'seriaObr', 'spokoj', 'wins', 'obudzony', 'hitT', 'skD', 'falaK', 'dwa', 'fwdT', 'budzi', 'mysli', 'celT'];
const TAKNIE = ['fell', 'did', 'whoosh', 'gr', 'fxDone', 'ratunek', 'dno', 'perf', 'latwe'], OBIEKTY = ['stat', 'inp', 'buf', 'odpor'];
const GRA_L = ['time', 'pt', 'freeze', 'slow', 'slowT', 'round'], GRA_T = ['live', 'over', 'pobudka'];
const wek = (v, f) => { v.x = f(v.x); v.y = f(v.y); v.z = f(v.z); };
function zaokraglij() {
  for (const k of GRA_L) G[k] = zao(G[k]); if (G.zoom) G.zoom.t = zao(G.zoom.t);
  for (const f of G.f) { for (const k of LICZBY) if (typeof f[k] === 'number') f[k] = zao(f[k]); for (const k of OBIEKTY) if (f[k]) for (const q in f[k]) if (typeof f[k][q] === 'number') f[k][q] = zao(f[k][q]); wek(f.pos, zao); wek(f.vel, zao); }
  for (const e of E.lista) { e.t = zao(e.t); wek(e.m.position, zao); if (e.v) wek(e.v, zao); }
  for (const a of G.ai || []) if (a) for (const k in a) if (typeof a[k] === 'number') a[k] = zao(a[k]);
}
function skrot() {
  const s = [kostka.s, G.phase]; for (const k of GRA_L) s.push(G[k]);
  for (const f of G.f) { s.push(f.st, f.mvn, f.celF?.idx, f.uzyte.length); for (const k of LICZBY) s.push(f[k]); for (const k in f.stat) s.push(f.stat[k]); s.push(f.pos.x, f.pos.y, f.pos.z, f.vel.x, f.vel.y, f.vel.z); }
  for (const e of E.lista) if (e.typ !== 'plo') s.push(e.typ, e.t, e.m.position.x, e.m.position.z); return skrotTekstu(s.join());
}
function zapiszStan() {
  return { k: kostka.s, phase: G.phase, g: GRA_L.map(k => G[k]), b: GRA_T.map(k => !!G[k]), win: G.winner?.idx ?? -1, spad: G.fallF?.idx ?? -1,
    f: G.f.map(f => ({ st: f.st, l: LICZBY.map(k => f[k] ?? null), b: TAKNIE.map(k => !!f[k]), o: OBIEKTY.map(k => f[k] || null), p: f.pos.toArray(), v: f.vel.toArray(), sp: f.sp ? (f.sp === f.c.s1 ? 0 : 1) : null, mvn: f.mvn || null, uz: f.uzyte, cel: f.celF?.idx ?? -1, kl: f.curName.replace(/_m$/, ''), kt: f.cur?.time || 0, w: f.root.visible })) };
}
const STANY = Object.fromEntries(['free', 'guard', 'atk', 'hit', 'launch', 'down', 'getup', 'fall', 'sleep', 'stun', 'block', 'parry', 'dodge', 'win'].map(k => [k, 1]));
const czysty = (o, k) => { if (!o || typeof o !== 'object') return k === 'buf' ? null : k === 'inp' ? { f: 0, s: 0, g: false } : {}; const w = {}; for (const q of Object.keys(o).slice(0, 12)) { const v = o[q]; if (typeof v === 'number' && isFinite(v) || typeof v === 'boolean') w[q] = v; else if (q === 'b' && /^[abksud]$/.test(v)) w[q] = v; } return k === 'buf' && !w.b ? null : w; };
/** Odtwarza walkę z przysłanego stanu. Pociski i plamy znikają u obu stron, komputery zaczynają myśleć od nowa. */
function wczytajStan(S) {
  kostka.s = S.k | 0; G.phase = String(S.phase); GRA_L.forEach((k, i) => G[k] = +S.g[i] || 0); GRA_T.forEach((k, i) => G[k] = !!S.b[i]); G.winner = G.f[S.win] || null; G.fallF = G.f[S.spad] || null; G.zoom = null; E.czysc(); G.ai = G.ai.map(a => a && new AI(a.lv));
  S.f.forEach((s, i) => {
    const f = G.f[i]; if (!f) return; f.st = jest(STANY, s.st) ? s.st : 'free'; LICZBY.forEach((k, j) => f[k] = s.l[j] == null ? undefined : +s.l[j]); TAKNIE.forEach((k, j) => f[k] = !!s.b[j]); OBIEKTY.forEach((k, j) => f[k] = czysty(s.o[j], k));
    f.pos.fromArray(s.p); f.vel.fromArray(s.v); f.prev.copy(f.pos); f.pyaw = f.yaw; f.sp = [f.c.s1, f.c.s2][s.sp] || null; f.mvn = typeof s.mvn === 'string' ? s.mvn : null; f.mv = f.sp ? f.ruchSpecjalu(f.sp) : f.mvn && jest(f.c.moves, f.mvn) ? f.c.moves[f.mvn] : null; if (f.st === 'atk' && !f.mv) f.st = 'free'; f.uzyte = s.uz.filter(n => jest(f.c.moves, n)).slice(0, 12); f.celF = G.f[s.cel] || null; f.root.visible = !!s.w; f.cur = null; f.mixer.stopAllAction(); f.play(s.kl, 0, 1, ['free', 'guard'].includes(f.st)); if (f.cur) f.cur.time = +s.kt || 0;
  });
}

// ---------- ramka: to, co gracz trzyma i nacisnął w jednym kroku ----------
const PUSTA = { x: 0, y: 0, g: false, e: false, p: [] };
const pakuj = r => !r.x && !r.y && !r.g && !r.p.length ? (r.e ? 1 : 0) : [Math.round(r.x * 100), Math.round(r.y * 100), (r.e ? 1 : 0) | (r.g ? 2 : 0), ...r.p];
/** Dane z drugiej strony są obce: tu sprowadzamy je do znanych wartości. */
function rozpakuj(q) {
  if (!Array.isArray(q)) return { ...PUSTA, e: q === 1 }; const os = v => clamp(Math.round(+v || 0), -100, 100) / 100, p = [];
  for (const n of q.slice(3, 11)) { if (typeof n === 'string' && /^[abksudc]$/.test(n)) p.push(n); else if (Array.isArray(n) && n[0] === 'd') p.push(['d', os(n[1]), os(n[2])]); }
  return { x: os(q[0]), y: os(q[1]), g: !!(q[2] & 2), e: !!(q[2] & 1), p };
}

export const siec = {
  stan: 'brak',       // brak, otwieram, czekam (gospodarz bez gościa), lacze (gość), pokoj (jesteśmy we dwoje)
  ja: 0,              // 0 gospodarz, 1 gość. Ten sam numer ma moja postać w walce
  kod: '', blad: '', u: null, gra: null, ping: 0,
  ja_: null, on_: null, // { pick, gotowy } moje i drugiej osoby
  na: () => {},       // (zdarzenie, dane) dla main.js
  get on() { return this.stan === 'pokoj'; },
  get link() { const wlasna = /^https?:$/.test(location.protocol) && !/androidplatform/.test(location.host); return (wlasna ? location.href.split('#')[0] : STRONA) + '#pokoj=' + this.kod; },
  czytajKod: s => { const t = String(s || ''), m = /pokoj=([a-z0-9]+)/i.exec(t); return (m ? m[1] : t).toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 5); },

  // ---- pokój ----
  async biblioteka() { if (window.Peer) return; await new Promise((ok, zle) => { const s = document.createElement('script'); s.src = 'vendor/peerjs.min.js'; s.onload = ok; s.onerror = () => zle(new Error('peerjs')); document.head.append(s); }); },
  async zaloz() {
    this.zamknij(); this.zmien('otwieram'); const nr = this.nr; try { await this.biblioteka(); } catch { return this.zamknij('Nie udało się wczytać gry przez internet.'); } if (nr !== this.nr) return;
    this.ja = 0; this.kod = losowyKod(5); const p = this.peer = new window.Peer(PREFIKS + this.kod, { ...SERWER, debug: 0 });
    p.on('open', () => { this.proby = 0; if (this.stan === 'otwieram') this.zmien('czekam'); });
    p.on('connection', c => { if (this.c?.open) return c.on('open', () => { c.send('["pelny"]'); setTimeout(() => c.close(), 400); }); this.c?.close(); this.przyjmij(c); });
    p.on('disconnected', () => this.wroc(p)); p.on('error', e => this.awaria(e, p)); this.limit(15000, 'otwieram', 'Serwer pokojów nie odpowiada. Spróbuj za chwilę.');
  },
  async dolacz(kod) {
    kod = this.czytajKod(kod); this.zamknij(); if (kod.length !== 5) return this.zamknij('Kod pokoju ma pięć znaków.'); this.kod = kod; this.zmien('lacze'); const nr = this.nr; try { await this.biblioteka(); } catch { return this.zamknij('Nie udało się wczytać gry przez internet.'); } if (nr !== this.nr) return;
    this.ja = 1; const p = this.peer = new window.Peer(PREFIKS + 'gosc-' + losowyKod(12), { ...SERWER, debug: 0 });
    p.on('open', () => { if (this.stan === 'lacze' && !this.c) this.przyjmij(p.connect(PREFIKS + kod, { reliable: true, serialization: 'raw', label: 'rozmowa' })); });
    p.on('disconnected', () => this.wroc(p)); p.on('error', e => this.awaria(e, p)); this.limit(20000, 'lacze', 'Nie udało się połączyć. Jedna z sieci może blokować takie połączenia: spróbujcie z innego Wi-Fi albo przez internet z telefonu.');
  },
  limit(ms, stan, blad) { clearTimeout(this.lt); const nr = this.nr; this.lt = setTimeout(() => { if (nr === this.nr && this.stan === stan) this.zamknij(blad); }, ms); },
  /** Serwer kojarzący bywa rozłączany w tle. Trwającej walce to nie szkodzi, a pokój powinien dalej czekać. */
  wroc(p) { if (p !== this.peer || p.destroyed) return; const n = this.proby = (this.proby || 0) + 1; if (n > 8 && !this.on) return this.zamknij('Serwer pokojów nie odpowiada. Spróbuj za chwilę.'); setTimeout(() => { if (p === this.peer && p.disconnected && !p.destroyed) p.reconnect(); }, Math.min(8000, 500 * 2 ** n)); },
  awaria(e, p) {
    if (p !== this.peer) return; const t = e?.type; if (t === 'unavailable-id' && this.ja === 0 && this.stan === 'otwieram') return this.zaloz(); if (this.on || (this.stan === 'czekam' && t !== 'browser-incompatible')) return;
    this.zamknij(t === 'peer-unavailable' ? `Nie ma pokoju ${this.kod}. Sprawdź kod i czy druga osoba ma nadal otwartą grę.` : t === 'browser-incompatible' ? 'Ta przeglądarka nie obsługuje gry przez internet.' : 'Serwer pokojów nie odpowiada. Sprawdź internet i spróbuj za chwilę.');
  },
  przyjmij(c) {
    this.c = c; const moj = () => this.c === c;
    c.on('open', () => { if (!moj()) return; this.slyszane = teraz(); this.pingi = [];
      // Osobny kanał bez powtórek dla ruchów: zgubiony pakiet nie wstrzymuje następnych, bo każdy niesie też poprzednie, jeszcze niepotwierdzone ruchy.
      try { const k = this.k = c.peerConnection.createDataChannel('ruchy', { negotiated: true, id: 77, ordered: false, maxRetransmits: 0 }); k.onmessage = e => { if (moj()) this.odbierz(e.data); }; } catch { this.k = null; }
      this.wyslij('czesc', mojaWersja()); clearInterval(this.puls); this.puls = setInterval(() => this.tetno(), 1000); });
    c.on('data', d => { if (moj()) this.odbierz(d); }); c.on('close', () => { if (moj()) this.zerwane(); }); c.on('error', () => { if (moj() && this.on) this.zerwane(); });
  },
  wyslij(...m) { try { if (this.c?.open) this.c.send(JSON.stringify(m)); } catch { /* zerwane: obsłuży zdarzenie close */ } },
  szybko(...m) { const s = JSON.stringify(m); try { if (this.k?.readyState === 'open') this.k.send(s); else if (this.c?.open) this.c.send(s); } catch { /* jw. */ } },
  tetno() { this.szybko('?', Math.round(teraz())); if (teraz() - this.slyszane > (G.paused || !this.gra ? CISZA_PAUZA : CISZA)) this.zerwane(); else if (this.on) this.na('ping', this.ping); },
  zmien(s) { this.stan = s; this.na('stan', s); },
  zerwane() { if (!this.c) return; const byl = this.on, c = this.c; this.c = null; clearInterval(this.puls); this.koniecGry(); this.k = null; this.u = null; try { c.close(); } catch { /* już zamknięte */ }
    if (this.ja === 0 && this.peer && !this.peer.destroyed) { this.blad = byl ? 'Druga osoba się rozłączyła. Może wrócić tym samym linkiem.' : ''; this.zmien('czekam'); } else { const kod = this.kod; this.zamknij(byl ? 'Połączenie zostało przerwane. Możesz wrócić do tego samego pokoju.' : this.blad || 'Nie udało się połączyć.'); this.kod = kod; return; } this.na('rozlaczenie', byl); },
  /** Sprzątanie. Bez `blad` to zwykłe wyjście z pokoju. */
  zamknij(blad = '') { const byl = this.on; this.nr = (this.nr || 0) + 1; clearTimeout(this.lt); clearInterval(this.puls); if (this.c) this.wyslij('pa'); const c = this.c, p = this.peer; this.c = this.k = this.peer = null; this.koniecGry(); this.u = null; this.blad = blad; if (p) setTimeout(() => { try { c?.close(); p.destroy(); } catch { /* już zamknięte */ } }, c ? 150 : 0); this.zmien('brak'); if (byl && blad) this.na('rozlaczenie', true); },

  // ---- rozmowa przed walką ----
  /** Wszystko, co przychodzi, jest obce. Zła wiadomość najwyżej kończy połączenie, nigdy nie zawiesza gry. */
  odbierz(d) { try { this.czytajWiadomosc(d); } catch (e) { console.warn('Zła wiadomość od drugiej strony', e); if ((this.zle = (this.zle || 0) + 1) > 3 || this.gra) this.zerwane(); } },
  /** Limit: uczciwa gra wysyła ok. 60 wiadomości na sekundę. */
  zaDuzo(n) { const s = Math.floor(teraz() / 1000); if (this.sek !== s) { this.sek = s; this.ileW = this.ileB = 0; } this.ileW++; this.ileB += n; return this.ileW > 600 || this.ileB > 600000; },
  czytajWiadomosc(d) {
    if (typeof d !== 'string' || d.length > 60000 || this.zaDuzo(d.length)) return; let m; try { m = JSON.parse(d); } catch { return; } if (!Array.isArray(m)) return; this.slyszane = teraz(); const [t, a, b, c] = m;
    if (t === 'r') return this.ruchy(m); if (t === '?') return Number.isFinite(a) && this.szybko('!', a); if (t === '!') { const r = teraz() - a; if (r >= 0 && r < 5000) { this.pingi.push(r); if (this.pingi.length > 9) this.pingi.shift(); this.ping = Math.round([...this.pingi].sort((x, y) => x - y)[this.pingi.length >> 1]); } return; }
    if (t === 'pelny') return this.zamknij('W tym pokoju są już dwie osoby.'); if (t === 'pa') { const c = this.c; return c && this.zerwane(); } if (t === 'wersja') return this.zamknij('Macie różne wersje gry. Najprościej, żeby obie osoby otworzyły ją w przeglądarce i odświeżyły stronę.');
    if (t === 'czesc') { if (a !== mojaWersja()) { this.wyslij('wersja'); return setTimeout(() => this.zamknij('Macie różne wersje gry. Najprościej, żeby obie osoby otworzyły ją w przeglądarce i odświeżyły stronę.'), 200); } if (this.on) return; clearTimeout(this.lt); this.blad = ''; this.ja_ = { pick: KOLEJNOSC[0], gotowy: false }; this.on_ = { pick: KOLEJNOSC[1], gotowy: false }; this.u = this.na('ustawienia'); this.zmien('pokoj'); this.ogloc(); if (this.ja === 0) this.ustaw({}); return; }
    if (!this.on) return;
    if (t === 'ja') { const byl = this.on_.gotowy; if (jest(POSTACIE, a)) this.on_.pick = a; this.on_.gotowy = !!b; this.na('druga', !byl && this.on_.gotowy); return this.sprobuj(); }
    if (t === 'ust' && this.ja === 1) { this.u = this.sprawdz(a); return this.na('ust'); }
    if (t === 'start' && this.ja === 1) return this.zacznij(a); if (t === 'mam' && this.gra?.nr === a) { this.gra.ona = true; return this.ruszaj(); }
    if (t === 'pauza' || t === 'dalej' || t === 'wybor') { if (t === 'wybor') { this.koniecGry(); this.ja_.gotowy = this.on_.gotowy = false; } return this.na(t); }
    if (!this.gra?.trwa || this.gra.nr !== a) return;
    if (t === 'd') this.d = clamp(b | 0, this.d, MAX_D); else if (t === 'h') this.porownaj(b, c, m[4]); else if (t === 'z' && this.ja === 1) this.naprawione(b | 0, c | 0, m[4]); else if (t === 'w' && this.ja === 1) this.gra.wynik = { krok: b | 0, kto: Number.isInteger(c) ? c : -1, wins: Array.isArray(m[4]) ? m[4] : [] };
  },
  /** Ustawienia pokoju przychodzą z sieci, więc zostaje tylko to, co gra zna. */
  sprawdz(q) { q = q && typeof q === 'object' ? q : {}; const s = q.styl === 'mrok' ? 'mrok' : 'lalki'; return { styl: s, tryb: q.tryb === 5 ? 5 : 2, tempo: jest(TEMPA, q.tempo) ? q.tempo : 'ostre', level: jest(LEVELS, q.level) ? q.level : 'normalny', arena: jest(ARENY, q.arena) && ARENY[q.arena].styl === s ? q.arena : 'losowa', kom: [0, 1].map(i => jest(POSTACIE, q.kom?.[i]) ? q.kom[i] : KOLEJNOSC[i + 2]) }; },
  ustaw(z) { if (this.ja !== 0 || !this.on) return; this.u = this.sprawdz({ ...this.u, ...z }); this.wyslij('ust', this.u); this.na('ust'); },
  ogloc() { this.wyslij('ja', this.ja_.pick, this.ja_.gotowy); },
  postac(id) { this.ja_.pick = id; this.ogloc(); }, gotowy(v = !this.ja_.gotowy) { this.ja_.gotowy = v; this.ogloc(); this.sprobuj(); }, wybor() { this.koniecGry(); this.ja_.gotowy = this.on_.gotowy = false; this.wyslij('wybor'); },
  sprobuj() {
    if (this.ja !== 0 || !this.on || !this.ja_.gotowy || !this.on_.gotowy || this.gra?.trwa === false) return; const pula = Object.keys(ARENY).filter(a => ARENY[a].styl === this.u.styl), u = this.u;
    const roz = this.pingi.length ? Math.max(...this.pingi) - Math.min(...this.pingi) : 0, d = clamp(Math.ceil((this.ping / 2 + Math.min(roz / 2, 40)) / 1000 / KROK) + 1, MIN_D, 10);
    const m = { nr: (this.licznik = (this.licznik || 0) + 1), u, ids: [this.ja_.pick, this.on_.pick, ...(u.tryb === 5 ? u.kom : [])], arena: u.arena === 'losowa' ? pula[Math.random() * pula.length | 0] : u.arena, ziarno: crypto.getRandomValues(new Uint32Array(1))[0], d }; this.wyslij('start', m); this.zacznij(m);
  },

  // ---- walka ----
  zacznij(m) {
    const u = this.sprawdz(m?.u), ids = m?.ids; if (!Array.isArray(ids) || ids.length !== (u.tryb === 5 ? 4 : 2) || !ids.every(i => jest(POSTACIE, i)) || !jest(ARENY, m.arena) || ARENY[m.arena].styl !== u.styl) return this.zamknij('Druga strona przysłała dane, których gra nie rozumie.');
    this.koniecGry(); this.u = u; this.ja_.gotowy = this.on_.gotowy = false; this.gra = { nr: m.nr | 0, trwa: false, ona: false, jaMam: false, wynik: null }; this.d = clamp(m.d | 0, MIN_D, MAX_D); this.krok = 0; this.nast = 0; this.potw = -1; this.ost = -1; this.moje = new Map(); this.jego = new Map(); this.kolejka = []; this.ramki = [PUSTA, PUSTA]; this.akum = 0; this.ichZapas = null; this.roznica = 0; this.zaciecia = []; this.stoi = 0; this.era = 0; this.napraw = 0; this.skroty = new Map(); this.ichSkroty = new Map(); this.opoznien = 0; this.doWyslania = new Map(); this.wyslane = 0;
    kostka.s = m.ziarno | 0; this.na('start', { tryb: u.tryb, ids, arena: m.arena });
  },
  /** Obie strony mają wczytane modele. Woła G.start; obietnica spełnia się, gdy można ruszać. */
  wczytane() { const g = this.gra; if (!g) return Promise.reject(new Error('rozlaczenie')); g.jaMam = true; this.wyslij('mam', g.nr); return new Promise((ok, zle) => { g.ok = ok; g.zle = zle; this.ruszaj(); }); },
  ruszaj() { const g = this.gra; if (!g?.jaMam || !g.ona || g.trwa || !g.ok) return; g.trwa = true; G.kosc = rzut; g.ok(); },
  koniecGry() { const g = this.gra; this.gra = null; G.kosc = Math.random; g?.zle?.(new Error('rozlaczenie')); },
  /** `n`: przycisk albo ['d', x, y]. `stan`: co było trzymane w chwili naciśnięcia, bo do najbliższego kroku mogło już zostać puszczone. */
  nacisnij(n, stan) { if (this.kolejka.length < 8) this.kolejka.push({ n: typeof n === 'string' ? n : [n[0], Math.round(n[1] * 100), Math.round(n[2] * 100)], stan }); },

  /** Jeden obrót pętli: liczy tyle kroków, ile minęło czasu i na ile pozwalają ruchy drugiej strony. Zwraca czas do animacji. */
  obrot(dt, probka, wykonaj) {
    if (Math.abs(dt - KROK) < .0035) dt = KROK; this.akum = Math.min(this.akum + dt * this.tempo(), KROK * 6); let s = 0;
    while (this.akum > KROK * .98 && G.screen === 'fight' && !G.paused) {
      this.probkuj(probka); if (this.ost < this.krok) { this.zaciecie(dt); this.akum = Math.min(this.akum, KROK * 3); break; } if (this.stoi) { this.stoi = 0; this.na('ping', this.ping); }
      this.akum -= KROK; const a = this.moje.get(this.krok), b = this.jego.get(this.krok); this.ramki = this.ja ? [b, a] : [a, b]; s += wykonaj(this.ramki); if (!this.gra) return s; zaokraglij(); this.krok++;
      if (this.krok % 30 === 0) { const h = skrot(); this.skroty.set(this.krok, h); this.wyslij('h', this.gra.nr, this.era, this.krok, h); this.sprawdzSkrot(this.krok); } this.moje.delete(this.krok - PAMIEC); this.jego.delete(this.krok - PAMIEC); this.skroty.delete(this.krok - PAMIEC);
      if (G.screen === 'result' && this.ja === 0) this.wyslij('w', this.gra.nr, this.krok, G.winner?.idx ?? -1, G.f.map(f => f.wins));
    }
    const w = this.gra.wynik; if (w && G.screen === 'fight' && this.stoi && teraz() - this.stoi > 1500) { G.f.forEach((f, i) => f.wins = w.wins?.[i] | 0); this.na('wynik', G.f[w.kto] || null); } return s;
  },
  probkuj(probka) { while (this.nast <= this.krok + this.d) { const q = probka(), k = this.kolejka.splice(0, 8); for (const { stan: t } of k) { q.g ||= t.g; if (!q.x && !q.y) { q.x = t.x; q.y = t.y; } } q.p = k.map(w => w.n); const z = pakuj(q); this.moje.set(this.nast++, rozpakuj(z)); this.doWyslania.set(this.nast - 1, z); } },
  /** Wołane co klatkę, także na ekranie wyniku, żeby ostatnie ruchy na pewno dotarły. */
  dosylaj() { if (!this.gra?.trwa) return; const t = teraz(), W = this.doWyslania, od = this.potw + 1, pilne = this.nast > this.wyslane; if (!pilne && (od >= this.nast && !this.stoi || t - (this.kiedy || 0) < 40)) return; this.kiedy = t; this.wyslane = this.nast; const r = []; for (let i = od; i < this.nast && r.length < 60; i++) r.push(W.get(i) ?? 0); this.szybko('r', this.gra.nr, od, r, this.ost, Math.max(0, this.ost - this.krok)); },
  ruchy([, nr, od, r, potw, zapas]) {
    if (this.gra?.nr !== nr || !Array.isArray(r) || !Number.isInteger(od) || od < 0 || od > this.krok + 400) return; r.slice(0, 60).forEach((q, i) => { const k = od + i; if (k > this.ost && !this.jego.has(k)) this.jego.set(k, rozpakuj(q)); }); const byl = this.ost; while (this.jego.has(this.ost + 1)) this.ost++;
    if (Number.isInteger(potw) && potw > this.potw && potw < this.nast) { for (let i = this.potw + 1; i <= potw; i++) this.doWyslania.delete(i); this.potw = potw; } if (this.ost > byl && zapas >= 0) { this.ichZapas = Math.min(zapas, 30); this.roznica += ((this.ichZapas - (this.ost - this.krok)) - this.roznica) * .05; } if (r.length && od + r.length - 1 <= byl) this.potwierdz();
  },
  /** Druga strona powtarza ruchy, które już mamy: nasze potwierdzenie zaginęło. */
  potwierdz() { if (teraz() - (this.potwT || 0) < 40) return; this.potwT = teraz(); this.szybko('r', this.gra.nr, this.nast, [], this.ost, Math.max(0, this.ost - this.krok)); },
  /** Kto jest z krokiem do przodu, ten odrobinę zwalnia, żeby druga strona nie musiała czekać. */
  tempo() { return this.roznica > 1 ? 1 - Math.min(.04, (this.roznica - 1) * .012) : 1; },
  zaciecie() { const t = teraz(); if (!this.stoi) { this.stoi = t; if (this.krok > 90) { this.zaciecia = this.zaciecia.filter(q => t - q < 3000); this.zaciecia.push(t); if (this.zaciecia.length >= 3 && this.d < MAX_D) { this.d++; this.opoznien++; this.zaciecia = []; this.wyslij('d', this.gra.nr, this.d); } } } else if (t - this.stoi > 700) this.na('czekam'); },

  // ---- pilnowanie zgodności ----
  porownaj(era, krok, h) { if (era !== this.era || typeof h !== 'string' || h.length > 12 || !Number.isInteger(krok) || Math.abs(krok - this.krok) > PAMIEC || this.ichSkroty.size > 200) return; this.ichSkroty.set(krok, h); this.sprawdzSkrot(krok); },
  sprawdzSkrot(k) { const a = this.skroty.get(k), b = this.ichSkroty.get(k); if (!a || !b) return; this.ichSkroty.delete(k); if (a !== b && this.ja === 0 && G.f) { this.napraw++; this.era++; this.skroty.clear(); this.ichSkroty.clear(); const S = JSON.parse(JSON.stringify(zapiszStan())); wczytajStan(S); this.wyslij('z', this.gra.nr, this.era, this.krok, S); } },
  naprawione(era, krok, S) { if (!G.f || !S?.f || S.f.length !== G.f.length || krok < 0) return; if (G.screen === 'result') this.na('wroc'); this.napraw++; this.era = era; this.krok = krok; this.skroty.clear(); this.ichSkroty.clear(); wczytajStan(S); },
  _test: { zapiszStan, wczytajStan, skrot, zaokraglij, kostka, rzut },
};
addEventListener('pagehide', () => { if (siec.c) siec.wyslij('pa'); });
