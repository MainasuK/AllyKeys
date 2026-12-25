#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
with ZipFile('AllyKeys.zip', 'w', ZIP_DEFLATED) as archive:
    for name in ('main.py','inputmap.py','layout.py','overlay.py','language.py','visual.py','glyph.py','dist/index.js','plugin.json','package.json','LICENSE'):
        data = Path(name).read_bytes()
        if name.endswith('.py'):
            compile(data, name, 'exec')
        archive.writestr('AllyKeys/'+name, data)
PY
