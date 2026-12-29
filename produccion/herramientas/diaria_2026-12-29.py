"""Valeng Closet - produccion organica del 29-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12, el duelo A/B del 26-12 y el texto en dos tiempos del 28-12
(prendas de la tienda, casual, sin modelo IA ni logos). Musica: guitarra sintetizada original.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-29.py <salida> [1 2 3 | fijas]
"""
import os, sys, re, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d28", os.path.join(D, "diaria_2026-12-28.py"))
b = importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
d, e, org, label, foto, pon, duelo, cuadro = b.d, b.e, b.org, b.label, b.foto, b.pon, b.duelo, b.cuadro
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto[, remate (entra en 1,6 s), y_remate])
V = {
 1: ("VC_20261229_Reel1_Deseo_La_maleta_del_31", [
   (5177, 2.4, .57, .5, 1.03, 1.07, 4.4, ["hoy es 29:", "¿ya empacaste?"], 250),
   (5175, 2.4, .56, .5, 1.03, 1.06, -4.0, ["para la noche del 31"], 1400),
   (5170, 1.8, .42, .78, 1.95, 2.03, 1.8, ["brillitos, por si acaso"], 1480),
   (5172, 2.5, .54, .5, 1.04, 1.08, 4.0, ["para dormir hasta tarde"], 290),
   (5178, 2.7, .52, .5, 1.04, 1.08, -4.0, ["para el desayuno", "que ya es almuerzo"], 270),
   (5176, 2.8, .54, .5, 1.02, 1.05, 4.0, ["para la caminada", "que nadie va a hacer"], 1360),
   (5179, 3.6, .53, .5, 1.03, 1.07, -3.4, ["¿qué te falta empacar?", "escríbenos por DM"], 215)]),
 2: ("VC_20261229_Reel2_Engagement_Premios_de_tu_closet", [
   (5171, 2.6, .55, .6, 1.04, 1.08, 4.2, ["los premios de tu clóset", "edición 2026"], 280),
   (5170, 3.6, .46, .6, 1.04, 1.08, -4.0, ["1. la más fotografiada"], 205, ["sale en todos los cumpleaños"], 300),
   (5175, 3.6, .56, .5, 1.03, 1.06, 4.0, ["2. la más paciente"], 1330, ["lleva un año sin estrenar"], 1425),
   (5179, 3.6, .53, .5, 1.03, 1.07, -4.0, ["3. la desaparecida"], 205, ["la tiene tu hermana"], 300),
   (5172, 3.6, .54, .5, 1.04, 1.08, 4.0, ["4. la más trabajadora"], 230, ["pijama, tienda y visitas"], 325),
   (5177, 3.6, .57, .5, 1.03, 1.06, -3.4, ["¿cuál ganó en tu clóset?", "comenta el número"], 250)]),
 3: ("VC_20261229_Reel3_Conversion_Faltan_2_dias", [
   (5176, 2.8, .54, .5, 1.02, 1.05, 4.2, ["faltan 2 días para el 31", "y aquí no echamos cuentos"], 1360),
   (5171, 3.5, .55, .6, 1.04, 1.08, -4.0, ["no es «llega seguro»"], 240, ["es: te decimos si alcanza"], 335),
   (5172, 3.5, .54, .5, 1.04, 1.08, 4.0, ["no es «corre, la última»"], 230, ["es: te decimos si queda"], 325),
   (5179, 3.5, .53, .5, 1.03, 1.07, -4.0, ["no es «está perfecta»"], 205, ["es: te contamos el estado"], 300),
   (5178, 4.2, .52, .5, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 220),
   (5175, 3.8, .56, .5, 1.03, 1.06, -3.4, ["escríbenos por DM:", "la prenda, tu talla", "y tu ciudad"], 1290)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 71, [[55,59,62,67],[52,55,59,64],[48,55,60,64],[50,57,62,66]], 84)
    if v == 2: return org.guitar(tot, 73, [[53,57,60,65],[50,57,62,65],[55,58,62,67],[48,55,60,64]], 104)
    return org.guitar(tot, 77, [[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]], 92)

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
    save(pon(foto(5179, .53), ["hoy es 29", "¿ya empacaste o vas tarde?"], 215), "H1_Gancho")
    save(duelo(5171, 5175, .9, 3, ["para el 31: ¿blusa o conjunto?"], 1475), "H2_Encuesta_blusa_o_conjunto", (190, 1575, 890, 1770, "ENCUESTA"))
    save(pon(foto(5178, .52), ["conjunto café:", "top de tiras anchas y short"], 270), "H3_Producto_conjunto_cafe")
    save(pon(foto(5171, .55, .6, 1.03), ["¿cuánto brillo es mucho brillo?"], 215), "H4_Deslizador_blusa_rosada", (190, 360, 890, 495, "DESLIZADOR"))
    save(pon(foto(5177, .57), ["¿dónde pasas el 31?"], 165), "H5_Caja_donde_pasas_el_31", (190, 310, 890, 500, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5170, (0, .05, .9), 537, 1000), (0, 0)); m.paste(d.celda(5179, (.10, .10, .95), 537, 1000), (543, 0))
    save(pon(m, ["segunda mano: $22.000 por prenda", "¿cuántas compras con $66.000?"], 1050), "H6_Quiz_cuantas_con_66000", (190, 1290, 890, 1640, "QUIZ"))
    save(pon(foto(5172, .54), ["respuesta: 3, a $22.000 cada una", "segunda mano del closet sale", "la ropa nueva tiene su precio"], 200), "H7_Oferta_closet_sale")
    save(pon(foto(5176, .54, z=1.02), ["faltan 2 días para el 31", "responde con tu prenda,", "tu talla y tu ciudad"], 1290), "H8_Cierre_faltan_2_dias")
    pon(foto(5177, .57), ["la maleta", "del 31"], 270).save(f"{pd}/Portada_Reel1_La_maleta_del_31.jpg", quality=92)
    pon(foto(5171, .55, .6, 1.03), ["los premios", "de tu clóset"], 320).save(f"{pd}/Portada_Reel2_Premios_de_tu_closet.jpg", quality=92)
    pon(foto(5175, .56), ["faltan 2 días", "para el 31"], 1290).save(f"{pd}/Portada_Reel3_Faltan_2_dias.jpg", quality=92)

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
