"""Música original para los vídeos (sin derechos de terceros): house suave a 124 BPM.
Bombo a negras, hi-hat a contratiempo, acordes Am-F-C-G con «bombeo», bajo y arpegio brillante.
Uso: python3 musica.py <segundos> <salida.wav>"""
import sys, wave
import numpy as np

SR = 44100
BPM = 124
NEGRA = 60 / BPM
COMPAS = 4 * NEGRA

def nota(n):                      # n en semitonos respecto a La 440
    return 440.0 * 2 ** (n / 12)

def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-t / r)
    return e

def sierra_suave(f, n, detune=0.0):
    t = np.arange(n) / SR
    s = np.zeros(n)
    for k in range(1, 9):         # sierra con pocos armónicos = sonido cálido
        s += np.sin(2 * np.pi * f * (1 + detune) * k * t) / k
    return s

def paso_bajo(x, a=0.08):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y

def crear(seg):
    n = int(seg * SR)
    mix = np.zeros(n)
    rng = np.random.default_rng(3)

    # acordes (semitonos respecto a A4): Am, F, C, G
    acordes = [[-12, -9, -5, 0], [-16, -12, -9, -4], [-21, -17, -14, -9], [-14, -10, -7, -2]]
    raices = [-24, -28, -33, -26]
    pad = np.zeros(n)
    nb = int(np.ceil(seg / COMPAS))
    for b in range(nb):
        i0 = int(b * COMPAS * SR); i1 = min(n, int((b + 1) * COMPAS * SR)); m = i1 - i0
        if m <= 0: break
        ac = acordes[b % 4]
        s = sum(sierra_suave(nota(x), m, 0.003) + sierra_suave(nota(x), m, -0.003) for x in ac) / (2 * len(ac))
        pad[i0:i1] += s * np.minimum(1, np.arange(m) / (0.02 * SR)) * np.minimum(1, (m - np.arange(m)) / (0.02 * SR))
    pad = paso_bajo(pad, 0.06)

    # bombeo tipo sidechain con cada negra
    t = np.arange(n) / SR
    tf = t % NEGRA
    bombeo = 1 - 0.6 * np.minimum(1, tf / 0.012) * np.exp(-tf / 0.16)   # bajada suave, sin chasquidos
    mix += pad * bombeo * 0.55

    # bombo
    nk = int(0.35 * SR); tk = np.arange(nk) / SR
    frec = 45 + 75 * np.exp(-tk / 0.03)
    bombo = np.sin(2 * np.pi * np.cumsum(frec) / SR) * np.exp(-tk / 0.12) * np.minimum(1, (nk - np.arange(nk)) / (0.03 * SR))
    for k in range(int(seg / NEGRA) + 1):
        i = int(k * NEGRA * SR)
        if i >= n: break
        m = min(nk, n - i); mix[i:i + m] += bombo[:m] * 0.9

    # hi-hat a contratiempo (ruido filtrado agudo)
    nh = int(0.06 * SR)
    ruido = rng.normal(0, 1, nh); hat = paso_bajo(ruido - paso_bajo(ruido, 0.35), 0.5) * env(nh, 0.002, 0.02)
    for k in range(int(seg / NEGRA) + 1):
        i = int((k + 0.5) * NEGRA * SR)
        if i >= n: break
        m = min(nh, n - i); mix[i:i + m] += hat[:m] * 0.16

    # bajo a corcheas a contratiempo
    for k in range(int(seg / (NEGRA / 2)) + 1):
        if k % 2 == 0: continue
        i = int(k * NEGRA / 2 * SR)
        if i >= n: break
        b = int((k * NEGRA / 2) // COMPAS) % 4
        nbj = int(0.2 * SR); m = min(nbj, n - i)
        tb = np.arange(m) / SR
        s = np.sin(2 * np.pi * nota(raices[b]) * tb) + 0.3 * np.sin(4 * np.pi * nota(raices[b]) * tb)
        mix[i:i + m] += s * env(m, 0.004, 0.09) * 0.45

    # arpegio brillante a semicorcheas (el «destello» del vestido), desde el compás 2
    for k in range(int(seg / (NEGRA / 4)) + 1):
        tt = k * NEGRA / 4
        if tt < COMPAS: continue
        i = int(tt * SR)
        if i >= n: break
        b = int(tt // COMPAS) % 4
        ac = acordes[b]
        x = ac[k % len(ac)] + 12
        na = int(0.15 * SR); m = min(na, n - i)
        ta = np.arange(m) / SR
        s = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * nota(x) * ta))       # triangular
        mix[i:i + m] += s * env(m, 0.002, 0.05) * 0.12

    # entrada y salida suaves, y normalizar a -1 dB
    f_in = np.minimum(1, t / 0.08); f_out = np.minimum(1, (seg - t) / 0.6)
    mix *= f_in * f_out
    mix /= np.max(np.abs(mix)) / (10 ** (-1 / 20))
    return mix

def guardar(x, ruta):
    est = np.stack([x, x], axis=1)
    est[:, 1] = np.roll(x, int(0.012 * SR))           # algo de anchura estéreo
    datos = (np.clip(est, -1, 1) * 32767).astype(np.int16)
    with wave.open(ruta, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(datos.tobytes())

if __name__ == "__main__":
    guardar(crear(float(sys.argv[1])), sys.argv[2])
    print("ok", sys.argv[2])
