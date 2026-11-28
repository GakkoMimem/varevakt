from pathlib import Path
root=Path(__file__).resolve().parents[1]/'docs'
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>')
for f in ['data.js','core.js','app.js']:
    html=html.replace(f'<script src="{f}"></script>','<script>'+ (root/f).read_text()+'</script>')
(root.parent/'Varevakt_Demo.html').write_text(html)
