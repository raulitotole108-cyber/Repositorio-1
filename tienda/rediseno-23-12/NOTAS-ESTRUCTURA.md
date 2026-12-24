# Estructura nueva (23/12), tomando como referencia Boii Life

- Menú nuevo `menu-fotos` (gid://shopify/Menu/342024159609). El anterior, `main-menu`, sigue intacto: para volver atrás, ponerlo en `sections/header-group.json`.
- Colecciones nuevas: botas, tacones, sandalias, zapatos-planos, joyas, estolas.
- Secciones nuevas del tema: io-circulos (incluye las dos fotos grandes), io-pestanas, io-marca, io-historia. Snippets: io-menu-movil, io-menu-fotos, io-producto-carrusel, io-ficha-texto.
- OJO: `snippets/io-tarjeta.liquid` es el dibujo de la tarjeta regalo; no reutilizar ese nombre.
- PUBLICADO el 23/12. La página «Sobre nosotros» ya usa la plantilla `historia`.
- La portada tiene 25 secciones, el máximo de Shopify: para añadir otra hay que borrar una apagada.
- Las líneas de oferta (2/3/4 prendas) se apagan solas el 31/12 a las 24:00.
- Revisados 400 productos: 58 fichas (faldas, pantalones, abrigos) con descripción pobre. Pendiente de permiso para reescribirlas.

## Segunda tanda (23/12, commit del tema 3921f18e)
- Paleta del logo: negro #1C1A17, oro #9A7741, oro oscuro #7A5A2C, oro claro #E2C48E, crema #F6F1EA (bloque «Paleta del logo» al final de `assets/ines-olmedo.css`).
- `snippets/io-foto-de-color.liquid`: foto de cada color aunque solo una talla la tenga asignada. Se asignó una foto por color a 42 productos. Jamila «Rosa» no tiene foto.
- `snippets/io-look.liquid`: «Look completo», 6 parecidos (colección más concreta; primero mismo tipo y más etiquetas en común). Un producto que solo esté en colecciones generales no lo muestra.
- `sections/io-ficha-visual.liquid`: tocar un color de abajo lo elige y sube a «Añadir al carrito».
- «Elegido para ti»: productos elegidos a mano en cada pestaña (ajuste `elegidos`).
- **PUBLICADO el 23/12 (segunda tanda, commit del tema efea5f78).**
- **PUBLICADO el 23/12 por la noche (commits cdcd9644 y 17c333ca):** reloj en la cesta vacía (`io-cesta-reloj-js`), precios y «Casi agotado» en rojo #b3202a, «Pago 100 % seguro», selector de cantidad visible, etiqueta de descuento y barra fija por debajo del menú del móvil, ofertas en una sola tarjeta (`.io-ofx` en `io-ficha-texto`). La cesta vacía decía «Lo más vendido» pero enseñaba Novedades: ahora dice «Novedades».
- **Descripciones (24/12):** reescritas y publicadas las 207 más cortas, comprobadas 207/207 en la tienda. Textos y copia de las antiguas en `tienda/descripciones-24-12/` (`nuevas.json`, `copia-antes.json`). Quedan unas 260 de calzado con texto de plantilla. Títulos que no cuadran con la foto: Renata, Romina, Daniela, Elsa, Erika, Estefanía.
- **PUBLICADO el 24/12 (commit 3fc7397b):** en la ficha, «Elige tu color» de abajo y «Un look para cada momento» apagados a petición del usuario. Se encienden con dos casillas en el editor, sección «Ficha visual» (`ver_colores`, `ver_looks`).
