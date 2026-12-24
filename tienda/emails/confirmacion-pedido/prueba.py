import re,sys,copy,subprocess
from liquid import Environment
R=open('order-confirmation.liquid').read()
# pickup_in_store? es válido en Shopify; este motor de prueba no admite «?»
T=R.replace('pickup_in_store?','pickup_in_store')
env=Environment()
eu=lambda v:f"{v/100:,.2f}".replace(',','#').replace('.',',').replace('#','.')
env.filters['money']=lambda c,v,*a,**k:'€'+eu(int(v or 0))
env.filters['img_url']=lambda c,v,*a,**k:(v or {}).get('foto','') if hasattr(v,'get') else ''
rec={}
for l in R.split('capture recomendados -%}')[1].split('{%- endcapture')[0].split('~~'):
    d=l.strip().split('|')
    if len(d)>4: rec[d[2].split('/')[-1]]=d
def ln(h,var,q,o,f,desc=None,titulo=None):
    d=rec.get(h); ti=titulo or d[1]
    return dict(image=True,foto=d[3] if d else '',product=dict(id=d[0] if d else '1',title=ti),product_id=d[0] if d else '1',title=ti,variant=dict(title=var),quantity=q,original_line_price=o,final_line_price=f,discount_allocations=[dict(amount=o-f,discount_application=dict(title=desc,target_selection='entitled'))] if desc else [])
dirE=dict(name='María Pérez',address1='Calle Mayor 1',address2='2.º A',zip='28001',city='Madrid',province='Madrid',country='España')
def ped(lines,sub,nombre='María',disc=(),env_=0,tax=None,**k):
    return dict(dict(order_name='#1234',created_at='2026-12-24T18:00:00+01:00',order_status_url='https://inesolmedo.com/ejemplo',customer=dict(first_name=nombre),subtotal_line_items=lines,subtotal_price=sub,shipping_price=env_,total_price=sub+env_,tax_price=tax if tax is not None else round(sub*21/121),requires_shipping=True,discount_applications=[dict(title=x) for x in disc],transactions=[dict(kind='sale',status='success',gateway='shopify_payments',gateway_display_name='Shopify Payments',payment_details=dict(credit_card_company='Visa',credit_card_last_four_digits='4242'))],shipping_address=dirE,billing_address=dirE),**k)
N='Navidad · 2 prendas -15 %'
casos={
'con-descuento':ped([ln('zaira','Beige / M',1,4999,4249,N),ln('judith','Burdeos / S',1,4999,4249,N)],8498,disc=[N]),
'codigo-al-pedido':ped([ln('olaia','Negro / M',1,4999,4999)],4499,disc=['NAVIDAD10']),
'sin-descuento-sin-nombre':ped([ln('olaia','Negro / M',1,4999,4999)],4999,nombre=None),
'nombre-vacio-envio-pago':ped([ln('olaia','Negro / M',1,4999,4999)],4999,nombre='',env_=495),
'compra-recomendado':ped([ln('mireia','Negro / S',2,6998,6998)],6998),
'compra-todos':ped([ln(h,'M',1,4999,4999) for h in rec],4999*len(rec)),
'quedan-tres':ped([ln(h,'M',1,4999,4999) for h in list(rec)[:5]],4999*5),
'regalo-paypal':ped([ln('samira','Leopardo / M',1,3499,3499),ln('x','Default Title',1,0,0,titulo='Regalo · Pendientes esfera plateada')],3499,transactions=[dict(kind='sale',status='success',gateway='paypal',gateway_display_name='PayPal')]),
'efectivo':ped([ln('olaia','Negro / M',1,4999,4999)],4999,transactions=[dict(kind='sale',status='success',gateway='cash',gateway_display_name='Cash')]),
'impuestos-aparte':dict(ped([ln('olaia','Negro / M',1,4999,4999)],4999,tax=1050),total_price=6049),
'recogida':ped([ln('olaia','Negro / M',1,4999,4999)],4999,pickup_in_store=True,requires_shipping=False),
'tarjeta-regalo':ped([ln('x','50 €',1,5000,5000,titulo='Tarjeta regalo')],5000,requires_shipping=False,tax=0,shipping_address=None),
}
import os
S=sys.argv[1];os.makedirs(S,exist_ok=True)
def rend(t,d): return env.parse(t).render(d)
for n,d in casos.items():
    h=rend(T,d); open(f'{S}/{n}.html','w').write(h)
    x=re.sub(r'<!--.*?-->|<style.*?</style>','',h,flags=re.S)
    nrec=x.count('max-width:252px')
    for t in ('table','tr','td','p','a','span','div'):
        a,b=len(re.findall(rf'<{t}[ >]',x)),x.count(f'</{t}>'); assert a==b,(n,t,a,b)
    assert '{{' not in h and '{%' not in h
    print(f"{n:28} kB={len(h)//1024} recom={nrec} titulo_rec={'también te guste' in x} ahorro={re.findall('Has ahorrado ([^<]*)',x)} total={re.findall('white-space:nowrap;.><strong>([^<]*)',x)} saludo={re.findall('Hola[^<]*',x)} pago={re.findall('4A443C;.>([^<]*)<br></p>',x)} imp={re.findall('Impuestos[^<]*',x)}")
for a,b in (('if','endif'),('for','endfor'),('unless','endunless'),('capture','endcapture'),('case','endcase'),('comment','endcomment')):
    c=lambda k:len(re.findall(r'\{%-?\s*'+k+r'\b',R)); assert c(a)==c(b),(a,c(a),c(b))
print('etiquetas Liquid cerradas; plantilla',len(R)//1024,'kB')
