import json,re,html
B='/home/user/Repositorio-1/tienda/descripciones-24-12/'
L=json.load(open('L.json'));T={}
for f in 'ab':
    for l in open(B+f+'.txt'):
        i,g,c,d=l.rstrip('\n').split('|');T[int(i)]=(g,c,d)
assert sorted(T)==list(range(207)),set(range(207))-set(T)
e=lambda s:html.escape(s,quote=False);R=[];av=[]
SOLO={**{i:'la falda' for i in list(range(57,97))+[11,12]},**{i:'el pantalón' for i in (13,14,15,16,17,18,19,20,99,100,101,102,103,104)}}
for i in (93,94,95,96):SOLO[i]='la falda pantalón'
SOLO.pop(62)
for i,p in enumerate(L):
    g,c,d=T[i];nom=p['title'].split(' ·')[0];old=p['body_html']
    if nom not in g+c:av.append((i,nom))
    li=[x.split(': ',1) for x in d.split(';')]
    op={o['name']:o['values'] for o in p['options'] if o['values']!=['Default Title']}
    col=next((v for k,v in op.items() if 'olor' in k),None);ta=next((v for k,v in op.items() if 'alla' in k),None)
    if col and len(col)>1:li.append(['Colores',(', '.join(col[:-1])+' y '+col[-1]).lower()])
    if ta and len(ta)>1:li.append(['Tallas',f'{ta[0]} a {ta[-1]}'])
    if i in SOLO:li.append(['Incluye',f'solo {SOLO[i]}; el resto del look de la foto va aparte'])
    h=f'<p><strong>{e(g)}</strong></p><p>{e(c)}</p><ul>'+''.join(f'<li><strong>{e(a)}:</strong> {e(b)}</li>' for a,b in li)+'</ul>'
    if 'tallan algo pequeño' in old:h+='<p>Nuestras prendas tallan algo pequeño: si dudas entre dos tallas, pide la mayor.</p>'
    if 'no admite devoluciones' in old:h+='<p>Este artículo no admite devoluciones.</p>'
    R.append({'i':i,'id':p['id'],'handle':p['handle'],'title':p['title'],'html':h})
json.dump(R,open(B+'nuevas.json','w'),ensure_ascii=False,indent=0)
print('sin nombre',av);import collections
print([k for k,v in collections.Counter(T[i][0] for i in T).items() if v>1])
print([(p['title'],[o['name'] for o in p['options']]) for p in L if not any('alla' in o['name'] for o in p['options'])][:5])
print(sum(len(r['html']) for r in R));[print(R[i]['html']) for i in (5,60,48,197)]
nn=[re.split(' ·',p['title'])[0] for p in L]
allp=[p for k in (1,2,3,4) for p in json.load(open(f'de/{k}.json'))['products']]
N={p['title'].split(' ·')[0] for p in allp if '·' in p['title']}
for r in R:
    o=[n for n in N if n!=r['title'].split(' ·')[0] and re.search(r'\b'+re.escape(n)+r'\b',r['html'])]
    if o:print(r['title'],o)
