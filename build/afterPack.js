// Linux: uruchamianie z --no-sandbox, inaczej AppImage nie startuje na części dystrybucji (np. Ubuntu 24.04).
const fs = require('fs'), path = require('path');
exports.default = async ctx => {
  if (ctx.electronPlatformName !== 'linux') return;
  const n = ctx.packager.executableName, p = path.join(ctx.appOutDir, n), b = p + '-bin';
  if (fs.existsSync(b)) return;
  fs.renameSync(p, b); fs.writeFileSync(p, `#!/bin/sh\nexec "$(dirname "$(readlink -f "$0")")/${n}-bin" --no-sandbox "$@"\n`, { mode: 0o755 });
};
