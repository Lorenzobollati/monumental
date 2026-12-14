"""CC0 assets. Fetch only the named maps and verify against the publisher digest."""
from pathlib import Path
import requests,hashlib,json,concurrent.futures
folder=Path('assets');folder.mkdir(exist_ok=True)
def get(k):
 try:
  meta=requests.get('https://api.polyhaven.com/files/'+k,timeout=15).json()
  maps=[('hdri','2k','hdr')] if 'puresky' in k else [('Diffuse','1k','jpg'),('Displacement','1k','jpg')]
  for name,res,ext in maps:
   if name not in meta or ext not in meta[name][res]:continue
   d=meta[name][res][ext];p=folder/(k+'_'+name+'.'+ext)
   if p.exists() and hashlib.md5(p.read_bytes()).hexdigest()==d['md5']:continue
   r=requests.get(d['url'],timeout=40);r.raise_for_status()
   assert hashlib.md5(r.content).hexdigest()==d['md5']
   p.write_bytes(r.content);print(p,flush=True)
 except Exception as exc:print(k,exc,flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 list(pool.map(get,['dirt_aerial_02','excavated_soil_wall','farm_soil','concrete_wall_004','brushed_concrete','aerial_asphalt_01','aerial_grass_rock','grass_ground','gravel','aerial_sand','farm_field_puresky','concrete_pavement','aerial_mud_1']))
