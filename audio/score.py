"""La ventana al río · partitura original en re mayor y si menor. 96 bpm, 60 compases."""
import numpy as np, wave,functools
from pathlib import Path
sr=48000;beat=.625;bar=4*beat
mix=np.zeros((sr*150,2),np.float32)
@functools.lru_cache(maxsize=180)
def sample(kind,note,dur):
 f=440*2**((note-69)/12);t=np.arange(round(dur*sr))/sr
 x=2*np.pi*f*t
 if kind=='p':
  y=sum(a*np.sin(x*i*(1+.00013*i*i))*np.exp(-(1+.43*i)*t) for i,a in enumerate([0,1,.45,.23,.11,.048,.032,.025,.012]))
  y+=.48*np.sin(x*1.0014)*np.exp(-t*1.2)+.12*np.sin(x*2.003)*np.exp(-t*.87)
  y*=1-np.exp(-t*240)
 elif kind=='b':
  y=np.sin(x-.21*np.exp(-t*60))*.82+.3*np.sin(2*x)+.17*np.sin(3*x)
  y*=(1-np.exp(-t*50))*np.exp(-t*2.2)
 else:
  y=np.zeros_like(t)
  for j in [-2,-1,0,1,2]:
   ph=x*(1+.0016*j)+.065*np.sin(t*(29+j)+j)+.83*j
   for i,w in enumerate([0,1,.4,.31,.22,.09,.09,.06,.04,.04] if kind=='s' else [0,1,.68,.39,.2,.09,.04,.02]):
    if i:y+=w*np.sin(ph*i)/4
  y*=np.minimum(1,t/(.44 if kind=='s' else .14))**1.18*(.91-.14*np.cos(2*np.pi*t/dur))
 y*=np.minimum(1,(dur-t)/min(.48,dur/3))
 return y.astype(np.float32)
def play(t,kind,n,v,d=2.5,pan=0):
 i=int(sr*t);y=sample(kind,n,d)[:len(mix)-i]*v
 mix[i:i+len(y),0]+=y*(1-pan);mix[i:i+len(y),1]+=y*(1+pan)
D=(38,57,62,66,69);G=(31,55,59,62,69);Bm=(35,54,59,62,66);A=(33,57,61,64,69);Em=(40,55,59,64,66);F=(30,54,57,61,66);As=(33,57,62,64,69)
prog=[D,G,Bm,As,D,F,G,A, Bm,G,D,A,Em,G,As,D, G,D,Bm,A,G,Em,D,A, Bm,G,D,As,G,D,Em,A, Bm,F,G,A,Em,Bm,G,As, D,A,Bm,G,D,F,G,A, G,A,Bm,D,Em,G,A,D, G,As,D,D]
assert len(prog)==60
for k,ch in enumerate(prog):
 t=k*bar;root,*notes=ch
 amp=np.interp(k,[0,4,12,15,20,25,31,36,41,48,53,57,59],[.16,.24,.54,.7,.52,.76,.6,.26,.59,1,.84,1,.14])
 play(t,'p',root+12,.22+amp*.14,4,-.26)
 for j,n in enumerate(notes[:3]):
  play(t+.024*j,'s',n,.125*amp+.024,3.15,(j-1)*.34)
 play(t,'s',root,.21*amp,3.18,-.07)
 if k<59:
  ar=[0,2,3,1,2,0,3,2] if k%2==0 else [1,2,3,2,0,2,1,2]
  for j,v in enumerate(ar):
   if (amp<.4 and j%2) or (amp<.65 and j in [3,7]):continue
   play(t+j*beat/2,'p',notes[v],(.13 if j%2 else .2)*(.66+amp*.45),2.2,.27)
  melody=[74,76,78,81,78,76,74,73,71,74,78,76,74,71,69,69]
  n=melody[(k%8)*2]
  for j in range(2):
   pitch=melody[(k%8)*2+j] if k<48 else [notes[2]+12,notes[1]+12][j]
   play(t+j*1.25,'p',pitch,.17+amp*.12,2.8,-.11)
   if k>7:play(t+j*1.25,'s',pitch,.155*amp,1.64,.22)
  if amp>.47:
   for j in [0,1.5,2,3.5]:
    play(t+beat*j,'b',root+(12 if j==1.5 else 0),amp*(.4 if not j else .19),.55,-.1)
   for j in range(8):play(t+j*beat/2,'v',notes[j%2]-12,.135*amp,.32,-.24)
  if amp>.75:
   play(t,'v',root+12,.31*amp,2.74,.18)
   play(t,'s',notes[2]+12,.12,2.8,-.36)
for t,n in [(8,50),(22,47),(36,50),(48,43),(56,45),(64,50),(80,47),(91,40),(107,42),(120,43),(125,47),(138,45),(145,38)]:
 play(t,'p',n,.38,4);play(t,'b',n-12,.31,2)
for j,n in enumerate([38,45,50,57,62,66,69,74,81]):play(145+j*.066,'p',n,.33,4.4,(j-4)/13)
wet=np.zeros_like(mix)
for delay,amount in [(.037,.16),(.061,.1),(.104,.12),(.17,.09),(.29,.09),(.434,.07),(.68,.04),(.91,.03)]:
 i=int(delay*sr);wet[i:]+=mix[:-i,::-1]*amount
mix+=wet;mix[-2*sr:]*=np.linspace(1,0,2*sr)[:,None]**1.4
mix=np.tanh(mix*.84);mix*=.91/np.max(abs(mix))
with wave.open(str(Path(__file__).with_name('Ventana.wav')),'wb') as w:
 w.setparams((2,2,sr,0,'NONE',''));w.writeframes((mix*32767).astype('<i2').tobytes())
print('150 s • stereo 48 kHz',np.max(abs(mix)))
