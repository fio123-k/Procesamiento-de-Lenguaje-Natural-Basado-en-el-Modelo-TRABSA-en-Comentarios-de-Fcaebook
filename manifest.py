"""Manifiesto local alternativo, formato sha256sum."""
from pathlib import Path
import sys,hashlib
base=Path(sys.argv[1])
if not base.is_dir(): raise SystemExit('Directorio inexistente')
paths=sorted(p for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
Path('MANIFEST.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.as_posix()+'\n' for p in paths),encoding='utf8')
