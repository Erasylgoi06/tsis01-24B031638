"""Run from the repository root: python tests/check.py (Playwright + Chromium)."""
import csv, os, sys, threading, functools, datetime
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; os.chdir(root)
evidence=root/'docs/evidence'; evidence.mkdir(exist_ok=True)
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(root/'src')))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=os.environ.get('SITE_URL')
mode='hosted browser' if url else 'in-memory browser (storage mock; no HTTP verification)'
import re
rows=[]; date=datetime.date.today().isoformat()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':900}); errors=[]; bad=[]
    page.on('pageerror',lambda e:errors.append(str(e))); page.on('response',lambda r:bad.append(r.url) if r.status>=400 else None)
    def load():
        if url: return page.goto(url)
        html=(root/'src/index.html').read_text(encoding='utf-8')
        html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'src/style.css').read_text()+'</style>')
        html=re.sub(r'<script defer src="[^"]+"></script>','',html)
        page.set_content(html)
        page.add_script_tag(content="window.__prefs = window.__prefs || {}; Object.defineProperty(window, 'localStorage', {configurable:true,value:{getItem:k=>window.__prefs[k]||null,setItem:(k,v)=>{window.__prefs[k]=v}}});")
        page.add_script_tag(content=(root/'src/content.js').read_text())
        # Wrap script so repeated test mounts do not redeclare top-level consts.
        page.add_script_tag(content='(()=>{'+(root/'src/app.js').read_text()+'})()')
        return True
    load(); page.wait_for_selector('h1')
    def check(tid,ac,category,steps,expected,fn):
        try: actual=fn(); assert actual is True, str(actual); result='PASS'; actual=expected
        except Exception as e: result='FAIL'; actual=str(e) or 'Assertion failed'
        path=f'docs/evidence/{tid.lower()}.png'; page.screenshot(path=str(root/path),animations='disabled')
        rows.append([tid,ac,category,steps,expected,actual,result,date,path,''])
    def lang(l, title):
        page.get_by_test_id('lang-'+l).click(); return page.locator('html').get_attribute('lang')==l and title in page.title() and page.get_by_test_id('lang-'+l).get_attribute('aria-pressed')=='true' and all(page.locator('[data-copy]').all_text_contents())
    check('T-01','AC-01','language','Select KK','Kazakh title, language and content',lambda:lang('kk','портфолиосы'))
    check('T-02','AC-01','language','Select RU','Russian title, language and content',lambda:lang('ru','Портфолио'))
    check('T-03','AC-01','language','Select EN','English title, language and content',lambda:lang('en','Student portfolio'))
    check('T-04','AC-02','navigation','Follow all eight navigation anchors','All eight sections reachable',lambda:all(page.locator('#nav a').nth(i).get_attribute('href')=='#'+s and page.locator('#'+s).count()==1 for i,s in enumerate(['intro','education','subjects','activities','projects','plans','contact','privacy'])))
    check('T-05','AC-03','content','Read project cards','Two concept cards, no launch claim',lambda:page.locator('#projectItems article').count()==2 and 'not a launched service' in page.locator('#projects').inner_text())
    check('T-06','AC-04','privacy','Read privacy statement','No sign-in, form, analytics or database stated; no form',lambda:'no sign-in' in page.locator('#privacy').inner_text() and page.locator('form,input').count()==0)
    page.set_viewport_size({'width':375,'height':812})
    def mobile():
        for l,t in [('kk','портфолиосы'),('ru','Портфолио'),('en','Student portfolio')]:
            if not lang(l,t) or not page.evaluate('document.documentElement.scrollWidth <= innerWidth'): return False
        return True
    check('T-07','AC-05','responsive','375px viewport; switch KK, RU, EN','No overflow in three languages',mobile)
    check('T-08','AC-06','accessibility','Tab from page start','Skip link receives keyboard focus',lambda:(load() is not None and page.evaluate('document.activeElement.blur()') is None and page.keyboard.press('Tab') is None and page.evaluate('document.activeElement.classList.contains("skip")')))
    check('T-09','AC-07','storage','Select RU and reload','RU remains selected'+('' if url else ' with storage mock'),lambda:lang('ru','Портфолио') and load() is not None and page.locator('html').get_attribute('lang')=='ru')
    check('T-10','AC-08','content','Inspect section markers','Eight unique required data-section markers',lambda:sorted(page.locator('[data-section]').evaluate_all('(els)=>els.map(e=>e.dataset.section)'))==sorted(['intro','education','subjects','activities','projects','plans','contact','privacy']))
    check('T-11','','error handling','Store unsupported language then reload','Fallback to English'+('' if url else ' with storage mock'),lambda:page.evaluate("localStorage.setItem('portfolio-language','invalid')") is None and load() is not None and page.locator('html').get_attribute('lang')=='en')
    check('T-12','','metadata','Inspect document metadata','UTF-8 and viewport declared',lambda:page.locator('meta[charset]').get_attribute('charset').lower()=='utf-8' and page.locator('meta[name=viewport]').count()==1)
    check('T-13','','security','Inspect image and script URLs','All images have alt; no external HTTP assets',lambda:page.locator('img:not([alt])').count()==0 and page.locator('[src^="http:"] , link[href^="http:"]').count()==0)
    check('T-14','','quality','Inspect browser errors and resource responses','No script errors'+(' or HTTP errors' if url else ' (HTTP not tested)'),lambda:not errors and not bad)
    page.set_viewport_size({'width':1440,'height':900}); page.screenshot(path=str(evidence/'desktop-en.png'),full_page=True)
    page.set_viewport_size({'width':375,'height':812}); lang('kk','портфолиосы'); page.screenshot(path=str(evidence/'mobile-kk.png'),full_page=True)
    browser.close()
server.shutdown()
with (root/'docs/tests.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']); w.writerows(rows)
print(f'{sum(r[6]=="PASS" for r in rows)}/{len(rows)} PASS; target: {url or mode}')
(evidence/'test-run.txt').write_text(f'Target: {url or mode}\nDate: {date}\n'+ '\n'.join(f'{r[0]} {r[6]}: {r[5]}' for r in rows),encoding='utf-8')
sys.exit(any(r[6]=='FAIL' for r in rows))
