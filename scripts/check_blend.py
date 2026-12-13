import bpy as b
s=b.context.scene
assert s.frame_end==3600 and s.render.resolution_y==1440
assert not b.data.libraries and not [i for i in b.data.images if i.filepath and not i.packed_file]
print(s.frame_current,len(s.objects),len(b.data.materials),len(b.data.node_groups))
for t in [1,15,40,52,63,85,114,135,145]:
 s.frame_set(24*t+1)
 print(t,len([o for o in s.objects if not o.hide_render]),sum(len(o.data.vertices) for o in s.objects if not o.hide_render and o.name.startswith('Filas')))

