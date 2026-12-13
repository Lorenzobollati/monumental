"""Publishable copies only. Python 3.14: sanitize each default Blender file-browser location and check byte lengths."""
from pathlib import Path
from compression import zstd
import re
folder=Path('checkpoints/public');folder.mkdir(parents=True,exist_ok=True)
for p in Path('blender').glob('Monumental*.blend'):
 data=zstd.decompress(p.read_bytes())
 def scrub(m):return b'//'.ljust(len(m.group()),b'\0')
 clean=re.sub(rb'[A-Za-z]:\\Users\\[^\x00]{2,450}',scrub,data)
 assert len(data)==len(clean)
 for needle in (b'\\users\\',b'onedrive',b'github_pat_',b'ghp_',b'api_key',str(Path.home()).encode().lower()):
  assert needle not in clean.lower(),p
 (folder/p.name).write_bytes(zstd.compress(clean,level=4))
 print(p.name,len(data))
