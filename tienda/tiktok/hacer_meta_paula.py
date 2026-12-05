"""23 y 24 · Anuncios de Meta de Paula · Conjunto de punto (chocolate y gris claro) con los vídeos de la usuaria.
- 4:5 (1080x1350) para el feed: vídeo entero a la izquierda SIN NADA ENCIMA y textos en la columna crema.
- 9:16 (1080x1920) para Reels e Historias: vídeo limpio con solo el logo arriba (en Reels el tercio de abajo lo
  tapan el texto y el botón de Meta; el texto de venta va en el anuncio).
Datos reales de la ficha: sudadera corta con cremallera y capucha + pantalón acampanado de tiro alto, punto acanalado
elástico, suave y que no pica, estiliza sin apretar; 74,90 € (antes 141,80 €); 4 colores; tallas XS a XL; envío
gratis (el pedido supera 55 €) y 30 días. Sin Black Friday: estos anuncios siguen después del 6/12.
Uso: python3 hacer_meta_paula.py"""
import subprocess
from PIL import Image, ImageDraw
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT, precio
from hacer_meta_ivana import (W, H, FPS, VW, PX0, PW, CREMA, TINTA, GRANATE, GRIS, LOGO, bloque, pastilla)

ORIGEN = "/root/.claude/uploads/0bc9e9eb-c9df-5054-b091-9c11860b69cf/"
VIDEOS = {
    "23-paula-chocolate": (ORIGEN + "f550fd77-VIDEO_1_REELS_STORIES_1080x1920.MP4", "chocolate",
                           "¿Otra Navidad en chándal?", "Cómoda y arreglada para las comidas en familia."),
    "24-paula-gris": (ORIGEN + "dae0cf3b-VIDEO_2_REELS_STORIES_1080x1920.MP4", "gris claro",
                      "Las fotos de Navidad no perdonan el pijama viejo.", "Mejor así: suave, no pica y estiliza."),
}
VX, VC = 55, 650

def columna(t, dur, color, g1, g2):
    base = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(base)
    base.paste(LOGO, (PX0 + 45, 48), LOGO)
    d.line((PX0 + 60, 48 + LOGO.height + 26, W - 60, 48 + LOGO.height + 26), fill=(214, 204, 190), width=2)
    corte = min(2.8, dur * 0.36)
    y = 175
    if t < corte:                                   # gancho: la emoción
        a = 1.0 if t < corte - 0.3 else 1 - (t - corte + 0.3) / 0.3
        y = bloque(d, y + 20, g1, fuente(F_BLACK, 56), TINTA, a)
        bloque(d, y + 24, g2, fuente(F_CORM_IT, 44), GRANATE, a)
    else:                                           # la prenda y sus beneficios reales
        a = ease((t - corte) / 0.4)
        y = bloque(d, y, "PAULA", fuente(F_ITALIANA, 84), TINTA, a)
        y = bloque(d, y + 2, f"conjunto de punto en {color}", fuente(F_CORM_IT, 38), GRANATE, a)
        y += 20
        for i, txt in enumerate(["Sudadera con cremallera", "Pantalón acampanado", "Punto suave que no pica"]):
            ai = ease((t - corte - 0.3 - 0.22 * i) / 0.35)
            if ai > 0:
                col = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * ai) for k in range(3))
                f = fuente(F_MED, 33)
                w = d.textlength(txt, font=f)
                x = PX0 + (PW - w - 26) / 2
                d.ellipse((x, y + 15, x + 12, y + 27), fill=col)
                d.text((x + 26, y), txt, font=f, fill=tuple(int(CREMA[k] + (TINTA[k] - CREMA[k]) * ai) for k in range(3)))
            y += 50
    # precio real, visible desde el segundo 0,5
    a = ease((t - 0.5) / 0.4)
    y = pastilla(d, 640, "EL CONJUNTO COMPLETO", fuente(F_BLACK, 30), GRANATE, (255, 255, 255), a)
    y = bloque(d, y + 14, precio(74.90), fuente(F_BLACK, 84), TINTA, a)
    s = "antes " + precio(141.80); f = fuente(F_BOLD, 34)
    if a > 0:
        col = tuple(int(CREMA[k] + (GRIS[k] - CREMA[k]) * a) for k in range(3))
        w = d.textlength(s, font=f); x = PX0 + (PW - w) / 2
        d.text((x, y + 4), s, font=f, fill=col)
        bb = f.getbbox(s); ym = y + 4 + (bb[1] + bb[3]) / 2
        d.line((x - 4, ym, x + w + 4, ym), fill=tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * a) for k in range(3)), width=4)
    bloque(d, y + 58, "En chocolate, gris, rosa y rojo", fuente(F_BOLD, 28), GRANATE, ease((t - 0.9) / 0.4))
    # garantía y llamada a la acción
    t3 = dur * 0.55
    for i, txt in enumerate(["Envío gratis", "30 días para devolverlo", "Tallas XS a XL"]):
        bloque(d, 1000 + i * 46, txt, fuente(F_BOLD, 32), TINTA, ease((t - t3 - 0.2 * i) / 0.35))
    b = ease((t - t3 - 0.7) / 0.4)
    if b > 0:
        f = fuente(F_BLACK, 38); s = "COMPRAR AHORA"
        w = d.textlength(s, font=f)
        fo = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * b) for k in range(3))
        d.rounded_rectangle((PX0 + 30, 1166, W - 30, 1254), radius=43, fill=fo)
        d.text((PX0 + (PW - w) / 2, 1188), s, font=f, fill=tuple(int(fo[k] + (255 - fo[k]) * b) for k in range(3)))
        bloque(d, 1268, "inesolmedo.com", fuente(F_MED, 28), GRIS, b)
    return base.crop((PX0, 0, W, H))

def duracion(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

def hacer_4x5(nombre, origen, musica, color, g1, g2):
    dur = duracion(origen)
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", origen, "-vf",
                            f"fps={FPS},scale={VW}:-2:flags=lanczos,crop={VC}:{H}:{VX}:0",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{nombre}-4x5.mp4"
    escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", "-i", musica, "-map", "0:v", "-map", "1:a",
                                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)],
                               stdin=subprocess.PIPE)
    tam = VC * H * 3; n = 0; portada = None
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        t = n / FPS
        fr = Image.new("RGB", (W, H), CREMA)
        fr.paste(Image.frombytes("RGB", (VC, H), buf), (0, 0))
        fr.paste(columna(t, dur, color, g1, g2), (PX0, 0))
        if n == int(dur * 0.8 * FPS):
            portada = fr.copy()
        escribe.stdin.write(fr.tobytes())
        n += 1
    escribe.stdin.close(); escribe.wait(); lee.wait()
    portada.save(SALIDA / f"{nombre}-4x5-portada.jpg", quality=92)
    print(out.name, f"{n / FPS:.1f} s")

def hacer_9x16(nombre, origen, musica):
    """Vídeo limpio con el logo en una pastilla crema arriba, dentro de la zona segura de Reels."""
    logo = Image.open(LOGO_N).convert("RGBA")
    lw = 330; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    capa = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    x0, y0 = (1080 - lw) // 2 - 30, 150
    d.rounded_rectangle((x0, y0, x0 + lw + 60, y0 + logo.height + 28), radius=(logo.height + 28) // 2, fill=(246, 241, 234, 225))
    capa.alpha_composite(logo, ((1080 - lw) // 2, y0 + 14))
    png = SALIDA / f".{nombre}-logo.png"
    capa.save(png)
    out = SALIDA / f"{nombre}-9x16.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", origen, "-i", str(png), "-i", musica,
                    "-filter_complex", "[0:v]scale=1080:1920,setsar=1[v0];[v0][1:v]overlay=0:0,format=yuv420p[v]",
                    "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    png.unlink()
    print(out.name)

if __name__ == "__main__":
    import musica
    for nombre, (origen, color, g1, g2) in VIDEOS.items():
        wav = str(SALIDA / f"musica-{nombre}.wav")
        musica.guardar(musica.crear(duracion(origen)), wav)
        hacer_4x5(nombre, origen, wav, color, g1, g2)
        hacer_9x16(nombre, origen, wav)
