U="?utm_source=klaviyo&amp;utm_medium=email&amp;utm_campaign=bolsos"
C="https://cdn.shopify.com/s/files/1/1055/4943/1161/files/"
S="https://inesolmedo.com/"
P=[("fara","Fara","De hombro, con bolsillos y bandolera","49,99","2_60450830-b180-4223-9198-662a730359e8.jpg"),
("desire","Desire","Grande, con neceser a juego","49,99","cleaned1742090696_1_2_1800x1800_1800x1800_7d808469-81ec-4ba5-ac93-a1768ce7e15d.png"),
("eos","Eos","Trenzado de gran capacidad","74,99","04_f90a52bd-f134-4a61-965d-b749b9fa51b3.jpg"),
("lydia","Lydia","De mano, rígido con solapa","39,99","3_ab6fa3a4-1ee5-4a47-9a76-a13a90c27e16.jpg"),
("balbina","Balbina","De hombro, trenzado","74,99","8_873ef3f5-3421-4d1d-a41c-5ab70c48c41b.jpg"),
("hestia","Hestia","De fiesta, con brillantes","56,99","O1CN01QjGLZ01yvAred06bi__2273776640-0-cib.jpg")]
def t(h,n,d,p,i):return f'<td style="padding:8px 8px 16px" valign="top" width="50%"><a href="{S}products/{h}{U}" style="text-decoration:none;color:#141210"><img alt="{n}" src="{C}{i}?width=528&amp;height=660&amp;crop=center" style="display:block;width:100%;height:auto;border:0;border-radius:6px" width="264"/><p style="margin:10px 0 2px;font-size:17px;font-weight:bold">{n}</p><p style="margin:0;font-size:14px;color:#555;line-height:1.4">{d}</p><p style="margin:4px 0 0;font-size:16px;font-weight:bold">{p} €</p></a></td>'
g="\n".join("<tr>"+t(*P[k])+t(*P[k+1])+"</tr>" for k in range(0,6,2))
def b(x,bg,c):return f'<a href="{S}collections/bolsos{U}" style="display:inline-block;background:{bg};color:{c};text-decoration:none;padding:16px 34px;font-size:16px;border-radius:4px;font-weight:bold">{x}</a>'
open('correo.html','w').write(f'''<html><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/></head><body style="margin:0;padding:0;background:#f7f3ee;font-family:Helvetica,Arial,sans-serif;color:#141210">
<table cellpadding="0" cellspacing="0" style="background:#f7f3ee" width="100%"><tr><td align="center" style="padding:20px 10px"><table cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#ffffff" width="600">
<tr><td align="center" style="padding:26px 20px 20px;font-size:22px;letter-spacing:6px">INES OLMEDO</td></tr>
<tr><td align="center" style="padding:34px 26px;background:#141210;color:#ffffff"><p style="margin:0;font-size:13px;letter-spacing:3px;color:#E2C48E;text-transform:uppercase">Nuevos bolsos</p><h1 style="margin:12px 0 10px;font-size:32px;line-height:1.2;font-weight:normal">El bolso que te pones<br/>con todo 👜</h1><p style="margin:0 0 22px;font-size:18px;line-height:1.5">Para el día a día, para el trabajo<br/>y para esa cena especial</p>{b("Ver los bolsos","#ffffff","#141210")}</td></tr>
<tr><td style="padding:28px 30px 10px;font-size:17px;line-height:1.6;color:#333">{{% if first_name %}}Hola, {{{{ first_name|title }}}}:{{% else %}}Hola:{{% endif %}}<br/><br/>¿Siempre sales con el mismo bolso porque ningún otro te pega con nada?<br/><br/>Han llegado <b>más de 60 bolsos nuevos</b>. Estos son nuestros favoritos:</td></tr>
<tr><td style="padding:10px 12px 0"><table cellpadding="0" cellspacing="0" width="100%">
{g}
</table></td></tr>
<tr><td align="center" style="padding:16px 20px 10px">{b("Ver todos los bolsos","#141210","#ffffff")}</td></tr>
<tr><td align="center" style="padding:10px 30px 26px;font-size:15px;color:#555;line-height:1.7">✔ Envío gratis a toda España<br/>✔ 30 días para cambios y devoluciones</td></tr>
<tr><td align="center" style="padding:18px 30px 26px;border-top:1px solid #eee;font-size:12px;color:#777;line-height:1.6">Recibes este correo porque te suscribiste a las novedades de Ines Olmedo.<br/>¿Dudas? Escríbenos a atencionalcliente@inesolmedo.com<br/>{{% unsubscribe 'Darme de baja' %}}</td></tr>
</table></td></tr></table></body></html>''')
