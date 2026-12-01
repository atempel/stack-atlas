"""Repository checks, run locally and in CI.

1. Every catalog source entry is valid and bilingual.
2. data/catalog.json and index.html are up to date with their sources.
3. index.html keeps the strict Content Security Policy and loads nothing from other hosts.

Usage (from the repository root): python3 scripts/check.py
"""
import glob, json, re, subprocess, sys

STAGES = {'discover', 'plan', 'design', 'build', 'test', 'release', 'operate', 'analyze', 'collaborate'}
errors, warnings = [], []
template = open('src/template.html', encoding='utf-8').read()
subs_block = template[template.index('const SUBS = {'):template.index('const SUB_ORDER')]
SUBS = set(re.findall(r"^\s*'([a-z0-9-]+)':(?:loc\()?\{d:", subs_block, re.M))

for path in sorted(p for p in glob.glob('data/sources/*.json') if not p.endswith('cross-listings.json')):
    for t in json.load(open(path, encoding='utf-8')):
        where = f"{path}: {t.get('id')}"
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', t.get('id', '')):
            errors.append(f'{where}: id must be kebab-case ASCII')
        if t.get('sub') not in SUBS:
            errors.append(f"{where}: unknown category '{t.get('sub')}'")
        desc, uses = t.get('desc', {}), t.get('uses', {})
        for lang in ('en', 'pt'):
            if not desc.get(lang):
                errors.append(f'{where}: missing desc.{lang}')
            elif len(desc[lang]) > 90:
                warnings.append(f'{where}: desc.{lang} longer than 90 characters')
        if len(uses.get('en') or []) != len(uses.get('pt') or []):
            errors.append(f'{where}: uses.en and uses.pt must have the same length')
        for u in (uses.get('en') or []) + (uses.get('pt') or []):
            if len(u) > 45:
                warnings.append(f'{where}: use longer than 45 characters: {u!r}')
        if not set(t.get('stages', [])) <= STAGES or not 1 <= len(t.get('stages', [])) <= 3:
            errors.append(f'{where}: stages must be 1 to 3 of {sorted(STAGES)}')
        if t.get('mcp') not in ('oficial', 'comunidade', 'nenhum'):
            errors.append(f'{where}: mcp must be oficial, comunidade or nenhum')

for tid, extra in json.load(open('data/sources/cross-listings.json', encoding='utf-8')).items():
    for s in extra:
        if s not in SUBS:
            errors.append(f"data/sources/cross-listings.json: {tid}: unknown category '{s}'")

before = {p: open(p, encoding='utf-8').read() for p in ('data/catalog.json', 'index.html')}
subprocess.run([sys.executable, 'scripts/build_catalog.py'], check=True, stdout=subprocess.DEVNULL)
subprocess.run([sys.executable, 'scripts/build_page.py'], check=True, stdout=subprocess.DEVNULL)
for p, old in before.items():
    if open(p, encoding='utf-8').read() != old:
        errors.append(f'{p} is out of date: run the build scripts and commit the result')

page = open('index.html', encoding='utf-8').read()
if "connect-src 'none'" not in page:
    errors.append("index.html: the Content Security Policy with connect-src 'none' is missing")
for m in re.finditer(r'<(?:script|link|img|iframe)[^>]+(?:src|href)="(https?:)?//', page):
    errors.append(f'index.html loads a resource from another host: {m.group(0)[:80]}')

for w in warnings:
    print('warning:', w)
for e in errors:
    print('error:', e)
print(f'{len(errors)} error(s), {len(warnings)} warning(s)')
sys.exit(1 if errors else 0)
