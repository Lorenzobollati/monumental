import bpy as b,time,pathlib
s=b.context.scene;s.render.resolution_percentage=20;s.eevee.taa_render_samples=2
for i in [139,40,52,64,149,112,1,13,18,28,58,72,78,84,89,93,98,104,121,128,134,145]:
 t=time.time();s.frame_set(1+i*24);s.render.filepath=str(pathlib.Path('previews/%03d.jpg'%i).resolve());b.ops.render.render(write_still=True);print(i,time.time()-t,flush=True)
