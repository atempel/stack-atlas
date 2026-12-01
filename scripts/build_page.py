"""Build the page from src/template.html and data/catalog.json.

Usage (from the repository root):
  python3 scripts/build_page.py          -> index.html (fonts and d3 self-hosted, strict CSP)
  python3 scripts/build_page.py --cdn    -> dist/artifact.html (fonts and d3 from a CDN, for hosts that block local files)

The repository URL used in the privacy links comes from the REPO_URL environment
variable or, if unset, from `git remote get-url origin`.
"""
import sys, os, subprocess, re

def repo_url():
    url = os.environ.get('REPO_URL', '').strip()
    if not url:
        try:
            url = subprocess.check_output(['git', 'remote', 'get-url', 'origin'], text=True, stderr=subprocess.DEVNULL).strip()
        except Exception:
            url = ''
    m = re.search(r'github\.com[:/](.+?)(?:\.git)?$', url)
    return f'https://github.com/{m.group(1)}' if m else url.rstrip('/')

CDN_FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Rubik:wght@400;500;600&display=swap" rel="stylesheet">'''
CDN_D3 = '<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>'
CSP = ("<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'self'; "
       "script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
       "font-src 'self'; connect-src 'none'; form-action 'none'; base-uri 'self'\">")

src = open('src/template.html', encoding='utf-8').read()
cat = open('data/catalog.json', encoding='utf-8').read()
assert CDN_FONTS in src and CDN_D3 in src, 'template changed: update the constants in this script'
page = src.replace('/*__CATALOG__*/[]', cat).replace('__REPO_URL__', repo_url() or 'https://github.com')
if '--cdn' in sys.argv:
    os.makedirs('dist', exist_ok=True)
    out = 'dist/artifact.html'
else:
    page = page.replace(CDN_FONTS, CSP + '\n<link rel="stylesheet" href="vendor/fonts.css">')
    page = page.replace(CDN_D3, '<script src="vendor/d3.min.js"></script>')
    out = 'index.html'
open(out, 'w', encoding='utf-8').write(page)
print('ok ->', out, len(page), 'bytes')
