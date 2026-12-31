// Obsługa padów (Gamepad API) bez zależności. Zwykły skrypt: <script src="pad.js">
// albo `import './pad.js'`. Wynik: window.Pad.
(function () {
  'use strict';
  // Układ "standard" (W3C), nazwy jak na Xboxie, liczy się POŁOŻENIE przycisku.
  const NAMES = ['a', 'b', 'x', 'y', 'lb', 'rb', 'lt', 'rt', 'view', 'menu', 'l3', 'r3', 'up', 'down', 'left', 'right'];
  const DIRS = ['up', 'down', 'left', 'right'];
  const LABELS = {
    xbox: { a: 'A', b: 'B', x: 'X', y: 'Y', lb: 'LB', rb: 'RB', lt: 'LT', rt: 'RT', view: 'VIEW', menu: 'START' },
    ps: { a: '✕', b: '○', x: '□', y: '△', lb: 'L1', rb: 'R1', lt: 'L2', rt: 'R2', view: 'SHARE', menu: 'OPTIONS' },
    nintendo: { a: 'B', b: 'A', x: 'Y', y: 'X', lb: 'L', rb: 'R', lt: 'ZL', rt: 'ZR', view: '−', menu: '+' }
  };
  const STICK_ON = 0.55, STICK_OFF = 0.35;  // odstęp progów: drżąca gałka nie klika wielokrotnie
  const DEADZONE = 0.18;                    // dla odczytu analogowego (Pad.axes)
  const CARRY_OVER_MS = 500;                // przycisk trzymany od poprzedniej strony nie działa
  const REPEAT_DELAY = 400, REPEAT_EVERY = 110;
  const STORE_KEY = 'pad-kind';

  const handlers = [], lostHandlers = [], states = new Map();
  let firstPoll = null, activeIndex = null, kind = 'xbox', used = false, hintParts = null, hintEl = null, styled = false;

  function stickDir(prev, x, y) {
    const along = { left: -x, right: x, up: -y, down: y };
    const main = Math.abs(x) >= Math.abs(y) ? (x < 0 ? 'left' : 'right') : (y < 0 ? 'up' : 'down');
    if (prev && along[prev] >= STICK_OFF) {
      if (main === prev || along[main] < STICK_ON || along[main] < along[prev] * 1.25) return prev;
      return main;
    }
    return along[main] >= STICK_ON ? main : null;
  }

  function readPad(gp, prevStick) {
    const held = new Set();
    gp.buttons.forEach((b, i) => { if (NAMES[i] && (b.pressed || b.value > 0.5)) held.add(NAMES[i]); });
    const hat = gp.axes[9]; // starsze pady: krzyżak jako jedna oś, dokładne 0 = brak odczytu
    if (gp.mapping !== 'standard' && hat && Math.abs(hat) <= 1.01) {
      const i = Math.round((hat + 1) * 3.5);
      if (i === 7 || i <= 1) held.add('up');
      if (i >= 1 && i <= 3) held.add('right');
      if (i >= 3 && i <= 5) held.add('down');
      if (i >= 5) held.add('left');
    }
    const stick = stickDir(prevStick, gp.axes[0] || 0, gp.axes[1] || 0);
    if (stick) held.add(stick);
    return { held, stick, repeatAt: Infinity };
  }

  function detectKind(id) {
    if (/054c|playstation|dualshock|dualsense/i.test(id)) return 'ps';
    if (/057e|nintendo|joy-con/i.test(id)) return 'nintendo';
    return 'xbox';
  }

  function setUsed(value) {
    if (used === value) return;
    used = value;
    try { if (value) sessionStorage.setItem(STORE_KEY, kind); else sessionStorage.removeItem(STORE_KEY); } catch { /* tryb prywatny */ }
    renderHint();
  }

  function getPads() {
    try { return navigator.getGamepads ? [...navigator.getGamepads()].filter((p) => p && p.connected) : []; } catch { return []; }
  }

  function emit(name, gp) {
    activeIndex = gp.index;
    const k = detectKind(gp.id);
    if (k !== kind) { kind = k; used = false; }
    setUsed(true);
    for (const fn of handlers) fn(name, gp.index);
  }

  function poll(now) {
    if (firstPoll === null) firstPoll = now;
    for (const gp of getPads()) {
      const prev = states.get(gp.index);
      const next = readPad(gp, prev ? prev.stick : null);
      if (prev) next.repeatAt = prev.repeatAt;
      states.set(gp.index, next);
      if (!prev && now - firstPoll < CARRY_OVER_MS) continue;
      const fresh = [...next.held].filter((n) => !prev || !prev.held.has(n));
      const dir = DIRS.find((d) => next.held.has(d));
      if (!dir) next.repeatAt = Infinity;
      else if (fresh.some((n) => DIRS.includes(n))) next.repeatAt = now + REPEAT_DELAY;
      else if (Pad.autoRepeat && now >= next.repeatAt) { next.repeatAt = now + REPEAT_EVERY; fresh.push(dir); }
      for (const name of fresh) emit(name, gp);
      if (Pad.scrollTarget && gp.mapping === 'standard') {
        const v = dead(gp.axes[3] || 0);
        if (v) Pad.scrollTarget.scrollBy(0, v * 22);
      }
    }
  }

  function loop(now) { requestAnimationFrame(loop); poll(now); } // najpierw kolejna klatka: błąd w obsłudze nie wyłączy pada

  const dead = (v) => (Math.abs(v) < DEADZONE ? 0 : (v - Math.sign(v) * DEADZONE) / (1 - DEADZONE));

  // --- Chodzenie po elementach ekranu ---
  const FOCUSABLE = 'a[href], button, input, select, textarea, summary, [tabindex]:not([tabindex="-1"])';

  function focusItem(el) {
    addStyle();
    el.focus();
    el.scrollIntoView?.({ block: 'nearest', inline: 'nearest' });
    el.classList.add('pad-focus');
    el.addEventListener('blur', () => el.classList.remove('pad-focus'), { once: true });
  }

  // Najbliższy element w danym kierunku, a gdy nic tam nie ma, null.
  function nearest(from, items, dir) {
    const a = from.getBoundingClientRect(), vertical = dir === 'up' || dir === 'down', sign = dir === 'up' || dir === 'left' ? -1 : 1;
    let best = null, bestScore = Infinity;
    for (const el of items) {
      if (el === from) continue;
      const b = el.getBoundingClientRect();
      const dx = (b.left + b.right - a.left - a.right) / 2, dy = (b.top + b.bottom - a.top - a.bottom) / 2;
      const ahead = (vertical ? dy : dx) * sign;
      if (ahead <= 1) continue;
      const overlap = vertical ? b.left < a.right && b.right > a.left : b.top < a.bottom && b.bottom > a.top;
      const score = ahead + Math.abs(vertical ? dx : dy) * (overlap ? 0.2 : 3);
      if (score < bestScore) { bestScore = score; best = el; }
    }
    return best;
  }

  // Zwraca true, gdy przycisk został zużyty.
  function menu(container, name) {
    const items = [...container.querySelectorAll(FOCUSABLE)].filter((el) => !el.disabled && el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden');
    if (!items.length || (name !== 'a' && !DIRS.includes(name))) return false;
    const current = items.includes(document.activeElement) ? document.activeElement : null;
    if (!current) { focusItem(items[0]); return true; }
    if (name === 'a') { current.click(); return true; }
    if ((name === 'left' || name === 'right') && current.matches('select, input[type=range]')) {
      const step = name === 'left' ? -1 : 1;
      if (current.tagName === 'SELECT') current.selectedIndex = Math.max(0, Math.min(current.options.length - 1, current.selectedIndex + step));
      else if (step > 0) current.stepUp(); else current.stepDown();
      for (const type of ['input', 'change']) current.dispatchEvent(new Event(type, { bubbles: true }));
      return true;
    }
    const next = nearest(current, items, name);
    if (next) focusItem(next);
    return true;
  }

  // --- Pasek podpowiedzi: Pad.hint([['a', 'Start'], ['lb+rb', 'Motyw']]) albo Pad.hint(null) ---
  function addStyle() {
    if (styled) return;
    styled = true;
    const style = document.createElement('style');
    style.textContent = `
      #padHint { position: fixed; left: 50%; bottom: 24px; transform: translateX(-50%); z-index: 9000; display: flex; gap: 18px; padding: 8px 18px;
        background: var(--pad-bg, rgba(12, 14, 20, .9)); color: var(--pad-ink, #f2f5f7); border-radius: 20px;
        font: 600 13px/22px system-ui, sans-serif; white-space: nowrap; pointer-events: none; }
      #padHint span { display: flex; align-items: center; gap: 7px; }
      #padHint b { min-width: 22px; padding: 0 6px; border-radius: 11px; background: var(--pad-ink, #f2f5f7); color: #0c0e14; font-size: 12px; text-align: center; }
      .pad-focus { outline: 3px solid var(--pad-focus, currentColor) !important; outline-offset: 3px; }`;
    document.head.appendChild(style);
  }

  function hint(parts) {
    if (JSON.stringify(parts) === JSON.stringify(hintParts)) return; // można wołać co klatkę
    hintParts = parts;
    renderHint();
  }

  function renderHint() {
    const visible = used && hintParts && hintParts.length > 0;
    if (!hintEl) {
      if (!visible) return;
      addStyle();
      hintEl = document.createElement('div');
      hintEl.id = 'padHint';
      hintEl.setAttribute('aria-hidden', 'true');
      document.body.appendChild(hintEl);
    }
    hintEl.style.display = visible ? 'flex' : 'none';
    if (!visible) return;
    hintEl.replaceChildren(...hintParts.map(([names, text]) => {
      const item = document.createElement('span');
      for (const name of names.split('+')) {
        const key = document.createElement('b');
        key.textContent = LABELS[kind][name] || name;
        item.appendChild(key);
      }
      item.append(text);
      return item;
    }));
  }

  const Pad = window.Pad = {
    autoRepeat: false,   // true w menu i listach: trzymany kierunek się powtarza. W grze zostaw false.
    scrollTarget: null,  // element (albo window) przewijany prawą gałką
    on(fn) { handlers.push(fn); },          // fn(nazwa, indeksPada), raz na naciśnięcie
    onLost(fn) { lostHandlers.push(fn); },  // odłączono pada, którym ktoś grał
    held(name, index = activeIndex) { return !!states.get(index)?.held.has(name); },
    raw(name, index) { const b = getPads().find((p) => p.index === index)?.buttons[NAMES.indexOf(name)]; return !!b && (b.pressed || b.value > 0.5); }, // sam przycisk, bez kierunku z gałki
    axes(index = activeIndex) {             // { lx, ly, rx, ry, lt, rt }, po martwej strefie
      const gp = getPads().find((p) => p.index === index);
      const ax = (i) => dead(gp?.axes[i] || 0), bt = (i) => gp?.buttons[i]?.value || 0;
      return { lx: ax(0), ly: ax(1), rx: ax(2), ry: ax(3), lt: bt(6), rt: bt(7) };
    },
    get used() { return used; },
    label(name, index) { const gp = index == null ? null : getPads().find((p) => p.index === index); return LABELS[gp ? detectKind(gp.id) : kind][name] || name.toUpperCase(); },
    // Lista podłączonych padów. Przeglądarka pokazuje pada dopiero po naciśnięciu na nim przycisku.
    list() { return getPads().map((p) => ({ index: p.index, kind: detectKind(p.id), standard: p.mapping === 'standard', name: p.id.replace(/\s*\(.*$/, '').replace(/^[0-9a-f]{4}-[0-9a-f]{4}-/i, '').trim() || 'Pad' })); },
    // Czy strona w ogóle może czytać pady: 'ok', 'brak' (przeglądarka bez obsługi) albo 'blokada' (ramka bez zgody).
    get access() { if (!navigator.getGamepads) return 'brak'; try { navigator.getGamepads(); } catch { return 'blokada'; } const pol = document.permissionsPolicy || document.featurePolicy; try { if (pol?.features?.().includes('gamepad') && !pol.allowsFeature('gamepad')) return 'blokada'; } catch { /* starsza przeglądarka */ } return 'ok'; },
    menu, hint, stickDir,
    rumble(ms = 300, strong = 1, weak = 0.6, index = activeIndex) {
      try { getPads().find((p) => p.index === index)?.vibrationActuator?.playEffect?.('dual-rumble', { duration: ms, strongMagnitude: strong, weakMagnitude: weak })?.catch(() => {}); } catch { /* bez wibracji */ }
    },
    unlockAudio(ctx) { // przycisk pada nie jest dla przeglądarki gestem odblokowującym dźwięk
      if (ctx.state !== 'suspended') return;
      for (const type of ['pointerdown', 'keydown']) window.addEventListener(type, () => ctx.resume(), { once: true });
    }
  };

  try { const saved = sessionStorage.getItem(STORE_KEY); if (LABELS[saved]) { kind = saved; used = true; } } catch { /* jw. */ }
  for (const type of ['keydown', 'pointerdown', 'touchstart']) window.addEventListener(type, () => setUsed(false), { passive: true, capture: true });
  window.addEventListener('gamepaddisconnected', (e) => {
    states.delete(e.gamepad.index);
    if (e.gamepad.index !== activeIndex) return;
    activeIndex = null;
    if (used) for (const fn of lostHandlers) fn();
  });
  requestAnimationFrame(loop);
})();
