"""Vídeo 3 de Noa (grabación de pantalla): quita la barra del móvil, gancho 0-2,2 s, cierre 2 s. Sin audio original."""
import subprocess
from montar import gancho, cierre
import os
for W, H, suf, crop in [(1080, 1920, '9x16', 'crop=1150:2044:28:170'), (1080, 1350, '4x5', 'crop=1150:1437:28:420')]:
    if not os.path.exists(f'cierre-{suf}.png'): cierre(W, H, f'cierre-{suf}.png')
    gancho('Sin filtros:', 'así queda puesto', W, H, int(H * (0.62 if suf == '9x16' else 0.66)), f'gancho-noa-real-{suf}.png')
    vf = (f"[0:v]{crop},scale={W}:{H},fps=30,trim=0:9.0,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2[v];"
          f"[v][1:v]overlay=0:0:enable='lt(t,2.2)'[a];[a][2:v]overlay=0:0:enable='gte(t,9.0)'[o]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'raw3.mp4', '-i', f'gancho-noa-real-{suf}.png', '-i', f'cierre-{suf}.png',
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-filter_complex', vf, '-map', '[o]', '-map', '3:a', '-t', '11.0',
                    '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', f'noa-real-{suf}.mp4'], check=True)
    print(suf)
