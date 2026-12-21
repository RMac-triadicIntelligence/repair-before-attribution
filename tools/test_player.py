from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--mute-audio'])
 for width in [390,1100,320]:
  p=b.new_page(viewport=dict(width=width,height=850),offline=True,has_touch=True)
  errors=[];net=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:110]))
  p.on('request',lambda r:net.append(r.url[:96]) if r.url.startswith('http') else None)
  p.set_default_timeout(4300)
  p.goto(Path('ChatGPTRepair_Before_Attribution.html').resolve().as_uri())
  assert p.evaluate('document.documentElement.scrollWidth')==width and not errors,errors
  def tap(s):p.locator('#'+s).tap()
  for name,k in [('half',16),('seven',7),('zero',0)]:
   tap(name)
   assert p.evaluate('d')==k
   tap('play');p.wait_for_function('!!source && ctx.currentTime>start');tap('play')
   if k:
    assert p.locator('#match').text_content().startswith('0 differences')
    for key in ['flute','hum']:
     tap(key);assert p.evaluate('a===b && measure(z).d===0')
     tap('play');p.wait_for_function('!!source && ctx.currentTime>start')
     tap('undo');assert p.evaluate('measure(z).d===d')
   else:assert p.locator('#flute').is_disabled()
  p.locator('#custom summary').click();p.locator('#x').select_option('31');p.locator('#y').select_option('4');tap('set');assert p.evaluate('d===5')
  assert not errors and not net,(errors,net)
  print(width,'ok',flush=True)
  p.close()
 p=b.new_page(offline=True)
 p.goto(Path('ChatGPTRepair_Before_Attribution.html').resolve().as_uri())
 results=p.evaluate("""()=>{let tests=0,verified=0,failed=0;
 for(let f=0;f<32;f++)for(let h=0;h<32;h++){
  const m=measure(mix(f,h)).d;tests++;
  if(m!==mod(h-f)){failed++;continue}
  if(!m)continue;
  if(measure(mix(f+m,h)).d===0)verified++;else failed++;
  if(measure(mix(f,h-m)).d===0)verified++;else failed++;
 }
 return {tests,verified,failed}}""")
 print(results)
 assert results=={'tests':1024,'verified':1984,'failed':0}
 b.close()
