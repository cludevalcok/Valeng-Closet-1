"""Valeng Closet - produccion organica del 25-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12 (prendas de la tienda, casual, sin modelo IA ni logos).
Musica: guitarra sintetizada; el reel 2 usa «Deck the Halls» (melodia tradicional galesa, dominio publico).
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-25.py <salida> [1 2 3 | fijas]
"""
import os, sys, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d24", os.path.join(D, "diaria_2026-12-24.py"))
d = importlib.util.module_from_spec(_s); _s.loader.exec_module(d)
e, org, label, foto, celda, pon = d.e, d.org, d.label, d.foto, d.celda, d.pon
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto)
V = {
 1: ("VC_20261225_Reel1_Deseo_Hoy_es_25", [
   (5172, 2.6, .54, .5, 1.04, 1.08, 4.4, ["hoy es 25", "y no pensamos hacer nada"], 230),
   (5172, 2.0, .54, .5, 1.75, 1.70, 1.8, ["10 am: seguimos en la cama"], 1480),
   (5178, 2.6, .52, .5, 1.04, 1.08, -4.0, ["1 pm: recalentado"], 290),
   (5178, 1.6, .52, .60, 1.65, 1.70, 1.8, None, 0),
   (5179, 2.6, .53, .5, 1.04, 1.08, 4.0, ["4 pm: película y cobija"], 215),
   (5177, 2.4, .57, .5, 1.04, 1.08, -4.0, ["7 pm: otra película"], 250),
   (5179, 3.4, .53, .5, 1.10, 1.06, 3.2, ["¿con cuál te quedas en casa?", "escríbenos por DM"], 205)]),
 2: ("VC_20261225_Reel2_Engagement_Un_punto_si", [
   (5170, 2.6, .46, .6, 1.04, 1.09, 4.4, ["hoy es 25: suma un punto", "si anoche te pasó esto"], 290),
   (5175, 2.5, .56, .5, 1.03, 1.06, -4.0, ["1 punto si repetiste", "natilla y buñuelo"], 1330),
   (5171, 2.5, .55, .6, 1.05, 1.10, 4.0, ["1 punto si te preguntaron", "por el novio"], 300),
   (5176, 2.5, .54, .5, 1.02, 1.05, -3.6, ["1 punto si bailaste", "con un tío"], 1390),
   (5177, 2.5, .57, .5, 1.03, 1.07, 4.0, ["1 punto si estrenaste", "y te cayó salsa"], 250),
   (5172, 2.5, .54, .5, 1.03, 1.07, -4.0, ["1 punto si hoy", "sigues en pijama"], 230),
   (5178, 3.4, .52, .5, 1.03, 1.06, 3.4, ["¿cuántos puntos hiciste?", "comenta tu número"], 290)]),
 3: ("VC_20261225_Reel3_Conversion_Faltan_6_dias", [
   (5175, 2.8, .56, .5, 1.03, 1.07, 4.4, ["hoy es 25 y", "faltan 6 días para el 31"], 1330),
   (5175, 2.2, .58, .32, 1.80, 1.72, 2.2, ["amarillo, para la suerte"], 1520),
   (5176, 2.4, .54, .5, 1.02, 1.05, -3.6, ["rojo, para el amor"], 1420),
   (5170, 2.4, .46, .6, 1.05, 1.10, 4.0, ["negro con brillitos,", "para bailar hasta las 6"], 290),
   (5179, 4.2, .53, .5, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 165),
   (5171, 4.4, .55, .6, 1.04, 1.08, -3.4, ["mándanos pantallazo por DM", "y dinos tu ciudad:", "te confirmamos el envío"], 240)]),
}
# Deck the Halls: 3 frases A A' con puente (48 tiempos)
DH = [(67,1.5),(65,.5),(64,1),(62,1),(60,1),(62,1),(64,1),(60,1),(62,.5),(64,.5),(65,.5),(62,.5),(64,1.5),(62,.5),(60,1),(59,1),(60,2),
      (62,1.5),(64,.5),(65,1),(62,1),(64,1.5),(65,.5),(67,1),(62,1),(64,.5),(66,.5),(67,1),(69,.5),(71,.5),(72,1),(71,1),(69,1),(67,2),
      (67,1.5),(65,.5),(64,1),(62,1),(60,1),(62,1),(64,1),(60,1),(69,.5),(69,.5),(69,.5),(69,.5),(67,1.5),(65,.5),(64,1),(62,1),(60,2)]
_C, _G, _F = d.JBC[0], (43, 55, 59, 62), (41, 53, 57, 60)
DHC = [_C, _C, _G, _C, _G, _C, _G, _G, _C, _C, _F, _C]

def musica(v, tot):
    if v == 1: return org.guitar(tot, 25, [[55,59,62,66],[60,64,67,71],[52,55,59,62],[50,54,57,60]], 74)
    if v == 2: return d.villancico(tot, DH, DHC, tot / 49, 4, 5)
    return org.guitar(tot, 31, [[57,61,64,68],[50,54,57,61],[54,57,61,64],[52,56,59,62]], 96)

def fijas(out):
    hd, gd, pd = (os.path.join(out, x) for x in ("historias", "historias/guias_stickers", "portadas"))
    for x in (hd, gd, pd): os.makedirs(x, exist_ok=True)
    def save(im, name, zone=None):
        im.save(f"{hd}/{name}.jpg", quality=92)
        if zone:
            x0, y0, x1, y1, tx = zone; g = im.copy(); r = ImageDraw.Draw(g); f = e.font("bold", 32)
            r.rounded_rectangle((x0, y0, x1, y1), 24, outline=PINK, width=6)
            r.rectangle((x0, y0 - 48, x0 + e.text_w(f, tx) + 24, y0), fill=PINK); r.text((x0 + 12, y0 - 45), tx, font=f, fill=(255,)*3)
            g.save(f"{gd}/{name}_GUIA.jpg", quality=88)
    def num(im, s, x, y):
        r = ImageDraw.Draw(im); r.ellipse((x-44, y-44, x+44, y+44), fill=(255,)*3); r.text((x, y), s, font=e.font("bold", 54), fill=e.NAVY, anchor="mm")
    save(pon(foto(5172, .54), ["hoy es 25", "¿quién más sigue en pijama?"], 215), "H1_Gancho")
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(celda(5179, (.10, .10, .95), 537, 1000), (0, 0)); m.paste(celda(5178, (.08, .10, .93), 537, 1000), (543, 0))
    save(pon(m, ["para el sofá, ¿crema o café?"], 1070), "H2_Encuesta_crema_o_cafe", (190, 1230, 890, 1470, "ENCUESTA"))
    save(pon(foto(5172, .54, .5, 1.45), ["mírala de cerca:", "satinada y con borde blanco"], 190), "H3_Producto_camisa_satinada")
    save(pon(foto(5170, .46, .6, 1.03), ["¿cuánto te gusta la de brillitos?"], 180), "H4_Deslizador_negra_brillitos", (190, 325, 890, 460, "DESLIZADOR"))
    save(pon(foto(5171, .55, .6, 1.03), ["¿cuál es tu plan del 31?", "te decimos con cuál irías"], 180), "H5_Caja_plan_del_31", (190, 400, 890, 645, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    for i, (k, b) in enumerate(((5175, (.02, .06, 1.0)), (5176, (.02, .18, 1.0)), (5170, (0, .30, .9)), (5171, (.08, .36, .98)))):
        x, y = (i % 2) * 543, (i // 2) * 566; m.paste(celda(k, b, 537, 560), (x, y)); num(m, str(i + 1), x + 70, y + 70)
    save(pon(m, ["faltan 6 días: ¿cuál para el 31?"], 1150), "H6_Juego_cual_para_el_31", (190, 1290, 890, 1600, "ENCUESTA · 4 OPCIONES"))
    save(pon(foto(5178, .52), ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 215), "H7_Oferta_closet_sale")
    save(pon(foto(5175, .56), ["¿lo quieres para el 31?", "escríbenos «31» y tu ciudad"], 1330), "H8_Cierre_escribe_31")
    pon(foto(5172, .54), ["hoy es 25 y no", "pensamos hacer nada"], 310).save(f"{pd}/Portada_Reel1_Hoy_es_25.jpg", quality=92)
    pon(foto(5171, .55, .6), ["suma un punto si", "anoche te pasó esto"], 330).save(f"{pd}/Portada_Reel2_Un_punto_si.jpg", quality=92)
    pon(foto(5175, .56), ["faltan 6 días", "para el 31"], 1180).save(f"{pd}/Portada_Reel3_Faltan_6_dias.jpg", quality=92)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); args = sys.argv[2:]
    if "fijas" in args: fijas(out); print("OK fijas")
    for v in [int(a) for a in args if a.isdigit()]:
        name, S = V[v]; tot = sum(s[1] for s in S); labs = [label(s[7], s[8]) if s[7] else None for s in S]
        if os.environ.get("PREVIEW"):
            o = Image.new("RGB", (len(S) * 270, 480))
            for i, s in enumerate(S): o.paste(d.fin(s, i, .4, labs[i]).resize((270, 480)), (i * 270, 0))
            o.save(f"{out}/prev{v}.jpg"); print(name, tot); continue
        r = f"{out}/reels"; os.makedirs(r, exist_ok=True); wav = f"{r}/{v}.wav"
        e.mix_and_write(tot, musica(v, tot), [], wav)
        p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",wav,
            "-af",f"volume={ {1: -2.6, 2: -3.4, 3: -3.5}[v]}dB","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","9M","-bufsize","18M","-pix_fmt","yuv420p",
            "-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{r}/{name}.mp4"], stdin=subprocess.PIPE)
        for i, s in enumerate(S):
            for n in range(round(s[1] * FPS)): p.stdin.write(d.fin(s, i, n / FPS, labs[i]).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.remove(wav); print("OK", name, tot)
