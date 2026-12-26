"""Odśwież wybrane pozycje, wyłącznie przy rozpoznanym układzie tabeli."""
import json,re,sys,urllib.request,urllib.parse
from pathlib import Path
import fitz
urls=["https://amrestcdn.azureedge.net/kfc-web-ordering/KFC/TOU/KFC_wartosci_odzywcze_23_11_2026.pdf","https://sawepecomcdn.blob.core.windows.net/bk-web-ordering/BK_PL/alergeny/tabela_wartosci_odzywcze_19_04_2023.pdf","https://mysubway.sk/pdf/pl/nutrition.pdf"]
def get(url):
    with urllib.request.urlopen(url,timeout=45) as r:
        return r.read(12_000_000)
def dane(url,k):
    if len(sys.argv)>1: return (Path(sys.argv[1])/(k+'.pdf')).read_bytes()
    if k=='kfc':
        try:
            html=get('https://kfc.pl/kcal-wartosci-odzywcze-alergeny-skladniki').decode()
            link=re.search(r'https://amrestcdn\.azureedge\.net/kfc-web-ordering/KFC/TOU/KFC_wartosci_odzywcze_[^"<> ]+\.pdf',html,re.I)
            if link: url=link.group()
        except Exception as e: print(e)
    return get(url)
def rows(pdf):
    for p in fitz.open(stream=pdf,filetype='pdf'):
        lines=[]
        for x,y,a,b,w,*_ in sorted(p.get_text('words'),key=lambda v:v[1]):
            if not lines or y-lines[-1][0]>1.9: lines.append([y,[]])
            lines[-1][1].append((round(x),w))
        for y,words in lines: yield p.number,y,sorted(words)
def nums(a,x0,x1):
    return [float(s.replace(',','.')) for x,s in a if x0<=x<x1 and re.fullmatch('[0-9]+(?:,[0-9]+)?',s)]
def norm(s):return re.sub(r'[^a-z0-9ąćęłóńśżź]+','',s.lower())
def parse(pdf,k):
    name=''
    for p,y,a in rows(pdf):
        if k=='kfc' and not p:
            title=' '.join(s for x,s in a if x<125).split('/')[0].strip()
            if title:name=title
            fields=[nums(a,x-3,x+4) for x in [130,178,357,214,285]]
            if all(len(x)==1 for x in fields):
                yield norm(name),[x[0] for x in fields]
                name=''
        if k=='bk':
            if a[0][0]==19 and a[0][1] not in ('na','Składniki:') and len(a)<8:
                name=' '.join(s for x,s in a if x<115).strip('¹')
            n=nums(a,120,360)
            if len(n)==10 and n[0]!=100:
                yield norm(name),[n[i] for i in [0,2,8,3,5]]
                name=''
        if k=='sub' and not p and 190<y<360:
            n=nums(a,170,360)
            if len(n)==10:yield norm(' '.join(s for x,s in a if x<170)),[n[i] for i in [0,2,8,3,5]]
path=Path('dania.json')
menu=json.loads(path.read_text())
for k,url in zip(['kfc','bk','sub'],urls):
    try:
        table=dict(parse(dane(url,k),k))
        entries=[r for r in menu if r[0]==k]
        values=[table[norm(r[1])] for r in entries]
        for r,v in zip(entries,values):
            if any(abs(x-y)>max(1.0,0.2*y) for x,y in zip(v,r[2:])):raise ValueError(r[1])
        for r,v in zip(entries,values):r[2:]=v
        print(k,len(entries))
    except Exception as e: print('Pozostawiono dane referencyjne',k,e)
path.write_text(json.dumps(menu,ensure_ascii=False))
