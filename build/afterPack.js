// Linux: piaskownica Chromium działa tylko tam, gdzie system pozwala zwykłym programom tworzyć przestrzenie nazw. Część dystrybucji (np. Ubuntu 24.04)
// to blokuje i AppImage by się nie uruchomił. Skrypt startowy sprawdza to i rezygnuje z piaskownicy tylko tam, gdzie naprawdę trzeba.
const fs = require('fs'), path = require('path');
exports.default = async ctx => {
  // Bezpieczniki Electrona: pliku programu nie da się użyć jako zwykłego Node ani podmienić mu kodu gry. Muszą być ustawione przed zamianą pliku poniżej.
  const { FuseVersion, FuseV1Options: F } = require('@electron/fuses');
  await ctx.packager.addElectronFuses(ctx, { version: FuseVersion.V1, [F.RunAsNode]: false, [F.EnableNodeOptionsEnvironmentVariable]: false, [F.EnableNodeCliInspectArguments]: false, [F.EnableEmbeddedAsarIntegrityValidation]: true, [F.OnlyLoadAppFromAsar]: true });
  if (ctx.electronPlatformName !== 'linux') return;
  const n = ctx.packager.executableName, p = path.join(ctx.appOutDir, n), b = p + '-bin';
  if (fs.existsSync(b)) return;
  fs.renameSync(p, b); fs.writeFileSync(p, `#!/bin/sh
BIN="$(dirname "$(readlink -f "$0")")/${n}-bin"
BEZ=--no-sandbox
if [ "$(id -u)" != 0 ] && [ "$(cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns 2>/dev/null || echo 0)" = 0 ] && unshare -Ur true 2>/dev/null; then BEZ=; fi
[ -n "$GRA_TEST" ] && echo "piaskownica: \${BEZ:-tak}"
exec "$BIN" $BEZ "$@"
`, { mode: 0o755 });
};
