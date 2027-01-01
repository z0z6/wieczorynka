// Powłoka na Windows i Linux. Gra to te same pliki co w przeglądarce, podawane przez własny protokół (fetch i moduły JS nie działają z file://).
const { app, BrowserWindow, protocol, Menu, session } = require('electron'), path = require('path'), fs = require('fs');
const APP = path.join(__dirname, '..', 'app'), TYPY = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.glb': 'model/gltf-binary' };
if (process.env.PORTABLE_EXECUTABLE_DIR) app.setPath('userData', path.join(process.env.PORTABLE_EXECUTABLE_DIR, 'Ostatnia dobranocka - zapis')); // wersja portable trzyma ustawienia obok pliku exe
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required'); app.commandLine.appendSwitch('ignore-gpu-blocklist'); app.commandLine.appendSwitch('lang', 'pl');
protocol.registerSchemesAsPrivileged([{ scheme: 'gra', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true } }]);
let win;
function okno() {
  win = new BrowserWindow({ width: 1280, height: 760, minWidth: 800, minHeight: 480, backgroundColor: '#0f2d28', autoHideMenuBar: true, icon: path.join(__dirname, '..', 'build', 'icon.png'), title: 'Ostatnia dobranocka', webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false, webviewTag: false, devTools: !app.isPackaged, backgroundThrottling: false } });
  Menu.setApplicationMenu(null);
  win.webContents.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && (i.key === 'F11' || (i.alt && i.key === 'Enter'))) { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); } });
  // Gra nie ma odnośników na zewnątrz: żadnych nowych okien i żadnego wychodzenia poza własne pliki.
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  for (const z of ['will-navigate', 'will-redirect']) win.webContents.on(z, e => { if (!e.url.startsWith('gra://app/')) e.preventDefault(); }); win.webContents.on('will-attach-webview', e => e.preventDefault());
  win.loadURL('gra://app/index.html');
  if (process.env.GRA_TEST) test();
}
async function test() { // GRA_TEST=plik.png: uruchamia walkę, robi zdjęcie i kończy (sprawdzenie paczki)
  const bledy = []; win.webContents.on('console-message', e => { if (e.level === 'error') bledy.push(e.message); }); const js = s => win.webContents.executeJavaScript(s), spij = t => new Promise(r => setTimeout(r, t));
  try { for (let i = 0; i < 240 && !(await js('!!window.__ready')); i++) await spij(250); await js("__ui.styl('mrok');__G.start(1,['firanka','slomislaw'],'cmentarz')"); for (let i = 0; i < 480 && (await js('__G.screen')) !== 'fight'; i++) await spij(250); await spij(9000); fs.writeFileSync(process.env.GRA_TEST, (await win.webContents.capturePage()).toPNG()); console.log('TEST', await js("JSON.stringify([__G.screen,__G.phase,navigator.userAgent.includes('Electron'),Pad.access])"), 'bledy:', bledy.length, bledy.slice(0, 3)); } catch (e) { console.log('TEST ZLE', e); bledy.push(e); } app.exit(bledy.length ? 1 : 0);
}
if (!app.requestSingleInstanceLock()) app.quit(); else {
  app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
  app.whenReady().then(() => {
    // Z uprawnień przeglądarki gra używa tylko pełnego ekranu i kopiowania linku do pokoju.
    const wolno = new Set(['fullscreen', 'clipboard-sanitized-write']); session.defaultSession.setPermissionRequestHandler((w, co, ok) => ok(wolno.has(co))); session.defaultSession.setPermissionCheckHandler((w, co) => wolno.has(co));
    protocol.handle('gra', async req => { const u = new URL(req.url), p = path.normalize(path.join(APP, decodeURIComponent(u.pathname))); if (u.host !== 'app' || !p.startsWith(APP + path.sep)) return new Response('', { status: 403 }); try { const d = await fs.promises.readFile(p); return new Response(d, { headers: { 'content-type': TYPY[path.extname(p)] || 'application/octet-stream', 'content-length': String(d.length) } }); } catch { return new Response('', { status: 404 }); } });
    okno();
  });
  app.on('window-all-closed', () => app.quit());
}
