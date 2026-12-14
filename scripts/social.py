"""Create separate social assets without uploading anything."""
from finish import *
from PIL import Image,ImageFont,ImageDraw
out=Path('SOCIAL_MEDIA');out.mkdir(exist_ok=True)
master=str(target/'Monumental_Master_1440p.mp4')
social=target/'Monumental_Social_1440p.mp4'
if not (out/social.name).exists() or not (out/social.name).samefile(social):
 alias=out/'social.tmp.mp4';os.link(social,alias);alias.replace(out/social.name)
def shorts(path,starts):
 dur=len(starts)*5
 cuts=''.join(f'[0:v]trim=start={t}:duration=5,setpts=PTS-STARTPTS[v{i}];' for i,t in enumerate(starts))
 cuts+=''.join(f'[v{i}]' for i in range(len(starts)))+f'concat=n={len(starts)}:v=1:a=0'
 cuts+=',scale=1920:1080'
 cuts+=f',fade=out:st={dur-.55}:d=0.55[v];[0:a]atrim=start={150-dur}:duration={dur},asetpts=PTS-STARTPTS,afade=in:d=0.55[a]'
 run('ffmpeg','-v','error','-y','-i',master,'-filter_complex',cuts,'-map','[v]','-map','[a]','-c:v','libx264','-threads','8','-preset','veryfast','-crf','18','-c:a','aac','-b:a','224k','-movflags','+faststart',str(out/path))
 probe(out/path,dur*24)
shorts('Trailer_30s.mp4',[31,47,58,86,108,145])
shorts('Teaser_15s.mp4',[35,86,145])
# Reframe raw QHD views so the original lower thirds are never clipped.
inputs=[];fx=''
for i,(sec,date) in enumerate([(36,'1938'),(110,'2021'),(145,'2026')]):
 inputs+=['-framerate','24','-start_number',str(sec*24+1),'-t','5','-i','checkpoints/qhd/f%04d.jpg']
 fx+=f"[{i}:v]crop=810:1440,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{date}':fontsize=58:fontcolor=white:x=55:y=1300:shadowx=2:shadowy=2,setsar=1,setpts=PTS-STARTPTS[v{i}];"
fx+="[v0][v1][v2]concat=n=3:v=1:a=0,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='MONUMENTAL':fontsize=72:fontcolor=white:shadowx=2:shadowy=2:x=(w-text_w)/2:y=80,fade=out:st=14.4:d=0.6[v]"
vp=out/'Vertical_15s.mp4'
run('ffmpeg','-v','error','-y',*inputs,'-ss','135','-i','audio/Ventana.wav','-filter_complex',fx,'-map','[v]','-map','3:a','-af','volume=-3.5dB,afade=in:d=0.55','-t','15','-c:v','libx264','-threads','6','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',str(vp))
probe(vp,360)
run(sys.executable,'scripts/timestamps.py')
x=out/'Monumental_X_138s.mp4'
encode(['-i',master],x,'setpts=PTS*138/150,fps=24,scale=1920:1080',20,'veryfast',['-af','atempo=1.086956522','-t','138','-maxrate','16M','-bufsize','24M'])
assert x.stat().st_size<512000000
probe(x,3312)



