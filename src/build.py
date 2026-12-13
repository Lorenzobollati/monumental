"""Monumental | metros, Z vertical, +Y hacia Sívori. Ejecutar desde la raíz."""
import bpy as b, random, sys, os, math
from math import sin,cos,pi,tau,radians,atan2
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
random.seed(35)
R=random.uniform
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.name='MONUMENTAL • 1935 — 2026'
s.render.engine='BLENDER_EEVEE'
s.render.resolution_x,s.render.resolution_y=2560,1440
s.render.resolution_percentage=100
s.render.fps=24;s.frame_end=3600;s.unit_settings.system='METRIC'
s.eevee.taa_render_samples=8
s.eevee.use_fast_gi=True
s.eevee.fast_gi_method='AMBIENT_OCCLUSION_ONLY'
s.eevee.fast_gi_distance=3
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
def group(n):
 global col
 col=b.data.collections.new(n);s.collection.children.link(col)
def obj(n,data=None):
 o=b.data.objects.new(n,data);col.objects.link(o);return o
def key(o,k,t,v):
 setattr(o,k,v);o.keyframe_insert(data_path=k,frame=1+round(t*24))
def period(o,a=0,e=155):
 for t,h in [(0,a>0)]+([(a,False)] if a else [])+([(e,True)] if e<=150 else []):
  for k in ('hide_render','hide_viewport'):key(o,k,t,h)
 return o
def move(o,t,p):key(o,'location',t,p)
def mat(n,c,noise=0,metal=0,emit=0):
 m=b.data.materials.new(n);m.use_nodes=True
 N=m.node_tree.nodes;L=m.node_tree.links;P=N.get('Principled BSDF')
 color=tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 P.inputs['Base Color'].default_value=color;m.diffuse_color=color
 P.inputs['Roughness'].default_value=.76-metal*.5;P.inputs['Metallic'].default_value=metal
 if emit:
  P.inputs['Emission Color'].default_value=color;P.inputs['Emission Strength'].default_value=emit
 if noise:
  a=N.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=noise;a.inputs['Detail'].default_value=3
  L.new(N.new('ShaderNodeTexCoord').outputs['Object'],a.inputs[0])
  r=N.new('ShaderNodeValToRGB')
  for x,f in zip(r.color_ramp.elements,[.46,1.4]):x.color=tuple(v*f for v in color[:3])+(1,)
  L.new(a.outputs[0],r.inputs[0]);L.new(r.outputs[0],P.inputs[0])
  bump=N.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.27;bump.inputs['Distance'].default_value=.035
  L.new(a.outputs[0],bump.inputs['Height']);L.new(bump.outputs[0],P.inputs['Normal'])
 return m
con=mat('Hormigón','cbc7bb',1.7);stone=mat('Viga','999892',2)
chalk=mat('Pintura','f7f5e9');red=mat('Banda','cc182b');black=mat('Grafito','22242a')
steel=mat('Acero','717981',0,.55);glass=mat('Vidrio','344650',0,.38)
grass=mat('Bermuda','538936',4);lime=mat('Corte','619440',4)
earth=mat('Excavación','876249',1.5);wet=mat('Arcilla','53382a',4);sand=mat('Arena','e1ba80',11)
gravel=mat('Grava','a0a099',14);pine=mat('Encofrado','ae7743',3);road=mat('Asfalto','595a57',.35)
water=mat('Río','537b84',.25);cyan=mat('Agua','39c9ff',0,.1,.9)
gold=mat('Máquinas','f6a81c',0,.18);light=mat('Luminarias','fff2da',0,0,6)
park=mat('Suelo','85905e',.12);pave=mat('Plaza','aba698',.42)
class Mesh:
 def __init__(self):self.v=[];self.f=[];self.i=[];self.ms=[]
 def add(self,vs,fs,m):
  j=len(self.v);self.v.extend(vs)
  if m not in self.ms:self.ms.append(m)
  for f in fs:self.f.append(tuple(j+t for t in f));self.i.append(self.ms.index(m))
 def quad(self,a,c,d,e,m):self.add((a,c,d,e),[(0,1,2,3)],m)
 def solid(self,v,m):self.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def box(self,p,size,m,ang=0):
  x,y,z=p;w,d,h=[u/2 for u in size];c=cos(ang);a=sin(ang)
  self.solid([(x+i*c-j*a,y+i*a+j*c,z+k) for k in (-h,h) for i,j in ((-w,-d),(w,-d),(w,d),(-w,d))],m)
 def rod(self,a,d,r,m,n=6):
  a=Vector(a);d=Vector(d);u=(d-a).normalized();v=u.orthogonal().normalized()*r;w=u.cross(v)
  self.add([tuple(p+v*cos(t*tau/n)+w*sin(t*tau/n)) for p in (a,d) for t in range(n)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,n*2))],m)
 def done(self,n,a=0,e=155):
  me=b.data.meshes.new(n);me.from_pydata(self.v,[],self.f)
  for m in self.ms:me.materials.append(m)
  if self.i:me.polygons.foreach_set('material_index',self.i)
  me.update();return period(obj(n,me),a,e)
def box(n,p,size,m,a=0,e=155):
 g=Mesh();g.box((0,0,0),size,m);o=g.done(n,a,e);o.location=p;return o
def lift(o,a,h=3,d=1):
 p=o.location.copy();move(o,a,p+Vector((0,0,h)));move(o,a+d,p);return o
def pt(t,x,y,z):return (x*cos(t),y*sin(t),z)
def panel(g,a,d,x,y,z,X,Y,Z,h,m):
 v=[pt(a,x,y,z),pt(a,X,Y,Z),pt(d,X,Y,Z),pt(d,x,y,z)]
 g.solid([(i,j,k-h) for i,j,k in v]+v,m)
def strip(g,a,d,x,y,z,w,h,m):panel(g,a,d,x,y,z,x+w,y+w,z,h,m)
group('00 • Buenos Aires')
box('Pampa',(0,0,-2.5),(4200,3800,1),park)
box('Río de la Plata',(0,1420,-1.96),(5000,1100,.06),water).rotation_euler.z=-.5
g=Mesh()
for x,y,w,d,ang in [(0,-149,1700,17,0),(-154,0,18,1600,-.41),(0,172,1900,26,-.4),(-426,0,27,2000,-.41)]:
 g.box((x,y,-1.93),(w,d,.1),road,ang)
for i in [-1,1]:g.box((i*2,315,-1.78),(2,2200,.24),steel,1.17)
g.done('Avenidas • trama orientativa')
for year,t,num in [(1935,0,110),(1958,48,180),(1978,60,270),(1995,71,210)]:
 g=Mesh()
 for i in range(num):
  x=random.randrange(-22,23)*28;y=random.randrange(-22,23)*28
  if math.hypot(x,y)<194 or y>180-.35*x or abs(y+150)<22 or abs(x+.42*y+154)<24:continue
  h=R(4,9) if t<55 else R(8,58)
  m=random.choice([con,pave,stone,pine])
  g.box((x,y,h/2-2),(20,19,h),m)
  g.box((x,y,h-1.8),(21,20,.5),chalk)
  for j in range(2,int(h),4):g.box((x,y,j-1),(20.1,19.1,1.3),glass)
 g.done('Tejido '+str(year),t)
leaf=[mat('Copa',c) for c in ('3e6139','5a7334','324f35','788344')]
g=Mesh()
for i in range(2700):
 x=R(-480,480);y=R(-410,410)
 if math.hypot(x,y)<145 or abs(y+148)<12 or abs(x+.42*y+154)<15 or (105<x<275 and -130<y<130):continue
 h=R(4,11);g.rod((x,y,-2),(x,y,h*.62),.32,pine,5)
 m=random.choice(leaf)
 for j in range(2):
  p=Vector((x+R(-1,1),y+R(-1,1),h*.54+j*1.4));r=R(1.6,3.8)
  g.add([tuple(p+Vector((r*cos(k*tau/7),r*sin(k*tau/7),R(-.5,.5)))) for k in range(7)]+[tuple(p+Vector((0,0,r*1.23))),tuple(p-Vector((0,0,r)))],[(k,(k+1)%7,7) for k in range(7)]+[((k+1)%7,k,8) for k in range(7)],m)
g.done('Arboleda')
g=Mesh()
for i in range(490):
 x=random.randrange(-24,25)*13;y=random.randrange(-24,25)*13
 if (y>-166 and x>-180+.4*y) or abs(x+.42*y+154)<16 or abs(y+149)<14 or math.hypot(x,y)<157:continue
 h=R(4,11);g.box((x,y,h/2-2),(11,10,h),random.choice([con,stone,pave]))
 g.box((x,y,h-2),(11.35,10.3,.45),random.choice([earth,pine,chalk]))
g.done('Casas entre medianeras',56)
g=Mesh()
for j in range(34):
 x=-77+j*4.6
 g.box((x,-137,-1.1),(1.86,4,1.25),random.choice([red,black,chalk,steel]))
 g.box((x,-137,-.29),(1.76,2,.59),glass)
g.done('Estacionamiento',73)
g=Mesh()
for h in [3,6,9]:
 g.box((33,149,h),(87,25,.58),con)
 for i in range(-6,7):g.box((33+i*6.8,149,h-1.45),(.61,24,3),stone)
 for y in [136.7,161.3]:g.box((33,y,h+.44),(87,.4,.93),chalk)
g.done('Estacionamiento cubierto • esquema',71)
g=Mesh()
for i in range(5):
 for j in range(3):
  x=123+19*i;y=5+j*33;g.box((x,y,-1.75),(18,32,.1),earth)
  g.box((x,y,-1.3),(16,.1,1),chalk)
for x,y,w,d,h in [(140,-89,72,59,13),(204,62,35,67,9),(188,-61,17,86,10),(160,395,120,62,30),(340,344,105,65,27)]:
 g.box((x,y,h/2-2),(w,d,h),con)
 for z in range(1,h-1,3):g.box((x,y,z),(w+.2,d+.2,1.7),glass)
g.box((224,-26,-1.73),(24,54,.3),water)
g.done('Club y pabellones universitarios • contexto',60)
group('01 • Terraplén y pista')
g=Mesh()
for i in range(120):
 t=i*tau/120;u=(i+1)*tau/120
 g.quad((0,0,-1.81),(119*cos(t),140*sin(t),-1.8),(119*cos(u),140*sin(u),-1.8),(0,0,-1.81),pave)
g.done('Explanada',6)
g=Mesh()
for i in range(128):
 a=tau*i/128;d=tau*(i+1)/128
 panel(g,a,d,.1,.1,-1.69,54,91,-1.69,.28,wet)
g.done('Lecho de tierra',81,120)
g=Mesh()
for i in range(128):
 a=tau*i/128;d=tau*(i+1)/128
 panel(g,a,d,.02,.02,-1.77,54,91,-1.77,.3,black)
g.done('Perímetro',120)
g=Mesh()
for i in range(128):
 a=tau*i/128;d=tau*(i+1)/128
 panel(g,a,d,.1,.1,.06,53,90,.06,1.7,grass)
g.done('Óvalo de césped',33,82)
for i in range(25):
 g=Mesh();g.box(((i-12)*4.2,0,-.86),(4.2,115,1.8),earth);g.done('Suelo anterior',7+i*.1,82+i*.24)
def pitch(a,e,z):
 g=Mesh()
 for i in range(18):g.box((0,(i-8.5)*111/18,z-.05),(74,111/18,.1),[grass,lime][i%2])
 for x in (-34,34):g.box((x,0,z+.01),(.19,105,.02),chalk)
 for y in (-52.5,0,52.5):g.box((0,y,z+.01),(68,.14,.02),chalk)
 for v in [-1,1]:
  for w,d in [(40.32,16.5),(18.32,5.5)]:
   g.box((0,v*(52.5-d),z+.01),(w,.14,.02),chalk)
   for x in [-w/2,w/2]:g.box((x,v*(52.5-d/2),z+.01),(.14,d,.02),chalk)
  for x in [-3.66,3.66]:g.rod((x,52.5*v,z),(x,52.5*v,z+2.44),.075,chalk)
  g.rod((-3.66,52.5*v,z+2.44),(3.66,52.5*v,z+2.44),.075,chalk)
  for j in range(29):
   x=j*.26-3.64;g.rod((x,52.5*v,z+2.44),(x,54*v,z),.014,chalk,3)
  g.rod((0,41.5*v,z),(0,41.5*v,z+.03),.16,chalk)
 for j in range(96):
  t=j*tau/96;u=(j+1)*tau/96
  g.rod((9.15*cos(t),9.15*sin(t),z+.02),(9.15*cos(u),9.15*sin(u),z+.02),.075,chalk)
 g.done('Campo • 105 × 68',a,e)
pitch(34,82,.08);pitch(120,155,-1.66)
for i in range(2):
 g=Mesh()
 def path(t,r,z):return (r*cos(t),r*sin(t)+(42.665 if i==0 else -42.665),z)
 for j in range(65):
  a=pi*(i+j/64);d=a+pi/64 if j<64 else a
  def tr(u,r,z):return path(u,r,z) if j<64 else (r*cos(a),(-1 if not i else 1)*42.665,z)
  g.quad(path(a,36.5,.095),path(a,46,.095),tr(d,46,.095),tr(d,36.5,.095),earth)
  for k in range(9):
   r=36.5+1.18*k;g.quad(path(a,r,.11),path(a,r+.06,.11),tr(d,r+.06,.11),tr(d,r,.11),chalk)
 g.done('Pista • media vuelta',33,81+i*.5)

group('02 • Taller de butacas')
def instancer(m):
 g=Mesh();g.box((0,0,.24),(.45,.39,.08),m);g.box((0,.19,.44),(.45,.065,.43),m)
 base=g.done('Butaca '+m.name);base.location.z=-50
 tree=b.data.node_groups.new('Serie • '+m.name,'GeometryNodeTree')
 for d in ['INPUT','OUTPUT']:tree.interface.new_socket(name='Geometry',in_out=d,socket_type='NodeSocketGeometry')
 N=tree.nodes;L=tree.links
 inp=N.new('NodeGroupInput');end=N.new('NodeGroupOutput');inst=N.new('GeometryNodeInstanceOnPoints')
 info=N.new('GeometryNodeObjectInfo');info.inputs['Object'].default_value=base
 attr=N.new('GeometryNodeInputNamedAttribute');attr.data_type='FLOAT_VECTOR';attr.inputs['Name'].default_value='giro'
 inp.location=(-500,220);info.location=(-500,-200);attr.location=(-500,0);end.location=(300,0)
 L.new(inp.outputs[0],inst.inputs[0]);L.new(attr.outputs['Attribute'],inst.inputs['Rotation']);L.new(info.outputs['Geometry'],inst.inputs['Instance']);L.new(inst.outputs[0],end.inputs[0]);return tree
seats=[instancer(m) for m in [mat('Platea gris','707278'),black,chalk,red]]
def chairs(ps,j,a,e=155):
 if not ps:return
 me=b.data.meshes.new('Localidades');me.from_pydata([v for v,r in ps],[],[])
 att=me.attributes.new('giro','FLOAT_VECTOR','POINT');att.data.foreach_set('vector',[x for v,r in ps for x in (0,0,r)])
 o=period(obj('Filas • '+str(len(ps)),me),a,e)
 o.modifiers.new('Butacas','NODES').node_group=seats[j]
def rail(g,a,d,x,y,z):
 for k in [0,.53,1.05]:g.rod(pt(a,x,y,z+k),pt(d,x,y,z+k),.052,steel,4)
 for i in [0,.5]:g.rod(pt(a+(d-a)*i,x,y,z),pt(a+(d-a)*i,x,y,z+1.05),.047,steel,4)
# Four sectors of twenty bays. Parametric risers and landings.
glyph={'R':[30,17,17,30,20,18,17],'I':[31,4,4,4,4,4,31],'V':[17,17,17,17,17,10,4],'E':[31,16,16,30,16,16,31],'P':[30,17,17,30,16,16,16],'L':[16,16,16,16,16,16,31],'A':[14,17,17,31,17,17,17],'T':[31,4,4,4,4,4,4],'C':[15,16,16,16,16,16,15],'1':[4,12,4,4,4,4,14],'9':[14,17,17,15,1,1,14],'0':[14,17,17,17,17,17,14],' ':[0]*7}
def mark(word,col,row):
 if 0<=row<7 and 0<=col<len(word)*6 and col%6<5:return glyph[word[col//6]][row] & (16>>(col%6))
 return False
B=80;step=tau/B
for sector,name in enumerate(['San Martín','Sívori','Belgrano','Centenario']):
 group('03 • '+name)
 north=sector==1
 for j in range(20):
  index=sector*20+j-10;a=index*step;d=a+step;mid=(a+d)/2
  order=((sector-1)*20+j-10)%80
  f=9+((order+34)%60)*.095 if not north else 46+j*.12
  low=21+order*.129 if not north else 48+j*.175
  high=low+2.5 if not north else 56+j*.29
  # supports
  g=Mesh();c=Mesh();u=Mesh()
  for x,y,z in [(59,96,4),(72,104,11),(86,114,19),(98,123,27)]:
   isupper=x>80
   xx,yy,_=pt(a,x,y,0)
   if not (north and isupper):g.box((xx,yy,-1.55),(3.3,3.3,1.15),stone,a)
   (u if isupper else c).box((xx,yy,(z-1.5)/2),(1.06,1.38,z+1.5),con,a)
   if not isupper or not north:
    for off in [-.3,.3]:g.rod((xx+off,yy,-1),(xx+off,yy,1.4),.058,steel)
  g.done('Bases',f)
  if north:
   g=Mesh()
   for x,y in [(86,114),(98,123)]:g.box(pt(a,x,y,-1.55),(3.3,3.3,1.15),stone,a)
   g.done('Base alta norte',high-2.3)
  for z,x,y in [(3,61,96),(8,71,103)]:c.rod(pt(a,x,y,z),pt(d,x,y,z),.52,stone,4)
  c.rod(pt(a,52,90,.05),pt(a,76,108,9.7),.82,con,4)
  c.done('Pórtico inferior',f+1.2)
  u.rod(pt(a,73,99,12.4),pt(a,104,128,31),1.03,con,4)
  for z in [4,10,16,22]:
   strip(u,a,d,87,115,z+4,1,4.4,black)
   strip(u,a,d,98.4,126.4,z+.27,.6,.49,stone)
   for frac in (0,.5):
    u.rod(pt(a+step*frac,99,127,z),pt(a+step*frac,99,127,z+5.9),.28,con,4)
   u.rod(pt(a,86,114,z),pt(a,98,123,z),.7,stone,4)
   strip(u,a,d,85,113,z,14,.52,con)
   strip(u,a,d,98,126,z+1,.5,1.4,con)
  u.done('Ménsulas y galerías',high-1.6 if north else f+3)
  for tier,(x,y,z,X,Y,Z,n,t) in enumerate([(53,90,.65,68,102,6.8,21,low),(66,99,8.3,77,109,12.6,13,low+.9),(74,100,14,104,128,32,40,high)]):
   g=Mesh();old=Mesh();rows=[[],[],[],[]];hist=[];px=(X-x)/n;py=(Y-y)/n;pz=(Z-z)/n
   for r in range(n):
    xx=x+r*px;yy=y+r*py;zz=z+r*pz
    width=math.hypot(xx*sin(mid),yy*cos(mid))*step
    stair=(j%2==0);mouth=stair and (r in range(3,8)) and tier!=1
    gap=(1.36 if mouth else .68)/width*step if stair else .00001
    for l,h in [(a,mid-gap),(mid+gap,d)]:
     panel(g,l,h,xx,yy,zz,xx+px,yy+py,zz,.66,con)
     if tier==2 and (r<12 or 25<=r<36):panel(old,l,h,xx,yy,zz+.023,xx+px,yy+py,zz+.023,.04,red)
    if not mouth:
     panel(g,mid-gap,mid+gap,xx,yy,zz,xx+px,yy+py,zz,.65,stone if stair else con)
    elif r==3:
     panel(g,mid-gap,mid+gap,xx,yy,zz-.08,xx+px*5,yy+py*5,zz-.08,.6,black)
     for ang in [mid-gap,mid+gap]:g.rod(pt(ang,xx,yy,zz),pt(ang,xx+px*5,yy+py*5,zz+pz*5),.13,chalk)
    count=int(width/.51)
    for q in range(count):
     angle=a+step*(q+.5)/count
     if abs(angle-mid)<gap:continue
     pair=(pt(angle,xx+px*.48,yy+py*.48,zz+.01),angle-pi/2)
     color=0
     if tier==0 and sector==0:
      colnum=int(39-angle*91)
      if mark('RIVER   PLATE',colnum,(17-r)//2):color=2
      elif 32<=colnum<45 and 7<=r<14:color=3 if 8<=r<=12 else 2
      else:color=1
     if tier==0 and sector==2 and r in range(9,13):color=3
     rows[color].append(pair)
     if tier!=2 or sector%2==0:hist.append(pair)
   if tier:
    strip(g,a,d,x+3,y+3,z-.48,.57,1.95,glass)
    strip(g,a,d,x-.07,y-.07,z-.8,.39,.53,stone)
   strip(g,a,d,x,y,z,.32,1.12,con);rail(g,a,d,x,y,z)
   if tier==2:strip(g,a,d,X,Y,Z+1,.45,1.5,con);rail(g,a,d,X,Y,Z+.8)
   g.done(['Baja','Media','Alta'][tier],t)
   change=129+sector*.65+j*.08+tier*.4
   if old.v:old.done('Franja',64,change)
   if hist:
    if tier==2:
     chairs([pair for pair in hist if 19.4<=pair[0][2]<25.25],2,64,change)
     chairs([pair for pair in hist if pair[0][2]<19.4 or pair[0][2]>=25.25],3,64,change)
    else:chairs(hist,2 if j%10 not in (4,5) else 3,64,change)
   for k in range(4):chairs(rows[k],k,change)
  g=Mesh()
  strip(g,a,d,73,99,12.95,2,2.7,glass)
  strip(g,a,d,72.9,98.9,13.1,2,.24,chalk)
  for i in (0,.5):g.rod(pt(a+i*step,72.85,98.85,10.2),pt(a+i*step,72.85,98.85,13),.09,steel)
  g.done('Palcos',125+j*.1 if sector%2 else 71)
  g=Mesh();strip(g,a,d,65.8,98.8,8.45,.2,.9,red);g.done('Cinta perimetral',135)
  # apron fitted to a rounded rectangle at pitch edge
  def inside(t):
   v=(abs(cos(t)/41)**6+abs(sin(t)/61)**6)**(-1/6)
   return Vector(pt(t,v,v,-1.37))
  g=Mesh();ps=[]
  t0=125.5+j*.12 if sector!=2 else 128+j*.1
  for r in range(17):
   def ip(t,k):return inside(t).lerp(Vector(pt(t,53,90,.62)),k/17)
   v=[ip(a,r),ip(a,r+1),ip(d,r+1),ip(d,r)]
   for p in v:p.z=-1.37+r*.115
   if sector==0 and j in (9,10) and r<12:continue
   g.solid([tuple(p-Vector((0,0,.35))) for p in v]+[tuple(p) for p in v],stone if sector%2 else con)
   if sector%2:
    for l in range(8):
     ang=a+l*step/8;ang2=ang+step/8
     x=int(12-(ang-sector*pi/2)*35)
     if mark('1901' if sector==1 else 'CARP',x,11-r):
      qv=[ip(ang,r),ip(ang,r+1),ip(ang2,r+1),ip(ang2,r)]
      for p in qv:p.z=v[0].z+.021
      g.quad(*qv,black)
   if j%2==0:g.rod(v[0],v[1],.19,chalk,4)
   if sector%2==0:
    count=int((v[0]-v[3]).length/.51)
    for q in range(1,count):
     ang=a+step*q/count;p=ip(ang,r+.5);p.z=v[0].z;ps.append((p,ang-pi/2))
   elif r%4==0:g.rod(v[0]+Vector((0,0,.7)),v[3]+Vector((0,0,.7)),.07,steel)
  g.done('Baja inferior',t0);chairs(ps,0,t0+.7)
  if sector%2==0 and 1<=j<=18:
   g=Mesh()
   for z in [36,39]:g.rod(pt(a,103,127,z),pt(d,103,127,z),.18,steel)
   g.rod(pt(a,103,127,31),pt(a,103,127,39),.23,steel)
   g.rod(pt(a,103,127,36),pt(d,103,127,39),.12,steel)
   strip(g,a,d,102,126,39,.75,2.5,glass)
   g.done('Iluminación',63)
   g=Mesh()
   for k in range(7):
    for z in [37,38.2]:g.box(pt(a+step*(k+.5)/7,101.75,125.75,z),(.48,.86,.69),light,mid)
   g.done('Encendido',145)
 if sector==2:
  g=Mesh()
  for j in range(22):
   angle=pi+step*(j-10.5)*.74;g.rod(pt(angle,95,120,26),pt(angle,95,120,36),.16,steel)
   if j<9:g.rod(pt(angle,95,120,36),pt(angle+step*.74,95,120,36),.18,steel)
  g.done('22 apoyos provisorios',140)
group('04 • Accesos y marcador')
for side in (-1,1):
 for sign in (-1,1):
  g=Mesh();x=side*85;y=sign*75
  for i in range(4):
   g.box((x+(-1)**i*4,y,11),(1.25,13,25),con)
   x+=side*1.4
  for i in range(9):
   for v in [0,1]:
    g.rod((x-7,y+v*6-3,i*2.7),(x+7,y+v*6-3,i*2.7+1.34),.58,stone,4)
    g.rod((x+7,y+v*6-3,i*2.7+1.34),(x-7,y+v*6-3,(i+1)*2.7),.58,stone,4)
  g.done('Rampas',62)
# Horizontal service entrances and colours along the gallery.
for k in range(4):
 g=Mesh()
 for j in range(20):
  t=(20*k+j-10)*step
  strip(g,t,t+step,99,127,11.2,.3,.65,red)
  strip(g,t,t+step,99,127,10.53,.3,.48,chalk)
  strip(g,t,t+step,99,127,17.7,.3,.62,chalk)
 g.done('Fajas exteriores',73)
g=Mesh()
for j in range(3):
 g.box((121,-j*12,2.7),(37,11,1.4),con)
 for x in [112,125,137]:g.box((x,-j*12,0),(1.2,8,5),stone)
g.done('Acceso San Martín',65)
g=Mesh()
for i in range(35):
 a=-pi*.5+pi*i/35;d=a+pi/35
 g.quad((101,-12,3.52),(101+41*cos(a),-12+24*sin(a),3.52),(101+41*cos(d),-12+24*sin(d),3.52),(101,-12,3.53),pave)
 g.rod((101+41*cos(a),-12+24*sin(a),3.52),(101+41*cos(d),-12+24*sin(d),3.52),.26,chalk)
g.done('Plaza de acceso',65)
g=Mesh()
for x in [-11,11]:g.box((x,130,18),(1.9,2.8,40),con)
g.box((0,129,36),(30,2,12),black);g.box((0,127.92,36),(28,.15,10),glass)
g.done('Marcador norte',63,141)
g=Mesh()
for x in [-11,11]:g.box((x,130,16),(1.9,2.8,35),con)
for z in [33,35]:g.rod((-12,130,z),(12,130,z),.22,steel)
for i in range(12):g.rod((-12+2*i,130,33),(-10+2*i,130,35),.16,steel)
g.done('Retiro de la pantalla • estructura',141,143.5)
g=Mesh()
for x in [-11,11]:g.box((x,130,12),(1.9,2.8,27 if x<0 else 22),con)
for z in [26,28]:g.rod((-12,130,z),(0,130,z),.18,steel)
for i in range(6):g.rod((-12+2*i,130,26),(-10+2*i,130,28),.11,steel)
g.done('Diciembre • soporte remanente esquemático',143.5)
g=Mesh()
for i in range(8):
 angle=(i-4)*step*.75;g.rod(pt(angle,95,120,26),pt(angle,95,120,36),.16,steel)
g.done('San Martín • apoyos en montaje',143)
g=Mesh()
for i in range(13):
 angle=2.73+i*.045 if i<7 else -.72+(i-7)*.064
 x,y,z=pt(angle,112,138,-1.76)
 g.rod((x,y,z),(x,y,-1.3),1.18,stone,12)
g.done('Diciembre • pilotes indicativos',144)
g=Mesh();g.box((0,127.76,36),(24,.12,8),glass)
for x in range(-10,11):g.box((x,127.66,36),(1,.07,1.25),red)
g.done('Panel digital',76.3,135)
g=Mesh();g.box((0,127.7,36),(30,.24,12),black)
g.box((0,127.5,36),(28,.22,9),chalk)
for j in range(26):g.box((-12.5+j,127.3,32.6+j*.265),(1.01,.19,2),red)
g.done('Pantalla',135,141)
g=Mesh()
for j in range(80):
 a=j*step;d=a+step
 for z in [3.2,9.2,15.2]:strip(g,a,d,99,127,z,.21,.22,light)
g.done('Luz de galerías',145)
# Perimeter signage on the lower front
g=Mesh()
for i in range(80):
 a=i*step;d=a+step
 strip(g,a,d,52.7,89.7,.56,.22,.64,black)
g.done('Borde inferior',125)
# Floating linework below the older tiers is avoided by filling the retaining face
g=Mesh()
for i in range(80):
 a=i*step;d=a+step;strip(g,a,d,53.1,90.1,.41,.9,2.3,stone)
g.done('Muro del campo',82)
g=Mesh()
for i in range(6):
 for j in range(2):
  g.box(((-1)**j*38,(i-2.5)*18,-1.06),(.21,17.9,1.2),red if i%3==1 else chalk)
for sign in [-1,1]:
 for x in [-26,26]:g.box((x,sign*57,-1.07),(18,.21,1.2),red)
g.done('Bordes',123)
g=Mesh()
for x in [41,51]:g.box((x,0,-1.62),(9,8,.2),black)
for y in [-4,4]:g.box((48,y,-.4),(13,.3,2.5),con)
g.box((51,0,1),(9,8,.43),black)
g.done('Túnel único',125)

group('05 • Obra')
# Lattice gantry, formwork & field equipment
g=Mesh()
for i in (-1,1):
 for j in (-1,1):g.rod((i,j,-1.9),(i,j,43),.12,steel)
 for j in range(21):g.rod((i,(-1)**j,j*2),(i,-(-1)**j,j*2+2),.105,steel)
 g.rod((-9,i,39),(31,i,39),.21,steel);g.rod((0,i,43),(29,i,39),.09,steel)
g.box((-6,0,38),(5,3,3),stone);g.box((2,0,38),(3,2.5,3),pine)
for i in range(20):g.rod((-9+i*2,-1,39),(-7+i*2,1,39),.12,steel)
g.rod((24,0,39),(24,0,30),.055,black);g.box((24,0,29),(6,1.4,1.4),pine)
for i,(x,y,a,e) in enumerate([(109,-14,15,34),(-107,-28,17,35),(20,135,53,63)]):
 o=g.done('Grúa de montaje',a,e);o.location=(x,y,0)
 key(o,'rotation_euler',a,(0,0,pi if not i else -.8));key(o,'rotation_euler',e,(0,0,5 if not i else 1))
g=Mesh()
for i in range(11):
 x=98*cos((i-5)*step);y=123*sin((i-5)*step)
 for j in [-1,1]:
  g.rod((x+j,y,-1.8),(x+j,y,18),.09,pine)
  for k in range(5):g.box((x+j,y,3*k),(1.8,9,.17),pine)
 for k in range(5):g.rod((x+1,y-4,k*3),(x+1,y+4,k*3+3),.08,steel)
 g.box((x,y,2),(1.7,1.7,6),pine)
 for j in range(3):
  p=Vector((x+2,y+j*1.2,3*j+.1))
  g.rod(p,p+Vector((0,0,.85)),.19,black);g.rod(p+Vector((0,0,.8)),p+Vector((0,0,1.45)),.26,chalk);g.rod(p+Vector((0,0,1.45)),p+Vector((0,0,1.76)),.16,pine)
g.done('Cimbra y cuadrilla',11,22)
for j in range(6):
 t=10+j*.6
 x,y,z=pt((j-3)*step,86,114,0)
 o=box('Hormigonado',(x,y,0),(1.07,1.38,1),stone,t,t+2.5)
 key(o,'scale',t,(1,1,.2));key(o,'scale',t+2.5,(1,1,19))
 move(o,t,(x,y,-1));move(o,t+2.5,(x,y,8.5))
def equipment(exc=True):
 g=Mesh()
 for side in [-1,1]:
  for x in [-2,-1,1.7]:g.rod((x,side,0.64),(x,side*1.44,.64),.62,black,12)
  if exc:g.box((0,side*1.2,.61),(5,.55,1.07),black)
 g.box((0,0,1.32),(5.4,2.6,.45),steel);g.box((1.6,0,2.23),(1.92,2.66,1.7),gold)
 g.box((1.72,0,2.72),(1.82,2.71,.88),glass);g.box((1.6,0,3.26),(2,2.75,.15),gold)
 if exc:
  g.box((-1,0,2),(3.2,2.5,1.16),gold)
  g.rod((1.8,-1,2),(4,-1,5),.34,gold);g.rod((4,-1,5),(6,-1,1),.28,gold)
  g.rod((2.3,-1,2),(4,-1,4.7),.13,steel);g.box((5.7,-1,.8),(1.2,1.5,1.1),steel)
 else:
  g.box((-1.85,0,2.35),(4.8,2.7,1.77),gold);g.box((-1.85,0,3.22),(4.46,2.52,.33),earth)
 return g
for i in range(3):
 o=equipment().done('Retroexcavadora',81,91)
 for j in range(6):move(o,80+j*2,(min(41,-49+max(0,j-1)*22),i*19-18,-1.63))
for i in range(4):
 o=equipment(False).done('Transporte',82,91);o.rotation_euler.z=0
 move(o,82,(-50+i*.4,-49+i*11.5,-1.61));move(o,91,(32+i*2,-49+i*11.5,-1.61))
# Engineering diorama above the pitch
g=Mesh()
for i in range(9):
 angle=-.94+i*.093
 x,y,z=pt(angle,113,139,-1.7)
 g.rod((x,y,z),(x,y,-1.31),2.4,earth,18)
 g.rod((x,y,z),(x,y,-1.12),1.3,con,18)
 for j in range(8):
  dx=cos(j*pi/4);dy=sin(j*pi/4)
  g.rod((x+dx,y+dy,-1.2),(x+dx,y+dy,1.24),.06,steel)
g.done('Obras perimetrales • posición indicativa',140)
g=Mesh()
g.box((0,0,-.4),(9,3,1.6),gold);g.box((-3,0,1),(2.1,2.8,1.8),glass)
for i in range(5):g.rod((-3+i*1.55,-1.7,-.86),(-3+i*1.55,1.7,-.86),.8,black,12)
g.rod((0,0,.3),(-21,0,43),.71,gold,8);g.rod((-21,0,43),(-21,0,35),.063,steel)
g.rod((-21,0,35),(-21,0,34),.29,black)
o=g.done('Grúa • apoyos temporarios',140);o.location=(115,-51,0)
group('06 • Sección ampliada')
H=800
cutbg=mat('Estudio','19232f')
box('Fondo del corte',(0,8,H),(180,.5,100),cutbg,91,120)
box('Base del corte',(0,0,H-1.63),(180,100,.23),cutbg,91,120)
def layer(n,z,h,m,a):
 o=box(n,(0,0,H+z),(12,5,h),m,a,120)
 move(o,a,(-14,0,H+z));move(o,a+1.35,(0,0,H+z));return o
g=Mesh()
for i in range(12):
 o=box('Apertura',(i-5.5,0,H+1.5),(.999,5,3),earth,91,95)
 move(o,91+i*.16,o.location.copy());move(o,92.8+i*.16,(i-5.5,11,H+1.5))
box('Estrato',(0,0,H-.75),(12,5,1.5),wet,91,120)
box('Napa variable',(0,-.02,H-.32),(12.02,5.02,.17),water,93,120)
for x in [-5.8,5.8]:
 g.rod((x,-2.56,H),(x,-2.56,H+3),.021,chalk)
 for z in [0,1.2,3]:g.box((x,-2.56,H+z),(.37,.04,.053),chalk)
g.done('Cotas',92,120)
layer('Geotextil',0,.04,black,95)
layer('Grava inferior',.16,.3,gravel,95.6)
layer('Geotextil superior',.33,.04,black,97.3)
layer('Suelo seleccionado',.58,.5,earth,98.7)
layer('Lecho drenante',.9,.14,gravel,100.6)
layer('Arena',1.045,.15,sand,103)
layer('Arena y turba',1.16,.08,wet,104.5)
layer('Híbrido',1.23,.07,grass,106)
for k,z in enumerate([.165,.91]):
 g=Mesh()
 for x in [-4,-2,0,2,4]:
  g.rod((x,-2.72,H+z),(x,2.5,H+z),.125 if not k else .077,steel,16)
  g.rod((x,-2.74,H+z),(x,-2.72,H+z),.1 if not k else .06,black,16)
  g.rod((x,-2.82,H+z),(x,-2.74,H+z),.04,cyan,8)
 g.rod((-5,-2.85,H+z),(5,-2.85,H+z),.052 if k else .08,glass,12)
 for x in [-5,5]:g.box((x,-2.8,H+z),(.39,.5,.39),steel)
 g.done(['Captación freática','SIS Air'][k],96.9+k*5,120)
g=Mesh()
for i in range(550):
 x=R(-5.97,5.97);y=R(-2.49,2.49)
 g.rod((x,y,H+1.21),(x+.036,y,H+R(1.3,1.41)),.018,lime,3)
 if i%4==0:g.rod((x,-2.515,H+1.29),(x+.02,-2.515,H+1.08),.009,chalk,3)
g.done('Raíces y costura',107.35,120)
for i in range(7):
 g=Mesh()
 for j in range(45):
  x=R(-5.6,5.6);y=R(-2.45,2.3);g.rod((x,y,0),(x+.035,y,.22),.014,cyan,4)
 o=g.done('Lluvia',109,117)
 for j in range(9):
  t=109+j+i/7;move(o,t,(0,0,H+5));move(o,t+.96,(0,0,H+1.28))
for i in range(8):
 g=Mesh();v=(-1)**i
 g.rod((-.1,0,0),(.1,0,0),.044,cyan)
 o=g.done('Flujo hacia cámaras',97.2+i*.52,120)
 for j in range(6):
  t=97.2+i*.52+j*4
  for dt,x,z in [(0,1,-.3),(1,1,.165),(3.93,5,.165)]:move(o,t+dt,(v*x,-3,H+z))
for i in range(10):
 g=Mesh()
 for j in [-1,1]:
  g.rod((0,0,0),(j*.21,0,.01),.032,cyan)
  for v in [-1,1]:g.rod((j*.21,0,0),(j*.14,0,v*.065),.022,cyan)
 o=g.done('Flujo',110+i*.4,120)
 v=(-1)**i
 for j in range(3):
  t=110+i*.4+j*3
  for dt,x,z in [(0,2,1.38),(.65,2,.91),(2.85,5,.91)]:move(o,t+dt,(v*x,-2.97,H+z))
group('07 • Fotografía')
s.world=b.data.worlds.new('Cielo');s.world.use_nodes=True
bg=s.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.54,.69,.88,1)
sun=obj('Sol',b.data.lights.new('Sol','SUN'));sun.data.angle=.078
sun.rotation_euler=(.89,-.52,-.45)
for t,p,q,c in [(0,3.6,.39,(1,.89,.72)),(139,3.6,.39,(1,.89,.72)),(144,2,.45,(1,.57,.32)),(148,.12,.14,(.5,.65,1))]:
 key(sun.data,'energy',t,p);key(bg.inputs[1],'default_value',t,q);key(sun.data,'color',t,c)
area=obj('Luz de cancha',b.data.lights.new('Luz de cancha','AREA'));area.location=(0,0,64);area.data.shape='DISK';area.data.size=96
key(area.data,'energy',144,0);key(area.data,'energy',147,172000)
cam=obj('Cámara',b.data.cameras.new('Óptica'));cam.data.clip_start=2.0;cam.data.clip_end=2600;cam.data.lens=43;s.camera=cam
shots=[
 (0,(240,-410,290),(162,-314,239),(0,0,0)),
 (8,(155,-142,97),(147,-74,49),(86,-39,6)),
 (15,(155,61,41),(153,-23,51),(91,1,12)),
 (22,(270,319,236),(213,358,277),(0,0,8)),
 (36,(6,422,264),(4,379,236),(0,0,9)),
 (44,(4,379,236),(4,379,236),(0,0,9)),
 (53,(-186,-253,196),(-105,-258,160),(0,45,20)),
 (64,(-83,-378,246),(139,-359,248),(0,0,7)),
 (74,(5,-53,3),(-14,-40,8),(0,85,20)),
 (80,(113,-144,162),(47,-89,98),(0,0,0)),
 (86,(16,-36,9),(52,-40,10),(19,-12,1)),
 (91,(6,-23,11),(3,-21,7),(0,0,H+1)),
 (99,(3,-21,7),(-2,-18,4),(0,0,H+.8)),
 (107,(-2,-18,4),(-3,-19,6),(0,0,H+.8)),
 (114,(-3,-19,6),(0,-23,10),(0,0,H+1)),
 (120,(0,-49,3),(17,-44,7),(0,62,11)),
 (125,(23,-168,196),(85,-128,182),(0,9,1)),
 (132,(-57,9,8),(-49,-4,6),(63,0,11)),
 (138,(302,-245,255),(155,-372,286),(0,0,9))]
for i,(t,p,q,target) in enumerate(shots):
 end=shots[i+1][0] if i+1<len(shots) else 150
 s.timeline_markers.new(str(t)+' s',frame=t*24+1)
 for tt,pos in [(t,p),(end-1/24,q)]:
  pos=Vector(pos);pos.z+=H if 91<=t<120 else 0
  if t==86:target=(-3 if tt==86 else 36,-16,1)
  move(cam,tt,pos);key(cam,'rotation_euler',tt,(Vector(target)-pos).to_track_quat('-Z','Y').to_euler())
for name,sec in [('Monumental_Historico',40),('Monumental_Ingenieria',113),('Monumental',144)]:
 s.frame_set(sec*24+1)
 for screen in b.data.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.clip_end=4000;ar.spaces.active.overlay.show_overlays=False
 b.ops.wm.save_as_mainfile(filepath=str(root/'blender'/(name+'.blend')),compress=True)


