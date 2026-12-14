import bpy as b,time,pathlib
pathlib.Path('previews/v2').mkdir(exist_ok=True,parents=True)
s=b.context.scene;s.render.resolution_percentage=50;s.eevee.taa_render_samples=6
for i in [86,87.35,88.92,89.25,90.5,84,112,13,40,71,134,139,149,2,17,78]:
 t=time.time();s.frame_set(1+round(i*24));s.render.filepath=str(pathlib.Path('previews/v2/%05d.jpg'%(i*100)).resolve());b.ops.render.render(write_still=True);print(i,time.time()-t,flush=True)
