"""37 · Vídeo de Meta Ads del corsé Greta (vídeo 1 de la usuaria, 360x640 y 15 s).
El 2.º vídeo que pasó NO se usa: es otro corsé (tirantes finos y cordones en el centro) y es de la tienda Je ne sais
pas (misma sala que su ficha y su frase «Made for each other»).
- 9:16 (1080x1920), para Historias y Reels: vídeo limpio, solo con el logo arriba, dentro de la zona segura.
- 4:5 (1080x1350), para el feed: el vídeo a la izquierda sin nada encima y el texto en la columna crema.
Cada formato sale con la voz original y con música propia (sin derechos de autor).
Descuento real: código NAVIDAD10 (-10 % en todo, hasta el 31/12 a las 23:59): 49,99 € → 44,99 €.
Uso: python3 hacer_meta_greta_video.py"""
import subprocess
from PIL import Image, ImageDraw
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT
from hacer_meta_ivana import W, H, FPS, VW, PX0, PW, CREMA, TINTA, GRANATE, GRIS, LOGO, bloque, pastilla

ORIGEN = str(SALIDA / "prendas/greta/video-1.mp4")
NOMBRE = "37-greta-video"
ROJO = (200, 16, 46)
VX, VC = 55, 650
ESCALA = "scale={w}:{h}:flags=lanczos,unsharp=5:5:0.6:5:5:0.0"


def mezcla(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


def columna(t, dur):
    base = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(base)
    base.paste(LOGO, (PX0 + 45, 48), LOGO)
    d.line((PX0 + 60, 48 + LOGO.height + 26, W - 60, 48 + LOGO.height + 26), fill=(214, 204, 190), width=2)
    corte = 2.8
    y = 175
    if t < corte:                                   # gancho: el dolor
        a = 1.0 if t < corte - 0.3 else 1 - (t - corte + 0.3) / 0.3
        y = bloque(d, y + 20, "¿Nochevieja y nada que ponerte?", fuente(F_BLACK, 54), TINTA, a)
        bloque(d, y + 24, "Este corsé lo arregla.", fuente(F_CORM_IT, 46), GRANATE, a)
    else:                                           # la prenda y lo que dice la ficha
        a = ease((t - corte) / 0.4)
        y = bloque(d, y, "GRETA", fuente(F_ITALIANA, 88), TINTA, a)
        y = bloque(d, y + 2, "corsé efecto piel", fuente(F_CORM_IT, 40), GRANATE, a)
        y += 20
        for i, txt in enumerate(["Cuello halter", "Cordones laterales", "Negro, marrón y burdeos"]):
            ai = ease((t - corte - 0.3 - 0.22 * i) / 0.35)
            if ai > 0:
                f = fuente(F_MED, 32)
                w = d.textlength(txt, font=f)
                x = PX0 + (PW - w - 26) / 2
                d.ellipse((x, y + 14, x + 12, y + 26), fill=mezcla(CREMA, GRANATE, ai))
                d.text((x + 26, y), txt, font=f, fill=mezcla(CREMA, TINTA, ai))
            y += 48
    # precio real con el código, visible desde el segundo 0,5
    a = ease((t - 0.5) / 0.4)
    y = pastilla(d, 630, "SOLO HASTA EL 31/12", fuente(F_BLACK, 30), ROJO, (255, 255, 255), a)
    y = bloque(d, y + 12, "44,99 €", fuente(F_BLACK, 88), ROJO, a)
    if a > 0:
        s = "antes 49,99 €"; f = fuente(F_BOLD, 34)
        w = d.textlength(s, font=f); x = PX0 + (PW - w) / 2
        d.text((x, y + 2), s, font=f, fill=mezcla(CREMA, GRIS, a))
        bb = f.getbbox(s); ym = y + 2 + (bb[1] + bb[3]) / 2
        d.line((x + d.textlength("antes ", font=f) - 4, ym, x + w + 4, ym), fill=mezcla(CREMA, ROJO, a), width=4)
    y = bloque(d, y + 52, "Ahorras 5,00 € con el código", fuente(F_BOLD, 25), TINTA, a)
    bloque(d, y + 2, "NAVIDAD10", fuente(F_BLACK, 30), ROJO, a)
    # garantía y llamada a la acción
    t3 = dur * 0.55
    for i, txt in enumerate(["Envío gratis", "30 días para devolverlo", "Tallas S a L"]):
        bloque(d, 1012 + i * 44, txt, fuente(F_BOLD, 30), TINTA, ease((t - t3 - 0.2 * i) / 0.35))
    b = ease((t - t3 - 0.7) / 0.4)
    if b > 0:
        f = fuente(F_BLACK, 38); s = "COMPRAR AHORA"
        w = d.textlength(s, font=f)
        fo = mezcla(CREMA, ROJO, b)
        d.rounded_rectangle((PX0 + 30, 1166, W - 30, 1254), radius=43, fill=fo)
        d.text((PX0 + (PW - w) / 2, 1188), s, font=f, fill=mezcla(fo, (255, 255, 255), b))
        bloque(d, 1268, "inesolmedo.com", fuente(F_MED, 28), GRIS, b)
    return base.crop((PX0, 0, W, H))


def duracion(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def hacer_4x5(dur, musica, sufijo):
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", ORIGEN, "-vf",
                            f"fps={FPS},{ESCALA.format(w=VW, h=-2)},crop={VC}:{H}:{VX}:0",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{NOMBRE}-4x5-{sufijo}.mp4"
    entrada_a, mapa_a = (["-i", musica], ["-map", "1:a"]) if musica else (["-i", ORIGEN], ["-map", "1:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"])
    escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", *entrada_a, "-map", "0:v", *mapa_a,
                                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)],
                               stdin=subprocess.PIPE)
    tam = VC * H * 3; n = 0; portada = None
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        t = n / FPS
        fr = Image.new("RGB", (W, H), CREMA)
        fr.paste(Image.frombytes("RGB", (VC, H), buf), (0, 0))
        fr.paste(columna(t, dur), (PX0, 0))
        if n == int(dur * 0.8 * FPS):
            portada = fr.copy()
        escribe.stdin.write(fr.tobytes())
        n += 1
    escribe.stdin.close(); escribe.wait(); lee.wait()
    if portada is not None:
        portada.save(SALIDA / f"{NOMBRE}-4x5-portada.jpg", quality=92)
    print(out.name, f"{n / FPS:.1f} s")


def hacer_9x16(musica, sufijo):
    logo = Image.open(LOGO_N).convert("RGBA")
    lw = 330; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    capa = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    x0, y0 = (1080 - lw) // 2 - 30, 150
    d.rounded_rectangle((x0, y0, x0 + lw + 60, y0 + logo.height + 28), radius=(logo.height + 28) // 2, fill=(246, 241, 234, 225))
    capa.alpha_composite(logo, ((1080 - lw) // 2, y0 + 14))
    png = SALIDA / f".{NOMBRE}-logo.png"
    capa.save(png)
    out = SALIDA / f"{NOMBRE}-9x16-{sufijo}.mp4"
    entrada_a, mapa_a = (["-i", musica], ["-map", "2:a"]) if musica else ([], ["-map", "0:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ORIGEN, "-i", str(png), *entrada_a,
                    "-filter_complex", f"[0:v]fps={FPS},{ESCALA.format(w=1080, h=1920)},setsar=1[v0];[v0][1:v]overlay=0:0,format=yuv420p[v]",
                    "-map", "[v]", *mapa_a, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    png.unlink()
    print(out.name)


if __name__ == "__main__":
    import musica as m
    dur = duracion(ORIGEN)
    wav = str(SALIDA / f"musica-{NOMBRE}.wav")
    m.guardar(m.crear(dur), wav)
    for mus, suf in ((None, "voz"), (wav, "musica")):
        hacer_9x16(mus, suf)
        hacer_4x5(dur, mus, suf)
