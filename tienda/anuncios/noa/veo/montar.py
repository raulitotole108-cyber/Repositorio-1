"""Monta los 2 vídeos de Veo de Noa: gancho 0-2,2 s + cierre de 2 s con la oferta real. Salida 9:16 y 4:5."""
from PIL import Image, ImageDraw, ImageFont
import subprocess
F = '/mnt/skills/examples/canvas-design/canvas-fonts/'
SERIF_I = F + 'InstrumentSerif-Italic.ttf'; SANS_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; SANS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
BURDEOS = (122, 30, 44, 255); ORO = (243, 221, 164, 255)
def cx(d, y, t, f, fill, W):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill)
def gancho(l1, l2, W, H, y, nombre):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(SANS_B, 58); f2 = ImageFont.truetype(SERIF_I, 104)
    w = max(d.textlength(l1, font=f1), d.textlength(l2, font=f2)) + 90
    d.rounded_rectangle([(W - w) / 2, y, (W + w) / 2, y + 230], radius=40, fill=(255, 255, 255, 235))
    cx(d, y + 22, l1, f1, (28, 20, 16, 255), W); cx(d, y + 92, l2, f2, BURDEOS, W); im.save(nombre)
def cierre(W, H, nombre):
    im = Image.new('RGBA', (W, H), (20, 10, 8, 165)); d = ImageDraw.Draw(im); y = H / 2 - 300
    cx(d, y, 'Conjunto Noa', ImageFont.truetype(SERIF_I, 130), (255, 255, 255, 255), W); y += 170
    cx(d, y, '10 colores · tallas S a XL', ImageFont.truetype(SANS, 50), (255, 255, 255, 255), W); y += 90
    cx(d, y, 'Envío gratis · 30 días para cambios', ImageFont.truetype(SANS, 44), (255, 255, 255, 255), W); y += 110
    f = ImageFont.truetype(SANS_B, 46); t = 'NAVIDAD10 · −10 % extra hasta el 31/12'; w = d.textlength(t, font=f)
    d.rounded_rectangle([(W - w) / 2 - 36, y - 14, (W + w) / 2 + 36, y + 70], radius=40, fill=BURDEOS); cx(d, y, t, f, ORO, W); y += 130
    cx(d, y, 'inesolmedo.com', ImageFont.truetype(SANS, 44), (255, 255, 255, 255), W); im.save(nombre)
VIDEOS = [('raw1.mp4', 'noa-tipazo', 'Cómodo…', 'y te hace este tipazo'),
          ('raw2.mp4', 'noa-comida-navidad', 'Comida de Navidad: 1', 'Vaqueros: 0')]
if __name__ == "__main__":
    for W, H, suf, crop in [(1080, 1920, '9x16', None), (1080, 1350, '4x5', 'crop=iw:iw*1350/1080:0:(ih-iw*1350/1080)*0.35')]:
        cierre(W, H, f'cierre-{suf}.png')
        for raw, nombre, l1, l2 in VIDEOS:
            gancho(l1, l2, W, H, int(H * (0.62 if suf == '9x16' else 0.66)), f'gancho-{nombre}-{suf}.png')
            vf = (f"[0:v]{crop + ',' if crop else ''}scale={W}:{H},fps=30,tpad=stop_mode=clone:stop_duration=2[v];"
                  f"[v][1:v]overlay=0:0:enable='lt(t,2.2)'[a];[a][2:v]overlay=0:0:enable='gte(t,8)'[o]")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-i', f'gancho-{nombre}-{suf}.png', '-i', f'cierre-{suf}.png',
                            '-filter_complex', vf + ';[0:a]apad=pad_dur=2[au]', '-map', '[o]', '-map', '[au]', '-t', '10',
                            '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart',
                            f'{nombre}-{suf}.mp4'], check=True)
            print(nombre, suf)
