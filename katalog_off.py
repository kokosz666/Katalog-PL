"""python3 katalog_off.py /path/to/en.openfoodfacts.org.products.csv.gz"""
import gzip, json, re, sqlite3, sys, unicodedata
from pathlib import Path

def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l')) if not unicodedata.combining(c))

def valid(k):
    return len(k) in (8,12,13,14) and k.isascii() and k.isdigit() and sum(int(c)*(1 if i%2==0 else 3) for i,c in enumerate(k[::-1]))%10==0

def number(s,maximum=100):
    try:
        n=float(s)
        if 0<=n<=maximum: return round(n,3)
    except ValueError: pass

shops={}
categories={}
def kategoria(tags):
    for key in reversed(tags.split(',')):
        label=categories.get(key,{}).get('name',{}).get('pl')
        if label and len(label)<60: return label
    return ''
brands=re.compile(r'\b(tymbark|mlekovita|mlekpol|piatnica|krasnystaw|wawel|wedel|hortex|sokolow|lowicz|polski|polska|kamis|dawtona|morliny|pudliszki|kucharek|polomarket|bonitka|kubus)\b')
chain=re.compile(r'\b(lidl|biedronka|kaufland|zabka)\b')
def rows(path):
    with (gzip.open if path.endswith('.gz') else open)(path,'rb') as f:
        keys=next(f).decode().strip().split('\t')
        for line in f:
            if path.endswith('.gz'):
                parts=line.split(b'\t',42)
                if len(parts)<43: continue
                if not (parts[0].startswith(b'590') or parts[0].decode() in shops or b'en:poland' in line or b'pl:' in line
                    or any(parts[i] for i in [18,37,38])): continue
            fields=line.decode().rstrip('\r\n').split('\t')
            if len(fields)==len(keys): yield dict(zip(keys,fields))

def convert(r):
    k=r['code']
    pl='en:poland' in r['countries_tags'].split(',')
    pl=pl or k in shops
    stores=', '.join(sorted(set(shops.get(k,[])+[r['stores'][:100]])- {''}))
    ident=fold(r['brands']+' '+stores)
    region=2 if pl else 1 if k.startswith('590') and len(k) in (8,13) else 0
    if not region:
        if ('en:poland' in (r['origins_tags']+','+r['manufacturing_places_tags']).split(',')
            or brands.search(ident) or 'pl:' in r['categories_tags'] or 'en:poland' in r['purchase_places'].lower()
            or re.search(r'\b(polska|poland)\b',fold(r['purchase_places'])) or 'biedronka' in ident or 'zabka' in ident):
            region=3
        elif chain.search(ident): region=4
        else: return
    if not valid(k): return
    name=r['product_name'].strip() or r['generic_name'].strip()
    if not name or len(name)>200 or r['no_nutrition_data']=='on': return
    brand=r['brands'].split(',')[0].strip()
    if brand and brand.lower() not in name.lower(): name+=' · '+brand[:80]
    kcal=number(r['energy-kcal_100g'],1000)
    if kcal is None:
        kj=number(r['energy-kj_100g'] or r['energy_100g'],4184)
        if kj is None: return
        kcal=round(kj/4.184,1)
    macros=[number(r[key+'_100g']) for key in ('proteins','fat','carbohydrates')]
    if None in macros or sum(macros)>103: return
    p,f,c=macros
    if abs(kcal-4*(p+c)-9*f)>max(40,kcal*.3) or (kcal==0 and sum(macros)>1): return
    extra={}
    for key in ('fiber','sugars','saturated-fat','salt'):
        n=number(r[key+'_100g'])
        if n is not None: extra[key]=n
    if extra.get('sugars',0)>c+1 or extra.get('saturated-fat',0)>f+1: return
    q=r['quantity'].strip()[:60]
    match=re.fullmatch(r'(\d+(?:[.,]\d+)?)\s*(kg|g|ml|cl|l)',q.lower())
    e=dict(zrodlo='Open Food Facts · ODbL',nazwa=name,ml=bool(re.search(r'\d\s*(ml|cl|l)\b',q.lower())),opis=q,
           pola=[f'{x:g}' for x in [kcal,p,f,c]],dodatki=extra)
    if match:
        size=float(match[1].replace(',','.'))*{'kg':1000,'l':1000,'cl':10}.get(match[2],1)
        if 0<size<=100000: e['rozmiar']=round(size,3)
    kat=kategoria(r['categories_tags'])
    details=[kat,q]
    if stores: details.append(stores[:80])
    if region==4: details.append('Brak potwierdzenia sprzedaży w Polsce')
    e['opis']=' · '.join(x for x in details if x)
    if k in shops: e['zrodlo']='Open Food Facts + Open Prices · ODbL'
    return k,fold(name+' '+stores+' '+kat),json.dumps(e,ensure_ascii=False,separators=(',',':')),region,int(r['unique_scans_n'] or 0)

if __name__=='__main__':
    if Path('categories.json').exists():
        categories=json.loads(Path('categories.json').read_text())
    shops=json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv)>2 else {}
    dest=Path(sys.argv[3]) if len(sys.argv)>3 else Path('ProduktyPL.sqlite')
    tmp=dest.with_suffix('.tmp')
    db=sqlite3.connect(tmp)
    db.execute('drop table if exists produkty')
    db.execute('drop table if exists licencja')
    db.execute('create table produkty(kod text primary key, szukaj text, etykieta text, polska integer, popularnosc integer)')
    records=filter(None,map(convert,rows(sys.argv[1])))
    db.executemany('insert or ignore into produkty values(?,?,?,?,?)',sorted(records,key=lambda a:({2:0,1:1,3:2,4:3}[a[3]],-a[4],a[0])))
    db.execute("create table if not exists licencja as select 'Open Food Facts, Open Prices, © OpenStreetMap contributors · https://prices.openfoodfacts.org · https://openstreetmap.org/copyright · https://world.openfoodfacts.org/data · adapted under ODbL 1.0 · https://opendatacommons.org/licenses/odbl/1-0/' as source")
    print(db.execute('select polska,count(*) from produkty group by polska').fetchall())
    if db.execute('select count(*) from produkty').fetchone()[0]<36000: raise ValueError('Niepełny katalog')
    db.commit()
    db.close()
    tmp.replace(dest)
