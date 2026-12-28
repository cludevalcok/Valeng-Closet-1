"""Valeng Closet - produccion organica del 28-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 27-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-28.py <salida> [1 2 3 | fijas]
"""
import os, sys, re, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d26", os.path.join(D, "diaria_2026-12-26.py"))
a = importlib.util.module_from_spec(_s); _s.loader.exec_module(a)
d, e, org, label, foto, pon, duelo = a.d, a.e, a.org, a.label, a.foto, a.pon, a.duelo
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK
B = 1.6  # segundo en que entra la respuesta

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto[, respuesta, y_respuesta])
V = {
 1: ("VC_20261228_Reel1_Deseo_Que_le_pides_al_2027", [
   (5175, 2.0, .58, .32, 1.80, 1.72, 2.2, ["¿qué le pides al 2027?"], 1330),
   (5175, 2.4, .56, .5, 1.03, 1.06, 4.0, ["amarillo: plata"], 1400),
   (5176, 2.4, .54, .5, 1.02, 1.05, -4.0, ["rojo: amor del bueno"], 1400),
   (5171, 2.5, .55, .6, 1.05, 1.09, 4.0, ["rosado: que escriba primero"], 300),
   (5179, 2.8, .53, .5, 1.03, 1.07, -4.0, ["crema: paz, y que nadie", "pregunte por el novio"], 215),
   (5178, 2.4, .52, .5, 1.04, 1.08, 4.0, ["café: más siestas"], 290),
   (5170, 3.6, .46, .6, 1.04, 1.08, -3.4, ["negro: ¿y tú qué pides?", "escríbenos por DM"], 270)]),
 2: ("VC_20261228_Reel2_Engagement_Verdad_o_inocentada", [
   (5177, 2.4, .57, .5, 1.03, 1.07, 4.2, ["hoy es 28: ¿verdad", "o inocentada?"], 250),
   (5172, 3.7, .54, .5, 1.03, 1.07, -4.0, ["1. el satín se plancha", "al revés y con poco calor"], 220, ["verdad"], 395),
   (5171, 3.9, .55, .6, 1.04, 1.08, 4.0, ["2. los brillitos se", "restriegan bien duro"], 240, ["inocentada: suave y al revés"], 415),
   (5176, 3.7, .54, .5, 1.02, 1.05, -4.0, ["3. el rojo es solo", "para diciembre"], 1250, ["inocentada: todo el año"], 1425),
   (5170, 3.7, .46, .6, 1.04, 1.08, 4.0, ["4. lo negro se lava", "al revés"], 205, ["verdad: destiñe menos"], 380),
   (5178, 3.6, .52, .5, 1.03, 1.06, -3.4, ["¿cuántas sabías?", "comenta tu puntaje"], 270)]),
 3: ("VC_20261228_Reel3_Conversion_Faltan_3_dias", [
   (5176, 2.8, .54, .5, 1.02, 1.05, 4.2, ["faltan 3 días para el 31", "y no es inocentada"], 1380),
   (5175, 2.2, .56, .5, 1.03, 1.06, -4.0, ["3 ideas para la noche"], 1400),
   (5170, 1.7, .46, .6, 1.05, 1.08, 4.0, ["la negra con brillitos"], 300),
   (5171, 1.7, .55, .6, 1.05, 1.08, -4.0, ["o la rosada"], 330),
   (5172, 2.2, .54, .5, 1.04, 1.08, 4.0, ["2 para dormir todo el 1"], 280),
   (5179, 1.7, .53, .5, 1.04, 1.07, -4.0, ["o este en crema"], 270),
   (5177, 4.2, .57, .5, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 225),
   (5178, 3.8, .52, .5, 1.03, 1.06, -3.4, ["y 1 mensaje por DM:", "la prenda, tu talla", "y tu ciudad"], 220)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 61, [[53,57,60,64],[55,59,62,67],[52,55,59,64],[57,60,64,67]], 80)
    if v == 2: return org.guitar(tot, 63, [[48,55,60,64],[45,52,57,60],[50,57,62,65],[43,55,59,62]], 108)
    return org.guitar(tot, 67, [[50,57,62,66],[47,54,59,62],[55,59,62,67],[57,61,64,67]], 96)

def cuadro(s, i, t, labs):
    im = d.fin(s, i, t, labs[0])
    if labs[1] and t >= B: im.paste(labs[1], (0, 0), labs[1])
    return im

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
    save(pon(foto(5178, .52), ["hoy es 28", "¿ya caíste en la primera?"], 270), "H1_Gancho")
    save(duelo(5175, 5179, .9, 3, ["¿plata o paz para el 2027?"], 1475), "H2_Encuesta_plata_o_paz", (190, 1575, 890, 1770, "ENCUESTA"))
    save(pon(foto(5176, .54, z=1.02), ["conjunto rojo: top y leggings", "con bordes blancos"], 1330), "H3_Producto_conjunto_rojo")
    save(pon(foto(5172, .54), ["¿cuánto le das a esta camisa?"], 235), "H4_Deslizador_camisa_satinada", (190, 380, 890, 515, "DESLIZADOR"))
    save(pon(foto(5171, .55, .6, 1.03), ["¿qué le pides al 2027?", "te respondemos con un look"], 215), "H5_Caja_que_le_pides", (190, 440, 890, 660, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5172, (.12, .10, .97), 537, 1000), (0, 0)); m.paste(d.celda(5178, (.10, .10, .95), 537, 1000), (543, 0))
    save(pon(m, ["¿verdad o inocentada?", "hay ropa a $22.000"], 1050), "H6_Quiz_verdad_o_inocentada", (190, 1290, 890, 1600, "QUIZ"))
    save(pon(foto(5170, .46, .6, 1.03), ["¡verdad! $22.000 por prenda", "segunda mano del closet sale", "la ropa nueva tiene su precio"], 220), "H7_Oferta_closet_sale")
    save(pon(foto(5175, .56), ["faltan 3 días para el 31", "responde con tu prenda,", "tu talla y tu ciudad"], 1290), "H8_Cierre_faltan_3_dias")
    pon(foto(5175, .56), ["¿qué le pides", "al 2027?"], 1290).save(f"{pd}/Portada_Reel1_Que_le_pides_al_2027.jpg", quality=92)
    pon(foto(5172, .54), ["¿verdad", "o inocentada?"], 320).save(f"{pd}/Portada_Reel2_Verdad_o_inocentada.jpg", quality=92)
    pon(foto(5176, .54, z=1.02), ["faltan 3 días", "para el 31"], 1290).save(f"{pd}/Portada_Reel3_Faltan_3_dias.jpg", quality=92)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); args = sys.argv[2:]
    if "fijas" in args: fijas(out); print("OK fijas")
    for v in [int(x) for x in args if x.isdigit()]:
        name, S = V[v]; tot = sum(s[1] for s in S)
        labs = [(label(s[7], s[8]) if s[7] else None, label(s[9], s[10]) if len(s) > 9 else None) for s in S]
        S = [s[:9] for s in S]
        if os.environ.get("PREVIEW"):
            o = Image.new("RGB", (len(S) * 270, 480))
            for i, s in enumerate(S): o.paste(cuadro(s, i, 1.65, labs[i]).resize((270, 480)), (i * 270, 0))
            o.save(f"{out}/prev{v}.jpg"); print(name, tot); continue
        r = f"{out}/reels"; os.makedirs(r, exist_ok=True); wav = f"{r}/{v}.wav"
        e.mix_and_write(tot, musica(v, tot), [], wav)
        q = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        g = -14 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", q)[-1])
        p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",wav,
            "-af",f"volume={g:.2f}dB,alimiter=limit=0.84:level=0","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","9M","-bufsize","18M","-pix_fmt","yuv420p",
            "-c:a","aac","-b:a","160k","-ar","48000","-shortest","-movflags","+faststart",f"{r}/{name}.mp4"], stdin=subprocess.PIPE)
        for i, s in enumerate(S):
            for n in range(round(s[1] * FPS)): p.stdin.write(cuadro(s, i, n / FPS, labs[i]).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.remove(wav); print("OK", name, tot)
