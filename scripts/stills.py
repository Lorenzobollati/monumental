from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import shutil
out=Path('SOCIAL_MEDIA');out.mkdir(exist_ok=True)
def frame(t):
 p=Path('checkpoints/qhd/f%04d.jpg'%(t*24+1))
 return p if p.exists() else Path('renders/%03d.jpg'%t)
for t in [40,52,72,89,112,145]:shutil.copyfile(frame(t),out/f'Fotograma_{t}.jpg')
im=Image.open(frame(145)).convert('RGB')
im.crop((0,160,2560,1280)).save(out/'Portada.jpg',quality=96)
im=im.resize((1280,720));d=ImageDraw.Draw(im,'RGBA')
for j in range(300):d.line((0,719-j,1280,719-j),(4,7,11,int(239*(1-j/300))))
d.rectangle((54,553,65,669),fill='#ec2236')
for y,t,size in [(540,'MONUMENTAL',89),(639,'1935 — 2026     /     LORENZO BOLLATI',25)]:
 d.text((86,y),t,fill='white',font=ImageFont.truetype('arialbd.ttf',size))
im.save(out/'YouTube.jpg',quality=94)
for t in [1,13,18,28,40,52,58,64,71,72,78,84,89,93,98,104,112,121,128,134,139,145,149]:
 im=Image.open(frame(t));im.thumbnail((1760,990));im.save('website/%03d.webp'%t,quality=89)

