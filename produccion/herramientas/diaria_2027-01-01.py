"""Valeng Closet - produccion organica del 01-01-2027: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 28-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2027-01-01.py <salida> [1 2 3 | fijas]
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
 1: ("VC_20270101_Reel1_Deseo_Hoy_es_1", [
   (5178, 2.6, .52, .44, 1.03, 1.07, 4.4, ["hoy es 1", "y todo es lo primero del año"], 250),
   (5172, 2.5, .54, .44, 1.06, 1.09, -4.0, ["la primera siesta"], 240),
   (5179, 2.5, .53, .44, 1.03, 1.07, 4.0, ["el primer recalentado"], 250),
   (5171, 2.6, .55, .6, 1.04, 1.08, -4.0, ["la primera vez que escribes", "2026 sin querer"], 240),
   (5176, 2.6, .54, .5, 1.02, 1.05, 4.0, ["el primer «mañana empiezo»"], 1400),
   (5175, 3.6, .56, .5, 1.03, 1.06, -3.4, ["¿y tu primer outfit?", "cuéntanos cuál sería"], 1330)]),
 2: ("VC_20270101_Reel2_Engagement_Cuanto_dura_el_proposito", [
   (5170, 2.6, .46, .6, 1.04, 1.08, 4.2, ["propósitos de clóset", "y cuánto duran"], 215),
   (5179, 3.4, .53, .44, 1.03, 1.07, -4.0, ["1. doblar todo el mismo día"], 205, ["hasta el martes"], 300),
   (5176, 3.4, .54, .5, 1.02, 1.05, 4.0, ["2. estrenar ropa de gym"], 1330, ["el gym, otro día"], 1425),
   (5171, 3.4, .55, .6, 1.04, 1.08, -4.0, ["3. no comprar más negro"], 240, ["hasta ver algo negro"], 335),
   (5172, 3.4, .54, .44, 1.06, 1.09, 4.0, ["4. vaciar la silla de la ropa"], 205, ["la silla siempre gana"], 300),
   (5178, 3.4, .52, .44, 1.03, 1.06, -3.4, ["¿cuál te dura menos?", "comenta el número"], 250)]),
 3: ("VC_20270101_Reel3_Conversion_Hoy_no_decidas_nada", [
   (5175, 2.7, .56, .5, 1.03, 1.06, 4.2, ["hoy es 1:", "no decidas nada"], 1330),
   (5177, 2.5, .57, .44, 1.03, 1.06, -4.0, ["solo mira y guarda este video"], 240),
   (5170, 2.3, .42, .78, 1.95, 2.03, 1.8, ["mira los brillitos de cerca"], 1480),
   (5171, 4.2, .55, .6, 1.04, 1.08, -3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 190),
   (5172, 3.2, .54, .44, 1.06, 1.09, 4.0, ["cuando tengas cabeza,", "escríbenos por DM"], 225),
   (5179, 3.8, .53, .44, 1.03, 1.07, -3.4, ["prenda, talla y ciudad", "y te decimos si queda"], 215)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 101, [[48,55,60,64],[45,52,57,60],[53,57,60,65],[55,59,62,67]], 74)
    if v == 2: return org.guitar(tot, 103, [[50,57,62,66],[55,59,62,67],[52,55,59,64],[57,61,64,67]], 104)
    return org.guitar(tot, 107, [[55,59,62,67],[48,55,60,64],[52,55,59,64],[50,57,62,66]], 70)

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
    save(pon(foto(5178, .52, .44), ["hoy es 1", "¿ya te levantaste?"], 250), "H1_Gancho")
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5178, (.08, .21, 1.0), 537, 760), (0, 0)); m.paste(d.celda(5179, (.08, .17, 1.0), 537, 760), (543, 0))
    num(m, "A", 74, 680); num(m, "B", 617, 680)
    save(pon(m, ["para el sofá de hoy: ¿café o crema?"], 860), "H2_Encuesta_cafe_o_crema", (190, 1060, 890, 1280, "ENCUESTA"))
    save(pon(foto(5172, .54, .44, 1.06), ["camisa negra satinada", "de botones, con borde blanco"], 225), "H3_Producto_camisa_satinada")
    save(pon(foto(5176, .54, z=1.02), ["¿cuánta energía tienes hoy?"], 1290), "H4_Deslizador_energia_de_hoy", (190, 1430, 890, 1590, "DESLIZADOR"))
    save(pon(foto(5177, .57, .44), ["lo primero que te pusiste en el 2027"], 215), "H5_Caja_lo_primero_que_te_pusiste", (190, 355, 890, 515, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    for i, (k, bx) in enumerate(((5176, (.02, .18, 1.0)), (5172, (.10, .30, 1.0)), (5175, (.05, .12, 1.0)), (5171, (.08, .36, .98)))):
        x, y = (i % 2) * 543, (i // 2) * 566; m.paste(d.celda(k, bx, 537, 560), (x, y)); num(m, str(i + 1), x + 70, y + 490)
    save(pon(m, ["¿cómo va a ser tu enero?"], 1150), "H6_Juego_como_sera_tu_enero", (190, 1290, 890, 1640, "ENCUESTA · 4 OPCIONES"))
    save(pon(foto(5171, .55, .6, 1.04), ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 190), "H7_Oferta_closet_sale")
    save(pon(foto(5170, .46, .6, 1.03), ["¿te gustó una? sin afán,", "responde: prenda, talla y ciudad"], 205), "H8_Cierre_sin_afan")
    pon(foto(5178, .52, .44), ["hoy es 1", "y todo es lo primero"], 270).save(f"{pd}/Portada_Reel1_Hoy_es_1.jpg", quality=92)
    pon(foto(5172, .54, .44, 1.07), ["propósitos de clóset", "y cuánto duran"], 240).save(f"{pd}/Portada_Reel2_Propositos_de_closet.jpg", quality=92)
    pon(foto(5175, .56), ["hoy es 1:", "no decidas nada"], 1290).save(f"{pd}/Portada_Reel3_No_decidas_nada.jpg", quality=92)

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
