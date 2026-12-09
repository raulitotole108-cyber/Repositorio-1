"""40-42 · Vídeos de regalo para Facebook, Instagram y TikTok (campaña de Navidad y Reyes, 09/12).
Regla de la usuaria: el texto NUNCA tapa las fotos; va en una franja crema (9:16) o en una columna (4:5).
Precios reales de hoy: precio de la ficha con la lista de precios de España al -5 % (redondeo al céntimo).
Urgencia real: el código NAVIDAD10 (-10 %) y las ofertas acaban el 31/12. Sin plazos de entrega prometidos.
- 40-regalo-greta: Greta en negro, marrón y burdeos → /products/greta
- 41-regalo-menos-30: estolas y complementos por menos de 30 € → /collections/regalos-menos-de-30
- 42-regalo-especial: vestidos de fiesta → /collections/regalos-especiales
Cada uno en 9:16 (TikTok, Reels, Historias) y 4:5 (feed), con música propia sin derechos.
Uso: python3 hacer_regalo_videos.py [40|41|42]"""
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image, ImageDraw
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT

FPS = 30
CREMA, TINTA, GRANATE, GRIS, ROJO, BLANCO = (246, 241, 234), (24, 21, 18), (123, 30, 44), (120, 112, 104), (200, 16, 46), (255, 255, 255)
P = SALIDA / "prendas"
FUNDIDO = 0.3


def pvp(base):
    """Precio que ve hoy la clienta: ficha -5 %, redondeado al céntimo, con coma."""
    v = (Decimal(base) * Decimal("0.95")).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return f"{v:.2f}".replace(".", ",") + " €"


def con_codigo(base):
    v = (Decimal(base) * Decimal("0.95")).quantize(Decimal("0.01"), ROUND_HALF_UP)
    v = (v * Decimal("0.9")).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return f"{v:.2f}".replace(".", ",") + " €"


# escena: (foto, fx, fy, duración, gancho/título, subtítulo, precio)
VIDEOS = {
    "40-regalo-greta": dict(
        escenas=[
            ("greta/greta-4.jpg", .5, .28, 1.7, "¿No sabes qué regalarle?", "Esta Navidad, acierta.", None),
            ("greta/greta-1.jpg", .5, .30, 2.1, "Regálale Greta", "el corsé efecto piel que sí se va a poner", None),
            ("greta/greta-6.jpg", .5, .40, 1.7, "En negro", "cuello halter y cordones a los lados", pvp("49.99")),
            ("greta/greta-7.jpg", .5, .40, 1.7, "En marrón", "se ajusta con los cordones", pvp("49.99")),
            ("greta/greta-9.jpg", .5, .40, 1.7, "En burdeos", "tallas S a L", pvp("49.99")),
            ("greta/greta-2.jpg", .5, .45, 1.8, "Espalda al aire", "con cremallera", None),
        ],
        final=("greta/greta-3.jpg", .5, .3, 3.0),
        cta=dict(precio=con_codigo("49.99"), antes=pvp("49.99"), linea="con el código NAVIDAD10",
                 boton="REGÁLALO AHORA")),
    "41-regalo-menos-30": dict(
        escenas=[
            ("regalo/gala.jpg", .5, .35, 1.8, "¿Amigo invisible y sin ideas?", "Regalos de menos de 30 €", None),
            ("regalo/ada.jpg", .5, .35, 1.7, "Estola Ada", "de chifón, para vestir cualquier look", pvp("20.90")),
            ("regalo/alba-tul.jpg", .5, .35, 1.7, "Estola Alba", "de tul bordado", pvp("20.90")),
            ("regalo/aurea.jpg", .62, .45, 1.7, "Pendientes Áurea", "el detalle que ilumina la cara", pvp("25.90")),
            ("regalo/julia.jpg", .6, .5, 1.7, "Brazalete Julia", "dorado y rígido", pvp("20.90")),
            ("regalo/elia.jpg", .5, .35, 1.7, "Estola Elia", "de tul bordado azul marino", pvp("20.90")),
        ],
        final=("regalo/gala.jpg", .5, .45, 3.0),
        cta=dict(precio="desde " + con_codigo("20.90"), antes=None, linea="más de 50 regalos · con NAVIDAD10",
                 boton="VER REGALOS")),
    "42-regalo-especial": dict(
        escenas=[
            ("regalo/ivana.jpg", .5, .45, 1.8, "¿Un regalo que no acabe en el cajón?", "Regálale un vestido de fiesta", None),
            ("regalo/ivana.jpg", .5, .30, 1.6, "Ivana", "vestido largo de pedrería dorado", pvp("74.90")),
            ("regalo/alejandra.jpg", .5, .35, 1.6, "Alejandra", "vestido largo de satén burdeos", pvp("89.90")),
            ("regalo/amaia.jpg", .5, .35, 1.6, "Amaia", "vestido largo de chifón", pvp("94.90")),
            ("regalo/adriana.jpg", .5, .35, 1.6, "Adriana", "vestido corto bordado", pvp("59.90")),
            ("regalo/soraya.jpg", .5, .35, 1.6, "Soraya", "conjunto de satén leopardo", pvp("85.90")),
        ],
        final=("regalo/ainara.jpg", .5, .35, 3.0),
        cta=dict(precio="-10 % extra", antes=None, linea="con el código NAVIDAD10", boton="ELEGIR SU REGALO")),
}


def encaja(ruta, fx, fy, w, h, margen=1.10):
    im = Image.open(P / ruta).convert("RGB")
    if "greta/" in ruta:
        im = im.crop((0, 0, im.width, im.height - 14))      # franja negra de las fotos del proveedor
    W, H = int(w * margen), int(h * margen)
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = min(max(round(im.width * fx - W / 2), 0), im.width - W)
    y = min(max(round(im.height * fy - H / 2), 0), im.height - H)
    return im.crop((x, y, x + W, y + H))


def zoom(base, w, h, t):
    """Zoom lento de 1,10 a 1,0 (efecto Ken Burns)."""
    z = 1.10 - 0.10 * t
    cw, ch = int(w * z), int(h * z)
    x, y = (base.width - cw) // 2, (base.height - ch) // 2
    return base.crop((x, y, x + cw, y + ch)).resize((w, h), Image.BILINEAR)


def lineas(d, txt, f, ancho):
    out, act = [], ""
    for p in txt.split():
        prueba = (act + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho:
            act = prueba
        else:
            out.append(act); act = p
    out.append(act)
    return out


def col(c, a):
    return tuple(int(CREMA[k] + (c[k] - CREMA[k]) * a) for k in range(3))


def texto(d, x0, ancho, y, txt, f, c, a, inter=1.15):
    for ln in lineas(d, txt, f, ancho):
        if a > 0:
            d.text((x0 + (ancho - d.textlength(ln, font=f)) / 2, y + (1 - a) * 10), ln, font=f, fill=col(c, a))
        y += int(f.size * inter)
    return y


def pastilla(d, x0, ancho, y, txt, f, fondo, c, a):
    if a <= 0:
        return y
    w = d.textlength(txt, font=f) + 36
    bb = f.getbbox("ÁHgy"); alto = bb[3] - bb[1] + 18
    x = x0 + (ancho - w) / 2
    d.rounded_rectangle((x, y, x + w, y + alto), radius=alto // 2, fill=col(fondo, a))
    d.text((x + 18, y + 9 - bb[1]), txt, font=f, fill=col(c, a) if c != BLANCO else tuple(int(col(fondo, a)[k] + (255 - col(fondo, a)[k]) * a) for k in range(3)))
    return y + alto


def tachado(d, x, y, s, f, c, raya):
    d.text((x, y), s, font=f, fill=c)
    bb = f.getbbox(s); ym = y + (bb[1] + bb[3]) / 2
    d.line((x - 3, ym, x + d.textlength(s, font=f) + 3, ym), fill=raya, width=3)


LOGO = Image.open(LOGO_N).convert("RGBA")


def logo(w):
    return LOGO.resize((w, int(LOGO.height * w / LOGO.width)), Image.LANCZOS)


def panel(d, im, x0, ancho, alto_util, y0, esc, t_esc, cta, t_total, dur_total, es_final, compacto):
    """Texto de la escena o de la llamada final dentro de una zona crema."""
    a = ease(t_esc / 0.35)
    k = 0.84 if compacto else 1.0
    y = y0
    y = pastilla(d, x0, ancho, y, "REGALOS DE NAVIDAD Y REYES", fuente(F_BLACK, int(24 * k)), GRANATE, BLANCO, 1.0) + int(22 * k)
    if not es_final:
        _, _, _, _, tit, sub, precio = esc
        gancho = tit.startswith("¿")
        y = texto(d, x0, ancho, y, tit, fuente(F_BLACK if gancho else F_ITALIANA, int((62 if gancho else 84) * k)), TINTA, a) + 6
        y = texto(d, x0, ancho, y, sub, fuente(F_CORM_IT, int(42 * k)), GRANATE, ease((t_esc - 0.15) / 0.35)) + 8
        if precio:
            texto(d, x0, ancho, y, precio, fuente(F_BLACK, int(58 * k)), ROJO, ease((t_esc - 0.3) / 0.35))
    else:
        y = texto(d, x0, ancho, y, cta["precio"], fuente(F_BLACK, int(70 * k)), ROJO, a) + 2
        if cta["antes"]:
            f = fuente(F_BOLD, int(30 * k)); s = "hoy " + cta["antes"]
            w = d.textlength(s, font=f); x = x0 + (ancho - w) / 2
            d.text((x, y), "hoy ", font=f, fill=col(GRIS, a))
            tachado(d, x + d.textlength("hoy ", font=f), y, cta["antes"], f, col(GRIS, a), col(ROJO, a))
            y += int(42 * k)
        y = texto(d, x0, ancho, y, cta["linea"], fuente(F_BOLD, int(30 * k)), TINTA, a) + 2
        y = texto(d, x0, ancho, y, "Solo hasta el 31/12", fuente(F_BLACK, int(32 * k)), ROJO, ease((t_esc - 0.2) / 0.35)) + 4
        y = texto(d, x0, ancho, y, "Envío gratis · 30 días para cambiar la talla", fuente(F_MED, int(27 * k)), GRIS,
                  ease((t_esc - 0.35) / 0.35)) + 14
        b = ease((t_esc - 0.6) / 0.4)
        if b > 0:
            f = fuente(F_BLACK, int(36 * k)); s = cta["boton"]
            w = d.textlength(s, font=f) + 80; x = x0 + (ancho - w) / 2; h = int(80 * k)
            d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=col(ROJO, b))
            d.text((x + 40, y + (h - f.size) / 2 - 4), s, font=f, fill=tuple(int(col(ROJO, b)[q] + (255 - col(ROJO, b)[q]) * b) for q in range(3)))
            texto(d, x0, ancho, y + h + 8, "inesolmedo.com", fuente(F_MED, int(26 * k)), GRIS, b)


def render(nombre, formato):
    v = VIDEOS[nombre]
    escenas = v["escenas"] + [(*v["final"], None, None, None)]
    dur = sum(e[3] for e in escenas)
    if formato == "9x16":
        W, H, fw, fh, fx0, fy0 = 1080, 1920, 1080, 1240, 0, 680
        lg_w, lg_y = 300, 150
        zona = (0, 1080, 282)                        # x0, ancho, y de inicio del texto (debajo del perfil)
    else:
        W, H, fw, fh, fx0, fy0 = 1080, 1350, 640, 1350, 0, 0
        lg_w, lg_y = 330, 48
        zona = (650, 420, 200)
    bases = [encaja(e[0], e[1], e[2], fw, fh) for e in escenas]
    lg = logo(lg_w)
    out = SALIDA / f"{nombre}-{formato}.mp4"
    import musica as m
    wav = SALIDA / f".{nombre}.wav"
    m.guardar(m.crear(dur), str(wav))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                           "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n_total = int(dur * FPS)
    inicio = [sum(e[3] for e in escenas[:i]) for i in range(len(escenas))]
    for n in range(n_total):
        t = n / FPS
        i = max(j for j in range(len(escenas)) if inicio[j] <= t)
        te = t - inicio[i]
        foto = zoom(bases[i], fw, fh, te / escenas[i][3])
        if i > 0 and te < FUNDIDO:                       # fundido con la foto anterior
            prev = zoom(bases[i - 1], fw, fh, 1.0)
            foto = Image.blend(prev, foto, te / FUNDIDO)
        fr = Image.new("RGB", (W, H), CREMA)
        fr.paste(foto, (fx0, fy0))
        d = ImageDraw.Draw(fr)
        x0, ancho, y0 = zona
        fr.paste(lg, (x0 + (ancho - lg.width) // 2, lg_y), lg)
        if formato == "4x5":
            d.line((x0 + 30, lg_y + lg.height + 22, x0 + ancho - 30, lg_y + lg.height + 22), fill=(214, 204, 190), width=2)
        final = i == len(escenas) - 1
        panel(d, fr, x0 + 18, ancho - 36, 0, y0, escenas[i], te, v["cta"], t, dur, final, formato == "4x5" or final)
        if n == int((inicio[-1] + 2.2) * FPS):
            fr.save(SALIDA / f"{nombre}-{formato}-portada.jpg", quality=92)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    wav.unlink()
    print(out.name, f"{dur:.1f} s")


if __name__ == "__main__":
    pedidos = sys.argv[1:] or ["40", "41", "42"]
    for nombre in VIDEOS:
        if nombre[:2] in pedidos:
            for formato in ("9x16", "4x5"):
                render(nombre, formato)
