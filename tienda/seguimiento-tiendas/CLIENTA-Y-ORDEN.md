# Clienta principal y orden de la tienda (27/12/2026)

- **Clienta principal:** mujer de 45-54 (resto: 35-64). Fuente: carritos por edad en Meta (ver METRICAS-WINNER.md).
- **Regla del usuario:** NO cambiar las imágenes de la tienda ni poner modelos mayores. A la clienta le gusta ver la prenda en una mujer más joven y pensar «qué bien le queda». Solo se ponen más a la vista los productos que encajan con esa edad.

- **También entran y compran de 25-30** (dicho por el usuario): repartir siempre alguna prenda juvenil entre las primeras.

- **Estilo de la clienta (captura del usuario, 27/12):** Alaina, Elisenda, Selena y Analía. Prendas que cubren, con caída, encaje, conjuntos y color. Buscar productos nuevos en esa línea.

## Elegidas una a una por el usuario (27/12)
- **Entran (25):** Selena, Alaina, Elisenda, Analía, Covadonga, Ondina, Mireia, Rosaura, Aspen, Nieves, Berta, Nai, Perla, Beatrice, Sara, Marinera, Ivana, Amelia, Carmina, Macarena, Sigrid, Begoña, Bárbara, Bibiana, Josefina.
- **Fuera de las primeras:** Noa (chándal negro), Azucena (corsé) y Beatriz. Siguen en la tienda.

## Orden puesto el 27/12 (tercer cambio)
- **«Lo más deseado» y «Ropa»:** las 25 en ese orden. En la portada se ven las 12 primeras. Después, con el sí del usuario, Tatiana (la del vídeo) pasó al puesto 10 y Nieves al 13. Último cambio: Sara la primera y Aspen fuera de la portada (puesto 13).
- **Vestidos:** Alaina, Ondina, Rosaura, Berta, Nai, Beatrice, Sara, Ivana, Macarena, Bibiana.

## Orden de antes (por si hay que volver)
- **Lo más deseado:** Mariane, Tatiana, Samira, Linda, Sila, Elise, Alejandra, Triana (no estaban Covadonga, Mireia, Aspen, Nai, Marinera, Perla ni Judith).
- **Vestidos:** Ondina, Rosaura, Alaina, Macarena, Ivana, Candela, Rozalia, Judith, Mariane, Erea, Sara, Ani.
- **Ropa:** Ondina, Covadonga, Rosaura, Carmina, Alaina, Elisenda, Selena, Analía, Aspen, Sigrid, Judith, Mariane, Nieves, Perla, Mireia, Ivana, Macarena.

## Ficha de producto en móvil (27/12/2026, pedido del usuario)
- **Regla del usuario: el producto se tiene que ver ENTERO.** Foto sin recortar, 34rem de alto (cada una con su ancho) y menos huecos arriba, para que el precio se vea nada más entrar desde el anuncio.
- Antes la foto era 4:5 y el precio empezaba por debajo de lo visible. Está al final de `assets/io-2027.css` del tema publicado.
- Descartados 1:1 y 5:4 recortados: cortan los vestidos.
- Correo «Año nuevo, armario nuevo» programado para el 28/12 a las 11:00; el del pijama de ese día, anulado.
- Se ven TODAS las fotos de todos los colores desde el principio («hide_variants» en false en `templates/product.json`); al tocar un color, su foto pasa a la primera. Afectaba a 408 productos. Sin foto propia: Jamila «Rosa»; misma foto: Henar pijama «Rosa suave» y «Gris perla».
- **Productos con más de 20 fotos (110):** pedido del usuario, «solo unas cuantas de cada color, buena variedad y las mejores». Se enseñan 3-5 por color (4.020 fotos → 1.725), sin borrar ninguna. Primero las del color elegido. Lista en el snippet `io-fotos-elegidas` del tema y en `tienda/fotos-ficha/`. Para que un producto vuelva a enseñarlas todas, borrar su línea del snippet.
- Ojo: el vestido con dirección «malena-vestido-largo-de-chifon-azul-marino» se llama **Zaida**.
