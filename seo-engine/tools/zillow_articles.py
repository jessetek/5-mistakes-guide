#!/usr/bin/env python3
"""Move the Zillow numbers in data_articles.py's drafts to the new month without losing hand edits made since.
Usage: python3 seo-engine/tools/zillow_articles.py <old zillow-cities.json> [old rate] [old rate week]
  old file: git show HEAD:seo-engine/data/zillow-cities.json > old.json      rate moved too? set RATE and RATE_WK in data_articles.py, then add e.g. 7.23 "December 10, 2026"
It writes each draft twice, from the old and the new month, and merges the difference into the live draft (git merge-file).
A line changed on both sides stops that draft and is printed: fix that sentence by hand. Then engine.py build each draft it names."""
import json, os, re, subprocess, sys, tempfile
T = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(T), 'drafts'); tmp = tempfile.mkdtemp()
def gen(name, data, **env):
    o = f'{tmp}/{name}'; os.makedirs(o); subprocess.run([sys.executable, f'{T}/data_articles.py'], check=True, stdout=subprocess.DEVNULL, env={**os.environ, 'DRAFTS_OUT': o, 'ZILLOW_CITIES': data, **env}); return o
split = lambda s: re.sub(r'(?=<(?:p|h2|h3|li|tr|td|ul|table|/table)\b)|(?<=[.?!] )|(?<=", )|(?<=\{)', '\n~\n', s)   # one sentence, cell or field per line; the ~ keeps neighbours from clashing
a, b = gen('old', os.path.abspath(sys.argv[1]), **dict(zip(('RATE', 'RATE_WK'), sys.argv[2:4]))), gen('new', os.path.join(os.path.dirname(D), 'data', 'zillow-cities.json'))
for f in sorted(os.listdir(b)):
    if not os.path.exists(f'{D}/{f}'): continue
    for side, src in (('ours', D), ('base', a), ('theirs', b)): open(f'{tmp}/{side}', 'w').write(split(json.dumps(json.load(open(f'{src}/{f}')), ensure_ascii=False)))
    r = subprocess.run(['git', 'merge-file', '-p', f'{tmp}/ours', f'{tmp}/base', f'{tmp}/theirs'], capture_output=True, text=True)
    if r.returncode: print('BY HAND', f); print('\n'.join(re.findall(r'<<<<<<<.*?>>>>>>>[^\n]*', r.stdout, re.S))[:3000]); continue
    new = json.loads(r.stdout.replace('\n~\n', '')); old = json.load(open(f'{D}/{f}'))
    if new != old: json.dump(new, open(f'{D}/{f}', 'w'), ensure_ascii=False, indent=1); print('merged', f)
