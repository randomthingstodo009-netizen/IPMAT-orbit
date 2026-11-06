"""Build the standalone Orbit page. All fonts, artwork, styles and scripts are embedded."""
from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent

def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode((ROOT / path).read_bytes()).decode()

html = (ROOT / 'src/index.template.html').read_text()
css = (ROOT / 'src/styles.css').read_text()
css = css.replace('__FONT_DM__', data_uri('assets/fonts/dm-sans-latin.woff2', 'font/woff2'))
css = css.replace('__FONT_JAKARTA__', data_uri('assets/fonts/plus-jakarta-sans-latin.woff2', 'font/woff2'))
html = html.replace('/*__STYLES__*/', css)
html = html.replace('__ILLUSTRATION__', data_uri('assets/study-illustration.png', 'image/png'))
html = html.replace('/*__MOCK_DATA__*/', (ROOT / 'src/mock-data.js').read_text())
html = html.replace('/*__CONTENT__*/', (ROOT / 'src/content.js').read_text())
html = html.replace('/*__MOCKS__*/', (ROOT / 'src/mocks.js').read_text())
html = html.replace('/*__APP__*/', (ROOT / 'src/app.js').read_text())
(ROOT / 'index.html').write_text(html)
print(f'Built index.html ({len(html.encode()):,} bytes), fully self-contained.')
