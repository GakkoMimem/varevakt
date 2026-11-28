from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import json, tempfile
root=Path(__file__).resolve().parents[1]
html=(root/'docs/index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'docs/style.css').read_text()+'</style>')
for file in ['data.js','core.js','app.js']:
 html=html.replace(f'<script src="{file}"></script>','<script>'+ (root/'docs'/file).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html);expect(page.locator('#caseHeading')).to_have_text('Ananas 200g');expect(page.locator('.metric').first).to_contain_text('3 / 8')
 page.screenshot(path=str(root/'screenshots'/'desktop-full.png'),full_page=True)
 expect(page.locator('.massvalue')).to_contain_text('2')
 expect(page.locator('.verificationline')).to_contain_text('0–8 °C')
 assert page.locator('.verificationline a').get_attribute('href').endswith('ananas-200g')
 assert page.locator('.fill.reference').evaluate('(e)=>e.style.getPropertyValue("--amount")')=='10%'
 page.locator('.evidencepanel summary').focus();page.keyboard.press('Enter');expect(page.locator('.evidencepanel')).to_have_attribute('open','');expect(page.locator('.evidence')).to_contain_text('2000 g');page.screenshot(path=str(root/'screenshots'/'evidence.png'),full_page=True);page.keyboard.press('Enter')
 page.locator('#correct').click();expect(page.locator('.metric').first).to_contain_text('4 / 8');expect(page.locator('.metric').nth(2)).to_contain_text('0 kg')
 expect(page.locator('.massstage')).to_have_class('massstage matched updated');expect(page.locator('.verificationline')).to_contain_text('0–4 °C');assert page.locator('.fill.reference').evaluate('(e)=>e.style.getPropertyValue("--amount")')=='10%'
 page.wait_for_timeout(500);page.screenshot(path=str(root/'screenshots'/'corrected.png'))
 page.locator('#nextIssue').click();expect(page.locator('#caseHeading')).to_have_text('Melonmiks 200 g')
 page.locator('[data-id=R07]').click();expect(page.locator('.candidate').first).to_contain_text('Melonmiks 200 g');page.locator('#hold').click();expect(page.locator('.metric').first).to_contain_text('5 / 8')
 page.locator('[data-id=R04]').click();page.locator('#correct').click();expect(page.locator('.metric').first).to_contain_text('6 / 8')
 page.locator('[data-tab=export]').click();expect(page.locator('.release h2')).to_have_text('6 rader kan eksporteres')
 with page.expect_download() as d:page.locator('#exportReady').click()
 text=Path(d.value.path()).read_text();assert 'R07' not in text and 'R08' not in text and 'R01' in text
 with page.expect_download() as d:page.locator('#exportAudit').click()
 assert len(json.loads(Path(d.value.path()).read_text())['events'])==3
 page.screenshot(path=str(root/'screenshots'/'release.png'),full_page=True)
 page.locator('[data-tab=catalog]').click();assert page.locator('tbody tr').count()==6
 page.locator('#reset').click();expect(page.locator('.metric').first).to_contain_text('3 / 8')
 page.locator('#filter').select_option('held');expect(page.locator('.queuelist')).to_contain_text('Ingen rader')
 page.locator('#filter').select_option('all');page.locator('.details summary').first.click();page.locator('input[name=g]').fill('0');page.locator('#edit button').click();expect(page.locator('.issue')).to_contain_text('Nettovekt må')
 with page.expect_download() as d:page.locator('#sample').click()
 sample=Path(d.value.path()).read_bytes();page.locator('#file').set_input_files({'name':'sample.csv','mimeType':'text/csv','buffer':sample});expect(page.locator('#notice')).to_contain_text('Importert 8 rader')
 page.locator('#file').set_input_files({'name':'bad.csv','mimeType':'text/csv','buffer':b'bad,data\n1,2'});expect(page.locator('#notice')).to_contain_text('Import avvist');expect(page.locator('.metric').first).to_contain_text('3 / 8')
 page.locator('#reset').click();page.locator('[data-id=R01]').focus();page.keyboard.press('Enter');expect(page.locator('#caseHeading')).to_have_text('Ananas 200g');page.locator('#correct').focus();page.keyboard.press('Enter');expect(page.locator('.metric').first).to_contain_text('4 / 8')
 for w,h in [(1440,900),(1280,800),(768,1024),(390,844),(320,800),(720,450)]:
  page.close();page=b.new_page(viewport={'width':w,'height':h});page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);expect(page.locator('#caseHeading')).to_have_text('Ananas 200g');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),w
  page.screenshot(path=str(root/'screenshots'/f'final-{w}.png'),full_page=False)
  if w==390: page.screenshot(path=str(root/'screenshots'/'mobile-full.png'),full_page=True)
  if w==1280: assert page.locator('#correct').bounding_box()['y']+page.locator('#correct').bounding_box()['height']<=h, page.locator('#correct').bounding_box()
  if w in (320,390): assert page.locator('#correct').is_visible()
 page.close();page=b.new_page(viewport={'width':1280,'height':800},reduced_motion='reduce');page.set_content(html);page.locator('#correct').click();assert page.locator('.fill').first.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
 expect(page.locator('.metric').first).to_contain_text('4 / 8')
 page.locator('#reset').click();expect(page.locator('.metric').first).to_contain_text('3 / 8')
 assert not errors,errors
 b.close()
 print('PASS: browser workflow, CSV export/import/reject, audit, filter, reset, keyboard, six viewport widths, source disclosure, next exception, corrected comparison, reduced motion, zero page errors')
