"""Private finding aid. Only source IDs and URLs are intended for distribution."""
from pathlib import Path
from PIL import Image, ImageDraw
import shutil
cache=Path('checkpoints/other');cache.mkdir(exist_ok=True)
index=[]
def collect(folder,prefix,keys):
 for p in sorted(Path(folder).glob(prefix+'-*.jpg')):
  i=int(p.stem.split('-')[1])
  if i not in keys:
   if not (cache/p.name).exists():p.rename(cache/p.name)
   continue
  index.append((keys[i],p,prefix))
collect('historical_photos','o0',{i:('1936–38 · estructura' if i<=3 else '1938 · inauguración' if i<=6 else '1958–77 · norte' if i<=9 else '1978 · anillo' if i==10 else '1998 · accesos') for i in range(1,12)})
collect('blueprints','a0',dict(enumerate(['Propuesta / +15.50','Propuesta / +22.00','Propuesta / +29.30','Propuesta / +35.30','Propuesta / +46.66','Corte Belgrano','Corte Centenario','Corte San Martín','Corte Sívori'])))
for i,k,n in [('EAM60','r6_0','1978 · Sívori Alta'),('o1_30','o1','1938 · acceso'),('af4_33','af4','2020 · campo'),('c1_45','c1','2023 · gradas'),('p1_41','p1','2025 · pantalla')]:
 index.append((n,Path('references',i+'.png'),k))
for i,k,n in [(10,'d0','IDOM · interior'),(15,'m3','River · anillo'),(22,'m3','2026 · exterior')]:
 index.append((n,Path('references',f'{k}-{i}.jpg'),k))
body='<meta charset=utf-8><style>body{font:17px system-ui;background:#18191a;color:#fff}a{display:inline-block;width:300px;color:white;padding:15px}img{width:100%;height:205px;object-fit:contain}</style><h1>Archivo de consulta privado</h1><p>Las láminas de anteproyecto no acreditan una obra realizada. No redistribuir.</p>'
for title,p,k in sorted(index,key=lambda v:v[0]):
 if p.exists():body+=f'<a href="../{p.as_posix()}"><img loading=lazy src="../{p.as_posix()}">{title} · {k}</a>'
Path('references/index.html').write_text(body,'utf8')
out=Image.new('RGB',(900,300),'white')
for i in range(5):
 a=Image.open(f'blueprints/a0-{i}.jpg');a.thumbnail((178,296));out.paste(a,(180*i,2))
out.save('references/plantas.jpg')
