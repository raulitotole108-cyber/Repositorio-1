#!/usr/bin/env python3
"""Ranking de más vendidos de una tienda Shopify, comparado con la foto anterior.
Uso: python3 ranking.py boiilife.com [dias=60]
Guarda fotos/<tienda>-AAAA-MM-DD.json y escribe el informe por pantalla. Solo lee páginas públicas, sin prisa."""
import sys, re, json, gzip, subprocess, datetime, pathlib, time
from concurrent.futures import ThreadPoolExecutor
T = sys.argv[1]; DIAS = int(sys.argv[2]) if len(sys.argv) > 2 else 60
AQUI = pathlib.Path(__file__).parent / 'fotos'; AQUI.mkdir(exist_ok=True)
hoy = datetime.datetime.now(datetime.timezone.utc)

def leer(url):
    for i in range(4):
        r = subprocess.run(['curl', '-sL', '--compressed', '-m', '30', '-w', '\n%{http_code}', url], capture_output=True)
        cuerpo, _, cod = r.stdout.rpartition(b'\n')
        if cod == b'200': return cuerpo.decode('utf8', 'ignore')
        time.sleep(4 * (i + 1))
    raise SystemExit(f'No se pudo leer {url} (código {cod.decode()}). No se guarda foto incompleta.')

def pagina(n):
    h = leer(f'https://{T}/collections/all?sort_by=best-selling&page={n}')
    m = re.search(r'<main.*?</main>', h, re.S); m = m.group(0) if m else h
    return h, list(dict.fromkeys(re.findall(r'href="[^"]*?/products/([^"?#/]+)', m)))

h, uno = pagina(1)
ult = max([int(x) for x in re.findall(r'[?&;]page=(\d+)', h)] or [1])
orden = {1: uno}
with ThreadPoolExecutor(3) as ex:
    for n, l in zip(range(2, ult + 1), ex.map(lambda n: pagina(n)[1], range(2, ult + 1))): orden[n] = l
# hay tiendas que no enseñan el número de páginas: se sigue leyendo mientras salgan productos nuevos
vistos = {x for l in orden.values() for x in l}
while ult < 300:
    l = pagina(ult + 1)[1]
    if not set(l) - vistos: break
    ult += 1; orden[ult] = l; vistos |= set(l)
rank = list(dict.fromkeys(x for n in sorted(orden) for x in orden[n]))
info, n = {}, 1
while True:
    ps = json.loads(leer(f'https://{T}/products.json?limit=250&page={n}'))['products']
    for p in ps:
        info[p['handle']] = dict(t=p['title'], alta=p['created_at'][:10], tipo=p['product_type'], precio=p['variants'][0]['price'],
                                 img=(p['images'] or [{}])[0].get('src', ''))
    # vienen de más nuevo a más viejo por publicación: con margen de sobra para los recientes
    if len(ps) < 250 or n >= 8: break
    n += 1
previas = sorted(AQUI.glob(f'{T}-*.json.gz')); dia = hoy.strftime('%Y-%m-%d')
previas = [p for p in previas if dia not in p.name]
ant = json.loads(gzip.open(previas[-1]).read())['rank'] if previas else []
pos_ant = {x: i + 1 for i, x in enumerate(ant)}
with gzip.open(AQUI / f'{T}-{dia}.json.gz', 'wt') as f: json.dump({'fecha': dia, 'rank': rank}, f)
lim = (hoy - datetime.timedelta(days=DIAS)).strftime('%Y-%m-%d')
rec = [(i + 1, x, info[x]) for i, x in enumerate(rank) if x in info and info[x]['alta'] >= lim]
def linea(p, x, d):
    s = '' if x not in pos_ant else f"{pos_ant[x] - p:+d}"
    return f"{p} | {s or 'nuevo' if ant else '-'} | {d['alta']} | {d['precio']} | {d['t']} | https://{T}/es/products/{x} | {d['img']}"
print(f"{T} · {dia} · {len(rank)} en el ranking · {len(rec)} con menos de {DIAS} días · foto anterior: {previas[-1].name if previas else 'ninguna'}")
print('MEJOR COLOCADOS'); [print(linea(*r)) for r in rec[:20]]
if ant:
    print('LOS QUE MÁS SUBEN'); [print(linea(*r)) for r in sorted((r for r in rec if r[1] in pos_ant), key=lambda r: r[0] - pos_ant[r[1]])[:15] if pos_ant[r[1]] > r[0]]
