# Cambios de la revisión en vídeo (31/12/2026)

Publicados el 31/12/2026: el tema publicado es «Ines Olmedo · cambios 31-12» (205641679225). El anterior, «copia 25-12» (205298041209), queda guardado sin publicar.

- Ficha: € a la derecha, «Ahorras» en verde, sin contador de personas, «Casi agotado» bajo la talla, sin packs ni frase,
  pagos en una línea, envío/30 días/pago seguro bajo el precio con iconos, «Otras también compraron», opiniones más cortas,
  un solo carrusel de joyas al final, sin chat, barra de abajo solo con el botón.
- Carrito: «Ahorras» por prenda y un solo precio, sin frases ni regalo, botón con la misma forma, reloj negro desde el 7/1/2027.
- Portada: menos texto, cuenta atrás real hasta el 31/12 a las 23:59, «Para ella» en carrusel, opiniones arriba, historia corta.
- Pago: sin emojis en la frase de clientes y texto «Envío gratis a toda España · 7-13 días hábiles» (sin comprobar en vivo).
- Incluye el pop-up sin fecha (BIENVENIDA10) y la retirada del regalo.

Hecho: producto `estela` en borrador y apps activas (mismo settings_data que el tema anterior).
Pendiente del usuario: formato de moneda en Shopify para el pago y los correos.

Después (31/12), publicados: fuera el código de la ficha y la barra de arriba (solo en el pop-up), menos hueco entre la
historia e Instagram, precio tachado en cada prenda del carrito.
Publicado también: «Casi agotado» bajo el precio y las ventajas bajo las tallas, con menos espacio.

Lista de mejoras que pasó el usuario (31/12), publicada: franja con el fin real de las ofertas (se apaga sola), miniaturas en
el móvil, preguntas frecuentes en portada y ficha, «Otras también compraron» justo tras la descripción, sin zoom, garantías
con iconos y colores del precio en el carrito, portada más oscura bajo el texto. No se puso «Envío 24/48 h» (el plazo es 7-13 días).
También: precio en el carrito de ordenador, tablas de la guía de tallas en el móvil y menú/buscador listos desde el principio.

Después: franja y barra con la fecha real de fin (31/12 a las 23:59); desde el 1/1 la barra solo dice envío gratis y 30 días.
Pop-up del 10 %: a los 30 s o al ir a salir (mínimo 8 s en la web). Sin contador de 5-15 min: el código BIENVENIDA10 no caduca.
Blair: título y puntos nuevos, tejido y peso orientativo sacados de la ficha del proveedor. Faltan composición y datos de la modelo.

Segunda revisión de la app (02:59, nivel 7): carrito con «Completa el look con…» (pendientes, bolsos y collares que no estén ya en
la cesta) y «Envío gratis incluido»; quitado del código el aviso de recogida en tienda (no se ofrece) y los restos del zoom.
Pendiente de respuesta: cambiar «Tu carrito está reservado por 10:00» (Shopify no reserva las prendas). Blair tiene 4 fotos: pedir más.

Tercera revisión (03:19, nivel 8): reloj del carrito a 15:00 (lo pidió el usuario), «Entrega en 7-13 días hábiles» bajo el botón, foto de la
ficha más arriba en el móvil. El 31/12 a las 23:59 se apagan solas la barra 15/20/30 % del carrito y la banda de las colecciones:
si en enero siguen los descuentos por cantidad, hay que cambiar la fecha (1798758000) en cart-drawer.liquid e io-black-friday.liquid.

REBAJAS DE ENERO (pedidas el 31/12, «ampliamos 24 horas cada día»): descuentos automáticos 2469542658425 (−15 %), 2469542691193 (−20 %) y
2469542723961 (−30 %), del 1/1 a las 00:00 al 7/1 a las 23:59. La portada, la barra, las colecciones y el carrito cambian solos en esas fechas
(1799362800), sin cuenta atrás. Para parar antes o ampliar: cambiar el fin de los tres descuentos y esa fecha en io-hero, io-barra-roja,
io-black-friday y cart-drawer.

Cuarta revisión (03:34, nivel 9): menú nuevo «menu-corto» (8 apartados con Inicio en vez de 11). El anterior, «menu-fotos», sigue guardado y lo usan
los atajos de colección y las migas: no borrarlo. Las colecciones ya no llevan animación de entrada.

## Tarde del 31/12
- Botón flotante de chat oculto con CSS (`shopify-chat` en `io-2027.css`); la app Shopify Inbox sigue activa.
- Pie del carrito: misma estructura de siempre, solo con menos espacio entre filas (de unos 290 a 210 px). El usuario NO quiere que se quiten filas.
- Kenza la primera en Novedades, Ropa, Ideas de regalo y Lo más deseado (portada).

## Madrugada del 1/1
- «Rebajas de enero» activas (15/20/30 %) hasta el 7/1 a las 23:59; importes comprobados.
- Cabecera como antes por petición del usuario: «Rebajas finales», franja con contador hasta el 7/1 23:59 (`io-hero.liquid`) y barra negra «Terminan el 7 de enero» (`io-barra-roja.liquid`). Si se cambia la fecha: 1799362800 en io-hero, io-barra-roja, io-black-friday y cart-drawer, y los textos.
- Colección «Ofertas de fin de año» → «Rebajas» (misma URL).

## Test del carrito (empieza el 1/1/2027, a mediodía)
- Copia previa: «Ines Olmedo · copia 01-01 (antes del test)».
- Paso 1 (hecho): en el cajón, fuera la barra de −15/−20/−30 % y su mensaje; queda «Envío gratis» fija. Archivos: `snippets/io-cesta-envio.liquid` (nuevo) y `snippets/cart-drawer.liquid` línea 81. Los descuentos siguen aplicándose. Para volver: en la línea 81, `io-cesta-envio` → `io-cesta-barra`.
- Paso 2 (no antes del 2-3/1, cuando lo pida): quitar «Completa el look». Paso 3: logos de pago.
- Ficha: «Casi agotado» con el punto en la línea de la izquierda (petición del usuario, aunque Odisea diga lo contrario).
- Paso 2 (hecho el mismo 1/1, porque el usuario pidió mejorar ya el carrito): fuera «Completa el look» (`snippets/cart-drawer.liquid`, línea 490; para volver, `render "io-cesta-completa"`). Con una sola prenda, foto grande y precio en su línea.
- La barra de envío gratis pasa a aviso fijo con camión: «Tu envío es gratis · Te llega a casa en 7-13 días hábiles» (`snippets/io-cesta-envio.liquid`).
- Franja roja de las rebajas: contador en casillas blancas (`snippets/io-franja-rebajas.liquid`). «Casi agotado» en naranja.
- Carrito: los tres puntos de abajo, centrados con el botón («Pago seguro · Devolución 30 días · Envío gratis»).
- Carrito: el contador de 15 min manda (grande) y el envío gratis va debajo en una línea pequeña: «Envío gratis · Te llega en 7-13 días hábiles» (petición del usuario).

### Estado final del 1/1 (tarde), pedido por el usuario
- Carrito limpio: contador de 15 min + barra de descuentos −15/−20/−30 % debajo (ha vuelto `io-cesta-barra`), camión y «Envío gratis incluido en tu pedido» abajo, «Total», una sola frase verde («Estás ahorrando»), «Pago seguro · Devolución 30 días». Fuera: ahorro por prenda, línea «Descuentos», aviso de envío de arriba, duda de la talla.
- Ficha: «Casi agotado» se queda SIEMPRE, en naranja (el usuario no quiere que se quite). La frase de 2 prendas −15 % no sale en la ficha (`io-oferta-2` sin usar). Botón fijo con precio. Debajo del botón, camión y «Envío gratis a toda España».
- Banner de rebajas (portada y colecciones): granate y dorado con la fecha real. Pendiente: las estrellitas se cortan en móviles pequeños y en ordenador.
- Datos España 19/12-1/1: 411 visitas, 39 carritos, 21 al pago, unas 7 compras. Covadonga 75 visitas, 13 carritos, 3 compras. Kenza 25 visitas, 3 carritos, 0 compras.
- Carrito: la barra de descuentos pasa a escalones en una línea (`snippets/io-cesta-escalones.liquid`). Banner: estrellas arregladas.
- Ficha: fuera la frase de envío de debajo del botón; pagos pegados al botón.
- Carrito: el «+» abre un panel para elegir color y talla (`snippets/io-cesta-elegir.liquid`, llamado en `layout/theme.liquid:412`). Probado: otra talla/color, la misma, restar y cerrar.
- Repaso del vídeo del 31/12 con su texto: en la ficha las reseñas van antes de las preguntas (nueva sección `io-faq-ficha`); en el carrito vuelve «Ahorras X €» junto a cada prenda, en verde (regla del semáforo). Pendiente: frase «+500.000 clientes» del pago.

- 1/1 · Ficha: recuadro rojo «ACTUALIZACIÓN: Quedan muy pocas unidades…» bajo los iconos de pago (`snippets/io-aviso-pocas.liquid`). Sale en Blair y en los productos con la etiqueta `pocas-unidades`.
- 1/1 · Portada: quitada la franja roja «Rebajas de enero» con contador (`sections/io-hero.liquid`). Sigue en las páginas de categoría.
- 1/1 (tarde) · Ficha estilo Amada: ventajas en lista bajo el precio y «Casi agotado» encima del botón.
- 1/1 · Barra fija del móvil (`snippets/io-fija-movil.liquid`): al bajar sale con foto, nombre, precio, color y talla.
- 1/1 · Carrito: contador en una línea fina con la hora en dorado, papelera arriba a la derecha, descuento conseguido en verde.
- 1/1 · Tarjetas: recuadro verde «Ahorras X €» (`snippets/io-sale-badge.liquid`) y tachado → precio → porcentaje.
- 1/1 (18:30) · Puntos de Odisea: tallas en su propio desplegable, portada a dos columnas en móvil (6 prendas), «Casi agotado» alineado, contador
  rojo en el carrito y en /cart, hora inicial real en la franja de la portada. Barra negra: «Pago seguro» con candado en vez de «Terminan el 7 de enero».
- 1/1 (19:15) · Odisea nivel 9: el reloj de la franja de la portada se escribe seguido (mismo aspecto) y ya lo detecta. Contador del carrito separado del texto
  y marcado como temporizador. El carrito vacío no lleva contador a propósito.
- 1/1 (19:45) · Odisea nivel 11. Tarjetas: fuera el enlace repetido e invisible (`snippets/card-product.liquid`) para que lea las dos columnas. Falta decidir si Novedades baja a 16 prendas.
- 1/1 (20:00) · Colección «Novedades»: de 1.384 a 16 prendas (11 recientes + 5 más vendidas). Antes era automática (precio mayor que 0); ahora la lista es
  manual, así que **cada prenda nueva hay que añadirla a mano y sacar otra**. Lista anterior en `novedades-antes-01-01.json`.
- 1/1 (20:15) · «Lo más deseado» vuelve al carrusel en el móvil (regla: siempre carrusel en la portada).
- 1/1 (20:25) · Tachado, precio y porcentaje en una sola línea en todas las tarjetas; «A partir de» pasa a «Desde» para que quepa (`io-2027.css`, `locales/es.json`).
- 1/1 (20:40) · Recuadro rojo «ACTUALIZACIÓN» en todos los productos disponibles (no en la tarjeta regalo): el usuario confirma que el proveedor le ha dicho que queda poco de todo y que ya se agotaron antes. Quitar cuando reponga.
- 1/1 (20:55) · Carrito vacío: «Seguir comprando» lleva a Novedades (antes a todo el catálogo) y sus 10 prendas solo se pintan con el carrito abierto, para que Odisea lea bien la colección.
- 1/1 (21:50) · Odisea lee `/collections/all` (lo dice su «Copiar prompt»). Hecho: la foto de cada tarjeta es un enlace (`card-product.liquid`); colección nueva «Lo nuevo y lo más
  vendido» con handle `all` (720009494905), las mismas 16 prendas que Novedades; colección «Toda la tienda» (`toda-la-tienda`, 720009462137, automática) para `io-cesta-js.liquid`.
  **Al cambiar Novedades, cambiar también `all`.** Para deshacer: borrar la colección `all` y Shopify vuelve a enseñar el catálogo entero en esa dirección.
- 1/1 (22:00) · Odisea 9,1 → 9,2 (Velocidad y UX 10). La colección `all` pasa a llamarse «Selección de la temporada»: 16 prendas con foto 3:4 y precio de 44,95 a 59,95 €
  (fuera Covadonga, Beltrana, Mireia, Ivana, Macarena y Eider; dentro Lucero, Selena, Aspen, Rufina, Elisenda y Berta). Ya no es copia de Novedades: **no hace falta cambiarlas a la vez**.
- 2/1 · Ficha: nombre y precio pasan justo debajo de las fotos (antes de las estrellas) y se ven sin bajar en el móvil; la foto se ajusta al alto de la pantalla (`--io-foto`), miniaturas más
  pequeñas y precio en rojo a 2,6rem. Títulos de producto en negro en fichas, tarjetas y carrito. Archivos: `assets/io-2027.css`, `templates/product.json`.
- 2/1 · Carrito: «Envío gratis incluido en tu pedido» pasa a ser una barra verde llena con el camión al final y «¡Envío gratis conseguido!» (`snippets/io-cesta-pie.liquid`).
- 2/1 · Recuadro «ACTUALIZACIÓN» de la ficha: de rojo a naranja (#bf4f06).
- 2/1 · La urgencia, siempre en naranja: reloj del carrito y franja con cuenta atrás de las categorías (`assets/io-2027.css`). Regla en CLAUDE.md.
- 2/1 · Quitada la franja naranja «Rebajas de enero» de las categorías (`layout/theme.liquid:345`, snippet `io-franja-rebajas` conservado). El usuario está poniendo ahí la roja.
- 2/1 · El usuario ha puesto la franja roja en la cabecera (sale en todas las páginas). En la ficha va en una tira fina de una línea (37 px) y la foto cede 4rem para que se vea el precio; en la portada se oculta la segunda copia (`assets/io-2027.css`).
- 2/1 · Franja roja un poco más estrecha en portada y colecciones (antes 118 px en móvil).

## 02/01 (tarde)
- Ficha en móvil: la barra fija de abajo es siempre solo el botón «Añadir al carrito» (`snippets/io-fija-movil.liquid`).
- Producto nuevo: **Odalis** (16117894513017, `/products/odalis`), 7 colores, S a 2XL, 59,95 € (precio del usuario). Origen:
  hosinvest.com/products/womens-lace-patchwork-v-neck-long-sleeve-top-1225 (14,99 £; ref. LF10547105; «Khaki» = Marrón, «Apricot» = Beige).
  Primera en Novedades (sale Hermelinda), Ropa, Tops y Lo más deseado.

## 02/01 (noche)
- Carrito: la barra de descuentos (−15/−20/−30 %) pasa a verde #43a02f, igual que la del envío (`assets/io-2027.css`, líneas 550-554). Comprobada con 1, 2 y 4 prendas.
- Nuevo «Dayana» (16118153871737, /products/dayana), conjunto de Beiiry en gris oscuro y azul marino, S a 5XL. Creado a 49,99 € sin tachar; a las 19:09 UTC aparece a 59,95 € / 119,90 €, cambio que no hice yo (se respeta). Ocupa el sitio de Anselma en Novedades.
