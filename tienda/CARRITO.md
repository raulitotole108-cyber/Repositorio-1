
# Carrito nuevo (24/12/2026)

- Piezas del tema: `snippets/io-cesta-panel.liquid` (estilos), `io-cesta-logo.liquid`, `io-cesta-reloj.liquid`, `io-cesta-barra.liquid`.
- Logo y nombre de la tienda en lugar de «Tu carrito».
- Reloj real: termina el 31/12 a las 23:59 y se esconde solo.
- Barra de descuentos 15/20/30 %. OJO: hay que quitarla el 1 de enero, cuando acaben las ofertas.
- Prueba social: «Otras clientas ya han elegido INES OLMEDO» (hay 5 pedidos reales; no se inventan cifras).
- Botón «Continuar con el pago» en el panel y en la página del carrito.
- Móvil: panel a la derecha, de arriba abajo, 82 % de ancho (hueco a la IZQUIERDA). El usuario rechazó el panel desde abajo: «aplanchetado, se ve fatal».
- Desde el 24/12 (tarde) es una sección: `sections/cart-drawer.liquid`, «Carrito lateral» en «Editar tema». Textos, colores,
  tamaños y fin del reloj se cambian allí. NO escribir esos textos en el código: lo que ponga el usuario en el editor manda.
- La página /cart tiene aparte su «Texto del botón de pago» en la sección del pie del carrito.
- El 1 de enero: desactivar «Mostrar la barra» en esa sección.
