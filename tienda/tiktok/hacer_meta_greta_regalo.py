"""38 · Creativos de Meta Ads de Greta con enfoque REGALO (campaña de Navidad y Reyes, 09/12).
Regla de la usuaria: el texto NUNCA tapa el vídeo ni las fotos; va en franjas y columnas crema aparte.
Precio actualizado (lista de precios de España al -5 %): 47,49 €; con el código NAVIDAD10 (-10 %, hasta el 31/12):
42,74 €. Sin precio tachado inventado: lo único tachado es el precio de hoy frente al precio con el código.
Vídeo 1: prendas/greta/video-1.mp4. Vídeo 2 (el de la sala blanca, grabado por la usuaria): prendas/greta/video-2.mp4,
se genera con VIDEO=prendas/greta/video-2.mp4 NOMBRE=39-greta-regalo-v2 Y916=560 SOLO_VIDEO=1.
Salidas:
- 38-greta-regalo-video-4x5-{voz,musica}.mp4  vídeo a la izquierda, texto en la columna crema.
- 38-greta-regalo-video-9x16-{voz,musica}.mp4 franja de texto arriba (debajo de la zona del perfil) y vídeo debajo.
- 38-greta-regalo-3-fotos-{4x5,9x16}.jpg       las 3 fotos del proveedor con el texto en franjas aparte.
Uso: python3 hacer_meta_greta_regalo.py"""
import os
import subprocess
from PIL import Image, ImageDraw
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT
from hacer_meta_ivana import W, H, FPS, VW, PX0, PW, CREMA, TINTA, GRANATE, GRIS, LOGO, bloque, pastilla
from hacer_meta_greta import collage, logo, centrado

ORIGEN = str(SALIDA / os.environ.get("VIDEO", "prendas/greta/video-1.mp4"))
NOMBRE = os.environ.get("NOMBRE", "38-greta-regalo")
Y916 = int(os.environ.get("Y916", "110"))      # desde dónde se recorta el vídeo en el 9:16
SOLO_VIDEO = os.environ.get("SOLO_VIDEO") == "1"
ROJO = (200, 16, 46)
VX, VC = 55, 650
ESCALA = "scale={w}:{h}:flags=lanczos,unsharp=5:5:0.6:5:5:0.0"
PRECIO, CODIGO, AHORRO = "47,49 €", "42,74 €", "4,75 €"


def mezcla(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


def tachado(d, x, y, s, f, color, raya):
    d.text((x, y), s, font=f, fill=color)
    bb = f.getbbox(s); ym = y + (bb[1] + bb[3]) / 2
    d.line((x - 4, ym, x + d.textlength(s, font=f) + 4, ym), fill=raya, width=4)


def columna(t, dur):
    base = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(base)
    base.paste(LOGO, (PX0 + 45, 48), LOGO)
    d.line((PX0 + 60, 48 + LOGO.height + 26, W - 60, 48 + LOGO.height + 26), fill=(214, 204, 190), width=2)
    corte = 2.8
    y = 175
    if t < corte:                                   # gancho: el problema de regalar
        a = 1.0 if t < corte - 0.3 else 1 - (t - corte + 0.3) / 0.3
        y = bloque(d, y + 20, "¿No sabes qué regalarle?", fuente(F_BLACK, 56), TINTA, a)
        bloque(d, y + 24, "Esta Navidad, acierta.", fuente(F_CORM_IT, 46), GRANATE, a)
    else:                                           # la prenda como regalo
        a = ease((t - corte) / 0.4)
        y = bloque(d, y, "El regalo que sí", fuente(F_CORM_IT, 40), GRANATE, a)
        y = bloque(d, y, "se va a poner", fuente(F_CORM_IT, 40), GRANATE, a)
        y = bloque(d, y + 6, "GRETA", fuente(F_ITALIANA, 88), TINTA, a)
        y += 14
        for i, txt in enumerate(["Corsé efecto piel", "Negro, marrón y burdeos", "Tallas S a L"]):
            ai = ease((t - corte - 0.3 - 0.22 * i) / 0.35)
            if ai > 0:
                f = fuente(F_MED, 31)
                w = d.textlength(txt, font=f)
                x = PX0 + (PW - w - 26) / 2
                d.ellipse((x, y + 14, x + 12, y + 26), fill=mezcla(CREMA, GRANATE, ai))
                d.text((x + 26, y), txt, font=f, fill=mezcla(CREMA, TINTA, ai))
            y += 46
    # precio real con el código, visible desde el segundo 0,5
    a = ease((t - 0.5) / 0.4)
    y = pastilla(d, 640, "NAVIDAD Y REYES", fuente(F_BLACK, 26), GRANATE, (255, 255, 255), a)
    y = bloque(d, y + 12, CODIGO, fuente(F_BLACK, 88), ROJO, a)
    if a > 0:
        f = fuente(F_BOLD, 32); s = "hoy " + PRECIO
        w = d.textlength(s, font=f); x = PX0 + (PW - w) / 2
        d.text((x, y + 2), "hoy ", font=f, fill=mezcla(CREMA, GRIS, a))
        tachado(d, x + d.textlength("hoy ", font=f), y + 2, PRECIO, f, mezcla(CREMA, GRIS, a), mezcla(CREMA, ROJO, a))
    y = bloque(d, y + 50, "con el código", fuente(F_BOLD, 25), TINTA, a)
    y = bloque(d, y + 2, "NAVIDAD10", fuente(F_BLACK, 32), ROJO, a)
    bloque(d, y + 2, "hasta el 31/12", fuente(F_MED, 24), GRIS, a)
    # lo que quita el miedo a regalar ropa, y la llamada a la acción
    t3 = dur * 0.5
    for i, txt in enumerate(["Envío gratis", "30 días para cambiar la talla"]):
        bloque(d, 1040 + i * 44, txt, fuente(F_BOLD, 29), TINTA, ease((t - t3 - 0.2 * i) / 0.35))
    b = ease((t - t3 - 0.6) / 0.4)
    if b > 0:
        f = fuente(F_BLACK, 36); s = "REGALAR AHORA"
        w = d.textlength(s, font=f)
        fo = mezcla(CREMA, ROJO, b)
        d.rounded_rectangle((PX0 + 30, 1166, W - 30, 1254), radius=43, fill=fo)
        d.text((PX0 + (PW - w) / 2, 1189), s, font=f, fill=mezcla(fo, (255, 255, 255), b))
        bloque(d, 1268, "inesolmedo.com", fuente(F_MED, 28), GRIS, b)
    return base.crop((PX0, 0, W, H))


def cabecera_9x16(alto):
    """Franja crema de arriba para el 9:16 (vídeo e imagen). Lo importante empieza en y=280 (debajo del perfil)."""
    im = Image.new("RGB", (1080, alto), CREMA)
    d = ImageDraw.Draw(im)
    lg = logo(330)
    im.paste(lg, ((1080 - lg.width) // 2, 150), lg)
    f = fuente(F_BLACK, 24); s = "REGALOS DE NAVIDAD Y REYES"
    w = d.textlength(s, font=f) + 36
    d.rounded_rectangle(((1080 - w) / 2, 282, (1080 + w) / 2, 322), radius=20, fill=GRANATE)
    centrado(d, 290, s, f, (255, 255, 255))
    centrado(d, 338, "¿No sabes qué regalarle?", fuente(F_BLACK, 64), TINTA)
    centrado(d, 418, "Greta, el corsé que sí se va a poner", fuente(F_CORM_IT, 44), GRANATE)
    # precio: hoy 47,49 € (tachado) · 42,74 € con NAVIDAD10
    fg, fp, fc = fuente(F_BOLD, 30), fuente(F_BLACK, 54), fuente(F_BOLD, 27)
    a, b, c = "hoy " + PRECIO, CODIGO, "con NAVIDAD10 · envío gratis"
    wa, wb, wc = d.textlength(a + " ", font=fg), d.textlength(b, font=fp), d.textlength(c, font=fc)
    x = (1080 - (wa + 22 + wb + 22 + wc)) / 2
    d.text((x, 490), "hoy", font=fg, fill=GRIS)
    tachado(d, x + d.textlength("hoy  ", font=fg), 490, PRECIO, fg, GRIS, ROJO)
    d.text((x + wa + 22, 476), b, font=fp, fill=ROJO)
    d.text((x + wa + 22 + wb + 22, 492), c, font=fc, fill=TINTA)
    return im


def duracion(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def audio(musica, idx):
    if musica:
        return ["-i", musica], ["-map", f"{idx}:a"]
    return [], ["-map", "0:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]


def hacer_4x5(dur, musica, sufijo):
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", ORIGEN, "-vf",
                            f"fps={FPS},{ESCALA.format(w=VW, h=-2)},crop={VC}:{H}:{VX}:0",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{NOMBRE}-video-4x5-{sufijo}.mp4"
    entrada_a, mapa_a = (["-i", musica], ["-map", "1:a"]) if musica else (["-i", ORIGEN], ["-map", "1:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"])
    escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", *entrada_a, "-map", "0:v", *mapa_a,
                                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)],
                               stdin=subprocess.PIPE)
    tam = VC * H * 3; n = 0
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        t = n / FPS
        fr = Image.new("RGB", (W, H), CREMA)
        fr.paste(Image.frombytes("RGB", (VC, H), buf), (0, 0))
        fr.paste(columna(t, dur), (PX0, 0))
        if n == int(dur * 0.8 * FPS):
            fr.save(SALIDA / f"{NOMBRE}-video-4x5-portada.jpg", quality=92)
        escribe.stdin.write(fr.tobytes())
        n += 1
    escribe.stdin.close(); escribe.wait(); lee.wait()
    print(out.name, f"{n / FPS:.1f} s")


def hacer_9x16(musica, sufijo):
    """Franja de texto arriba (0-570) y el vídeo entero de ancho debajo, recortado a 4:5 sin tapar nada."""
    cab = SALIDA / f".{NOMBRE}-cab.png"
    cabecera_9x16(570).save(cab)
    out = SALIDA / f"{NOMBRE}-video-9x16-{sufijo}.mp4"
    entrada_a, mapa_a = audio(musica, 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ORIGEN, "-loop", "1", "-framerate", str(FPS), "-i", str(cab), *entrada_a,
                    "-filter_complex",
                    f"[0:v]fps={FPS},{ESCALA.format(w=1080, h=1920)},crop=1080:1350:0:{Y916},setsar=1[v0];"
                    f"[1:v][v0]vstack=inputs=2:shortest=1,format=yuv420p[v]",
                    "-map", "[v]", *mapa_a, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    cab.unlink()
    print(out.name)


def imagen_4x5():
    W4, H4 = 1080, 1350
    im = Image.new("RGB", (W4, H4), CREMA)
    d = ImageDraw.Draw(im)
    lg = logo(260)
    im.paste(lg, (48, (120 - lg.height) // 2 + 4), lg)
    f = fuente(F_CORM_IT, 40); s = "¿No sabes qué regalarle?"
    d.text((W4 - 48 - d.textlength(s, font=f), 36), s, font=f, fill=GRANATE)
    collage(im, 120, 1170, 664)
    d.text((48, 1186), "GRETA", font=fuente(F_ITALIANA, 70), fill=TINTA)
    d.text((50, 1266), "El regalo que sí se va a poner", font=fuente(F_CORM_IT, 34), fill=GRANATE)
    d.text((50, 1306), "Envío gratis · 30 días para cambiar la talla", font=fuente(F_BOLD, 22), fill=GRIS)
    fp = fuente(F_BLACK, 66)
    d.text((W4 - 48 - d.textlength(CODIGO, font=fp), 1180), CODIGO, font=fp, fill=ROJO)
    fg = fuente(F_BOLD, 26); s = "hoy " + PRECIO
    x = W4 - 48 - d.textlength(s, font=fg)
    d.text((x, 1262), "hoy ", font=fg, fill=GRIS)
    tachado(d, x + d.textlength("hoy ", font=fg), 1262, PRECIO, fg, GRIS, ROJO)
    f = fuente(F_BOLD, 22); s = "con NAVIDAD10 · hasta el 31/12"
    d.text((W4 - 48 - d.textlength(s, font=f), 1306), s, font=f, fill=TINTA)
    out = SALIDA / f"{NOMBRE}-3-fotos-4x5.jpg"
    im.save(out, quality=94)
    print(out.name)


def imagen_9x16():
    im = Image.new("RGB", (1080, 1920), CREMA)
    im.paste(cabecera_9x16(570), (0, 0))
    collage(im, 580, 1920, 664)
    out = SALIDA / f"{NOMBRE}-3-fotos-9x16.jpg"
    im.save(out, quality=94)
    print(out.name)


if __name__ == "__main__":
    import musica as m
    if not SOLO_VIDEO:
        imagen_4x5()
        imagen_9x16()
    dur = duracion(ORIGEN)
    wav = str(SALIDA / f"musica-{NOMBRE}.wav")
    m.guardar(m.crear(dur), wav)
    for mus, suf in ((None, "voz"), (wav, "musica")):
        hacer_9x16(mus, suf)
        hacer_4x5(dur, mus, suf)
