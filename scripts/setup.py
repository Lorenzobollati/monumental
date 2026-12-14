from pathlib import Path
import sys,os
os.chdir(Path(__file__).resolve().parents[1])
for folder in 'research references historical_photos blueprints engineering geography sources src blender assets materials vegetation vehicles animations cameras renders previews previews/v2 documentary audio SOCIAL_MEDIA website reports scripts checkpoints docs'.split():
 Path(folder).mkdir(exist_ok=True)

