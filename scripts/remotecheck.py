"""Verify the published files against GitHub release digests, without writing credentials."""
from pathlib import Path
import json,hashlib,subprocess,requests
repo='https://github.com/Lorenzobollati/monumental'
site='https://lorenzobollati.github.io/monumental/'
out={}
for tag in ['estudios-2026','v1.0.0']:
 data=json.loads(subprocess.check_output(['gh','release','view',tag,'--json','url,isDraft,assets']))
 out[tag]=[]
 for a in data['assets']:
  p=next(p/a['name'] for p in map(Path,['checkpoints/public','documentary','SOCIAL_MEDIA']) if (p/a['name']).is_file())
  with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
  assert 'sha256:'+h==a['digest'] and a['size']==p.stat().st_size and a['state']=='uploaded',p
  out[tag].append(a['name']);print('SHA-256 OK',a['name'])
 assert len(data['assets'])==(3 if tag=='estudios-2026' else 8)
 if data['isDraft']:assert '--draft' in __import__('sys').argv
if '--draft' not in __import__('sys').argv:
 for u in [repo,repo+'/releases/tag/v1.0.0',site,site+'film.mp4',site+'2026.bin',repo+'/releases/download/v1.0.0/Monumental_Master_1440p.mp4']:
  with requests.get(u,stream=True,timeout=40) as r:
   print(r.status_code,u);r.raise_for_status();assert sum(len(chunk) for chunk in [next(r.iter_content(4096))])>0
 Path('reports/published.json').write_text(json.dumps(dict(site=site,repository=repo,verified=out),indent=2))

