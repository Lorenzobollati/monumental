from PIL import Image,ImageDraw
from pathlib import Path
import requests,io,concurrent.futures,json
from urllib.parse import urljoin
links=json.loads(Path('sources/links.json').read_text('utf-8-sig'))
def plate(k):
 urls=Path('references/'+k+'.img').read_text('utf8').splitlines()
 def one(t):
  i,u=t
  if not u or u.startswith('data:') or (k=='a0' and i>8) or (k=='o0' and i not in range(1,12)):return
  try:
   p=Path(('historical_photos' if k=='o0' else 'blueprints' if k=='a0' else 'references')+'/'+k+'-'+str(i)+'.jpg')
   if not p.exists():
    r=requests.get(urljoin(links[k],u),timeout=10);r.raise_for_status()
    Image.open(io.BytesIO(r.content)).convert('RGB').save(p,quality=94)
   im=Image.open(p);im.thumbnail((215,131));return (i,im)
  except:pass
 with concurrent.futures.ThreadPoolExecutor(8) as pool:ims=[t for t in pool.map(one,enumerate(urls[:42])) if t and t[1].width>100]
 if not ims:return
 out=Image.new('RGB',(880,150*((len(ims)+3)//4)));d=ImageDraw.Draw(out)
 for n,(i,im) in enumerate(ims):
  x=n%4*220;y=n//4*150;out.paste(im,(x,y));d.text((x,y+131),k+str(i))
 out.save('references/'+k+'-sheet.jpg')
for k in ['o0','a0','d0','m3','k0']:plate(k)

