#!/usr/bin/env python3
"""Validate the static timeline, its CSV and local assets without extra packages."""
import csv, pathlib, re, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
source=(ROOT/'juegos.html').read_text(encoding='utf-8')
assets={'favicon.png','img/fondo.jpg','img/mapamundi.jpg','img/player.png'}
with (ROOT/'juegos.csv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f))
for row in rows:
    if row.get('image','').strip():assets.add('img/juegos/'+row['image'].strip())
    int(row['year'])
missing=[p for p in sorted(assets) if not (ROOT/p).is_file()]
if missing:raise SystemExit('Missing assets: '+', '.join(missing))
count=0
for body in re.findall(r'<script\b[^>]*>(.*?)</script\s*>',source,re.I|re.S):
    if not body.strip():continue
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w',encoding='utf-8') as f:
        f.write(body);f.flush();subprocess.run(['node','--check',f.name],check=True)
    count+=1
print(f'OK: {len(rows)} timeline entries, {len(assets)} local assets, {count} JavaScript blocks.')
