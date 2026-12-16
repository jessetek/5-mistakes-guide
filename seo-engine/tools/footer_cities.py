"""One line of real city links in every footer, plus plain links inside the homepage map panel.
Why: AI crawlers do not run JavaScript, so the map's city list was invisible to them, and the city pages had 3 to 5 links each.
The links go to the city guides from the homepage map (/neighborhoods/<city>) and end at the map itself. Jesse, 2026-12-16: the
/real-estate-agent-<city> pages read as SEO filler, so never link them from the footer. They stay live, linked from the guides and /service-areas.
Safe to run again. New posts get it from seo-engine/templates/post.html."""
import glob, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = R + '/public/'
C = ['Downey', 'Whittier', 'Norwalk', 'Long Beach', 'Cerritos', 'Lakewood', 'Bellflower', 'Pico Rivera', 'La Mirada', 'La Habra', 'Montebello']
sl = lambda c: c.lower().replace(' ', '-')
for c in C: assert os.path.exists(f'{P}neighborhoods/{sl(c)}.html'), c
ROW = '<nav class="f-cities" aria-label="Cities"><span>Explore</span> ' + ' '.join(f'<a href="/neighborhoods/{sl(c)}">{c}</a>' for c in C) + ' <a href="/#service-map">See the map</a></nav>'
n = 0
for f in glob.glob(P + '**/*.html', recursive=True) + [R + '/seo-engine/templates/post.html']:
    s = open(f).read(); o = s
    s = re.sub(r'<nav class="f-cities".*?</nav>\s*', '', s)
    s = s.replace('<div class="footer-bot">', ROW + '\n  <div class="footer-bot">', 1)
    if f.endswith('/home.html'):   # servicemap.js replaces this panel as soon as it loads
        s = re.sub(r'(<aside class="svc-side" data-svc-list[^>]*>).*?(</aside>)', lambda m: m.group(1) + ' '.join(f'<a href="/neighborhoods/{sl(c)}">{c} home values</a>' for c in C) + m.group(2), s, flags=re.S)
    if s != o: open(f, 'w').write(s); n += 1
print(n, 'files')
