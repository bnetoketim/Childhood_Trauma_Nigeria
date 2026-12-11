"""Verify distributed source fingerprints and Python syntax without study data."""
from pathlib import Path
import ast, csv, hashlib
root=Path(__file__).resolve().parents[1]
with (root/'code_manifest.csv').open() as f:
    rows=list(csv.DictReader(f))
for row in rows:
    p=root/row['repository_path']; b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==row['distributed_sha256'], p
    if p.suffix=='.py': ast.parse(b, filename=str(p))
assert len(rows)==len(list((root/'code').rglob('*.py')))+len(list((root/'code').rglob('*.R')))
# Also check maintained local entry points and source adaptations without clinical data.
for p in (root/'scripts').glob('*.py'):
    ast.parse(p.read_bytes(), filename=str(p))
from adapt_figures import p1_fig1, p1_trauma_labels, p2_fig2
for file, transform in [
    ('P1_Fig1_original/make_figure.py',p1_fig1),
    ('P1_Fig3/make_figure.py',p1_trauma_labels),
    ('P1_Fig4_OptionC/make_figure.py',p1_trauma_labels),
    ('P2_Fig2_earlier_palette/plot_figure.py',p2_fig2)
]:
    ast.parse(transform((root/'code/figures'/file).read_text()),filename=file)
print(f'{len(rows)} source files checked against distributed-source manifest; Python syntax and figure adaptation checks valid.')
