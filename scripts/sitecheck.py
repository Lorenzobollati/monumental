from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu'])
 for w,h in [(1360,860),(390,844)]:
  a=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce')
  errs=[]
  a.on('pageerror',lambda e:errs.append(str(e)))
  a.goto(sys.argv[1] if len(sys.argv)>1 else Path('website/index.html').resolve().as_uri(),wait_until='load',timeout=60000)
  a.screenshot(path=f'checkpoints/site{w}.jpg',quality=83)
  assert a.locator('body').evaluate('(e)=>e.scrollWidth<=innerWidth+1')
  a.locator('#lang').click();assert a.locator('#lang').inner_text()=='ES'
  for year in [1938,1958,1998,2026]:
   a.get_by_role('button',name=str(year)).click()
   a.wait_for_function('document.querySelector("#still").naturalWidth>0')
   assert a.locator('#year').inner_text()==str(year)
  a.locator('#slide').press('Home');assert a.locator('#slide').input_value()=='0'
  a.locator('#grid button').first.click();a.locator('dialog').wait_for(state='visible',timeout=14000);a.keyboard.press('Escape')
  if len(sys.argv)>1 or Path('website/film.mp4').exists():
   a.locator('.play').click()
   a.wait_for_function('document.querySelector("video").currentTime>0',timeout=45000)
   print(a.locator('video').evaluate('e=>[e.duration,e.videoWidth,e.videoHeight]'))
  print(w,errs);assert not errs
 b.close()

