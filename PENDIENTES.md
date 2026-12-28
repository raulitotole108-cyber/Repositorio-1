# Pendientes del usuario (recordárselos en cuanto vuelva a escribir)

## Tienda Ines Olmedo
- [ ] 🔔 **Pop-up del 10 % (28/12):** sale a los 30 s de entrar (`snippets/io-popup-entrada.liquid`); quitado el de añadir al carrito, que no guardó ningún correo. Falta comprobar que el correo se guarda (clientes con etiqueta `popup-entrada`). Caduca solo el 31/12 con NUEVOAÑO10: decidir código para enero.
- Portada: 25 secciones, el máximo de Shopify. Joyas ocupa el hueco de «marca» (copia en `tienda/seccion-marca-portada.json`).
- [ ] 👜 **28/12: 43 bolsos de Emmafy + blusa Lucero + sudadera Rufina, subidos y publicados.** Falta que el proveedor confirme que los sirve, coste, colores y tallas (`tienda/joyas/bolsos-emmafy-28-12.json`).
- [ ] 💍👜 **Joyas, bolsos y cinturones (27/12): 547 productos subidos y publicados** (337 joyas de Boii Life; 210 de Renley, Armiea y Roschic). Secciones nuevas: Pendientes, Collares, Anillos, Pulseras, Tobilleras, Bolsos y Cinturones. **Falta que el proveedor confirme que los sirve y a qué coste.** Fuera por parecer copia de marca de lujo: varios bolsos, Leya y Thalia.
- [ ] 🧶 **Olaia y Zaira (23/12):** jerséis de Boii Life subidos y activos a 49,99 €. Zaira no tiene medidas (la tienda de origen no las da). Falta que el proveedor confirme si los sirve, coste y tallas, y que el usuario confirme el precio.
- [ ] 🎄 **1 de enero:** cambiar los textos de Navidad y Nochevieja (hay aviso programado).
- [ ] 📈 **Boii Life:** ranking diario a las 11:34 (`tienda/seguimiento-tiendas/ranking.py`). El seguimiento de hosinvest y otras tiendas está en el Mac del usuario, no aquí.
- [ ] 👠 **Calzado (22/12): SUBIDO ENTERO.** 254 zapatos nuevos + 5 antiguos = 259 en la colección «Calzado», publicados en los 4 canales y ordenados (botas, tacones, zapatos, sandalias). **NO importar `tienda/calzado/calzado-ines-olmedo.csv`**: ya no hace falta y podría duplicar o pisar productos. Falta: (1) que el proveedor confirme si los sirve, a qué coste y en qué tallas, ANTES de anunciarlos; (2) en el pago (checkout) las tallas que no son la primera de cada color enseñan la foto principal del zapato, no la del color (en la ficha y en la cesta está resuelto en el tema); (3) los catálogos de Meta, Google y TikTok también usan esa foto principal. (4) «Jamila», color Rosa: la tienda de origen no tiene foto de ese color.
- [ ] 📸 **Pedirle las FOTOS de los productos en borrador** (las descarga él de la app de AliExpress: yo no puedo, AliExpress bloquea con captcha). Ainhoa (jersey con pelo, solo en NEGRO) y Bruna (chaqueta cervatillo). Greta (corsé halter, /products/greta) YA TIENE FOTOS: activo, 49,99 € (sin tachado: el usuario pidió 79,99 tachado; no lo puse porque nunca ha costado eso), negro/marrón/burdeos, tallas S-M-L (confirmadas por el usuario); PUBLICADO en todos los canales, en Tops y corsés, Ofertas de Navidad (añadido a mano) y el 1.º en «Lo más deseado». Con las fotos, subirlas y activar los productos. El envío es el de la tienda (gratis + 30 días).
- [ ] 🎬 **Recordar: la chaqueta Bruna (estampado cervatillo, AliExpress) tiene VÍDEO → hacer anuncio para Meta Ads.** Pedirle el vídeo (descargado de AliExpress).
- [ ] Productos en BORRADOR esperando fotos/tejido/envío: Ainhoa (jersey con pelo, negro) , Bruna (chaqueta cervatillo, ya tiene tallas).  Ver `tienda/productos-pendientes/PRODUCTOS-PARA-SUBIR.md`.
- [ ] Apuntados para subir: vestido largo con abertura (Noa, AliExpress) y pantalón acampanado de vaca.

## Canal de GTA

- [ ] Subir el Short **CÓDIGO ESCONDIDO🖼️ en unas postales de gta 6** (`salida_dinero/d15-postales/`, portada en `salida_dinero/portadas/portada-d15-postales.jpg`).
- [ ] Subir el Short **BOLSA ESCONDIDA💰 con 10.000 dólares en gta 6**, el del muelle/laboratorio de Pelican Valley (`salida_dinero/d13-muelle/`, portada `portada-d13-muelle.jpg`).
- [ ] Subir el Short **RUTA MILLONARIA💸 50.000 dólares en gta 6** (`salida_dinero/d14-ruta-50k/`, portada `portada-d14-ruta-50k.jpg`).
- [ ] Subir el Short **MAPA GRATIS🗺️ de gta 6 para imprimir** (`salida_dinero/d17-mapa-gratis/`, portada `portada-d17-mapa-gratis.jpg`).
- [ ] Subir el Short **SUPERDEPORTIVO ROBADO🏎️ cómo quedártelo en gta 6** (`salida_dinero/d18-superdeportivo/`, portada `portada-d18-superdeportivo.jpg`).
- [ ] Subir el Short **AJUSTES OCULTOS⚙️ que debes cambiar en gta 6** (`salida_dinero/d19-ajustes/`, portada `portada-d19-ajustes.jpg`).

Títulos y descripciones: en `canal/guiones_dinero.py` y en `salida_dinero/<vídeo>/descripcion.txt`.
Al subir: No listado primero, portada del último fotograma, vídeo relacionado = el largo del mapa, publicar entre la 1 y las 3.

## Regalo con el pedido (desde el 20/12/2026)
- Producto «Regalo · Pendientes esfera plateada» (`/products/estela`, 0 €, oculto) que se añade solo a la cesta con cualquier prenda.
  Bloque en la ficha: `snippets/io-regalo.liquid`; script: `snippets/io-regalo-js.liquid`.
- **Límite real: 100 pedidos.** Contar los pedidos que lleven el producto estela. Al llegar a 100: `regalo_activo = false` en los
  dos snippets y el producto estela a borrador.
- Pedirle al proveedor que enlace «Regalo · Pendientes esfera plateada» con los pendientes esfera plateada (Itziar) en su ERP.
- El descuento BXGY «Regalo: pendientes gratis» está DESACTIVADO (quitaba el -15 % a una prenda); no reactivarlo.

- [x] **Tienda: sección de bolsos y joyas** hecha el 27/12 (orden elegido en `tienda/joyas/orden-colecciones-27-12.json`; correo en `tienda/emails/joyas-27-12/`).
- [ ] Preguntar al proveedor: milímetros reales y tipo de piedra de las 23 joyas con tamaño de piedra (los mm puestos son equivalencias aproximadas).
- [ ] Correo de bolsos (Klaviyo «Bolsos 28/12», en borrador): pedido para las 18:00 del 28/12, sin programar hasta que el usuario lo confirme.
- [ ] Correo de Ofertas de Año Nuevo: el del 28/12 a las 11:00 no llegó a nadie (Klaviyo se saltó a los 13). Falta volver a mandarlo antes del 31/12.
- [ ] Decidir si se cancelan los tres correos repetidos de pijamas (29, 30 y 31/12 a las 20:30).
- [ ] Vestido Sila: el producto real es beige y con menos brillo que las fotos de la tienda. Pedido #1009 cambia a talla S (avisar a la clienta). Tallas XS y XXL quitadas el 28/12.
- [ ] Pedidos #1001 y #1002 sin entregar (30 días el 1/01) y #1007 sin movimiento; faltan facturas del proveedor de #1003, #1006, #1007, #1008 y #1009.
- [ ] 28/12: enviados correos de pago sin terminar a 7 personas (Virtudes, Rosana, Estrella, Eloi, Lorena, Angélica y Nadezhda). Falta Alina: quería el vestido Isabela (ahora Sila), que no se parece a las fotos; decidir qué se le escribe.
- [ ] Pedido #1010 (28/12): 3 blusas Covadonga 2XL (burdeos, verde y gris) + regalo, 86,39 €, sin preparar.
