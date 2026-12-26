"""python3 zywnosc.py folder_with_USDA_SR_Legacy_CSV"""
import csv, json, sqlite3, sys, re, unicodedata
from pathlib import Path
src=Path(sys.argv[1])
def read(name):
    with (src/(name+'.csv')).open(encoding='utf-8-sig') as f: yield from csv.DictReader(f)
def norm(s):
    return ''.join(x for x in unicodedata.normalize('NFD',s.lower().replace('ł','l')) if not unicodedata.combining(x))
names=dict(line.split(' ',1) for line in """167746 Cytryna bez skórki
167747 Sok z cytryny
167754 Pomelo
167755 Maliny
167758 Rabarbar
167762 Truskawki
167765 Arbuz
168155 Limonka
168195 Klementynki
168249 Polędwiczka wieprzowa surowa bez tłuszczu zewnętrznego
168389 Szparagi surowe
168421 Jarmuż
168424 Kalarepa
168448 Dynia surowa
168462 Szpinak świeży
168874 Komosa ryżowa sucha
168917 Komosa ryżowa gotowana
169097 Pomarańcza
169098 Sok pomarańczowy świeży
169118 Gruszka
169124 Ananas świeży
169134 Granat
169145 Burak surowy
169219 Roszponka
169228 Bakłażan surowy
169230 Czosnek
169231 Imbir świeży
169251 Pieczarki białe surowe
169276 Rzodkiewka
169387 Rukola
169640 Miód
169655 Cukier biały
169700 Kuskus gotowany
169910 Mango
169914 Nektarynka
169926 Papaja
169949 Śliwki
169975 Kapusta surowa
169986 Kalafior surowy
169988 Seler naciowy
169994 Szczypiorek
169997 Kolendra świeża
170000 Cebula surowa
170108 Papryka czerwona słodka
170383 Brukselka surowa
170400 Seler korzeniowy
170417 Pasternak
170499 Szalotka
170567 Migdały
170845 Ser mozzarella pełnotłusty
170894 Jogurt grecki naturalny 0%
171025 Olej słonecznikowy
171241 Ser gouda
171697 Morele
171705 Awokado
171711 Borówki świeże
171722 Żurawina świeża
172183 Białko jaja kurzego surowe
172184 Żółtko jaja kurzego surowe
172421 Soczewica gotowana bez soli
173021 Figi świeże
173030 Agrest
173420 Ser feta
173430 Masło bez soli
173468 Sól kuchenna
173757 Ciecierzyca gotowana bez soli
173946 Jeżyny
173950 Borówki mrożone bez cukru
174030 Mięso mielone wołowe 10% tłuszczu, surowe
171790 Mięso mielone wołowe 5% tłuszczu, surowe
173110 Mięso mielone wołowe 7% tłuszczu, surowe
173111 Mięso mielone wołowe 3% tłuszczu, surowe
174036 Mięso mielone wołowe 20% tłuszczu, surowe
174037 Mięso mielone wołowe 25% tłuszczu, surowe
168652 Mięso mielone wołowe 30% tłuszczu, surowe
168372 Mięso mielone wieprzowe 16% tłuszczu, surowe
169190 Mięso mielone wieprzowe 4% tłuszczu, surowe
171116 Mięso mielone z kurczaka, surowe
171117 Mięso mielone z kurczaka, smażone
171505 Mięso mielone z indyka, surowe
171506 Mięso mielone z indyka po obróbce cieplnej
172850 Mięso mielone z indyka 7% tłuszczu, surowe
174493 Mięso mielone z indyka 15% tłuszczu, surowe
171794 Mięso mielone wołowe 10% tłuszczu, smażone
171799 Mięso mielone wołowe 20% tłuszczu, smażone
174028 Mięso mielone wołowe 5% tłuszczu, smażone
169192 Mięso mielone wieprzowe 16% tłuszczu po obróbce cieplnej
169193 Mięso mielone wieprzowe 4% tłuszczu po obróbce cieplnej
174683 Winogrona czerwone lub zielone
171287 Jajko kurze surowe
173424 Jajko na twardo
172187 Jajecznica
172185 Omlet
172186 Jajko w koszulce
171077 Pierś z kurczaka bez skóry, surowa
171477 Pierś z kurczaka bez skóry, pieczona
171078 Pierś z kurczaka bez skóry, smażona
171478 Pierś z kurczaka bez skóry, duszona
171098 Pierś z indyka, surowa
169756 Ryż biały długoziarnisty, suchy
169757 Ryż biały długoziarnisty, gotowany
169703 Ryż brązowy, suchy
169704 Ryż brązowy, gotowany
170685 Kasza gryczana prażona, sucha
170686 Kasza gryczana prażona, gotowana
169702 Kasza jaglana, sucha
168871 Kasza jaglana, gotowana
168927 Makaron suchy
168928 Makaron gotowany bez soli
173904 Płatki owsiane suche
170026 Ziemniaki surowe ze skórką
170438 Ziemniaki gotowane w mundurkach, bez skórki
173944 Banan
171688 Jabłko ze skórką
171689 Jabłko bez skórki
170457 Pomidor surowy
172182 Serek wiejski 2%
175167 Łosoś atlantycki hodowlany, surowy
175168 Łosoś atlantycki hodowlany, pieczony
172684 Chleb żytni
172688 Chleb pełnoziarnisty pszenny
171413 Oliwa z oliwek
172336 Olej rzepakowy
173410 Masło solone
170886 Jogurt naturalny niskotłuszczowy
171284 Jogurt naturalny pełnotłusty
170379 Brokuł surowy
168409 Ogórek surowy ze skórką
170393 Marchew surowa
171267 Mleko 2% z witaminami A i D
172470 Masło orzechowe gładkie bez soli""".splitlines())
aliases=dict(line.split(':',1) for line in """chicken:kurczak kurczaka
beef:wołowina wołowe
pork:wieprzowina wieprzowe
turkey:indyk indyka
breast:pierś filet
eggs?:jajko jajka jaja
bread:chleb pieczywo
rice:ryż
fish:ryba
salmon:łosoś
tuna:tuńczyk
milk:mleko
cheese:ser
yogurt:jogurt
avocados:awokado
almonds:migdały
walnuts:orzechy włoskie
cashew nuts:nerkowce
peanuts:orzeszki ziemne
strawberries:truskawki
blueberries:borówki
raspberries:maliny
oranges:pomarańcza
pears:gruszka
grapes:winogrona
watermelon:arbuz
pineapple:ananas
peaches:brzoskwinia
plums:śliwki
lemons:cytryna
apples:jabłko
bananas:banan
carrots:marchew marchewka
potatoes:ziemniaki ziemniak
sweet potato:batat
onions:cebula
garlic:czosnek
mushrooms:grzyby pieczarki
zucchini:cukinia
cabbage:kapusta
spinach:szpinak
lettuce:sałata
peppers:papryka
cauliflower:kalafior
peas:groszek
corn:kukurydza
lentils:soczewica
beans:fasola
chickpeas:ciecierzyca
beets:buraki
flour:mąka
sugar:cukier
honey:miód
butter:masło
oats:owsianka płatki owsiane
pasta:makaron
raw:surowe surowa surowy
cooked:gotowane gotowana gotowany
fried:smażone smażona
roasted:pieczone pieczona
french fries:frytki
french fried:frytki
sandwich:kanapka
salad:sałatka
soup:zupa
ice cream:lody
shrimp:krewetki
coffee:kawa
tea:herbata
chocolate:czekolada""".splitlines())
patterns=[(re.compile(r'\b'+k+r'\b',re.I),v) for k,v in aliases.items()]
nut={}
for r in read('food_nutrient'):
    k=int(r['nutrient_id'])
    if k in (1003,1004,1005,1008,1079,2000,1258,1093) and r['amount']:
        nut.setdefault(r['fdc_id'],{})[k]=float(r['amount'])
portions={}
for r in read('food_portion'):
    if r['amount']=='1' and r['gram_weight'] and re.search(r'^(large|medium|sandwich|serving|piece|burger|slice|patty|portion)\b',r['modifier'],re.I):
        portions.setdefault(r['fdc_id'],float(r['gram_weight']))
def record(k,name,terms,cal,protein,fat,carb,source,detail,extra,portion=None):
    e=dict(zrodlo=source,nazwa=name,ml=False,opis=detail,pola=[f'{v:g}' for v in (cal,protein,fat,carb)],dodatki=extra)
    if portion: e['rozmiar']=portion
    return (k,norm(name+' '+terms),json.dumps(e,ensure_ascii=False))
base=Path(__file__).parent
import gzip
with gzip.open(base/'nazwy.json.gz','rt',encoding='utf8') as f: translations=json.load(f)
out=[]
for r in read('food'):
    k=r['fdc_id']
    v=nut.get(k,{})
    if not all(i in v for i in [1003,1004,1005,1008]): continue
    text=r['description'].split(' (Includes foods')[0]
    name=names.get(k,translations.get(k,text))
    restaurant=r['food_category_id'] in ('21','25')
    if restaurant and '--basic' in sys.argv: continue
    tags=' '.join(s for pat,s in patterns if pat.search(text))
    if re.match('^(beef|turkey|chicken|pork|veal|lamb),',text,re.I):
        tags+=' mięso'
        if ', ground,' in text.lower():tags+=' mielone mielona mielony mielonego'
    if k in ('171287','173424','172186','172187'):tags+=' jajka jaja jajko jajek jajeczko'
    extra={s:v[i] for i,s in [(1079,'fiber'),(2000,'sugars'),(1258,'saturated-fat')] if i in v}
    if 1093 in v:extra['salt']=round(v[1093]*0.0025,3)
    carb=max(0,round(v[1005]-v.get(1079,0),2))
    if 'salt' in extra: extra['salt']=min(100,extra['salt'])
    if max(carb,v[1003],v[1004],*extra.values())>100 or v[1008]>1000:continue
    group='Restauracje USA · receptura może się różnić' if restaurant else 'Produkty podstawowe USA'
    if k not in names:
        group+=' · tłum. automatyczne · '+text
    terms=text+' '+tags+' '+('fast food restauracje '+text.replace("'","") if restaurant else '')
    out.append((-1 if k in ("171287","173424","174030") else 0 if k in names else 1 if restaurant else 2,record('fdc-'+k,name,terms,v[1008],v[1003],v[1004],carb,'USDA SR Legacy 2018',group,extra,portions.get(k) if restaurant else {'171287':50,'173424':50,'173944':118,'171688':182}.get(k))))
# https://cdn.mcdonalds.pl/uploads/20251029152211/352978-tabela-wo-8-11-2023-mop.pdf
if '--basic' not in sys.argv:
    for i,(name,cal,p,f,c,total) in enumerate([
        ('Big Mac',231,12,12,18,544),('Cheeseburger',254,13,11,25,306),
        ('Hamburger',243,13,8.9,27,258),('McRoyal',256,15,13,18,547),
        ('WieśMac',261,13,16,15,607),('McChicken',229,11,9,25,433),
        ('Jalapeño Burger',250,11,12,24,303),('Chikker',272,9.6,12,30,407),
        ('Red Chikker',225,9.4,6.1,32,342)]):
        size=round(100*total/cal,1)
        out.append((-1,record('mcpl-'+str(i),name+" · McDonald’s Polska",
            "mcdonalds mcdonald's mak mcdonald fast food restauracje burger "+name.replace(' ',''),
            cal,p,f,c,"McDonald’s Polska · 2025",f"Porcja {total} kcal · masa szacunkowa",{},size)))
sieci={'bk':('Burger King','04.2023'),'sub':('Subway','05.2024'),'kfc':('KFC','11.2026')}
for siec,nazwa,gramy,kcal,b,t,w in json.loads((base/'dania.json').read_text()):
    marka,data=sieci[siec]
    nazwa=nazwa.strip()
    kod='pl-'+siec+'-'+norm(nazwa).replace(' ','-')
    if not (0<gramy<=2000 and 0<kcal<=10*gramy and 0<=min(b,t,w) and b+t+w<=gramy and abs(4*b+9*t+4*w-kcal)<max(30,kcal*.18)):
        raise ValueError(kod)
    tag='fast food restauracje '+siec+' '+nazwa.replace(' ','')
    if siec=='sub': tag+=' kanapka 15 cm'
    if siec=='bk': tag+=' burgerking'
    if nazwa=='Hot Wings':tag+=' pikantne skrzydełka'
    if nazwa=='Hot & Spicy Strips':tag+=' pikantne polędwiczki stripsy'
    out.append((-2,record(kod,nazwa+' · '+marka+' Polska',tag,
        *[round(x*100/gramy,3) for x in (kcal,b,t,w)],marka+' Polska · '+data,
        f'Porcja {gramy:g} g · {kcal:g} kcal',{},gramy)))
for key,(name,en,vals,extra) in json.loads((base/'surowe.json').read_text()).items():
    terms='surowe surowa surowy przed obróbką '+en
    if key.startswith('03.'):terms+=' mięso'
    if 'kurczaka' in name:terms+=' kurczak drobiowe'
    if key=='03.205':terms+=' pierś filet drobiowy'
    if 'wieprz' in name:terms+=' wieprzowina'
    if key=='02.001':terms+=' jajka jaja jajek'
    out.append((-1,record('pl-no-'+key,name+' · na surowo',terms,*vals,
        'Matvaretabellen · Norwegia','Przed obróbką · część jadalna',extra)))
db=sqlite3.connect(sys.argv[2] if len(sys.argv)>2 else 'Zywnosc.sqlite')
db.execute('drop table if exists produkty')
db.execute('create table produkty(kod text primary key,szukaj text,etykieta text)')
db.executemany('insert into produkty values (?,?,?)',[row for rank,row in sorted(out)])
assert len(out)>=7800 and db.execute("select count(*) from produkty where kod like 'pl-%'").fetchone()[0]>=44
db.execute('drop table if exists zrodla')
db.execute("create table zrodla as select 'Matvaretabellen 2026, Norwegian Food Safety Authority, https://www.matvaretabellen.no · CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ · wybór, tłumaczenie i dostosowanie formatu' as opis")
db.commit()
print(len(out),sum(rank==1 for rank,row in out))
