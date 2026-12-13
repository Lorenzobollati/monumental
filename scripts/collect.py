import requests,bs4,json,concurrent.futures,sys
from pathlib import Path
sys.path.insert(0,'checkpoints/deps')
def get(kv):
 k,u=kv
 p=Path('references',k)
 try:
  if not p.exists():
   r=requests.get(u,timeout=22);r.raise_for_status();p.write_bytes(r.content)
  b=p.read_bytes()
  if b.startswith(b'%PDF'):
   import pymupdf as fitz
   doc=fitz.open(stream=b,filetype="pdf")
   t='\n'.join('P%d '%(i+1)+' '.join(x.get_text().split()) for i,x in enumerate(doc))
  else:
   soup=bs4.BeautifulSoup(b,'html.parser')
   t=' '.join(soup.stripped_strings)
   p.with_suffix('.img').write_text('\n'.join(str(i.get('src')) for i in soup.select('img')),encoding='utf8')
  p.with_suffix('.txt').write_text(t,encoding='utf8');print(k,len(t))
 except Exception as e: print(k,str(e)[:70])
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,json.loads(Path('sources/'+(sys.argv[1] if len(sys.argv)>1 else 'links')+'.json').read_text('utf-8-sig')).items()))

