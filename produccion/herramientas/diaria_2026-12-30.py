"""Valeng Closet - produccion organica del 30-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 28-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-30.py <salida> [1 2 3 | fijas]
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
 1: ("VC_20261230_Reel1_Deseo_Manana_es_31", [
   (5171, 2.6, .55, .6, 1.04, 1.08, 4.4, ["mañana es 31", "¿y ya sabes qué te pones?"], 240),
   (5170, 2.0, .42, .78, 1.95, 2.03, 1.8, ["brillitos, si hay rumba"], 1480),
   (5175, 2.5, .56, .5, 1.03, 1.06, -4.0, ["amarillo, si hay foto familiar"], 1400),
   (5176, 2.5, .54, .5, 1.02, 1.05, 4.0, ["rojo, si te toca", "cargar el hielo"], 1360),
   (5178, 2.5, .52, .44, 1.04, 1.08, -4.0, ["café, si la fiesta", "es en tu sala"], 270),
   (5172, 2.8, .54, .44, 1.06, 1.09, 4.0, ["satinada, si a las 12:05", "ya te dormiste"], 230),
   (5170, 3.6, .46, .6, 1.04, 1.08, -3.4, ["¿cuál es tu plan?", "escríbenos por DM"], 230)]),
 2: ("VC_20261230_Reel2_Engagement_Agueros_del_31", [
   (5175, 2.6, .56, .5, 1.03, 1.06, 4.2, ["mañana es 31", "¿cuál agüero haces tú?"], 1330),
   (5179, 3.6, .53, .44, 1.03, 1.07, -4.0, ["1. las doce uvas"], 205, ["en la cuarta ya no puedes"], 300),
   (5176, 3.6, .54, .5, 1.02, 1.05, 4.0, ["2. la vuelta con la maleta"], 1330, ["y viajaste a la cocina"], 1425),
   (5177, 3.6, .57, .44, 1.03, 1.06, -4.0, ["3. lentejas en el bolsillo"], 240, ["aparecen en marzo"], 335),
   (5171, 3.6, .55, .6, 1.04, 1.08, 4.0, ["4. los calzones amarillos"], 240, ["la plata viene en camino"], 335),
   (5178, 3.6, .52, .44, 1.03, 1.06, -3.4, ["¿cuál sí te funcionó?", "comenta el número"], 270)]),
 3: ("VC_20261230_Reel3_Conversion_Ultimo_gustico", [
   (5177, 2.7, .57, .44, 1.03, 1.07, 4.2, ["mañana es 31: ¿el último", "gustico del 2026?"], 240),
   (5170, 3.6, .46, .6, 1.04, 1.08, -4.0, ["¿la quieres para mañana?"], 205, ["pregunta primero si alcanza"], 300),
   (5179, 3.6, .53, .44, 1.03, 1.07, 4.0, ["¿no alcanza a llegar?"], 205, ["la estrenas en enero"], 300),
   (5172, 4.2, .54, .44, 1.06, 1.09, -3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 210),
   (5175, 2.6, .56, .5, 1.03, 1.06, 4.0, ["te contamos talla y estado", "antes de que pagues"], 1330),
   (5171, 3.8, .55, .6, 1.04, 1.08, -3.4, ["escríbenos por DM:", "la prenda, tu talla", "y tu ciudad"], 230)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 81, [[48,55,60,64],[45,57,60,64],[50,57,62,65],[43,55,59,62]], 88)
    if v == 2: return org.guitar(tot, 83, [[50,57,62,66],[47,54,59,62],[55,59,62,67],[57,61,64,67]], 108)
    return org.guitar(tot, 87, [[53,57,60,64],[55,59,62,67],[52,55,59,64],[57,60,64,69]], 80)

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
    save(pon(foto(5178, .52, .44), ["mañana es 31", "¿quién sigue sin plan?"], 270), "H1_Gancho")
    save(duelo(5171, 5176, .9, 3, ["mañana a las 12: ¿rosada o rojo?"], 1475), "H2_Encuesta_rosada_o_rojo", (190, 1575, 890, 1770, "ENCUESTA"))
    save(pon(foto(5179, .53, .44), ["conjunto crema:", "top de tiras y short"], 215), "H3_Producto_conjunto_crema")
    save(pon(foto(5177, .57, .44), ["¿cuántas ganas tienes de enero?"], 165), "H4_Deslizador_conjunto_negro", (190, 310, 890, 445, "DESLIZADOR"))
    save(pon(foto(5170, .46, .6, 1.03), ["¿qué quieres estrenar en el 2027?"], 180), "H5_Caja_que_estrenas_en_2027", (190, 325, 890, 485, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    for i, (k, bx) in enumerate(((5179, (.02, .25, 1.0)), (5176, (.02, .18, 1.0)), (5175, (.05, .12, 1.0)), (5178, (0, .285, .98)))):
        x, y = (i % 2) * 543, (i // 2) * 566; m.paste(d.celda(k, bx, 537, 560), (x, y)); num(m, str(i + 1), x + 70, y + (300 if i < 2 else 490))
    save(pon(m, ["según el agüero,", "¿qué color atrae la plata?"], 1150), "H6_Quiz_color_de_la_plata", (190, 1370, 890, 1700, "QUIZ"))
    save(pon(foto(5175, .56), ["respuesta: el amarillo", "segunda mano: $22.000 por prenda", "la ropa nueva tiene su precio"], 1290), "H7_Oferta_closet_sale")
    save(pon(foto(5172, .54, .44, 1.07), ["mañana es 31", "¿un último gustico del 2026?", "responde: prenda, talla y ciudad"], 210), "H8_Cierre_manana_es_31")
    pon(foto(5170, .46, .6, 1.03), ["mañana es 31", "¿qué te pones?"], 230).save(f"{pd}/Portada_Reel1_Manana_es_31.jpg", quality=92)
    pon(foto(5175, .56), ["los agüeros", "del 31"], 1290).save(f"{pd}/Portada_Reel2_Agueros_del_31.jpg", quality=92)
    pon(foto(5177, .57, .44), ["el último gustico", "del 2026"], 270).save(f"{pd}/Portada_Reel3_Ultimo_gustico.jpg", quality=92)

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
