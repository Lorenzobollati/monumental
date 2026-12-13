from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import sys
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory='website'))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu'])
 page=b.new_page(viewport={'width':1024,'height':760},reduced_motion='reduce')
 page.on('pageerror',lambda x: print(x))
 page.on('console',lambda m: print(m.text[:120]) if m.type=='error' else None)
 page.goto(sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:%s/'%server.server_port)
 page.locator('#load').click()
 for y in (2026,1938,1958,1978):
  btn=page.locator('[data-y="%s"]'%y)
  if y!=2026:btn.click()
  page.wait_for_selector('[data-y="%s"][aria-pressed=true]'%y,timeout=24000)
  page.locator('#viewport').screenshot(path='checkpoints/web%s.jpg'%y)
  print(y,'OK')
 b.close()
server.shutdown()
