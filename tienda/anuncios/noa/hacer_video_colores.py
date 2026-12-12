"""Vídeo Noa (12/12): 10 colores en cortes rápidos, 9:16, ~9 s, sin música (la música la pone la usuaria en la app)."""
from PIL import Image, ImageDraw, ImageFont
import subprocess, os, shutil
P = '../../prendas/noa/'
F = '/mnt/skills/examples/canvas-design/canvas-fonts/'
SERIF_I = F + 'InstrumentSerif-Italic.ttf'; SANS_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; SANS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
ORDEN = [('negro', 'Negro'), ('burdeos', 'Burdeos'), ('gris-claro', 'Gris claro'), ('gris-marengo', 'Gris marengo'), ('marron-moca', 'Marrón moca'),
         ('azul-marino', 'Azul marino'), ('verde-esmeralda', 'Verde esmeralda'), ('rosa-empolvado', 'Rosa empolvado'), ('azul-empolvado', 'Azul empolvado'), ('azul-klein', 'Azul klein')]
W, H = 1080, 1920
tmp = 'frames'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
def base(nombre):
    im = Image.open(P + f'noa-{nombre}-1.jpg').convert('RGB'); w, h = im.size
    s = max(W / w, H / h); im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    x = (im.width - W) // 2; return im.crop((x, 0, x + W, H))
def texto(d, y, t, font, fill, sombra=True):
    w = d.textlength(t, font=font); x = (W - w) / 2
    if sombra: d.text((x + 2, y + 3), t, font=font, fill=(0, 0, 0, 120))
    d.text((x, y), t, font=font, fill=fill)
n = 0
def guardar(im, veces):
    global n
    for _ in range(veces): im.save(f'{tmp}/{n:04d}.jpg', quality=90); n += 1
FPS = 30
for i, (s, nom) in enumerate(ORDEN):
    im = base(s).convert('RGBA'); capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    if i < 3:  # gancho en los 2 primeros segundos
        d.rounded_rectangle([90, 1240, 990, 1460], radius=36, fill=(255, 255, 255, 230))
        texto(d, 1260, 'El conjunto que te pones', ImageFont.truetype(SANS_B, 54), (28, 20, 16), sombra=False)
        texto(d, 1335, 'todo el invierno', ImageFont.truetype(SERIF_I, 92), (122, 30, 44), sombra=False)
    d.rounded_rectangle([W / 2 - 230, 1580, W / 2 + 230, 1660], radius=40, fill=(20, 18, 16, 200))
    texto(d, 1596, f'{i + 1}/10 · {nom}', ImageFont.truetype(SANS, 40), (255, 255, 255), sombra=False)
    fr = Image.alpha_composite(im, capa).convert('RGB')
    guardar(fr, int(0.75 * FPS) if i else int(1.0 * FPS))
# cierre
fin = base('burdeos').convert('RGBA'); capa = Image.new('RGBA', fin.size, (20, 10, 8, 150)); d = ImageDraw.Draw(capa)
texto(d, 640, '¿Cuál te pides', ImageFont.truetype(SERIF_I, 120), (255, 255, 255))
texto(d, 780, 'primero?', ImageFont.truetype(SERIF_I, 120), (243, 221, 164))
texto(d, 990, 'Conjunto Noa · 10 colores', ImageFont.truetype(SANS, 50), (255, 255, 255))
texto(d, 1070, 'Envío gratis · 30 días para cambios', ImageFont.truetype(SANS, 42), (255, 255, 255))
texto(d, 1150, 'NAVIDAD10 · −10 % extra hasta el 31/12', ImageFont.truetype(SANS_B, 42), (243, 221, 164))
guardar(Image.alpha_composite(fin, capa).convert('RGB'), int(2.2 * FPS))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', 'noa-10-colores-9x16.mp4'], check=True)
shutil.rmtree(tmp); print('ok', n / FPS, 's')
