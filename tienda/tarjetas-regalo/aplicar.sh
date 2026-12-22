cat > assets/io-tarjetas.css <<'IOFIN'
/* Tarjetas regalo: portada, ficha de compra y miniatura de la cesta */
.io-tr,.io-tf{--tinta:#141210;--rojo:#9b1c2c;background:#fff;color:#141210}
.io-tr *,.io-tf *{box-sizing:border-box}
.io-tr{padding:56px 20px 60px}
.io-tr__caja{max-width:1120px;margin:0 auto;display:grid;gap:34px}
.io-tr__h,.io-tf__h{font-family:"Cormorant Garamond",Georgia,serif;font-weight:500;font-size:clamp(3.8rem,10.5vw,6rem);line-height:1.02;letter-spacing:-.01em;margin:0 0 16px;color:#141210;text-wrap:balance}
.io-tr__p,.io-tf__p{margin:0;font-size:1.6rem;line-height:1.6;letter-spacing:0;max-width:44ch;color:#3a3532;text-wrap:pretty}
.io-tr__lista,.io-tf__lista{list-style:none;margin:24px 0 0;padding:0}
.io-tr__lista{display:none}
.io-tr__lista li,.io-tf__lista li{padding:13px 0;border-top:1px solid #e6dfd8;font-size:1.5rem;line-height:1.45;letter-spacing:0}
.io-tr__lista li:last-child,.io-tf__lista li:last-child{border-bottom:1px solid #e6dfd8}
.io-tr__lista b,.io-tf__lista b{font-weight:600}
.io-tr__btn{display:block;text-align:center;background:var(--tinta);color:#fff;text-decoration:none;font-size:1.4rem;letter-spacing:.12em;text-transform:uppercase;padding:17px 28px;border-radius:4px;transition:background .2s}
.io-tr__btn:hover{background:var(--rojo);color:#fff}
.io-tr__pila{list-style:none;margin:0 auto;padding:0;width:100%;max-width:480px}
.io-tr__pila li{position:relative}
.io-tr__pila li+li{margin-top:-45.5%}
.io-tj{display:block;position:relative;aspect-ratio:1.586;border-radius:clamp(14px,4vw,20px);padding:4.6% 5.6%;text-decoration:none;overflow:hidden;box-shadow:0 -6px 18px rgba(20,18,16,.16),inset 0 0 0 1px rgba(255,255,255,.22);transition:transform .35s cubic-bezier(.2,.8,.2,1),background-color .35s,color .35s}
.io-tj::before{content:"";position:absolute;inset:0;background:linear-gradient(112deg,rgba(255,255,255,.26) 0%,rgba(255,255,255,.05) 34%,rgba(255,255,255,0) 52%,rgba(255,255,255,.1) 100%)}
.io-tj__fila{position:relative;display:flex;align-items:center;justify-content:space-between}
.io-tj__marca{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;letter-spacing:.24em;font-size:clamp(1.35rem,3.9vw,1.7rem)}
.io-tj__valor{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;font-size:clamp(3.2rem,9.4vw,4.2rem);line-height:1;letter-spacing:0;font-variant-numeric:lining-nums}
.io-tj__nom{position:absolute;left:5.6%;bottom:7%;font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:500;font-size:clamp(3rem,8.6vw,4rem);line-height:1;letter-spacing:0}
.io-tj--50{background-color:#f2e8da;color:#141210}
.io-tj--100{background-color:#dcaaa1;color:#141210}
.io-tj--200{background-color:#9b1c2c;color:#fff6ee}
.io-tj--300{background-color:#1d3c33;color:#f6efe2}
.io-tj--500{background-color:#141210;color:#e2c48d;box-shadow:0 -6px 18px rgba(20,18,16,.2),0 22px 40px -18px rgba(20,18,16,.55),inset 0 0 0 1px rgba(226,196,141,.45)}
.io-tj--sola{box-shadow:0 24px 44px -20px rgba(20,18,16,.5),inset 0 0 0 1px rgba(255,255,255,.22)}
a.io-tj:focus-visible{outline:3px solid var(--rojo);outline-offset:3px}
@media(hover:hover){.io-tr__pila li:not(:last-child) .io-tj:hover{transform:translateY(-14px)}}
@media(prefers-reduced-motion:reduce){.io-tj{transition:none}}
/* Miniatura en la cesta */
.io-tj--mini{width:100%;border-radius:6px;padding:0;display:flex;align-items:center;justify-content:center;box-shadow:none}
.io-tj--mini .io-tj__valor{position:relative;font-size:2rem}
/* Ficha de compra */
.io-tf{padding:28px 20px 56px}
.io-tf__caja{max-width:1120px;margin:0 auto;display:grid;gap:30px}
.io-tf__media{width:100%;max-width:520px;margin:0 auto}
.io-tf__importes{border:0;margin:26px 0 20px;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.io-tf__importes legend{padding:0;margin:0 0 10px;font-size:1.4rem;letter-spacing:0}
.io-tf__importes input{position:absolute;opacity:0;width:1px;height:1px}
.io-tf__importes label{display:flex;align-items:center;justify-content:center;min-height:50px;border:1px solid #b9b0a8;border-radius:6px;font-size:1.6rem;letter-spacing:0;cursor:pointer;transition:background .2s,color .2s,border-color .2s;white-space:nowrap}
.io-tf__importes label:hover{border-color:#141210}
.io-tf__importes input:checked+label{background:#141210;border-color:#141210;color:#fff}
.io-tf__importes input:focus-visible+label{outline:3px solid var(--rojo);outline-offset:2px}
.io-tf .product-form{margin:0;max-width:none}
.io-tf .recipient-form{max-width:none}
@media(min-width:900px){
  .io-tr{padding:88px 40px 96px}
  .io-tr__caja{grid-template-columns:1fr 480px;gap:0 96px;align-items:center}
  .io-tr__pila{grid-column:2;grid-row:1/3}
  .io-tr__txt{align-self:end}
  .io-tr__cta{align-self:start}
  .io-tr__lista{display:block}
  .io-tr__btn{display:inline-block;margin-top:30px}
  .io-tf{padding:64px 40px 96px}
  .io-tf__caja{grid-template-columns:minmax(0,1fr) minmax(0,480px);gap:0 80px;align-items:start}
  .io-tf__media{position:sticky;top:120px;max-width:none}
  .io-tj--sola .io-tj__marca{font-size:2.2rem}
  .io-tj--sola .io-tj__valor{font-size:5.6rem}
  .io-tj--sola .io-tj__nom{font-size:5.2rem}
}
IOFIN
cat > snippets/io-tarjeta.liquid <<'IOFIN'
{%- comment -%}
  Dibujo de una tarjeta regalo. precio: en céntimos · enlace: opcional · nombre: true pinta «Tarjeta regalo» · forma: '' | 'sola' | 'mini'
{%- endcomment -%}
{%- liquid
  assign io_euros = precio | divided_by: 100
  assign io_tono = 500
  if io_euros <= 50
    assign io_tono = 50
  elsif io_euros <= 100
    assign io_tono = 100
  elsif io_euros <= 200
    assign io_tono = 200
  elsif io_euros <= 300
    assign io_tono = 300
  endif
-%}
{%- if forma == 'mini' -%}
<span class="io-tj io-tj--mini io-tj--{{ io_tono }}" role="img" aria-label="Tarjeta regalo de {{ io_euros }} €"><span class="io-tj__valor">{{ io_euros }} €</span></span>
{%- elsif enlace != blank -%}
<a class="io-tj io-tj--{{ io_tono }}" href="{{ enlace }}" aria-label="Tarjeta regalo de {{ io_euros }} €"><span class="io-tj__fila"><span class="io-tj__marca">INES OLMEDO</span><span class="io-tj__valor">{{ io_euros }} €</span></span>{%- if nombre -%}<span class="io-tj__nom">Tarjeta regalo</span>{%- endif -%}</a>
{%- else -%}
<div class="io-tj io-tj--sola io-tj--{{ io_tono }}" data-io-tj><span class="io-tj__fila"><span class="io-tj__marca">INES OLMEDO</span><span class="io-tj__valor" data-io-tj-valor>{{ io_euros }} €</span></span>{%- if nombre -%}<span class="io-tj__nom">Tarjeta regalo</span>{%- endif -%}</div>
{%- endif -%}
IOFIN
cat > sections/io-tarjetas-regalo.liquid <<'IOFIN'
{%- comment -%} Sección de portada: las tarjetas regalo apiladas. Cada importe lleva a su tarjeta ya elegida. {%- endcomment -%}
{%- liquid
  assign tarjeta = section.settings.tarjeta
  if tarjeta == blank
    assign tarjeta = all_products['ines']
  endif
  assign ruta = tarjeta.url | default: '/products/ines'
-%}
{%- if tarjeta != blank and tarjeta.available -%}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&display=swap">
{{ 'io-tarjetas.css' | asset_url | stylesheet_tag }}
<section class="io-tr" aria-labelledby="io-tr-{{ section.id }}">
  <div class="io-tr__caja">
    <div class="io-tr__txt">
      <h2 class="io-tr__h" id="io-tr-{{ section.id }}">{{ section.settings.titulo }}</h2>
      <p class="io-tr__p">{{ section.settings.texto }}</p>
      <ul class="io-tr__lista">
        <li><b>Sin envío:</b> la recibe por correo electrónico</li>
        <li><b>Para toda la tienda:</b> vestidos, pijamas, calzado y accesorios</li>
        <li><b>Sin prisa:</b> puede gastarla en varias compras</li>
      </ul>
    </div>
    <ul class="io-tr__pila">
      {%- for v in tarjeta.variants -%}
        {%- assign con_nombre = forloop.last -%}
        {%- assign destino = ruta | append: '?variant=' | append: v.id -%}
        <li>{%- render 'io-tarjeta', precio: v.price, enlace: destino, nombre: con_nombre -%}</li>
      {%- endfor -%}
    </ul>
    <div class="io-tr__cta"><a class="io-tr__btn" href="{{ ruta }}">{{ section.settings.boton }}</a></div>
  </div>
</section>
{%- elsif request.design_mode -%}
<p style="padding:40px;text-align:center">La sección de tarjetas regalo aparece cuando la tarjeta está a la venta.</p>
{%- endif -%}

{% schema %}
{
  "name": "Tarjetas regalo",
  "settings": [
    { "type": "product", "id": "tarjeta", "label": "Producto de tarjeta regalo (si no, usa «ines»)" },
    { "type": "text", "id": "titulo", "label": "Título", "default": "¿No sabes su talla? Regálale una tarjeta" },
    { "type": "textarea", "id": "texto", "label": "Texto", "default": "Tú eliges el importe y ella elige lo que más le guste. Le llega por correo electrónico, con un mensaje tuyo." },
    { "type": "text", "id": "boton", "label": "Botón", "default": "Elegir mi tarjeta" }
  ],
  "presets": [{ "name": "Tarjetas regalo" }]
}
{% endschema %}
IOFIN
cat > sections/io-tarjeta-ficha.liquid <<'IOFIN'
{%- comment -%} Página de compra de la tarjeta regalo: el dibujo cambia de color con el importe y se puede enviar a otra persona. {%- endcomment -%}
{%- assign elegida = product.selected_or_first_available_variant -%}
{%- assign product_form_id = 'product-form-' | append: section.id -%}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&display=swap">
{{ 'section-main-product.css' | asset_url | stylesheet_tag }}
{{ 'io-tarjetas.css' | asset_url | stylesheet_tag }}
<section class="io-tf" data-io-tf>
  <div class="io-tf__caja">
    <div class="io-tf__media">{%- render 'io-tarjeta', precio: elegida.price, nombre: true, forma: 'sola' -%}</div>
    <div class="io-tf__info">
      <h1 class="io-tf__h">{{ section.settings.titulo }}</h1>
      <p class="io-tf__p">{{ section.settings.texto }}</p>
      <fieldset class="io-tf__importes">
        <legend>Elige el importe</legend>
        {%- for v in product.variants -%}
          {%- assign euros = v.price | divided_by: 100 -%}
          <div>
            <input type="radio" name="io-importe-{{ section.id }}" id="io-imp-{{ v.id }}" value="{{ v.id }}" data-euros="{{ euros }}"{% if v.id == elegida.id %} checked{% endif %}{% unless v.available %} disabled{% endunless %}>
            <label for="io-imp-{{ v.id }}">{{ euros }} €</label>
          </div>
        {%- endfor -%}
      </fieldset>
      {%- for block in section.blocks -%}
        {%- if block.type == 'buy_buttons' -%}
          {%- render 'buy-buttons', block: block, product: product, product_form_id: product_form_id, section_id: section.id, show_pickup_availability: false, section: section -%}
        {%- endif -%}
      {%- endfor -%}
      <ul class="io-tf__lista">
        <li><b>Sin envío:</b> llega por correo electrónico con su código</li>
        <li><b>Para toda la tienda:</b> vestidos, pijamas, calzado y accesorios</li>
        <li><b>Sin prisa:</b> se puede gastar en varias compras hasta agotar el saldo</li>
        <li><b>Fácil de usar:</b> el código se escribe al pagar</li>
      </ul>
    </div>
  </div>
</section>
<script src="{{ 'product-form.js' | asset_url }}" defer="defer"></script>
<script>
(function () {
  var caja = document.querySelector('[data-io-tf]');
  if (!caja) return;
  var dibujo = caja.querySelector('[data-io-tj]'), valor = caja.querySelector('[data-io-tj-valor]');
  function tono(e) { return e <= 50 ? 50 : e <= 100 ? 100 : e <= 200 ? 200 : e <= 300 ? 300 : 500; }
  caja.addEventListener('change', function (ev) {
    var r = ev.target;
    if (!r.matches || !r.matches('.io-tf__importes input')) return;
    var e = Number(r.dataset.euros), id = caja.querySelector('form[data-type="add-to-cart-form"] [name="id"]');
    if (id) { id.value = r.value; id.disabled = false; }
    dibujo.className = 'io-tj io-tj--sola io-tj--' + tono(e);
    valor.textContent = e + ' €';
    var rf = caja.querySelector('recipient-form');
    if (rf) { rf.dataset.productVariantId = r.value; rf.currentProductVariantId = r.value; }
    try { history.replaceState({}, '', location.pathname + '?variant=' + r.value); } catch (err) {}
  });
})();
</script>

{% schema %}
{
  "name": "Ficha de tarjeta regalo",
  "settings": [
    { "type": "text", "id": "titulo", "label": "Título", "default": "Tarjeta regalo" },
    { "type": "textarea", "id": "texto", "label": "Texto", "default": "Tú eliges el importe y ella elige lo que más le guste, en su talla y en su color." }
  ],
  "blocks": [
    { "type": "buy_buttons", "name": "Botón de compra", "limit": 1, "settings": [
      { "type": "checkbox", "id": "show_dynamic_checkout", "label": "Pago rápido", "default": false },
      { "type": "checkbox", "id": "show_gift_card_recipient", "label": "Enviar a otra persona", "default": true }
    ] }
  ]
}
{% endschema %}
IOFIN
cat > templates/product.tarjeta.json <<'IOFIN'
{
  "sections": {
    "ficha": {
      "type": "io-tarjeta-ficha",
      "blocks": { "comprar": { "type": "buy_buttons", "settings": { "show_dynamic_checkout": false, "show_gift_card_recipient": true } } },
      "block_order": ["comprar"],
      "settings": { "titulo": "Tarjeta regalo", "texto": "Tú eliges el importe y ella elige lo que más le guste, en su talla y en su color." }
    }
  },
  "order": ["ficha"]
}
IOFIN
sed -i 's/else prendas += it\.quantity;/else if (!it.gift_card) prendas += it.quantity;/' snippets/io-regalo-js.liquid
grep -c 'it.gift_card' snippets/io-regalo-js.liquid
awk '{print} /assign n = n \| minus: it.quantity/ && !d {getline; print; print "    if it.product.gift_card?"; print "      assign n = n | minus: it.quantity"; print "    endif"; d=1}' snippets/io-cesta-barra.liquid > /tmp/b && cat /tmp/b > snippets/io-cesta-barra.liquid
head -12 snippets/io-cesta-barra.liquid
awk '{print} /for item in cart.items reversed/ && !d {print "    {%- if item.product.gift_card? -%}{%- continue -%}{%- endif -%}"; d=1}' snippets/io-cesta-look.liquid > /tmp/l && cat /tmp/l > snippets/io-cesta-look.liquid
grep -n "gift_card" snippets/io-cesta-look.liquid
for f in snippets/cart-drawer.liquid sections/main-cart-items.liquid; do
awk '/\{%-? if io_img -?%\}/ && !d {en=1} {if(en && /\{%-? endif -?%\}/){match($0,/^ */); s=substr($0,1,RLENGTH); print s "{% elsif item.product.gift_card? %}"; print s "  {{ \"io-tarjetas.css\" | asset_url | stylesheet_tag }}{% render \"io-tarjeta\", precio: item.original_price, forma: \"mini\" %}"; en=0; d=1} print}' $f > /tmp/c && cat /tmp/c > $f
grep -n "gift_card?" -B3 -A3 $f
done
T=templates/index.json
L=$(grep -n '\*/' $T | head -1 | cut -d: -f1)
head -n $L $T > /tmp/cab
tail -n +$((L+1)) $T | jq '.sections.tarjetas_regalo={"type":"io-tarjetas-regalo","settings":{"titulo":"¿No sabes su talla? Regálale una tarjeta","texto":"Tú eliges el importe y ella elige lo que más le guste. Le llega por correo electrónico, con un mensaje tuyo.","boton":"Elegir mi tarjeta"}} | (.order|index("featured_collection")) as $i | .order = (.order[0:$i+1] + ["tarjetas_regalo"] + .order[$i+1:])' > /tmp/cuerpo
cat /tmp/cab /tmp/cuerpo > $T
tail -n +$((L+1)) $T | jq -c '.order'
head -3 $T
cat snippets/io-fija-movil.liquid | head -40