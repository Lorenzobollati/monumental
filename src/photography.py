# High dynamic range lighting and focus
env=s.world.node_tree.nodes.new('ShaderNodeTexEnvironment')
env.image=packed('farm_field_puresky_hdri.hdr')
mix=s.world.node_tree.nodes.new('ShaderNodeMixRGB');mix.inputs[0].default_value=.62;mix.inputs[1].default_value=(.59,.72,.95,1)
s.world.node_tree.links.new(env.outputs[0],mix.inputs[2]);s.world.node_tree.links.new(mix.outputs[0],bg.inputs[0])
sun.data.angle=.054
cam.data.dof.use_dof=True
cam.data.dof.aperture_fstop=3.6
for i,(t,p,q,target) in enumerate(shots):
 end=shots[i+1][0] if i+1<len(shots) else 150
 for tt,pos in [(t,p),(end-1/24,q)]:
  pos=Vector(pos);pos.z+=H if 91<=t<120 else 0
  key(cam.data.dof,'focus_distance',tt,20 if t==86 else (Vector(target)-pos).length)
  key(cam.data.dof,'aperture_fstop',tt,2.1 if t==86 else 5.6)
s.eevee.fast_gi_distance=6;s.eevee.fast_gi_ray_count=3
s.eevee.taa_render_samples=12

