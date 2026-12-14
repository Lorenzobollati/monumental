import bpy as b,time,pathlib,json,subprocess
s=b.context.scene
out=pathlib.Path('renders');out.mkdir(exist_ok=True)
s.eevee.taa_render_samples=12
for i in [139,40,112,89,149,1,13,18,28,52,58,64,72,78,84,93,98,104,121,128,134,145]:
 t=time.time();s.frame_set(1+i*24);p=out/('%03d.jpg'%i);s.render.filepath=str(p.resolve());b.ops.render.render(write_still=True)
 row=dict(second=i,elapsed=round(time.time()-t,3),bytes=p.stat().st_size,gpu=subprocess.check_output(['nvidia-smi','--query-gpu=memory.used,temperature.gpu','--format=csv,noheader,nounits']).decode().strip())
 with open('checkpoints/benchmark.jsonl','a') as f:print(json.dumps(row),file=f)
