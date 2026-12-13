"""Check public files on the current branch, excluding reference caches."""
import subprocess,re,pathlib
from compression import zstd
def audit(data):
 check=(str(pathlib.Path.home()).encode().lower(),b'github_pat_'+b'1',b'-----begin '+b'private key-----')
 assert not any(q in data.lower() for q in check)
 assert not re.search(rb'gh[pousr]_[0-9A-Za-z]{30,}|sk-[0-9A-Za-z_-]{40,}',data)
for name in subprocess.check_output(['git','ls-files','-z']).decode().split(chr(0)):
 if not name:continue
 p=pathlib.Path(name)
 assert p.parts[0] not in {'references','blueprints','historical_photos','checkpoints','geography'}
 assert not p.name.startswith('.env')
 if p.suffix=='.mp4':assert p.as_posix()=='website/film.mp4'
 else:audit(p.read_bytes())
for p in pathlib.Path('checkpoints/public').glob('*.blend'):audit(zstd.decompress(p.read_bytes()))
print('Public files checked')
