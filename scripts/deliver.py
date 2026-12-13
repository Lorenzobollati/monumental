"""Package checked local files for a later, deliberate release."""
from pathlib import Path
from finish import probe,run
import json,shutil,hashlib,zipfile
from PIL import Image
out=Path('checkpoints/public')
out.mkdir(parents=True,exist_ok=True)
D=Path('documentary');S=Path('SOCIAL_MEDIA')
names={'Monumental_Master_1440p':(2560,1440,3600),'Monumental_Social_1440p':(2560,1440,3600),'Monumental_Sin_Narracion_1440p':(2560,1440,3600),'Monumental_Preview_720p':(1280,720,3600),'Trailer_30s':(1920,1080,720),'Teaser_15s':(1920,1080,360),'Vertical_15s':(810,1440,360),'Monumental_X_138s':(1920,1080,3312)}
audit={}
for name,(w,h,n) in names.items():
 p=(D if n==3600 else S)/(name+'.mp4')
 v,a=probe(p,n)
 assert (v['width'],v['height'],v['avg_frame_rate'])==(w,h,'24/1')
 assert abs(float(a['duration'])-n/24)<.11 and p.stat().st_size<2**31
 with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
 audit[p.name]=dict(bytes=p.stat().st_size,sha256=sha,video=v,audio=a)
Path('reports/media.json').write_text(json.dumps(audit,indent=2))
assert len(list(Path('checkpoints/qhd').glob('f*.jpg')))==3600
for t in [1,13,18,28,40,52,58,64,71,72,78,84,89,93,98,104,112,121,128,134,139,145,149]:
 p=Path('checkpoints/qhd/f%04d.jpg'%(t*24+1))
 with Image.open(p) as im:assert im.size==(2560,1440);im.verify()
 shutil.copyfile(p,'renders/%03d.jpg'%t)
with zipfile.ZipFile(out/'Monumental_Fotogramas.zip','w') as z:
 for p in sorted(Path('renders').glob('*.jpg')):z.write(p,'QHD/'+p.name)
 for p in sorted(S.glob('*.jpg'))+[S/'COPYS.md']:z.write(p,'Social/'+p.name)
preview=D/'Monumental_Preview_720p.mp4';site=Path('website/film.mp4')
if preview.stat().st_size<93000000:shutil.copyfile(preview,site)
else:run('ffmpeg','-v','error','-y','-i',str(preview),'-c:v','libx264','-b:v','2900k','-threads','6','-preset','fast','-c:a','copy','-movflags','+faststart',str(site))
assert site.stat().st_size<98000000;probe(site)
run('ffmpeg','-v','error','-y','-i',str(site),'-vf','fps=1/6,scale=320:180,tile=5x5','-frames:v','1','-q:v','2','reports/final.jpg')
run('ffmpeg','-v','error','-y','-i',str(S/'Vertical_15s.mp4'),'-vf','fps=1/5,scale=216:384,tile=3x1','-frames:v','1','-q:v','2','reports/vertical.jpg')
