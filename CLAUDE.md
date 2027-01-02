# Reglas para CADA vídeo del canal (obligatorias)

> **Al empezar cada conversación:** lee `PENDIENTES.md` y recuérdale al usuario lo que tenga pendiente antes de nada.

## Flujo obligatorio con las skills (SIEMPRE, en cada vídeo)

1. **`/yt-script`**: escribir 5 ganchos con las 21 fórmulas (`.claude/skills/yt-script/hooks.json`),
   puntuarlos con `python3 .claude/skills/yt-script/hookscore.py` y quedarse con el mejor. Guion con
   las preguntas en cadena y el bucle (reglas de abajo).
2. **`/yt-package`**: escribir 10 títulos, pasarlos por `python3 .claude/skills/yt-package/title.py`
   junto con el texto de la miniatura o la cabecera (3 palabras como máximo y sin repetir el título),
   y quedarse con el mejor.
3. **`/yt-seo`**: descripción con las dos primeras líneas pensadas para la búsqueda y las 3 búsquedas que
   el vídeo debería ganar (para TikTok, la descripción para pegar y sus hashtags).
4. **`/yt-shorts`**: para cada Short, texto en pantalla en los 2 primeros segundos con palabras distintas
   a las de la locución, y punto de bucle.
5. Vídeos largos: además **`/yt-chapters`**. Semanalmente: **`/yt-plan`**; con comentarios:
   **`/yt-comment`**; con datos de YouTube Studio: **`/yt-retention`** y **`/yt-audit`**.
6. Con cada entrega, decir al usuario la nota del gancho y del título, y terminar con la pregunta de las
   skills: **¿lo subes o lo cambiamos?**


Sacadas del TikTok de referencia que pasó el usuario (@labsia_agency, «Por qué tu short se queda en
200 visitas», 194 K vistas) y de todo lo analizado en `APRENDIZAJES_TIKTOK.md`. **Antes de montar
cualquier vídeo, comprobar que cumple las 5 reglas. Si no las cumple, se reescribe el guion.**

## Por qué

No compites contra otros vídeos, compites contra un pulgar: la gente da menos de 2 segundos a cada
vídeo antes de deslizar. El algoritmo lo enseña a unos pocos y, si se quedan, se lo enseña a miles.

## Las 5 reglas

1. **Gancho en el primer segundo (1,5 s como máximo):** decir DE QUÉ VA y enseñar LO MÁS BESTIA del vídeo ya
   en el primer plano: la mejor imagen o clip, no una de relleno. La palabra de interrupción va cambiando
   («¡PARA!», «¡QUIETO!», «¡ALTO!», «¡OJO!», «¡ESPERA!», «¡NO DESLICES!», «¡MIRA ESTO!»…), y no se repite en dos
   vídeos seguidos.
2. **Preguntas en cadena:** cada frase responde a una pregunta y abre otra («…y eso no es lo peor»,
   «pero hay un detalle», «¿y sabes por qué?»). Es como una canción que se corta antes del estribillo:
   el cerebro no puede dejarla así. No vale una lista plana de datos.
3. **Final que enlaza con el principio:** la última frase tiene que llevar de forma natural a la primera,
   para que el vídeo vuelva a empezar sin que se note y se vea en bucle. No hay pantalla final.
4. **Algo que den ganas de ENVIAR:** según el jefe de Instagram, compartir es lo que más lleva a
   desconocidos. La gente envía lo que la **asombra**, la **indigna** o la **asusta**. Cada vídeo
   tiene que tener al menos uno de esos tres.
5. **Petición de envío concreta al final:** «Envíaselo a ese amigo que…», con un amigo concreto y
   reconocible (el que se lo sabe todo, el que dice que no va a salir nunca…), mejor que «compártelo».

## Además (aprendido de los virales)

- Vídeos de 7 a 30 s. Los memes, de 7 a 14 s.
- Variar las imágenes: usar el material nuevo de `canal/imagenes/extra/` y los clips 4K de
  `canal/imagenes/clips/`, y no repetir los mismos planos en vídeos seguidos.
- Nada de mascotas animadas en los Shorts. Nada de clips de famosos ni de canciones con derechos: los
  sonidos de tendencia los pone el usuario en TikTok.
- Datos siempre verificados (fuentes en `FUENTES.md`). Los rumores se dicen como rumores.
- Cada vídeo se entrega con su descripción para copiar y pegar.

## Skills instaladas: YouTube Agent (11 skills, licencia MIT)

En `.claude/skills/yt-*` (de github.com/Jakeschincariol/youtube-agent-skill, revisadas: todo local,
sin red, no publican). El perfil de voz está en `.claude/youtube/voice.md`; cópialo en
`~/.claude/youtube/voice.md` al empezar una sesión nueva. Úsalas así:
- `/yt-script`: guion con 21 fórmulas de gancho y nota del gancho (`hookscore.py`). La nota está calibrada en
  inglés, así que con ganchos en español sirve para comparar entre ellos, no como nota absoluta.
- `/yt-package`: título y miniatura juntos. `/yt-seo`: descripción. `/yt-chapters`: capítulos.
- `/yt-viral`: qué funciona en el nicho, ordenado por cuántas veces supera la media de su propio canal.
- `/yt-plan`: plan semanal. `/yt-comment`: respuestas a comentarios. `/yt-retention`: lectura de la retención.
- `/yt-shorts`, `/yt-edit`, `/yt-audit`.

## Voz (medido en los virales que pasó el usuario, 17/11)

Los narradores virales hablan a **3,1–4,4 palabras/s** (media ≈ 4), con tono masculino de **125–155 Hz** y
una variación de entonación de **11–23 semitonos**. Nuestra voz neural sin ajustar iba a ~2 palabras/s:
lenta. Reglas: velocidad de +26 % a +34 %, silencios internos recortados a ≤ 0,1 s, narrador de la serie
`es-ES-AlvaroNeural` a -12 Hz y +34 % (≈ 4,4 palabras/s, 119 Hz).

## Reglas añadidas por el usuario (20/11/2026) — obligatorias

1. **Cada frase enseña lo que se dice.** Si se habla del loro, sale el loro (o su sitio en el mapa); si se habla de
   Weird Al, sale la radio. Se elige la imagen exacta del catálogo (`canal/imagenes/catalogo_clips.json` para el
   gameplay, capturas oficiales por nombre, mapa oficial `canal/imagenes/oficial_extra/Leonida_Map_Poster.jpg`). Si no
   existe imagen, se hace un gráfico (mapa con chincheta, icono, titular de prensa, contador, trofeo, pasos, teclado,
   línea de tiempo: `canal/graficos.py`). Prohibido rellenar con planos al azar.
2. **Ningún plano repetido** en el mismo vídeo ni en el vídeo anterior (el motor avisa con `canal/usados.json`).
3. **Títulos (Shorts Y vídeos largos):** las DOS primeras palabras, las más llamativas, en MAYÚSCULAS y con un emoji
   pegado; el resto de la frase en minúscula. Ejemplo: «TRUCO SECRETO🤔 para ganar dinero».
4. **Vídeos largos de YouTube:** unos 10 minutos, con el formato de análisis del canal de referencia
   (`APRENDIZAJES_GLOOBY.md`): mapa y capturas analizadas con etiquetas y lupa, capítulos, datos en tarjetas.
5. **Descripciones (Shorts Y vídeos largos):** frase corta e impactante de qué trata + palabras clave separadas por
   comas + al final EXACTAMENTE 5 hashtags: `#shorts #videoshorts` y 3 sobre la temática del vídeo (nada genérico).
   En los largos, entre la frase y las palabras clave van los capítulos (sin ellos YouTube no los muestra).
6. **Cómo se suben los Shorts** (vídeo de Edu Serrano que pasó el usuario):
   - Desde la app de YouTube o de YouTube Studio en el móvil (actualizadas), nunca desde el ordenador.
   - Primero en «Oculto/No listado», se termina de optimizar en la app y luego se publica.
   - Sonido en tendencia de la biblioteca de la app, por debajo de la voz (por eso se entrega también la versión sin música).
   - Portada: el último fotograma (0,3 s) que añade el motor con las dos palabras clave del título.
   - Vídeo relacionado: el vídeo largo del mismo tema.
   - Hora: probar entre la 1 y las 3 de la madrugada (hora de España) y comparar con las estadísticas.
   - Ocultar el número de «me gusta» hasta que pase de unos 500-1.000.

## Tienda Shopify «Ines Olmedo» — reglas obligatorias (pedidas por el usuario)

- **URL de producto solo con un nombre propio corto.** Cada producto nuevo o importado lleva como identificador de URL
  (handle) únicamente un nombre, p. ej. `inesolmedo.com/products/naiara`, nunca el título largo. Se cambia con
  `productUpdate(handle, redirectNewHandle: true)`. Nombres ya usados: alba, carmela, valeria, martina, elena, candela,
  olivia, aitana, ivana, ainhoa, bruna, greta, sara, amelia, ani, marian, cintia, noa, mireia, perla, estela, nieves, marinera, belen, amaya, mariane, samira, olaia, zaira, judith, sigrid, aspen, rozalia, elisenda, selena, alaina, analia, carmina, rosaura, ondina, ines (tarjeta regalo) (no repetir).
  Los nombres del calzado están en `tienda/calzado/orden_final.json` (tampoco se repiten).
  Los de joyas, bolsos y cinturones (27/12) están en `tienda/joyas/boii-life.json` y `tienda/joyas/bolsos-joyas-cinturones-27-12.json`,
  más azura, beltrana, coralina, covadonga, lucero y rufina (tampoco se repiten).
  Los de Amada Barcelona (29/12) están en `tienda/seguimiento-tiendas/amada-barcelona-29-12.json` (tampoco se repiten).
  De Lavechic (30/12 a 1/1): blair, kenza, tyra (tampoco se repiten).
  De Hosinvest (2/1): odalis (tampoco se repite).
  De Beiiry (2/1): dayana (tampoco se repite).
  Los de los bolsos de Emmafy (28/12) están en `tienda/joyas/bolsos-emmafy-28-12.json` (tampoco se repiten).
- Tienda: `bqb3fd-sb.myshopify.com` (inesolmedo.com). Tema publicado: «Ines Olmedo (Dawn)». Correo de contacto:
  atencionalcliente@inesolmedo.com.
- **Tiendas de referencia (regla del usuario, 24/12/2026):** apuntar SIEMPRE en `tienda/seguimiento-tiendas/TIENDAS.md` cada
  tienda que mencione o de la que pase un enlace o captura, sin que lo pida: nombre, web, fecha y qué salió de ella.
  La mejor para el usuario es **Teepor (teepor.cool)** (29/12/2026): mirarla la primera al buscar productos nuevos.
- **Móvil primero (regla del usuario, 29/12/2026):** el 98 % de las visitas entra desde el móvil. Diseñar, comprobar y enseñar
  siempre primero la versión de móvil.
- **Sin pendientes de regalo (regla del usuario, 29/12/2026):** ya no se regalan pendientes con las compras. No ofrecerlos en
  la tienda, los correos ni los creativos. Los pendientes Itziar se siguen vendiendo.
- **Plazo de envío (regla del usuario, 29/12/2026):** 7-13 días hábiles en total (1-3 de preparación + 6-10 de entrega, lo que da el proveedor). Es el
  único plazo que se escribe en la tienda, los correos y los mensajes.
- **Apps del tema (regla del usuario, 09/12/2026):** nunca desactivar las apps. Al crear, copiar o publicar un tema,
  comprobar antes en `config/settings_data.json` (bloque `current.blocks`) que siguen activas: Klaviyo, AfterSell (UTM y
  Rokt), Parcel Panel, Booster Page Speed y Shopify Inbox. No escribir nunca `config/settings_data.json` desde el
  entorno de trabajo del tema (puede tener una copia vieja sin esas apps); los cambios de ajustes se hacen en el editor.
- **Publicar siempre (regla del usuario, 31/12/2026):** los retoques de la tienda que pida se publican directamente, sin volver a
  preguntar: guardar, publicar, comprobar en el móvil y contarle qué ha cambiado.
- **Regla del semáforo en los precios (regla del usuario, 01/01/2027):** en la ficha y en el carrito, precio rebajado en ROJO, «Casi agotado» en
  NARANJA y lo que se ahorra en VERDE. El precio tachado, en gris.
- **La urgencia, siempre en NARANJA (regla del usuario, 02/01/2027):** recuadro «ACTUALIZACIÓN», «Casi agotado», relojes y avisos de pocas unidades o de fin de oferta. El rojo queda
  solo para el precio rebajado.
- **Orden de los precios (regla del usuario, 01/01/2027):** siempre tachado → precio real → porcentaje o ahorro en verde, con el símbolo € a la
  derecha. En las tarjetas, recuadro verde claro «Ahorras X €» pequeño en la esquina superior derecha de la foto (estilo Amada Barcelona).
- **Carrusel siempre (regla del usuario, 01/01/2027):** los productos de la portada («Lo más deseado» y similares) van siempre en carrusel que se
  desliza de lado, también en el móvil. Nunca en rejilla de dos columnas, aunque lo pida Odisea. La rejilla es solo para las páginas de colección.
- **Creativos para Facebook, Instagram y TikTok (regla del usuario, 29/11/2026):** la gente compra por impulso. Cada
  creativo tiene que atacar un DOLOR concreto o despertar una EMOCIÓN que empuje a comprar ya, desde el primer segundo.
  - Dolores de la clienta de Ines Olmedo: «no tengo nada que ponerme», repetir vestido en las fotos, no sentirse guapa
    en un evento, la barriga o la figura (faja, drapeados), el frío con vestido de tirantes, gastar mucho en un look de
    un solo día, no acertar con la talla, que el pedido no llegue a tiempo.
  - Emociones: sentirse la más guapa de la boda o de la cena, que te pregunten «¿de dónde es?», la ilusión de
    Navidad y Nochevieja, miedo a quedarse sin la oferta o sin su talla (urgencia real, nunca inventada), pertenecer
    al grupo de amigas.
  - Estructura: gancho con el dolor o la emoción → la prenda como solución (con su beneficio real, sacado de la ficha)
    → prueba o garantía (envío gratis, 30 días) → oferta y urgencia reales → llamada a la acción.
  - **Formatos de vídeo (lista que pasó el usuario, 29/12/2026):** variar entre ellos y no repetir siempre el mismo estilo:
    1. UGC (persona real enseñando la prenda). 2. Vídeos del dueño o la dueña. 3. Vídeos grabados con iPhone, sin producción.
    4. Green screen (persona delante de una captura, la ficha o fotos). 5. Modelando con música. 6. B-rolls con música
    (tela, caída, detalles). 7. UGC largos de 1 a 3 minutos. 8. Nativo con prelander (anuncio que parece contenido y lleva
    a una página intermedia antes de la ficha). El UGC tiene que ser de personas de verdad: no se inventan clientas ni opiniones.
  - Nunca inventar reseñas, escasez, plazos ni beneficios que no estén en la ficha.
