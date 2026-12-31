(() => {
  const mk = (index, id) => ({ index, id, mapping: 'standard', connected: true, axes: [0, 0, 0, 0],
    buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })),
    vibrationActuator: { playEffect: async () => { window.__rumble = (window.__rumble || 0) + 1; } } });
  const pads = [null, null];
  navigator.getGamepads = () => pads;
  const get = (n) => (pads[n] ||= mk(n, 'Wireless Controller (STANDARD GAMEPAD Vendor: 054c Product: 09cc)'));
  window.__btn = (i, on, n = 0) => { get(n).buttons[i] = { pressed: on, value: +on }; };
  window.__axes = (a, n = 0) => { get(n).axes = a; };
  window.__lose = (n = 0) => { const e = new Event('gamepaddisconnected'); e.gamepad = pads[n]; pads[n] = null; window.dispatchEvent(e); };
})();
