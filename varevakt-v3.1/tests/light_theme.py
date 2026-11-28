from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from PIL import Image, ImageChops
root = Path(__file__).resolve().parents[1]
html = (root/'Varevakt_Demo.html').read_text()
with sync_playwright() as p:
    for forced in [False, True]:
        browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'] + (['--enable-features=WebContentsForceDark'] if forced else []))
        for width,height in [(1440,900),(390,844)]:
            shots=[]
            for scheme in (['dark'] if forced else ['light','dark']):
                page=browser.new_page(viewport={'width':width,'height':height},color_scheme=scheme,reduced_motion='reduce')
                # Model an embedding preview that adds a competing dark body/root background.
                page.set_content(html)
                if scheme=='dark':
                    page.add_style_tag(content='html, body { background-color: #111 !important; color-scheme: dark !important; }')
                expect(page.locator('#caseHeading')).to_have_text('Ananas 200g')
                assert page.evaluate('''() => [document.documentElement, document.body].every(e => getComputedStyle(e).backgroundColor === 'rgb(243, 246, 250)' && getComputedStyle(e).colorScheme === 'light only')''')
                page.locator('h1').evaluate('(e)=>e.blur()')
                path=root/'screenshots'/f'light-lock-{width}-{scheme}{"-auto" if forced else ""}.png'
                page.screenshot(path=str(path),animations='disabled');shots.append(path)
                page.locator('#correct').click();expect(page.locator('.metric').first).to_contain_text('4 / 8')
                page.locator('[data-tab=catalog]').click();assert page.locator('tbody tr').count()==6
                page.locator('[data-tab=export]').click();expect(page.locator('.release h2')).to_have_text('4 rader kan eksporteres')
                page.close()
            baseline=root/'screenshots'/f'light-lock-{width}-light.png'
            assert ImageChops.difference(Image.open(baseline).convert('RGB'),Image.open(shots[-1]).convert('RGB')).getbbox() is None,(width,forced)
        browser.close()
print('PASS: pixel-identical light and dark preferences at 1440 and 390 px, including Chromium auto-dark feature flag with dark preference and simulated competing host CSS; correction, catalogue and export navigation verified.')
