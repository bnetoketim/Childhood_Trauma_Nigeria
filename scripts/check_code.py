"""Static verification of recovered Python source and source manifest, no study data needed."""
from pathlib import Path
import ast, csv, hashlib
root=Path(__file__).resolve().parents[1]
with (root/'code_manifest.csv').open() as f:
    rows=list(csv.DictReader(f))
for row in rows:
    p=root/row['repository_path']; b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==row['sha256'], p
    if p.suffix=='.py': ast.parse(b, filename=str(p))
assert len(rows)==len(list((root/'code').rglob('*.py')))+len(list((root/'code').rglob('*.R')))
print(f'{len(rows)} source files checked against manifest; Python syntax valid.')
