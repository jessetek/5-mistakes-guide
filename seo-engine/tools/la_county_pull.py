#!/usr/bin/env python3
"""Counts every house in LA County by city, from the county's public parcel map, and works out
the typical house and the typical property tax rate.

  python3 seo-engine/tools/la_county_pull.py WORKDIR TRA-2027-2028.csv

WORKDIR keeps what is already pulled, so a stopped run picks up where it left off.
The CSV is the Auditor's "tax rates by tax rate area" file, new every fall.
Writes seo-engine/data/la-county-houses.json. Then run data_articles_18.py and city_houses.py.
Public data, no key. Takes about half an hour.

Why it is built this way: the map answers in half a second or hangs, so 8 second timeout and
retry. When grouped by a formula it hands back the same page forever, so stop on a repeat.
"""
import subprocess,json,time,pickle,os,sys,csv,collections
WORK,TRA=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2])
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','la-county-houses.json')
os.makedirs(WORK,exist_ok=True)
U="https://public.gis.lacounty.gov/public/rest/services/LACounty_Cache/LACounty_Parcel/MapServer/0/query"
def q(where,group=None,stats=None,**k):
    out=[];off=0
    while True:
        p=dict(where=where,f='json',resultOffset=off,**k)
        if group:p['groupByFieldsForStatistics']=group;p['orderByFields']=k.get('orderByFields',group)
        if stats:p['outStatistics']=json.dumps([dict(statisticType=t,onStatisticField=f,outStatisticFieldName=n) for t,f,n in stats])
        for a in range(20):
            try:
                cmd=['curl','-s','-m','8','--http1.1','-H','Connection: close','-X','POST',U]
                for kk,vv in p.items(): cmd+=['--data-urlencode',f'{kk}={vv}']
                j=json.loads(subprocess.run(cmd,capture_output=True).stdout);break
            except Exception as e: err=e;time.sleep(.5)
        else: raise err
        if 'error' in j: raise Exception(j['error'])
        r=[x['attributes'] for x in j['features']];out+=r
        if not j.get('exceededTransferLimit') or not group or len(r)<500:return out
        if off and r==out[:len(r)]: raise Exception('paging loop')
        off+=len(r)

N=[('count','AIN','n')]
H="UseCode IN ('0100','0101','0103','0104','0108','0109','010D','01D6','01A6','01D7','01A7','01SD')"
HC=H[:-1]+",'010C')"
CITIES="AGOURA HILLS,ALHAMBRA,ARCADIA,ARTESIA,AVALON,AZUSA,BALDWIN PARK,BELL,BELL GARDENS,BELLFLOWER,BEVERLY HILLS,BRADBURY,BURBANK,CALABASAS,CARSON,CERRITOS,CLAREMONT,COMMERCE,COMPTON,COVINA,CUDAHY,CULVER CITY,DIAMOND BAR,DOWNEY,DUARTE,EL MONTE,EL SEGUNDO,GARDENA,GLENDALE,GLENDORA,HAWAIIAN GARDENS,HAWTHORNE,HERMOSA BEACH,HIDDEN HILLS,HUNTINGTON PARK,INDUSTRY,INGLEWOOD,IRWINDALE,LA CANADA FLINTRIDGE,LA HABRA HEIGHTS,LA MIRADA,LA PUENTE,LA VERNE,LAKEWOOD,LANCASTER,LAWNDALE,LOMITA,LONG BEACH,LOS ANGELES,LYNWOOD,MALIBU,MANHATTAN BEACH,MAYWOOD,MONROVIA,MONTEBELLO,MONTEREY PARK,NORWALK,PALMDALE,PALOS VERDES ESTATES,PARAMOUNT,PASADENA,PICO RIVERA,POMONA,RANCHO PALOS VERDES,REDONDO BEACH,ROLLING HILLS,ROLLING HILLS ESTATES,ROSEMEAD,SAN DIMAS,SAN FERNANDO,SAN GABRIEL,SAN MARINO,SANTA CLARITA,SANTA FE SPRINGS,SANTA MONICA,SIERRA MADRE,SIGNAL HILL,SOUTH EL MONTE,SOUTH GATE,SOUTH PASADENA,TEMPLE CITY,TORRANCE,unincorporated,VERNON,WALNUT,WEST COVINA,WEST HOLLYWOOD,WESTLAKE VILLAGE,WHITTIER".split(",")
SKIP=('LOS ANGELES','unincorporated','INDUSTRY','VERNON')  # too big to page, not a city, hardly any houses
FAST=dict(use=('UseCode',"UseType='Residential'"),tra=('TaxRateArea',HC),year=('YearBuilt1',H),base=('Roll_LandBaseYear',H),beds=('Bedrooms1',H))
SLOW=dict(sqft=('FLOOR(SQFTmain1/20)',H+' AND SQFTmain1>0 AND SQFTmain1<12000'),lot=('FLOOR(Shape.STArea()/250)',H+' AND Shape.STArea()<150000'),
          val=('FLOOR((Roll_LandValue+Roll_ImpValue)/10000)',H+' AND (Roll_LandValue+Roll_ImpValue)<9000000'))
def pull(name,fields,keep):
    f=os.path.join(WORK,name+'.pkl'); D=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
    for c in CITIES:
        if c in D or c in keep: continue
        try: D[c]={k:[(x.get('Expr1',x.get(g)),x['n']) for x in q(f"TaxRateCity='{c}' AND {w}",g,N,orderByFields=g)] for k,(g,w) in fields.items()}
        except Exception as e: print('FAIL, run again:',c,str(e)[:80],flush=True); continue
        pickle.dump(D,open(f,'wb')); print(name,c,flush=True)
    return D
fast=pull('fast',FAST,[c for c in SKIP if c!='LOS ANGELES']); slow=pull('slow',SLOW,SKIP)
R=collections.defaultdict(float)
for x in csv.reader(open(TRA,encoding='utf-8-sig')):
    if len(x)==4 and x[1].strip().isdigit(): R[int(x[1])]+=float(x[3])
def med(p,step=1,off=0,total=None):
    p=sorted((float(a),n) for a,n in p if a not in (None,'') and float(a)>0); t=total or sum(n for _,n in p); c=0
    for a,n in p:
        c+=n
        if c>=t/2: return a*step+off
S={}
for c,d in fast.items():
    tr=collections.Counter()
    for a,n in d['tra']:
        if a and a.isdigit() and int(a) in R: tr[round(R[int(a)],4)]+=n
    tot=sum(tr.values()); miss=sum(n for a,n in d['tra'])-tot
    if not tot: print('no rate',c); continue
    avg=sum(k*v for k,v in tr.items())/tot; top=tr.most_common(1)[0]
    use=dict(d['use']); H=sum(n for _,n in d['year']); pool=sum(use.get(k,0) for k in ('0101','0103'))
    adu=sum(v for k,v in use.items() if k and k[:2]=='01' and k[2:3] in 'AD' and k[3:4] in '67')
    yr=[(a,n) for a,n in d['year'] if a and a.isdigit() and int(a)>1800]; yt=sum(n for _,n in yr)
    by=[(int(a),n) for a,n in d['base'] if a and a.isdigit() and int(a)>=1975]; bt=sum(n for _,n in by)
    s=dict(houses=H,condos=use.get('010C',0),rate_avg=round(avg,4),rate=top[0],rate_share=round(top[1]/tot*100),rate_lo=min(tr),rate_hi=max(tr),no_rate=miss,
      year=int(med(yr)),pre60=round(sum(n for a,n in yr if int(a)<1960)/yt*100),new=round(sum(n for a,n in yr if int(a)>=2000)/yt*100),pool=round(pool/H*100,1),adu=adu,beds=med(d['beds']),
      base=int(med(by)),b75=round(sum(n for a,n in by if a==1975)/bt*100,1),pre2000=round(sum(n for a,n in by if a<2000)/bt*100),since20=round(sum(n for a,n in by if a>=2020)/bt*100))
    sl=slow.get(c)
    if sl: s.update(sqft=med(sl['sqft'],20,10),lot=med(sl['lot'],250,125,H),val=med(sl['val'],10000,5000,H))
    S[c]=s
json.dump(dict(source='LA County Assessor parcel map and LA County Auditor tax rates by tax rate area ('+os.path.basename(TRA)+'). Read '+time.strftime('%Y-%m-%d'),cities=S),open(OUT,'w'),indent=0)
print(len(S),'cities',sum('sqft' in s for s in S.values()),'with sizes; missing rates',{c:s['no_rate'] for c,s in S.items() if s['no_rate']>20})
