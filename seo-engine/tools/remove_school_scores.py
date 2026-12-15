#!/usr/bin/env python3
"""Take the old "x out of 10" school block out of the city guides (2026-12-15). The scores had no source and some were wrong
(private schools marked public). The card built from the state school directory (servicemap/hub.py) stays, with a link to the
state's own results. Safe to run again."""
import re, glob
DASH = ' See how each school did on the <a style="color:inherit;text-decoration:underline;text-underline-offset:3px" href="https://www.caschooldashboard.org/" target="_blank" rel="noopener">California School Dashboard</a>.'
END = 'so confirm with the district before you buy.'
LA = '''<section class="nbhd-schools">
  <div class="nbhd-schools-inner">
    <div class="sec-head reveal">
      <h2 class="sec-title">Schools in<br>Sherman Oaks.</h2>
      <p class="sec-sub">Sherman Oaks is part of Los Angeles Unified. Schools are assigned by address, so check with the district before you buy.%s</p>
    </div>
  </div>
</section>''' % DASH
n = d = 0
for f in sorted(glob.glob('public/neighborhoods/*.html')):
    s = o = open(f).read()
    for m in re.finditer(r'<section class="nbhd-schools">.*?</section>\n*', s, re.S):
        if 'nbhd-school-badge' in m[0]:
            s = s.replace(m[0], LA + '\n\n' if f.endswith('sherman-oaks.html') else ''); n += 1
    if 'Counted from the California Department of Education' in s and 'caschooldashboard.org' not in s:
        i = s.index(END, s.index('Counted from the California Department of Education')) + len(END)
        s = s[:i] + DASH + s[i:]; d += 1
    if s != o: open(f, 'w').write(s)
print('blocks removed', n, '| dashboard links added', d)
