"""Polish labels for selected Matvaretabellen raw ingredients, CC BY 4.0."""
import json,re,sys,urllib.request
from pathlib import Path
src='https://www.matvaretabellen.no/api/en/foods.json'
labels="""03.205 Filet z piersi kurczaka bez skóry
03.331 Podudzie kurczaka ze skórą
03.334 Podudzie kurczaka bez skóry
03.225 Noga kurczaka ze skórą
03.332 Noga kurczaka bez skóry
03.330 Udko kurczaka ze skórą
03.333 Udko kurczaka bez skóry
03.366 Mięso mielone z kurczaka 8% tłuszczu
03.292 Kurczak bez skóry
03.006 Kurczak ze skórą
03.259 Wątróbka drobiowa z kurczaka
03.204 Pierś z indyka bez skóry
03.239 Indyk bez skóry
03.128 Mięso mielone wieprzowo-wołowe
03.348 Mięso mielone wieprzowe 9% tłuszczu
03.208 Szynka wieprzowa – zrazowa górna
03.493 Szynka wieprzowa – zrazowa dolna
03.083 Karkówka wieprzowa – kotlet
03.090 Boczek wieprzowy
03.210 Schab wieprzowy
03.209 Polędwiczka wieprzowa
03.123 Wątroba wieprzowa
03.397 Mięso mielone wołowe 13% tłuszczu
03.126 Mięso mielone wołowe 4,5% tłuszczu
03.221 Łopatka wołowa bez kości
03.054 Antrykot wołowy
03.066 Rostbef wołowy
03.058 Polędwica wołowa
03.122 Wątroba wołowa
02.001 Jajko kurze
04.220 Łosoś hodowlany
04.015 Łosoś oceaniczny
04.038 Dorsz dziki
04.326 Dorsz hodowlany
06.754 Pomidor
06.752 Pomidorki koktajlowe
06.038 Czosnek
06.042 Cebula
06.036 Marchew
06.010 Ogórek
06.003 Ziemniaki jesienne
06.001 Ziemniaki młode
06.136 Batat
06.748 Brokuł
06.853 Kalafior
06.085 Cukinia
06.064 Szpinak
06.062 Pieczarki
06.126 Boczniaki
06.116 Kurki
06.057 Burak
06.093 Kapusta czerwona
06.037 Kapusta biała
06.040 Kapusta pekińska
06.059 Sałata lodowa
06.034 Szczypiorek
06.108 Imbir
06.284 Por
06.050 Natka pietruszki
06.051 Pietruszka korzeń
06.054 Rzodkiewka
06.047 Papryka zielona
06.048 Papryka czerwona
06.088 Papryka żółta lub pomarańczowa
06.115 Papryczka chili czerwona
06.524 Awokado
06.525 Banan
06.758 Jabłko
06.760 Gruszka
06.667 Borówki amerykańskie
06.502 Jagody
06.503 Maliny
06.504 Truskawki
06.517 Ananas"""
def generate(data):
    foods={x['foodId']:x for x in data['foods']}
    out={}
    for line in labels.splitlines():
        key,name=line.split(' ',1)
        r=foods[key]
        if not re.search(r'\braw$',r['foodName'],re.I):raise ValueError(key)
        n={c['nutrientId']:c['quantity'] for c in r['constituents'] if 'quantity' in c and c.get('unit')=='g'}
        vals=[r['calories']['quantity'],n['Protein'],n['Fett'],n['Karbo']]
        if min(vals)<0 or not 0<vals[0]<=950 or sum(vals[1:])>102:raise ValueError(key)
        more={a:n[b] for a,b in [('fiber','Fiber'),('salt','NaCl'),('saturated-fat','Mettet'),('sugars','Mono+Di')] if b in n}
        out[key]=[name,r['foodName'],vals,more]
    return out
if __name__=='__main__':
    dest=Path('surowe.json')
    try:
        data=json.loads(Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urllib.request.urlopen(src,timeout=45).read())
        new=generate(data)
        if dest.exists():
            old=json.loads(dest.read_text())
            for key,entry in new.items():
                if key in old and old[key][1]!=entry[1]: raise ValueError(key)
        dest.write_text(json.dumps(new,ensure_ascii=False,indent=1))
    except Exception as e:
        if not dest.exists():raise
        print('Zachowano ostatni zestaw surowych produktów',e)
