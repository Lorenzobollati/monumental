"""FFmpeg concat can leave the final packet without duration at microsecond time base."""
from finish import *
for name,n in [('Trailer_30s',720),('Teaser_15s',360),('Vertical_15s',360)]:
 p=Path('SOCIAL_MEDIA',name+'.mp4')
 v=probe(p,n)[0]
 if v['avg_frame_rate']=='24/1' and float(v['duration'])==n/24:continue
 tmp=Path('checkpoints',name+'.mp4')
 run('ffmpeg','-v','error','-y','-i',str(p),'-c','copy','-bsf:v','setts=pts=PTS:dts=DTS:duration=41667','-video_track_timescale','24000','-movflags','+faststart',str(tmp))
 v=probe(tmp,n)[0];assert v['avg_frame_rate']=='24/1' and float(v['duration'])==n/24
 tmp.replace(p)
