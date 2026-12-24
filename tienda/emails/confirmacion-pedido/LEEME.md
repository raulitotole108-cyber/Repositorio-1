# Email de confirmación de pedido (Shopify, sin apps)

No está puesto en la tienda: lo pega el usuario.

- `order-confirmation.liquid`: lo que se pega. `plantilla.txt` + `gen.py` lo generan.
- `prueba.py <carpeta>`: 12 pedidos de ejemplo. `previsualizacion.pdf/.html` y `previsualizacion-movil.png`.
- Asunto: `Gracias por tu pedido {{ order_name }} · INES OLMEDO`
- 24/12/2026: el usuario pidió quitar las reseñas del email. No volver a ponerlas aquí.
- Precios y fotos de los recomendados van fijos: si cambian en la tienda, cambiarlos en `gen.py` y regenerar.
- No excluye compras anteriores: no hay documentación oficial que garantice ese dato en este email.
- Variables contrastadas solo con resultados de búsqueda de la ayuda oficial (la página no se deja leer desde
  aquí). Sin confirmar: `requires_shipping`, `pickup_in_store?`, `target_selection`. Falta la vista previa en Shopify.
