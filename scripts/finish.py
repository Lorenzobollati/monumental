"""Edición 24 fps. El piloto temporal usa 4 muestras/s y el máster 24."""
import json,sys,subprocess,os,shutil
from pathlib import Path
from runner import run
target=Path('documentary');target.mkdir(exist_ok=True)
years=[(0,1935),(8,1936),(20,1937),(36,1938),(41,1938),(46,1957),(47,1958),(53,1958),(55,1976),(56,1977),(63,1978),(66,1978),(74,2010),(79,2019),(80,2020),(108,2020),(109,2021),(123,2021),(124,2022),(125,2023),(131,2023),(132,2024),(135,2025),(139,2025),(140,2026),(150,2026)]
def overlay(height):
 k=height/1440
 def px(x):return round(x*k)
 fx=['format=yuv420p','eq=contrast=1.035:saturation=1.08']
 def txt(word,size,x,y,a,b,bold=True,fade=.3):
  font='arialbd' if bold else 'arial'
  path="C\\:/Windows/Fonts/"+font+".ttf"
  alpha=f":alpha='min(1,min((t-{a})/{fade},({b}-t)/{fade}))'" if fade else ''
  fx.append(f"drawtext=fontfile='{path}':text='{word}':fontsize={px(size)}:fontcolor=white:x={x}:y={px(y)}:shadowcolor=black@0.8:shadowx=1:shadowy=2:bordercolor=black@0.22:borderw={px(2)}:enable='gte(t,{a})*lt(t,{b})'"+alpha)
 fx.append(f'drawbox=x={px(88)}:y={px(1301)}:w={px(8)}:h={px(56)}:color=0xEB243B:t=fill')
 def year(t):
  for (a,y),(b,v) in zip(years,years[1:]):
   if a<=t<b:return int(y+(v-y)*(t-a)/(b-a))
  return 2026
 a=0
 for i in range(1,3601):
  if i==3600 or year(i/24)!=year(a/24):
   txt(year(a/24),72,px(119),1302,a/24,i/24,True,0);a=i
 mid='(w-text_w)/2'
 txt('MONUMENTAL',162,mid,566,.4,6.7,True,.9)
 txt('La construcción de una historia',60,mid,746,.85,6.7,False,.8)
 txt('1935    —    2026',39,mid,855,1.4,6.7,False,.6)
 for a,b,t in [(36,40.7,'La herradura'),(48,52.8,'Almirante Brown  /  baja y media'),(59,63.8,'El cierre del anillo'),(81,86,'Excavación   ·   ≈ 35.000 m³'),(91,95,'Fondo de obra   −3,00 m     /     Césped   −1,80 m'),(95,98.8,'Napa   /   Grava 30 cm   ·   Tubos Ø 250 mm'),(98.8,101.2,'Suelo compactado   ·   50 cm en promedio'),(101.2,104.5,'Drenaje y aireación   /   SIS Air'),(104.5,107,'Arena y turba'),(107,110,'Césped híbrido cosido'),(110,114,'El agua atraviesa el sustrato'),(114,119.7,'Captación y drenaje'),(135,138.6,'85.018 espectadores'),(140,144,'Ampliación y techado en obra')]:
  txt(t,46,px(353),1312,a,b,False)
 txt('CORTE ESQUEMÁTICO',34,px(90),85,91,119.95)
 txt('Lorenzo Bollati',56,'w-text_w-'+str(px(92)),1244,145,149.95)
 txt('Creado con Codex y Blender',35,'w-text_w-'+str(px(92)),1320,145,149.95,False)
 fx+=['fade=in:d=0.55','fade=out:st=149.25:d=0.75']
 return ','.join(fx)
def probe(p,count=3600):
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,avg_frame_rate,duration','-of','json',str(p)]))['streams']
 assert info[0]['codec_name']=='h264' and int(info[0]['nb_frames'])==count and info[1]['codec_name']=='aac',info
 print(p,info,flush=True)
 return info
def encode(src,out,fx,crf,speed='fast',limit=None):
 tmp=out.with_suffix('.tmp.mp4')
 run('ffmpeg','-loglevel','error','-y',*src,'-vf',fx,'-c:v','libx264','-threads','8','-preset',speed,'-crf',str(crf),'-pix_fmt','yuv420p','-r','24','-c:a','aac','-b:a','256k','-movflags','+faststart',*(limit or []),str(tmp))
 tmp.replace(out)
def finish(draft):
 tag='pilot' if draft else 'qhd'
 if draft:
  for i in range(600):
   p=Path('checkpoints/pilot/f%04d.jpg'%(1+6*i));dst=p.with_name('p%04d.jpg'%i)
   if not dst.exists():os.link(p,dst)
 src=['-framerate','4' if draft else '24','-start_number','0' if draft else '1','-i',f'checkpoints/{tag}/'+('p' if draft else 'f')+'%04d.jpg','-i','audio/Ventana.wav','-af','volume=-3.5dB','-t','150']
 preview=target/'Monumental_Preview_720p.mp4'
 if draft:
  encode(src,preview,'fps=24,'+overlay(720),22,'veryfast');probe(preview);return
 master=target/'Monumental_Master_1440p.mp4'
 encode(src,master,overlay(1440),15);probe(master)
 silent=target/'Monumental_Sin_Narracion_1440p.mp4'
 if silent.exists() and silent.samefile(master):pass
 else:
  dup=target/'alias.tmp.mp4'
  if not dup.exists():os.link(master,dup)
  dup.replace(silent)
 for file,h,crf in [(preview,720,24),(target/'Monumental_Social_1440p.mp4',1440,20)]:
  encode(['-i',str(master)],file,'scale=-2:'+str(h),crf,'veryfast');probe(file)
 run(sys.executable,'scripts/stills.py')
 run(sys.executable,'scripts/social.py')
 run(sys.executable,'scripts/review.py',str(master))
if __name__=='__main__':finish('draft' in sys.argv)
