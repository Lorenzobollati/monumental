from PIL import Image,ImageDraw
import sys
pts=list(map(float,sys.argv[1:]))
im=Image.new('RGB',(1080,219*((len(pts)+2)//3)))
for i,t in enumerate(pts):
 p=Image.open('checkpoints/qhd/f%04d.jpg'%(round(t*24)+1))
 p.draft('RGB',(360,203))
 x=i%3*360;y=i//3*219
 im.paste(p.resize((360,203)),(x,y))
 ImageDraw.Draw(im).text((x+5,y+203),f'{t} s')
im.save('reports/frame%d.jpg'%round(pts[-1]*24+1),quality=92)
