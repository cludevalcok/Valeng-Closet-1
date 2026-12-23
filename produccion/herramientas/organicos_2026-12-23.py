"""Valeng Closet - videos organicos para vender (23-12-2026, tarde).

Pedido: casuales, tranquilos, "como grabados con el celular". Solo prendas de las fotos
de la tienda (sin modelo IA), camara en mano, cortes directos, texto sencillo, sin logos
ni tarjetas. Musica: guitarra suave sintetizada (original).
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 organicos_2026-12-23.py <salida> [1 2 3]
"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vc_engine as e, prendas_fisica as pf
import numpy as np
from PIL import Image, ImageDraw
W, H, FPS = 1080, 1920, 30

def label(lines, y):
    """Texto tipo Instagram: renglones con fondo blanco redondeado."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); f = e.font("body", 54)
    for i, s in enumerate(lines):
        w = e.text_w(f, s) + 52; assert w <= 920, s; yy = y + i * 78
        d.rounded_rectangle((W / 2 - w / 2, yy, W / 2 + w / 2, yy + 82), 18, fill=(255, 255, 255, 240))
    for i, s in enumerate(lines): d.text((W / 2, y + i * 78 + 41), s, font=f, fill=e.NAVY + (255,), anchor="mm")
    return L

def hand(t, sd):
    """Pulso de la mano que graba."""
    n = lambda a, b, c: np.sin(a * t + sd) * .5 + np.sin(b * t + 2.1 * sd) * .3 + np.sin(c * t + .7 * sd) * .2
    return .0075 * n(1.1, 2.3, 4.7), .0055 * n(1.4, 2.9, 5.3), .006 * n(.8, 1.7, 3.1)

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto)
V = {
 1: ("VC_20261223_Organico1_Manana_es_24", [
   (5175, 3.0, .56, .5, 1.03, 1.06, 4.0, ["mañana es 24", "y tú sin saber qué ponerte"], 1330),
   (5175, 2.4, .58, .32, 1.75, 1.7, 2.2, ["mira este conjunto amarillo"], 1420),
   (5170, 2.8, .46, .6, 1.04, 1.10, 4.0, ["o esta con brillitos"], 330),
   (5170, 2.0, .42, .78, 2.0, 2.05, 1.8, None, 0),
   (5171, 2.6, .55, .6, 1.06, 1.10, -4.0, ["también está en rosado"], 330),
   (5175, 3.2, .56, .5, 1.05, 1.03, 3.0, ["¿cuál te gustó?", "escríbenos y te decimos", "precio, talla y si queda"], 1270)]),
 2: ("VC_20261223_Organico2_El_25_se_descansa", [
   (5178, 3.0, .52, .5, 1.04, 1.07, 4.0, ["mañana es 24, mucha fiesta", "pero el 25 toca descansar"], 270),
   (5178, 2.2, .52, .58, 1.6, 1.64, 2.0, None, 0),
   (5177, 2.4, .57, .55, 1.12, 1.15, -4.0, ["en negro"], 330),
   (5179, 2.4, .53, .5, 1.12, 1.15, 4.0, ["en crema"], 220),
   (5176, 2.8, .54, .5, 1.03, 1.06, -3.5, ["o este rojo de leggings"], 170),
   (5179, 3.0, .53, .5, 1.05, 1.04, 3.0, ["¿cuál te pides?", "escríbenos por DM"], 205)]),
 3: ("VC_20261223_Organico3_Date_un_regalito", [
   (5172, 3.0, .54, .5, 1.04, 1.07, 4.0, ["mañana es 24", "date un regalito tú también"], 230),
   (5172, 2.4, .54, .5, 1.7, 1.75, 1.8, ["miren esta camisa satinada"], 1420),
   (5171, 2.6, .55, .6, 1.06, 1.1, 4.0, ["esta rosadita"], 330),
   (5176, 2.8, .54, .5, 1.03, 1.06, -3.5, ["este para entrenar en enero"], 170),
   (5177, 4.0, .57, .5, 1.03, 1.06, 3.5, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 200),
   (5178, 3.4, .52, .5, 1.05, 1.03, -3.0, ["mándanos pantallazo", "de la que te gustó", "y te decimos si queda"], 210)]),
}

def guitar(dur, seed, prog, bpm=76):
    sr = e.SR; rng = np.random.default_rng(seed); out = np.zeros(int((dur + 3) * sr)); q = 60 / bpm / 2
    def pluck(m, ln=2.6):
        n = int(sr / e.note_hz(m)); buf = rng.uniform(-1, 1, n); buf = (buf + np.roll(buf, 1) + np.roll(buf, 2)) / 3
        per = int(ln * sr / n); o = np.empty(per * n)
        for i in range(per): o[i * n:(i + 1) * n] = buf; buf = .996 * .5 * (buf + np.roll(buf, 1))
        return o * np.minimum(1, np.arange(len(o)) / 90)
    t, k = .15, 0
    while t < dur - .4:
        ch = prog[(k // 8) % len(prog)]; m = [ch[0] - 12, ch[2], ch[1], ch[3], ch[2], ch[1], ch[3], ch[1]][k % 8]
        s = pluck(m) * (.8 if k % 8 == 0 else rng.uniform(.35, .55)); i = int((t + rng.uniform(-.012, .012)) * sr)
        out[i:i + len(s)] += s[:len(out) - i]; t += q; k += 1
    out = out[:int(dur * sr)]; out = e.lowpass(out, 3800)
    out += e.lowpass(rng.standard_normal(len(out)), 900) * .012  # aire de cuarto
    out[-int(1.2 * sr):] *= np.linspace(1, 0, int(1.2 * sr)); return out

def shot(sh, lt, i):
    k, d, x, y, z0, z1, A, tx, ty = sh; u = lt / d; dx, dy, dz = hand(lt + i * 7.3, i + 1.7)
    return pf.frame(k, lt + .1, x + dx, y + dy, (z0 + (z1 - z0) * u) * (1 + dz) + .012, A)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for v in [int(a) for a in sys.argv[2:]] or [1, 2, 3]:
        name, S = V[v]; tot = sum(s[1] for s in S)
        labs = [label(s[7], s[8]) if s[7] else None for s in S]
        def fin(s, i, lt):
            im = Image.fromarray(shot(s, lt, i))
            if labs[i]: im.paste(labs[i], (0, 0), labs[i])
            return im
        if os.environ.get("PREVIEW"):
            ims = [fin(s, i, t).resize((270, 480)) for i, s in enumerate(S) for t in (.1, s[1] - .3)]
            o = Image.new("RGB", (12 * 270, 480))
            for i, im in enumerate(ims): o.paste(im, (i * 270, 0))
            o.save(f"{out}/org{v}.jpg"); print(name, tot); continue
        wav = f"{out}/{name}.wav"
        prog = {1: [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]], 2: [[55, 59, 62, 66], [52, 55, 59, 62], [48, 52, 55, 59], [50, 54, 57, 60]], 3: [[57, 61, 64, 68], [54, 57, 61, 64], [50, 54, 57, 61], [52, 56, 59, 62]]}[v]
        e.mix_and_write(tot, guitar(tot, v, prog), [], wav)
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
            "-af", "volume=-3dB", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", f"{out}/{name}.mp4"], stdin=subprocess.PIPE)
        for i, s in enumerate(S):
            for n in range(round(s[1] * FPS)): p.stdin.write(fin(s, i, n / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.remove(wav); print("OK", name, tot)
