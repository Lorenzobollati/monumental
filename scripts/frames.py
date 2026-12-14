"""Blender native animation with verified restart and GPU/disk checks."""
import bpy as b,sys,time,shutil,subprocess,json,os
from pathlib import Path
s=b.context.scene
draft='draft' in sys.argv
step=6 if draft else 1
tag='pilot' if draft else 'qhd'
folder=Path('checkpoints',tag).resolve();folder.mkdir(exist_ok=True,parents=True)
s.render.resolution_percentage=50 if draft else 100
s.eevee.taa_render_samples=2 if draft else 12
s.render.filepath=str(folder/'f####')
s.render.image_settings.quality=93 if draft else 99
s.frame_step=step
start=last=time.time()
def valid(n):
 p=folder/('f%04d.jpg'%n)
 if not p.exists() or p.stat().st_size<5000:return False
 with p.open('rb') as f:
  f.seek(-2,2);return f.read()==b'\xff\xd9'
needed=[i for i in range(1,3601,step) if not valid(i)]
count=3600//step-len(needed);base=count
def check():
 global gpu
 free=shutil.disk_usage(folder).free/2**30
 if free<12:raise RuntimeError('Espacio insuficiente')
 gpu=subprocess.check_output(['nvidia-smi','--query-gpu=memory.free,temperature.gpu','--format=csv,noheader,nounits']).decode().splitlines()[0]
 v,temp=map(int,gpu.split(','))
 if temp>=87 or v<1000:
  time.sleep(20);check()
def written(scene,*args):
 global count,last
 count+=1;now=time.time();i=scene.frame_current
 with open('checkpoints/'+tag+'.jsonl','a') as f:print(json.dumps([i,round(now-last,4),round(now),gpu]),file=f)
 last=now
 if count%8==0 or count==3600//step or count==base+1:
  stats=dict(phase=tag,frames=count,total=3600//step,seconds_frame=round((now-start)/(count-base),3),eta_min=round((3600//step-count)*(now-start)/(count-base)/60,1),free_GiB=round(shutil.disk_usage(folder).free/2**30,2),gpu_free_MiB_temp_C=gpu,updated=time.strftime('%Y-%m-%d %H:%M:%S'),pid=os.getpid())
  Path('RENDER.json').write_text(json.dumps(stats,indent=2))
  if Path('scripts/panel.py').exists():subprocess.run([os.environ.get('MON_PY','python'),'scripts/panel.py'])
  if count%40==0:check()
b.app.handlers.render_write.append(written)
while needed:
 check()
 startframe=needed[0];end=startframe
 while end+step in needed and end-startframe<479:end+=step
 s.frame_start=startframe;s.frame_end=end
 b.ops.render.render(animation=True)
 if not all(valid(n) for n in range(startframe,end+1,step)):raise RuntimeError('Secuencia incompleta')
 needed=[n for n in needed if n>end]

