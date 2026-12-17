"""53 · Anuncio de Mireia en burdeos (unboxing + espejo, generado por el usuario), con rótulos en 9:16 y 4:5.
Precio real en la ficha el 17/12: 34,99 €. Datos de la ficha: encaje en escote y mangas, puños elásticos,
caída suelta, envío gratis, 30 días de cambio. NAVIDAD10 vale hasta el 31/12. Uso: python3 hacer_videos_16.py"""
import hacer_videos_15 as v15
from hacer_videos_15 import B, T

FIN = [("Mireia · 34,99 €", 64, B, T), ("Envío gratis · 30 días de cambio", 38, T, B),
       ("10 % extra con NAVIDAD10", 38, T, B)]
VIDEO = ("33e84ce4-633487236_1797535962053140.mp4", "53-mireia-unboxing-burdeos", [
    (0.0, 1.6, [("Te van a preguntar", 62, B, T), ("«¿de dónde es?»", 62, B, T, "👀")]),
    (1.6, 3.0, [("Encaje floral en el escote", 54, B, T)]),
    (3.0, 5.0, [("Mangas de encaje", 58, B, T), ("con puños elásticos", 40, T, B)]),
    (5.0, 6.5, [("Caída suelta: no marca", 56, B, T)]),
    (6.5, 8.0, FIN)])

if __name__ == "__main__":
    for f in v15.FORMATOS:
        v15.hacer(*VIDEO, f)
