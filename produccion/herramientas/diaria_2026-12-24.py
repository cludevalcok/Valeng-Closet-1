"""Valeng Closet - produccion organica del 24-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Estilo de FEEDBACK.md (23-dic): casual, prendas de la tienda, sin modelo IA, sin logos ni tarjetas.
Musica: guitarra sintetizada; melodias de dominio publico (Noche de paz, 1818; Jingle Bells, 1857).
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-24.py <salida> [1 2 3 | fijas]
"""
import os, sys, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("org", os.path.join(D, "organicos_2026-12-23.py"))
org = importlib.util.module_from_spec(_s); _s.loader.exec_module(org)
import vc_engine as e, prendas_fisica as pf
import numpy as np
from PIL import Image, ImageDraw
W, H, FPS = 1080, 1920, 30
label = org.label

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto)
V = {
 1: ("VC_20261224_Reel1_Deseo_Hoy_es_24", [
   (5175, 2.6, .56, .5, 1.03, 1.07, 4.2, ["hoy es 24", "y la noche es larga"], 1330),
   (5175, 2.4, .58, .32, 1.8, 1.72, 2.4, ["7 pm: la cena"], 1520),
   (5170, 2.6, .46, .6, 1.04, 1.10, -4.2, ["12 am: los regalos"], 330),
   (5170, 1.8, .42, .78, 2.05, 2.1, 1.8, None, 0),
   (5172, 2.8, .54, .5, 1.04, 1.08, 4.0, ["2 am: ya en modo cama"], 250),
   (5178, 2.8, .52, .5, 1.04, 1.08, -4.0, ["y el 25: sofá y natilla"], 290),
   (5171, 3.4, .55, .6, 1.05, 1.09, 3.4, ["¿con cuál te quedas?", "escríbenos por DM"], 300)]),
 2: ("VC_20261224_Reel2_Engagement_Cual_eres_hoy", [
   (5179, 2.4, .53, .5, 1.03, 1.07, 4.2, ["¿cuál eres tú", "en la cena de hoy?"], 215),
   (5175, 2.5, .56, .5, 1.03, 1.06, -4.0, ["1. la que está lista", "desde las 5 de la tarde"], 1330),
   (5170, 2.5, .46, .6, 1.05, 1.10, 4.0, ["2. la que pone la música", "y no suelta el celular"], 290),
   (5171, 2.5, .55, .6, 1.05, 1.10, -4.0, ["3. la que toma", "todas las fotos"], 290),
   (5172, 2.5, .54, .5, 1.03, 1.07, 4.0, ["4. la que a las 9", "ya quiere pijama"], 230),
   (5176, 2.5, .54, .5, 1.02, 1.05, -3.6, ["5. la que jura que", "en enero sí entrena"], 1390),
   (5177, 3.2, .57, .5, 1.03, 1.06, 3.4, ["comenta tu número", "y etiqueta a la 4"], 250)]),
 3: ("VC_20261224_Reel3_Conversion_Platica_de_navidad", [
   (5177, 2.8, .57, .5, 1.03, 1.08, 4.2, ["si hoy te dan", "platica de navidad"], 250),
   (5177, 1.8, .57, .58, 1.62, 1.66, 2.0, ["ya sabes en qué gastarla"], 1480),
   (5179, 2.0, .53, .5, 1.10, 1.14, -4.0, ["uno para ti"], 215),
   (5171, 2.0, .55, .6, 1.05, 1.10, 4.0, ["otra para ti"], 330),
   (5176, 2.0, .54, .5, 1.02, 1.05, -3.6, ["y este… también para ti"], 1420),
   (5178, 4.2, .52, .5, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 200),
   (5170, 4.2, .46, .6, 1.04, 1.08, -3.4, ["mándanos pantallazo por DM", "y te decimos talla, estado", "y si todavía queda"], 220)]),
}

NP = [(67,1.5),(69,.5),(67,1),(64,3),(67,1.5),(69,.5),(67,1),(64,3),(74,2),(74,1),(71,3),(72,2),(72,1),(67,3),
      (69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3)]
NPC = [[48,55,64]]*4 + [[43,55,62]]*2 + [[48,55,64]]*2 + [[41,53,60]]*2 + [[48,55,64]]*4
JB = [(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4),
      (65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(67,1),(67,1),(65,1),(62,1),(60,4)]
JBC = [[48,55,64]]*4 + [[41,53,60],[48,55,64],[43,55,62],[48,55,64]] + [[48,55,64]]*8

def villancico(dur, mel, ch, beat, meter, seed):
    sr = e.SR; rng = np.random.default_rng(seed); out = np.zeros(int((dur + 4) * sr))
    def pluck(t, m, g, ln):
        n = int(sr / e.note_hz(m)); buf = rng.uniform(-1, 1, n)
        for _ in range(2): buf = (buf + np.roll(buf, 1) + np.roll(buf, 2)) / 3
        per = int(ln * sr / n); o = np.empty(per * n)
        for i in range(per): o[i*n:(i+1)*n] = buf; buf = .997 * .5 * (buf + np.roll(buf, 1))
        o *= np.minimum(1, np.arange(len(o)) / 90) * np.minimum(1, (len(o) - np.arange(len(o))) / 2000)
        o *= g / (np.abs(o).max() + 1e-9); i = int((t + rng.uniform(0, .012)) * sr)
        if i < len(out): out[i:i+len(o)] += o[:len(out) - i]
    t = .1
    for m, b in mel:
        if t < dur - .3: pluck(t, m, .8, max(1.2, b * beat + .5))
        t += b * beat
    for k in range(int(dur / beat)):
        c = ch[(k // meter) % len(ch)]; q = k % meter
        pluck(.1 + k * beat, c[0] if q == 0 else c[1 + q % 2], .42 if q == 0 else .24, 1.6)
    out = e.lowpass(out[:int(dur * sr)], 4200) + e.lowpass(rng.standard_normal(int(dur * sr)), 900) * .006
    out[-int(1.3 * sr):] *= np.linspace(1, 0, int(1.3 * sr)); return out

def musica(v, tot):
    if v == 1: return villancico(tot, NP, NPC, .62, 3, 1)
    if v == 2: return villancico(tot, JB, JBC, tot / 34, 4, 2)
    return org.guitar(tot, 24, [[60,64,67,71],[53,57,60,64],[57,60,64,67],[55,59,62,65]], 88)

def fin(s, i, t, lab):
    im = Image.fromarray(org.shot(s, t, i))
    if lab: im.paste(lab, (0, 0), lab)
    return im

# ---------- fijas: portadas e historias (con las mismas fotos de la tienda) ----------
PINK = (236, 72, 153)
def foto(k, x=.5, y=.5, z=1.03, t=.9, A=3.0): return Image.fromarray(pf.frame(k, t, x, y, z, A))
def celda(k, box, w, h):
    """Recorte de la foto original animada para mosaicos: box = fraccion (x0,y0,x1) de la foto."""
    im = Image.fromarray(pf.frame(k, 9.0, .5, .5, 1.0, 0)); x0, y0, x1 = box
    cw = (x1 - x0) * W; c = im.crop((round(x0*W), round(y0*H), round(x1*W), round(y0*H + cw*h/w)))
    return c.resize((w, h), Image.LANCZOS)
def pon(im, lines, y): L = label(lines, y); im.paste(L, (0, 0), L); return im

def fijas(out):
    hd, gd, pd = (os.path.join(out, x) for x in ("historias", "historias/guias_stickers", "portadas"))
    for d in (hd, gd, pd): os.makedirs(d, exist_ok=True)
    def save(im, name, zone=None):
        im.save(f"{hd}/{name}.jpg", quality=92)
        if zone:
            x0, y0, x1, y1, tx = zone; g = im.copy(); d = ImageDraw.Draw(g); f = e.font("bold", 32)
            d.rounded_rectangle((x0, y0, x1, y1), 24, outline=PINK, width=6)
            d.rectangle((x0, y0 - 48, x0 + e.text_w(f, tx) + 24, y0), fill=PINK); d.text((x0 + 12, y0 - 45), tx, font=f, fill=(255,)*3)
            g.save(f"{gd}/{name}_GUIA.jpg", quality=88)
    def num(im, s, x, y):
        d = ImageDraw.Draw(im); d.ellipse((x-44, y-44, x+44, y+44), fill=(255,)*3); d.text((x, y), s, font=e.font("bold", 54), fill=e.NAVY, anchor="mm")
    save(pon(foto(5178, .52), ["hoy es 24 y adivina", "quién va tarde otra vez"], 290), "H1_Gancho")
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(celda(5170, (0, .05, .9), 537, 1000), (0, 0)); m.paste(celda(5171, (.08, .05, .98), 537, 1000), (543, 0))
    save(pon(m, ["¿negra o rosada?"], 1070), "H2_Encuesta_negra_o_rosada", (190, 1230, 890, 1470, "ENCUESTA"))
    save(pon(foto(5175, .56), ["este conjunto amarillo", "pide foto de familia"], 1330), "H3_Producto_conjunto_amarillo")
    save(pon(foto(5176, .54, z=1.02), ["¿qué tanto te gusta el rojo?"], 1290), "H4_Deslizador_conjunto_rojo", (190, 1430, 890, 1590, "DESLIZADOR"))
    save(pon(foto(5171, .55, .6, 1.03), ["¿qué quieres que traigamos?"], 180), "H5_Caja_que_quieres_encontrar", (190, 325, 890, 600, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    for i, (k, b) in enumerate(((5177, (.02, .295, 1.0)), (5178, (0, .285, .98)), (5179, (.02, .25, 1.0)), (5176, (.02, .18, 1.0)))):
        x, y = (i % 2) * 543, (i // 2) * 566; m.paste(celda(k, b, 537, 560), (x, y)); num(m, str(i + 1), x + 70, y + (300 if i < 2 else 70))
    save(pon(m, ["solo te puedes llevar uno"], 1150), "H6_Juego_solo_te_llevas_uno", (190, 1290, 890, 1600, "ENCUESTA · 4 OPCIONES"))
    save(pon(foto(5177, .57), ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 215), "H7_Oferta_closet_sale")
    save(pon(foto(5172, .54), ["feliz navidad", "¿viste algo que te gustó?", "responde con un pantallazo"], 215), "H8_Cierre_responde_con_pantallazo")
    pon(foto(5175, .56), ["hoy es 24", "y la noche es larga"], 1180).save(f"{pd}/Portada_Reel1_Hoy_es_24.jpg", quality=92)
    pon(foto(5172, .54), ["¿cuál eres tú", "en la cena de hoy?"], 420).save(f"{pd}/Portada_Reel2_Cual_eres_hoy.jpg", quality=92)
    pon(foto(5177, .57), ["si hoy te dan", "platica de navidad"], 310).save(f"{pd}/Portada_Reel3_Platica_de_navidad.jpg", quality=92)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); args = sys.argv[2:]
    if "fijas" in args: fijas(out); print("OK fijas")
    for v in [int(a) for a in args if a.isdigit()]:
        name, S = V[v]; tot = sum(s[1] for s in S); labs = [label(s[7], s[8]) if s[7] else None for s in S]
        if os.environ.get("PREVIEW"):
            o = Image.new("RGB", (len(S) * 270, 480))
            for i, s in enumerate(S): o.paste(fin(s, i, .4, labs[i]).resize((270, 480)), (i * 270, 0))
            o.save(f"{out}/prev{v}.jpg"); print(name, tot); continue
        r = f"{out}/reels"; os.makedirs(r, exist_ok=True); wav = f"{r}/{v}.wav"
        e.mix_and_write(tot, musica(v, tot), [], wav)
        p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",wav,
            "-af",f"volume={ {1: -1.2, 2: -2.3, 3: -3.3}[v]}dB","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","9M","-bufsize","18M","-pix_fmt","yuv420p",
            "-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{r}/{name}.mp4"], stdin=subprocess.PIPE)
        for i, s in enumerate(S):
            for n in range(round(s[1] * FPS)): p.stdin.write(fin(s, i, n / FPS, labs[i]).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.remove(wav); print("OK", name, tot)
