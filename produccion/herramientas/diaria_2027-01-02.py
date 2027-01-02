"""Valeng Closet - produccion organica del 02-01-2027: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 28-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2027-01-02.py <salida> [1 2 3 | fijas]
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
 1: ("VC_20270102_Reel1_Deseo_Hoy_es_2_y_es_sabado", [
   (5170, 2.6, .46, .6, 1.04, 1.08, 4.4, ["hoy es 2, es sábado", "y te acaban de escribir"], 215),
   (5179, 2.6, .53, .44, 1.03, 1.07, -4.0, ["«salgamos un momentico»"], 215, ["esto, y tenis"], 310),
   (5171, 2.8, .55, .6, 1.04, 1.08, 4.0, ["«es algo tranqui»"], 240, ["brillitos por si acaso"], 335),
   (5175, 2.8, .56, .5, 1.03, 1.06, -4.0, ["«vamos a comer»"], 1330, ["listo, ya voy saliendo"], 1425),
   (5172, 2.8, .54, .44, 1.06, 1.09, 4.0, ["«se canceló»"], 205, ["qué alegría tan grande"], 300),
   (5178, 3.4, .52, .44, 1.03, 1.06, -3.4, ["¿cuál mensaje te llegó?", "escríbenos por DM"], 250)]),
 2: ("VC_20270102_Reel2_Engagement_Prueba_de_memoria", [
   (5177, 2.8, .57, .44, 1.03, 1.07, 4.2, ["prueba de memoria:", "vienen 5 prendas, mira bien"], 225),
   (5171, 2.0, .55, .6, 1.04, 1.08, -4.0, ["concéntrate"], 240),
   (5179, 2.0, .53, .44, 1.03, 1.07, 4.0, ["¿apagaste el fogón?"], 215),
   (5176, 2.0, .54, .5, 1.02, 1.05, -4.0, ["tu ex está escribiendo…"], 1400),
   (5175, 2.0, .56, .5, 1.03, 1.06, 4.0, ["mentiras, sigue mirando"], 1400),
   (5178, 2.0, .52, .44, 1.03, 1.07, -4.0, ["última, ya casi"], 250),
   (5177, 4.0, .57, .44, 1.03, 1.06, 3.4, ["¿de qué color era la tercera?"], 225, ["comenta sin devolver el video"], 320)]),
 3: ("VC_20270102_Reel3_Conversion_Una_prenda_y_lo_que_ya_tienes", [
   (5172, 2.8, .54, .44, 1.06, 1.09, 4.2, ["¿enero y sin plata?", "una prenda + lo que ya tienes"], 205),
   (5170, 2.5, .46, .6, 1.04, 1.08, -4.0, ["esta, con tu jean de siempre"], 240),
   (5170, 1.8, .42, .78, 1.95, 2.03, 1.8, None, 0),
   (5178, 2.5, .52, .44, 1.03, 1.07, 4.0, ["este, con una camisa encima"], 250),
   (5175, 2.5, .56, .5, 1.03, 1.06, -4.0, ["este, con tus tenis blancos"], 1400),
   (5179, 4.2, .53, .44, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 175),
   (5177, 3.8, .57, .44, 1.03, 1.06, -3.4, ["escríbenos por DM:", "prenda, talla y ciudad"], 225)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 111, [[52,55,59,64],[57,60,64,67],[50,57,60,65],[55,59,62,65]], 92)
    if v == 2: return org.guitar(tot, 113, [[45,52,57,60],[50,57,62,65],[52,56,59,64],[45,52,57,60]], 116)
    return org.guitar(tot, 117, [[53,57,60,64],[50,57,60,65],[55,58,62,65],[48,55,58,64]], 84)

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
    save(pon(foto(5175, .56), ["hoy es 2 y es sábado", "¿sales o te quedas?"], 1330), "H1_Gancho")
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5175, (.17, .06, .92), 537, 960), (0, 0)); m.paste(d.celda(5172, (.17, .18, .92), 537, 960), (543, 0))
    num(m, "A", 74, 880); num(m, "B", 617, 880)
    save(pon(m, ["A: salgo · B: ni me busquen"], 1050), "H2_Encuesta_salgo_o_me_quedo", (190, 1230, 890, 1460, "ENCUESTA"))
    save(pon(foto(5177, .57, .44), ["conjunto negro de short", "top de tiras y tiro alto"], 215), "H3_Producto_conjunto_negro")
    save(pon(foto(5171, .55, .6, 1.03), ["¿qué tantos brillitos", "son demasiados brillitos?"], 180), "H4_Deslizador_brillitos", (190, 400, 890, 560, "DESLIZADOR"))
    m = Image.new("RGB", (W, H), e.IVORY); m.paste(d.celda(5178, (0, .22, 1.0), 1080, 1180), (0, 0))
    save(pon(m, ["cuéntanos tu plan de hoy", "y te decimos qué ponerte"], 1225), "H5_Caja_tu_plan_de_hoy", (190, 1460, 890, 1680, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY); m.paste(d.celda(5170, (0, .24, 1.0), 1080, 1180), (0, 0))
    save(pon(m, ["¿con qué la completas?"], 1215), "H6_Juego_completa_el_look", (190, 1370, 890, 1690, "ENCUESTA · 4 OPCIONES"))
    save(pon(foto(5179, .53, .44), ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 175), "H7_Oferta_closet_sale")
    save(pon(foto(5176, .54, z=1.02), ["¿ya te la imaginaste puesta?", "responde: prenda, talla y ciudad"], 1330), "H8_Cierre_DM")
    pon(foto(5170, .46, .6, 1.04), ["hoy es 2, es sábado", "y te acaban de escribir"], 300).save(f"{pd}/Portada_Reel1_Hoy_es_2.jpg", quality=92)
    pon(foto(5177, .57, .44), ["prueba de memoria", "¿cuántas recuerdas?"], 300).save(f"{pd}/Portada_Reel2_Prueba_de_memoria.jpg", quality=92)
    pon(foto(5172, .54, .44, 1.07), ["¿enero y sin plata?", "una prenda + lo que ya tienes"], 240).save(f"{pd}/Portada_Reel3_Lo_que_ya_tienes.jpg", quality=92)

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
