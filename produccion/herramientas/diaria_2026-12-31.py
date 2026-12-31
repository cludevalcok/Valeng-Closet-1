"""Valeng Closet - produccion organica del 31-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 28-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-31.py <salida> [1 2 3 | fijas]
"""
import os, sys, re, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d28", os.path.join(D, "diaria_2026-12-28.py"))
b = importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
d, e, org, label, foto, pon, duelo, cuadro = b.d, b.e, b.org, b.label, b.foto, b.pon, b.duelo, b.cuadro
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK

# y=.44 en 5172 y 5177-5179: deja fuera los tomacorrientes del borde inferior de la foto.
# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto[, remate (entra en 1,6 s), y_remate])
V = {
 1: ("VC_20261231_Reel1_Deseo_Hoy_es_31", [
   (5175, 2.6, .56, .5, 1.03, 1.06, 4.4, ["hoy es 31", "y la noche va más o menos así"], 1330),
   (5170, 2.3, .42, .78, 1.95, 2.03, 1.8, ["6 pm: sigues en toalla"], 1480),
   (5176, 2.6, .54, .5, 1.02, 1.05, -4.0, ["8 pm: te cambias", "por tercera vez"], 1360),
   (5171, 2.6, .55, .6, 1.04, 1.08, 4.0, ["10 pm: 40 fotos", "y sirve una"], 240),
   (5179, 2.6, .53, .44, 1.03, 1.07, -4.0, ["12 am: abrazos", "y alguien llorando"], 215),
   (5172, 2.6, .54, .44, 1.06, 1.09, 4.0, ["3 am: pijama, por fin"], 230),
   (5178, 3.6, .52, .44, 1.04, 1.08, -3.4, ["¿tú en cuál hora vas?", "feliz año"], 270)]),
 2: ("VC_20261231_Reel2_Engagement_Se_queda_o_se_viene", [
   (5177, 2.8, .57, .44, 1.03, 1.06, 4.2, ["hoy es 31: ¿se queda en el 2026", "o se viene contigo?"], 240),
   (5170, 3.6, .46, .6, 1.04, 1.08, -4.0, ["1. comprar y no estrenar"], 205, ["se queda"], 300),
   (5178, 3.6, .52, .44, 1.03, 1.06, 4.0, ["2. repetir outfit"], 250, ["se viene, y con orgullo"], 345),
   (5176, 3.6, .54, .5, 1.02, 1.05, -4.0, ["3. el jean «para cuando baje»"], 1330, ["se queda, y tranquila"], 1425),
   (5171, 3.6, .55, .6, 1.04, 1.08, 4.0, ["4. prestarle ropa a tu amiga"], 240, ["se viene, pero con lista"], 335),
   (5179, 3.6, .53, .44, 1.03, 1.07, -3.4, ["¿qué dejas tú en el 2026?", "te leemos"], 215)]),
 3: ("VC_20261231_Reel3_Conversion_Primer_estreno", [
   (5172, 2.7, .54, .44, 1.06, 1.09, 4.2, ["hoy es 31 y no venimos", "a meterte afán"], 230),
   (5171, 2.6, .55, .6, 1.04, 1.08, -4.0, ["mira con calma"], 260),
   (5175, 2.8, .56, .5, 1.03, 1.06, 4.0, ["¿cuál sería tu primer", "estreno del 2027?"], 1330),
   (5177, 4.2, .57, .44, 1.03, 1.06, -3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 205),
   (5179, 3.4, .53, .44, 1.03, 1.07, 4.0, ["escríbenos por DM:", "prenda, talla y ciudad"], 215),
   (5170, 3.8, .46, .6, 1.04, 1.08, -3.4, ["te contamos si queda,", "cómo está y cuánto vale"], 205)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 91, [[55,59,62,67],[52,55,59,64],[48,55,60,64],[50,57,62,66]], 92)
    if v == 2: return org.guitar(tot, 93, [[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]], 108)
    return org.guitar(tot, 97, [[50,57,62,66],[55,59,62,67],[47,54,59,62],[57,61,64,67]], 78)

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
    save(pon(foto(5176, .54, z=1.02), ["hoy es 31", "¿a qué hora empiezas a arreglarte?"], 1330), "H1_Gancho")
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5170, (0, .05, .9), 537, 950), (0, 0)); m.paste(d.celda(5172, (.12, .10, .97), 537, 950), (543, 0))
    num(m, "A", 74, 250); num(m, "B", 617, 250)
    save(pon(m, ["hoy a las 12: ¿brillitos o satín?"], 1030), "H2_Encuesta_brillitos_o_satin", (190, 1220, 890, 1440, "ENCUESTA"))
    save(pon(foto(5170, .46, .6, 1.03), ["blusa negra de tiras anchas", "con brillitos al frente"], 205), "H3_Producto_blusa_negra")
    save(pon(foto(5171, .55, .6, 1.04), ["¿qué tan listo está tu look de hoy?"], 250), "H4_Deslizador_look_listo", (190, 410, 890, 570, "DESLIZADOR"))
    save(pon(foto(5172, .54, .44, 1.06), ["tu propósito de clóset para el 2027"], 235), "H5_Caja_proposito_de_closet", (190, 390, 890, 565, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    for i, (k, bx) in enumerate(((5171, (.08, .36, .98)), (5175, (.05, .12, 1.0)), (5176, (.02, .18, 1.0)), (5172, (.10, .30, 1.0)))):
        x, y = (i % 2) * 543, (i // 2) * 566; m.paste(d.celda(k, bx, 537, 560), (x, y)); num(m, str(i + 1), x + 70, y + 490)
    save(pon(m, ["¿quién eres hoy a las 12?"], 1150), "H6_Juego_quien_eres_a_las_12", (190, 1290, 890, 1640, "ENCUESTA · 4 OPCIONES"))
    save(pon(foto(5177, .57, .44), ["¿tu primer estreno del 2027?", "segunda mano: $22.000 por prenda", "la ropa nueva tiene su precio"], 205), "H7_Oferta_closet_sale")
    save(pon(foto(5178, .52, .44), ["feliz año", "¿te gustó una? responde:", "prenda, talla y ciudad"], 225), "H8_Cierre_feliz_ano")
    pon(foto(5175, .56), ["hoy es 31", "y la noche va así"], 1290).save(f"{pd}/Portada_Reel1_Hoy_es_31.jpg", quality=92)
    pon(foto(5178, .52, .44), ["¿se queda en el 2026", "o se viene contigo?"], 270).save(f"{pd}/Portada_Reel2_Se_queda_o_se_viene.jpg", quality=92)
    pon(foto(5172, .54, .44, 1.07), ["tu primer estreno", "del 2027"], 240).save(f"{pd}/Portada_Reel3_Primer_estreno.jpg", quality=92)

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
