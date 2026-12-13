"""Extract the same meshes from four frames. XYZ in cm, vertex colour sRGB."""
import bpy,struct,gzip,math
from mathutils import Vector
from pathlib import Path
sun=Vector((.42,-.57,.82)).normalized()
for t,y in [(40,1938),(52,1958),(64,1978),(144,2026)]:
 bpy.context.scene.frame_set(t*24+1)
 data=bytearray()
 for o in bpy.context.scene.objects:
  if o.hide_render or o.type!='MESH' or o.name.startswith(('Filas','Butaca','Luz','Grúa')):continue
  if o.users_collection[0].name.startswith(('00','06')):continue
  m=o.data;w=o.matrix_world;verts=[tuple(round(c*100) for c in w@v.co) for v in m.vertices]
  if not verts or max(max(map(abs,v)) for v in verts)>30000:continue
  colors=[tuple(v**(1/2.2)*255 for v in mat.diffuse_color[:3]) for mat in m.materials]
  for tri in m.loop_triangles:
   if tri.area<.025 and not o.name.startswith('Campo'):continue
   normal=tri.normal;shade=.64+.35*max(0,sun.dot(normal))
   c=colors[tri.material_index]
   if o.name.startswith(('Alta','Baja','Media')) and y>=2026 and abs(normal.z)>.5:shade*=.59
   if o.name.startswith('Alta') and y==1978 and 16<verts[tri.vertices[0]][2]/100<22:c=(175,30,40)
   data.extend(struct.pack('<9h3B',*(q for i in tri.vertices for q in verts[i]),*(min(255,int(k*shade)) for k in c)))
 p=Path('website',str(y)+'.bin');p.write_bytes(gzip.compress(data,compresslevel=4,mtime=0));print(y,len(data)//21,p.stat().st_size,flush=True)

