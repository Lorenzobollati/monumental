"""Camiones, excavadoras y movimiento de tierra a escala ilustrativa."""
from mathutils import Quaternion,Euler
group('05B • Terraplenado y carga')
random.seed(2020)
def part(g,name,par=None,place=(0,0,0),radius=.025,on=82,end=91):
 o=g.done(name,on,end);o.parent=par;o.location=place
 if radius:
  md=o.modifiers.new('Canto','BEVEL');md.width=radius;md.segments=3;md.harden_normals=True;md.use_clamp_overlap=False;md.width=min(.016,radius);md.limit_method='ANGLE';md.angle_limit=.62
 return o
def oval(g,at,sz,m,sides=10,levels=6,jitter=.08):
 x,y,z=at;rx,ry,rz=sz;v=[]
 for k in range(levels+1):
  a=pi*(k/levels-.5)
  for j in range(sides):
   t=tau*j/sides;d=R(1-jitter,1+jitter)
   v.append((x+rx*cos(a)*cos(t)*d,y+ry*cos(a)*sin(t)*d,z+rz*sin(a)*d))
 fs=[]
 for k in range(levels):
  for j in range(sides):
   a=k*sides+j;c=k*sides+(j+1)%sides;fs.append((a,c,c+sides,a+sides))
 g.add(v,fs,m)
def rim(g,x,y,z,r,w,m,n=20):g.rod((x,y-w*.5,z),(x,y+w*.5,z),r,m,n)
def hydraulic(g,A,B):
 a=Vector(A);d=Vector(B)
 g.rod(a,d,.073,alloy,12);g.rod(a,a.lerp(d,.48),.12,iron,12);g.rod(a.lerp(d,.45),a.lerp(d,.52),.132,gold,12)
def dump(i,colour,a,y,x):
 main=obj('Camión volcador '+str(i));g=Mesh();B=g.box
 B((-.26,0,.86),(7.58,.92,.32),iron)
 for z in [.91,1.04]:B((-.2,0,z),(7.95,1.42,.155),black)
 for w in [-2.9,-1.54,2.27]:rim(g,w,0,.56,.14,2.18,steel)
 B((.24,0,1.01),(1.64,2.16,.68),steel)
 for j in (-1,1):
  for w in [-.33,.74]:B((w,j*1.091,.98),(.069,.043,.61),black)
  B((-2.2,j*1.03,1.23),(2.85,.52,.12),iron)
  B((-3.65,j*1.045,.79),(.08,.5,.96),rubber)
 B((-1.28,0,1.43),(5.35,2.44,.24),iron)
 for j in [-1,1]:
  B((-1.28,j*1.158,2.13),(5.39,.12,1.38),colour)
  for z in [1.49,2.79]:B((-1.28,j*1.21,z),(5.48,.11,.135),colour)
  for k in range(8):
   w=-3.9+k*.748
   g.rod((w,j*1.234,1.51),(w+.03,j*1.234,2.73),.082,colour,4)
   B((w,j*1.28,1.52),(.36,.035,.052),chalk)
  B((-3.97,j*.96,.92),(.12,.42,.21),red)
 for w in [-3.93,1.38]:
  B((w,0,2.11),(.119,2.38,1.38),colour)
  for l in [-.94,0,.94]:B((w-.07,l,2.1),(.14,.135,1.39),colour)
 B((1.54,0,2.76),(.38,2.51,.16),colour)
 for loc,size,m in [((2.8,0,1.695),(2.13,2.41,.95),paint),((2.72,0,2.45),(1.98,2.31,1.06),paint),((2.72,0,3.065),(2.12,2.47,.18),paint),((2.68,0,3.19),(1.81,2.19,.118),paint),((3.82,0,2.545),(.12,2.22,.79),mirror),((3.92,0,2.977),(.32,2.34,.09),black),((3.881,0,1.62),(.07,1.96,.96),black),((3.7,0,.85),(.56,2.48,.44),iron),((3.99,0,.77),(.04,.55,.135),chalk)]:B(loc,size,m)
 for j in range(7):B((3.93,0,1.21+j*.118),(.065,1.68,.042),steel)
 for j in [-1,1]:
  for xx in [2.08,3.58]:B((xx,j*1.208,1.71),(.019,.014,.89),iron)
  for zz in [1.32,2.11]:B((2.83,j*1.209,zz),(1.51,.019,.021),iron)
  B((2.22,j*1.212,1.95),(.15,.019,.047),gold)
  B((2.91,j*1.175,2.55),(1.42,.052,.76),mirror)
  B((3.61,j*1.193,2.55),(.096,.095,.94),paint)
  B((1.91,j*1.205,2.48),(.17,.09,.95),black)
  B((2.38,j*1.221,1.88),(.21,.04,.057),black)
  g.rod((3.45,j*1.21,2.96),(3.69,j*1.45,2.68),.039,black)
  B((3.69,j*1.434,2.55),(.12,.19,.45),black)
  B((3.992,j*.924,.94),(.053,.48,.166),lamp)
  for k in range(3):B((3.29,j*1.08,.56+k*.246),(.49,.31,.07),steel)
  g.rod((3.89,j*.98,2.16),(3.89,j*.06,2.28),.022,black)
  B((2.28,j*1.05,1.195),(1.34,.52,.11),black)
 for k in range(7):B((1.553,-1,1.43+.205*k),(.22,.45,.042),alloy)
 part(g,'Camión • caja, largueros y cabina',main,radius=.024,on=a)
 g=Mesh()
 for _ in range(120):
  xx=R(-3.68,1.05);yy=R(-.92,.92)
  oval(g,(xx,yy,2.23+.22*cos((xx+1.3)*1.2)),(.47,.27,R(.2,.52)),fill,8,4,.25)
 g.box((-1.25,0,1.88),(5.18,2.22,.8),fill);part(g,'Material acopiado',main,radius=0,on=a)
 if i==0:motion=[(82,-32),(84,-19),(86,x),(89.6,x),(91,x+10.6)]
 else:motion=[(a,x),(86,x+22),(91,x+61)]
 for t,X in motion:move(main,t,(X,y,-1.65))
 for w in [-2.9,-1.54,2.27]:
  for j in [-1,1]:
   g=Mesh();rim(g,0,0,0,.556,.405,rubber,36);rim(g,0,j*.213,0,.35,.061,steel,28);rim(g,0,j*.249,0,.29,.045,iron,24);rim(g,0,j*.281,0,.15,.09,alloy,20)
   for k in range(10):
    ang=k*tau/10;rim(g,cos(ang)*.206,j*.28,sin(ang)*.206,.036,.062,alloy,8)
   for k in range(32):
    ang=k*tau/32;g.rod((.55*cos(ang),-.18,.55*sin(ang)),(.55*cos(ang),.18,.55*sin(ang)),.034,rubber,4)
   tire=part(g,'Rueda • neumático y masa',main,(w,j*1.01,.56),0,on=a)
   for t,X in motion:key(tire,'rotation_euler',t,(0,(X-motion[0][1])/.564,0))
 return main
truck=dump(0,bodywork,82,6.23,1.37)
dump(1,paint,82.3,-30,-41);dump(2,gold,82,29,-39);dump(3,iron,82.25,-21,-45)
def loader(id,Y):
 base=obj('Excavadora '+str(id))
 for t,x in [(82,-36),(84,-18),(86,0),(91,0)]:move(base,t,(x,Y,-1.65))
 g=Mesh();g.box((0,0,.63),(3.44,2.3,.48),iron)
 for j in [-1,1]:
  for k in range(10):rim(g,-1.69+k*.378,j*1.17,.55,.415,.64,iron,18)
  for k in range(14):rim(g,-1.66+k*.256,j*1.486,.53,.138,.059,steel,14)
  for k in range(21):
   for h in [.091,1.01]:g.box((-1.75+k*.175,j*1.17,h),(.159,.76,.143),rubber)
  for v in [-1,1]:
   for k in range(9):
    ang=-pi/2+pi*k/8;rim(g,v*(1.74+.445*cos(ang)),j*1.17,.55+.446*sin(ang),.086,.76,rubber,6)
   rim(g,1.68*v,j*1.51,.54,.289,.06,steel);rim(g,1.68*v,j*1.572,.54,.153,.065,iron)
 g.rod((0,0,.76),(0,0,1.25),1.04,steel,32)
 part(g,'Orugas • rodillos y zapatas',base,radius=.014)
 turret=obj('Torre giratoria');turret.parent=base
 g=Mesh();B=g.box
 B((-.42,0,1.265),(4.22,2.86,.24),iron)
 B((-1.31,0,1.858),(2.42,2.89,1.11),gold)
 B((-2.38,0,1.88),(.47,2.8,.56),black)
 B((-1.5,0,2.48),(1.73,2.13,.18),gold)
 for j in [-1,1]:
  for k in range(12):B((-1.91+.095*k,j*1.454,2.047),(.042,.04,.46),iron)
  B((-1.035,j*1.451,1.52),(2.58,.05,.119),black)
  g.rod((-.33,j*1.22,2.31),(-.33,j*1.22,3.05),.033,iron)
  g.rod((-.33,j*1.22,3.05),(-1.89,j*1.22,3.05),.036,iron)
  g.rod((-1.89,j*1.22,3.05),(-1.89,j*1.22,2.31),.033,iron)
 g.rod((-1.83,.86,2.56),(-1.83,.86,3.22),.086,iron,12)
 B((.72,-.89,1.61),(1.79,1.12,.53),gold)
 B((.72,-.89,2.526),(1.71,1.075,1.5),mirror)
 B((.72,-.89,3.32),(1.88,1.22,.16),gold)
 B((.45,.96,1.83),(1.24,.93,.88),gold)
 for k in [-.11,.43,1.56]:
  for y in [-1.427,-.35]:B((k,y,2.59),(.075,.081,1.44),black)
 for z in [1.93,2.23,3.22]:B((.73,-1.445,z),(1.78,.058,.064),black)
 B((1.61,-.86,3.16),(.102,.92,.108),lamp)
 B((.63,.07,1.61),(1.5,.62,.73),gold)
 part(g,'Cabina de mando',turret,radius=.037)
 g=Mesh()
 g.rod((0,0,0),(2.15,0,.715),.376,gold,5);g.rod((2.12,0,.71),(4.65,0,0),.296,gold,5)
 for side in [-1,1]:
  for x,z in [(0,0),(2.15,.715),(4.65,0)]:rim(g,x,side*.29,z,.16,.09,iron)
  for dx in [0,.08]:
   g.rod((.08,side*.18,.36+dx),(2.12,side*.18,1.1+dx),.028,black)
   g.rod((2.12,side*.18,1.1+dx),(4.61,side*.18,.33+dx),.028,black)
 hydraulic(g,(2.04,0,1.08),(4.87,0,.43))
 boom=part(g,'Pluma',turret,(.47,0,1.68))
 g=Mesh();g.rod((-.4,0,0),(3.4,0,0),.245,gold,5)
 for x in [0,3.4]:rim(g,x,0,0,.21,.66,steel)
 hydraulic(g,(.03,0,.31),(3.34,0,.36))
 stick=part(g,'Brazo',boom,(4.65,0,0))
 g=Mesh()
 profile=[(-.64,-.79),(-.67,-.35),(-.5,-.06),(-.25,.09),(.27,.07),(.64,-.34),(.62,-.88)]
 for y in [-.64,.64]:g.add([(x,y,z) for x,z in profile],[tuple(range(len(profile)))],iron)
 for (x,z),(X,Z) in zip(profile,profile[1:]):g.quad((x,-.64,z),(X,-.64,Z),(X,.64,Z),(x,.64,z),steel)
 for j in range(6):g.box((.58,-.575+j*.23,-.93),(.18,.095,.34),iron)
 rim(g,0,0,0,.17,1.45,gold)
 bucket=part(g,'Cuchara dentada',stick,(3.4,0,0),.025)
 g=Mesh()
 oval(g,(0,0,-.53),(.55,.61,.47),fill,19,9,.13)
 part(g,'Carga de la cuchara',bucket,radius=0,on=86.55,end=89.08)
 states=[(82,0,39,-46,-23),(84,0,29,-58,-15),(86,0,24,-54,-31),(86.55,0,28,-61,-55),(87.4,8,51,-51,-84),(88.2,55,57,-39,-83),(88.85,89,57,-22.5,-79),(89.3,90,57,-22.5,0),(89.85,83,61,-25,20),(90.95,6,32,-57,-31)]
 for t,rot,a,d,c in states:
  key(turret,'rotation_euler',t,(0,0,radians(rot)))
  key(boom,'rotation_euler',t,(0,-radians(a),0));key(stick,'rotation_euler',t,(0,radians(a-d),0));key(bucket,'rotation_euler',t,(0,radians(d-c),0))
 for side in [-1,1]:
  for typ in [0,1]:
   g=Mesh();g.rod((0,0,0),(0,0,1),.103 if typ else .139,alloy if typ else iron,12)
   cyl=part(g,'Cilindro hidráulico',turret,radius=0)
   cyl.rotation_mode='QUATERNION'
   for t,_,a,_,_ in states:
    p=Vector((1.2,side*.375,1.35));u=Vector((.47,0,1.68))+Euler((0,-radians(a),0)).to_matrix()@Vector((2.13,side*.375,.65))
    delta=u-p
    move(cyl,t,p+delta*.44 if typ else p);key(cyl,'rotation_quaternion',t,delta.to_track_quat('Z','Y'));key(cyl,'scale',t,(1,1,delta.length*(.56 if typ else .49)))
 if not id:
  for j in range(17):
   g=Mesh()
   for k in range(8):oval(g,(R(-.43,.43),R(-.31,.31),R(-.2,.2)),(.15,.1,.125),fill,6,4,.24)
   t=88.92+j*.022
   clod=part(g,'Tierra descargada',radius=0,on=t,end=t+.52)
   for z in [0,.5,1]:move(clod,t+z*.52,(.12,6.13+.24*z,2.15-1.58*z*z))
loader(0,0);loader(1,-40);loader(2,43)
# Granular ground and discontinuous excavated front
for i in range(68):
 g=Mesh()
 for k in range(12):
  x=(i-33.5)*1.37;y=(k-5.5)*9.62
  if math.hypot(x/52,y/81)>1.018:continue
  g.box((x,y,-.854),(1.38,9.68,1.788),ballast)
 g.done('Relleno • franjas',7+i*.032,82+i*.066)
g=Mesh()
for y in [-40,-30,-21,0,6.23,29,43]:
 for j in [-1,1]:
  for k in range(2):
   w=j*(.94+.18*k)
   g.box((-9,y+w,-1.674),(69,.176,.025),wet)
  for n in range(222):
   u=n*.216-39
   g.box((u,y+j*1.06,-1.663),(.045,.30,.014),wet,j*.42)
for i in range(2700):
 x=R(-36,36);y=R(-54,53);r=R(.02,.15)
 oval(g,(x,y,-1.681),(r,r*.72,r*.65),random.choice([fill,wet,ballast]),5,3,.26)
g.done('Huellas y cascotes',82,120)
for j,(x,y,r,h) in enumerate([(6.9,.08,2.45,1.04),(-9,11,5,2.9),(-13,-10,3,1.68),(-16,16,6,3.5),(21,18,4,2.35),(12,-12,2.5,1.25),(-7,38,3.5,1.94),(23,-36,6,3.22)]):
 g=Mesh()
 v=[(0,0,h)];fs=[]
 for ring in range(1,32):
  d=ring/31
  for k in range(80):
   a=tau*k/80
   u=d*(1+.065*sin(5*a+j)+.085*cos(3*a)+.025*cos(13*a)+R(-.025,.025))
   v.append((r*u*cos(a),r*u*sin(a)*.85,h*(.99-d**1.22+.04*sin(a*7+2*d)*d+R(-.033,.033))-.19*d))
   q=1+(ring-1)*80+k;z=q+1 if k<79 else q-79
   fs.append((0,q,z) if ring==1 else (q-80,q,z,z-80))
 g.add(v,fs,fill)
 for k in range(90):
  a=R(0,tau);d=R(0,1)**.5;rad=r*R(.008,.042)
  oval(g,(r*d*cos(a),r*d*sin(a)*.85,h*(.96-d**1.22)-.14*d),(rad,rad*.78,rad*.72),fill,6,4,.28)
 pile=part(g,'Acopio',place=(x,y,-1.65),radius=0,on=84.9 if x>0 else 83.7)
 for poly in pile.data.polygons:poly.use_smooth=True
 if j==0:
  key(pile,'scale',86.25,(1,1,1));key(pile,'scale',87,(1,1,.6))


