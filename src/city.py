"""Arbolado en mallas compartidas y alumbrado urbano aproximado."""
random.seed(311)
def canopy():
 g=Mesh()
 g.rod((0,0,0),(0,0,5),.22,iron,6)
 m=random.choice(leaf)
 for i in range(10):
  a=i*2.4;d=R(.9,2.2) if i<8 else .4
  x=d*cos(a);y=d*sin(a);z=R(4.2,6) if i<8 else 6.53
  g.rod((0,0,2),(x,y,z),.13,iron,5)
  vv=[];ff=[]
  for j in range(6):
   for k in range(8):
    w=tau*k/8;u=pi*(j/5-.5);r=R(1.09,2.05)
    vv.append((x+r*cos(w)*cos(u),y+r*sin(w)*cos(u),z+1.18*r*sin(u)))
    if j:
     q=j*8+k;v=j*8+(k+1)%8;ff.append((q-8,v-8,v,q))
  g.add(vv,ff,m if i%4 else random.choice(leaf))
 o=g.done('Fresno')
 for f in o.data.polygons:f.use_smooth=True
 return o
trees=[canopy() for _ in range(9)]
def plant(x,y):
 o=obj('Arboleda',random.choice(trees).data)
 o.location=(x,y,-2);v=R(.68,1.45);o.scale=(v,v,v);o.rotation_euler.z=R(0,tau)
for o in trees:o.location=(R(-330,330),-335,-2)
for i in range(2360):
 x=R(-470,470);y=R(-410,410)
 if math.hypot(x,y)<146 or abs(y+148)<12 or abs(x+.42*y+154)<15 or (105<x<275 and -130<y<130) or abs(y+.422*x-172)<18:continue
 plant(x,y)
g=Mesh()
for k in range(-48,49):
 x=k*9
 for y in [-152,-146]:g.box((x,y,-1.854),(4,.16,.02),chalk)
 if abs(x+215)>19:
  plant(x,-162)
  if k%3==0:
   g.rod((x,-158,-2),(x,-158,8),.13,steel)
   g.rod((x,-158,8),(x,-155,8),.1,steel)
   g.box((x,-155,8),(1,1.8,.24),night)
g.done('Alumbrado y demarcación',62)
random.seed(371)
