#!/usr/bin/env python3
"""Puts this week's Freddie Mac rate into the plain html of every page that shows a live rate.
Why: those numbers are filled in by JavaScript, so Google and AI tools only ever saw the old typed-in number
(6.30% was still there in December 2026, when the real rate was 7.23%).
Run from landing-page, weekly: python3 seo-engine/tools/refresh_rates.py   Then it rebuilds the calculator answers."""
import csv,io,re,subprocess,sys,urllib.request,datetime as D
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/'public'
# curl, because the Mac's own Python has no certificate bundle
raw=subprocess.run(['curl','-sfL','https://www.freddiemac.com/pmms/docs/PMMS_history.csv'],capture_output=True,text=True).stdout
rows=[r for r in csv.reader(io.StringIO(raw)) if r and re.match(r'\d+/\d+/\d{4}$',r[0]) and r[1].strip()]
if len(rows)<100: sys.exit('Freddie Mac file did not load, nothing changed')
day=D.datetime.strptime(rows[-1][0],'%m/%d/%Y').date(); rate,prev=float(rows[-1][1]),float(rows[-2][1])
if not 2<rate<15 or (D.date.today()-day).days>21: sys.exit(f'rate looks wrong or old: {rate} on {day}, nothing changed')
d=rate-prev; arrow='↑' if d>0 else '↓' if d<0 else '→'; snap=round(rate*8)/8
pmt=lambda loan,r:loan*(r/1200)/(1-(1+r/1200)**-360)
def sub(f,pairs):
    p=P/f; s=o=p.read_text()
    for a,b in pairs:
        s,n=re.subn(a,b,s)
        if not n: print('  not found in',f,':',a[:60])
    if s!=o: p.write_text(s); print('updated',f)
for f in ('sellers','buyer','seller','home','valuation','checklist'): sub(f+'.html',[(r'(id="lrcNum">)[\d.]+%',rf'\g<1>{rate:.2f}%')])
sub('rates.html',[(r'(id="rcNum">)[\d.]+%',rf'\g<1>{rate:.2f}%'),(r'(id="rcDelta">)[^<]*',rf'\g<1>{arrow} {abs(d):.2f} vs last week'),(r'(id="rcTipV">)[\d.]+%',rf'\g<1>{rate:.2f}%'),
  (r'(id="labR1">)[\d.]+%',rf'\g<1>{rate:.2f}%'),(r'(window\.__liveRate \|\| )[\d.]+',rf'\g<1>{rate:.2f}'),
  (r'(class="rv2-t30v">)[\d.]+%',rf'\g<1>{rate:.2f}%'),(r'class="\w+ rv2-t30d">[^<]*',f'class="{"up" if d>0 else "dn" if d<0 else "fl"} rv2-t30d">{arrow} {abs(d):.2f}')])
sub('calculator.html',[(r'(id="cRateVal">)[\d.]+%',rf'\g<1>{snap:.2f}%'),(r'(id="cRate"[^>]*value=")[\d.]+',rf'\g<1>{snap:.2f}'),(r'(id="cMonthly">)\$[\d,]+',rf'\g<1>${round(pmt(520000,snap)):,}')])
sub('rent-vs-buy.html',[(r'(id="rbRateVal">)[\d.]+%',rf'\g<1>{snap:.2f}%'),(r'(id="rbRate"[^>]*value=")[\d.]+',rf'\g<1>{snap:.2f}')])
say=("Translation: rates dropped a hair this week. If you're 60 to 90 days from buying, this is the kind of dip worth watching. Reply if you want to chat." if d<0 else
     "Translation: rates went up a little this week. If you're 60 to 90 days from buying, ask your lender what it costs to lock. Reply if you want to chat." if d>0 else
     "Translation: no change this week. If you're 60 to 90 days from buying, use the time to get pre-approved. Reply if you want to chat.")
sub('rates.html',[(r"(This week's 30-yr fixed: <strong>)[\d.]+%</strong> \S [\d.]+ from last Thursday",rf'\g<1>{rate:.2f}%</strong> {arrow} {abs(d):.2f} from last Thursday'),(r"Translation: [^<]*?Reply if you want to chat\.",lambda m:say),
  (r'(id="labP1">)\$[\d,]+',rf'\g<1>${round(pmt(480000,rate)):,}'),(r'(id="labR2">)[\d.]+%',rf'\g<1>{rate+1:.2f}%'),(r'(id="labP2">)\$[\d,]+',rf'\g<1>${round(pmt(480000,rate+1)):,}')])
# the backup numbers the rate api serves when the live source is down: real weeks, not made up ones
j=R/'api/rates.js'; t=j.read_text(); w=rows[-13:]; iso=lambda x:D.datetime.strptime(x,'%m/%d/%Y').strftime('%Y-%m-%d')
t2=re.sub(r"current: [\d.]+,\n    delta: -?[\d.]+,\n    asOf: [^\n]+,",f"current: {rate:.2f},\n    delta: {d:.2f},\n    asOf: '{day}',",t,count=1)
t2=re.sub(r"points: \[\n.*?\n    \],","points: [\n"+',\n'.join(f"      {{ date: '{iso(r[0])}', value: {float(r[1]):.2f} }}" for r in w)+"\n    ],",t2,count=1,flags=re.S)
if t2!=t: j.write_text(t2); print('updated api/rates.js')
sub('js/citypay.js',[(r'(FALLBACK_RATE = )[\d.]+',rf'\g<1>{rate:.2f}')])
c=R/'seo-engine/tools/build_calc_answers.py'; s=c.read_text()
s=re.sub(r"RATE, RATE_DAY = [\d.]+, '[^']+'",f"RATE, RATE_DAY = {rate:.2f}, '{day:%B} {day.day}, {day.year}'",s); c.write_text(s)
subprocess.run([sys.executable,str(c)],cwd=R,check=True)
subprocess.run([sys.executable,str(R/'seo-engine/tools/build_city_faq.py')],cwd=R,check=True)  # city guides use the same rate
print(f'rate {rate}% for the week of {day}')
