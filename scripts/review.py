import numpy as np,json,sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
file=sys.argv[1]
w,h=192,108
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',file,'-vf','scale=192:108,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
diff=[];last=None
while True:
 v=p.stdout.read(w*h)
 if not v:break
 a=np.frombuffer(v,np.uint8).astype(float)
 diff.append(round(np.abs(a-last).mean(),2) if last is not None else 0);last=a
assert p.wait()==0 and len(diff)==3600,len(diff)
print(sorted([(d,round(i/24,3)) for i,d in enumerate(diff)],reverse=True)[:30])
Path('reports/'+Path(file).stem+'.json').write_text(json.dumps(diff))
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',file,'-vf',"fps=1/5,scale=320:180,tile=3x10",'-frames:v','1','-q:v','2','reports/'+Path(file).stem+'.jpg'],check=True)
