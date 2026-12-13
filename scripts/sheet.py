from PIL import Image,ImageDraw
import sys
from pathlib import Path
ps=sorted(Path(sys.argv[1]).glob('*.jpg'))
w=int(sys.argv[2]);h=w*9//16;n=int(sys.argv[3])
out=Image.new('RGB',(n*w,((len(ps)+n-1)//n)*(h+16)));d=ImageDraw.Draw(out)
for i,p in enumerate(ps):
 x=i%n*w;y=i//n*(h+16)
 out.paste(Image.open(p).resize((w,h)),(x,y));d.text((x,y+h),p.stem)
out.save(sys.argv[4],quality=91)
