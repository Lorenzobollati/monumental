import subprocess,sys,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
blender=str(sorted(Path('C:/Program Files/Blender Foundation').glob('Blender */blender.exe'))[-1])
def run(*args):subprocess.run(args,check=True)
if __name__=='__main__':
 for task in sys.argv[1:]:
  if task=='build':run(blender,'-b','--factory-startup','--disable-autoexec','--python-exit-code','17','-P','src/build.py')
  else:run(blender,'-b','--disable-autoexec','blender/Monumental.blend','--python-exit-code','17','-P','scripts/'+task+'.py')
