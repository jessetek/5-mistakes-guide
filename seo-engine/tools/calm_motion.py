#!/usr/bin/env python3
"""Keeps the site's motion calm (Jesse, 2026-12-23: moving hovers "feel cheap", the scroll reveals are good).
The rules: nothing moves on hover (cards get a shadow, links and buttons a color), nothing loops for decoration
(no pulsing dots, bobbing, spinning glow), nothing bounces past its spot. Scroll reveals, loading spinners, the
photo zoom inside a frame, the menu arrow and press feedback (:active) stay.
    python3 seo-engine/tools/calm_motion.py          # fix every css file, page and template
    python3 seo-engine/tools/calm_motion.py --check  # list what breaks the rules, change nothing"""
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CHECK = '--check' in sys.argv
LOOPS = ('arrowBounce dotPulse glowPulse mapPulse stepBadgePulse b1anim onlinePulse statusDotPulse zoomOnlinePulse scrollRing '
         'mlsLivePulse liveDot rcPulse chipDrift howFloat scarcityPulse winsPulse rv2Shimmer rv2Spin bob howDashFlow').split()
RING = {'mapPulse': 'display:none', 'stepBadgePulse': 'content:none', 'scrollRing': 'content:none', 'rcPulse': 'display:none', 'onlinePulse': 'content:none'}  # these are only a ring, so without the loop there is nothing to show
KEEP = ('nav-chev', 'nav-menu', '.hub-shot:hover img', '.strip-photo:hover img')
found = []


def css(text, where):
    def rule(m):
        sel, body = m[1], m[2]; clean = re.sub(r'/\*.*?\*/', '', sel, flags=re.S); new = body
        if ':hover' in clean and not any(k in clean for k in KEEP):
            new = re.sub(r'(?<![-\w])transform\s*:\s*(?!none)[^;}]+;?', '', new)
        for a in re.finditer(r'(?<![-\w])animation\s*:\s*([^;}]+);?', body):
            parts = re.split(r',(?![^(]*\))', a[1]); stay = [p for p in parts if not any(re.search(rf'(?<![\w-]){n}(?![\w-])', p) for n in LOOPS)]
            if len(stay) < len(parts):
                gone = next(n for n in LOOPS if re.search(rf'(?<![\w-]){n}(?![\w-])', a[1]))
                new = new.replace(a[0], ('animation:' + ','.join(stay) + ';') if stay else RING.get(gone, '') + (';' if gone in RING else ''))
        new = re.sub(r'cubic-bezier\(([^)]*)\)', lambda b: 'cubic-bezier(.22,1,.36,1)' if max(float(x) for x in b[1].split(',')[1::2]) > 1.001 else b[0], new)
        if new == body: return m[0]
        found.append((where, re.sub(r'\s+', ' ', clean).strip()[:90]))
        if not new.strip(): return ''.join(re.findall(r'/\*.*?\*/', sel, flags=re.S))
        return sel + '{' + new + '}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}', rule, text)


files = glob.glob('public/css/*.css') + glob.glob('public/**/*.html', recursive=True) + glob.glob('seo-engine/templates/*.html')
n = 0
for f in files:
    s = open(f, encoding='utf-8').read()
    t = css(s, f) if f.endswith('.css') else re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m[1] + css(m[2], f) + m[3], s, flags=re.S)
    if t != s:
        n += 1
        if not CHECK: open(f, 'w', encoding='utf-8').write(t)
if CHECK:
    for w, s in found[:40]: print(w, '|', s)
print(f'{len(found)} rules in {n} files' + (' break the motion rules' if CHECK else ' calmed'))
sys.exit(1 if CHECK and found else 0)
