from runner import *
os.environ['MON_PY']=sys.executable
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'master'
 for attempt in range(3):
  try:
   run(blender,'-b','--disable-autoexec','blender/Monumental.blend','--python-exit-code','17','-P','scripts/frames.py','--',mode)
   break
  except subprocess.CalledProcessError:
   if attempt==2:raise
   import time;time.sleep(15)
 if Path('scripts/finish.py').exists():run(sys.executable,'scripts/finish.py',mode)
