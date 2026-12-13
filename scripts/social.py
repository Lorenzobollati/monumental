"""Create separate social assets without uploading anything."""
from finish import *
from PIL import Image,ImageFont,ImageDraw
out=Path('SOCIAL_MEDIA');out.mkdir(exist_ok=True)
master=str(target/'Monumental_Master_1440p.mp4')
social=target/'Monumental_Social_1440p.mp4'
if not (out/social.name).exists():os.link(social,out/social.name)
def shorts(path,starts,vertical=False):
 dur=len(starts)*5
 cuts=''.join(f'[0:v]trim=start={t}:duration=5,setpts=PTS-STARTPTS[v{i}];' for i,t in enumerate(starts))
 cuts+=''.join(f'[v{i}]' for i in range(len(starts)))+f'concat=n={len(starts)}:v=1:a=0'
 if vertical:cuts+=",crop=810:1440,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='MONUMENTAL':fontsize=74:fontcolor=white:shadowx=2:shadowy=2:x=(w-text_w)/2:y=90"
 else:cuts+=',scale=1920:1080'
 cuts+=f',fade=out:st={dur-.55}:d=.55[v];[0:a]atrim=start={150-dur}:duration={dur},asetpts=PTS-STARTPTS,afade=in:d=.55[a]'
 run('ffmpeg','-v','error','-y','-i',master,'-filter_complex',cuts,'-map','[v]','-map','[a]','-c:v','libx264','-threads','8','-preset','veryfast','-crf','18','-c:a','aac','-b:a','224k','-movflags','+faststart',str(out/path))
 probe(out/path,dur*24)
shorts('Trailer_30s.mp4',[1,31,47,58,108,145])
shorts('Teaser_15s.mp4',[35,109,145])
shorts('Vertical_15s.mp4',[36,110,139],True)
x=out/'Monumental_X_138s.mp4'
encode(['-i',master],x,'setpts=PTS*138/150,fps=24,scale=1920:1080',20,'veryfast',['-af','atempo=1.086956522','-t','138','-maxrate','16M','-bufsize','24M'])
assert x.stat().st_size<512000000
probe(x,3312)

