"""Valeng Closet - produccion organica del 27-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12 y el duelo A/B del 26-12 (prendas de la tienda, casual, sin modelo IA ni logos).
Nuevo: texto en dos tiempos (primero la frase, luego el remate) para el reel 2.
Musica: guitarra sintetizada original en los tres reels.
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-27.py <salida> [1 2 3 | fijas]
"""
import os, sys, re, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d26", os.path.join(D, "diaria_2026-12-26.py"))
a = importlib.util.module_from_spec(_s); _s.loader.exec_module(a)
d, e, org, label, foto, pon, duelo = a.d, a.e, a.org, a.label, a.foto, a.pon, a.duelo
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK
B = 1.3  # segundo en que entra el remate

# (prenda, dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto[, remate, y_remate])
V = {
 1: ("VC_20261227_Reel1_Deseo_Ultimo_domingo", [
   (5178, 2.6, .52, .5, 1.04, 1.08, 4.4, ["hoy es 27", "el último domingo del año"], 270),
   (5178, 1.7, .52, .40, 1.80, 1.74, 1.8, None, 0),
   (5179, 2.5, .53, .5, 1.04, 1.08, -4.0, ["plan 1: no salir de la casa"], 230),
   (5172, 2.5, .54, .5, 1.05, 1.09, 4.0, ["plan 2: no salir de la cama"], 300),
   (5177, 2.5, .57, .5, 1.04, 1.08, -4.0, ["plan 3: caminar un ratico", "y volver por helado"], 250),
   (5171, 1.8, .50, .78, 1.95, 2.02, 1.8, ["o escoger lo del 31"], 1500),
   (5171, 3.6, .55, .6, 1.05, 1.09, 3.4, ["¿cuál es tu plan de hoy?", "escríbenos por DM"], 300)]),
 2: ("VC_20261227_Reel2_Engagement_Mentiras_de_diciembre", [
   (5176, 2.7, .54, .5, 1.02, 1.05, -4.2, ["mañana es 28, inocentes", "mentiras que todas decimos"], 1390),
   (5172, 3.0, .54, .5, 1.04, 1.08, 4.0, ["1. «ya voy saliendo»"], 250, ["sigue en pijama"], 345),
   (5170, 3.0, .46, .6, 1.04, 1.08, -4.0, ["2. «solo voy a mirar»"], 205, ["ya pidió dos"], 300),
   (5175, 3.0, .56, .5, 1.03, 1.06, 4.0, ["3. «no tengo qué ponerme»"], 1330, ["el clóset ya no cierra"], 1430),
   (5177, 3.0, .57, .5, 1.03, 1.07, -4.0, ["4. «en enero sí entreno»"], 240, ["no dijo de qué año"], 335),
   (5178, 3.8, .52, .5, 1.03, 1.06, 3.4, ["¿cuál dices tú?", "comenta el número"], 290)]),
 3: ("VC_20261227_Reel3_Conversion_Faltan_4_dias", [
   (5170, 1.8, .42, .78, 2.02, 1.94, 2.0, ["faltan 4 días para el 31"], 1480),
   (5170, 2.4, .46, .6, 1.05, 1.09, 4.0, ["¿te falta la blusa?"], 300),
   (5175, 2.4, .56, .5, 1.03, 1.06, -4.0, ["¿te falta todo el look?"], 1400),
   (5172, 2.4, .54, .5, 1.04, 1.08, 4.0, ["¿o algo para dormir el 1?"], 300),
   (5179, 4.2, .53, .5, 1.03, 1.06, 3.4, ["segunda mano del closet sale:", "$22.000 por prenda", "la ropa nueva tiene su precio"], 165),
   (5176, 3.0, .54, .5, 1.02, 1.05, -3.6, ["¿es con envío? pregúntanos", "hoy si alcanza a llegar"], 1390),
   (5171, 3.8, .55, .6, 1.05, 1.08, 3.4, ["escríbenos por DM:", "la prenda, tu talla", "y tu ciudad"], 250)]),
}

def musica(v, tot):
    if v == 1: return org.guitar(tot, 51, [[48,55,59,64],[57,60,64,67],[53,57,60,64],[55,59,62,65]], 72)
    if v == 2: return org.guitar(tot, 53, [[50,57,62,66],[55,59,62,67],[52,55,59,64],[57,61,64,67]], 112)
    return org.guitar(tot, 57, [[52,59,64,67],[48,55,60,64],[55,59,62,67],[50,57,62,66]], 92)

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
    save(pon(foto(5179, .53), ["último domingo del año", "¿y ya sabes qué te pones el 31?"], 230), "H1_Gancho")
    save(duelo(5175, 5176, .9, 3, ["¿amarillo o rojo?"], 1475), "H2_Encuesta_amarillo_o_rojo", (190, 1575, 890, 1770, "ENCUESTA"))
    save(pon(foto(5177, .57, .5, 1.12), ["conjunto negro:", "top de tiras anchas y short"], 230), "H3_Producto_conjunto_negro")
    save(pon(foto(5178, .52), ["¿qué tan de domingo es este?"], 180), "H4_Deslizador_conjunto_cafe", (190, 325, 890, 455, "DESLIZADOR"))
    save(pon(foto(5171, .55, .6, 1.03), ["¿qué estás buscando?", "dinos prenda y talla"], 170), "H5_Caja_que_buscas", (190, 390, 890, 640, "PREGUNTAS"))
    m = Image.new("RGB", (W, H), e.IVORY)
    m.paste(d.celda(5170, (0, .05, .9), 537, 1000), (0, 0)); m.paste(d.celda(5177, (.12, .10, .97), 537, 1000), (543, 0))
    save(pon(m, ["¿cuánto vale una prenda de", "segunda mano del closet sale?"], 1050), "H6_Quiz_cuanto_vale", (190, 1290, 890, 1640, "QUIZ"))
    save(pon(foto(5179, .53), ["respuesta: $22.000 por prenda", "segunda mano del closet sale", "la ropa nueva tiene su precio"], 165), "H7_Oferta_closet_sale")
    save(pon(foto(5175, .56), ["faltan 4 días para el 31", "responde con lo que buscas,", "tu talla y tu ciudad"], 1290), "H8_Cierre_faltan_4_dias")
    pon(foto(5178, .52), ["hoy es 27", "el último domingo del año"], 290).save(f"{pd}/Portada_Reel1_Ultimo_domingo.jpg", quality=92)
    pon(foto(5176, .54, z=1.02), ["mentiras que todas", "decimos en diciembre"], 1290).save(f"{pd}/Portada_Reel2_Mentiras_de_diciembre.jpg", quality=92)
    pon(foto(5170, .46, .6, 1.03), ["faltan 4 días", "para el 31"], 320).save(f"{pd}/Portada_Reel3_Faltan_4_dias.jpg", quality=92)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); args = sys.argv[2:]
    if "fijas" in args: fijas(out); print("OK fijas")
    for v in [int(x) for x in args if x.isdigit()]:
        name, S = V[v]; tot = sum(s[1] for s in S)
        labs = [(label(s[7], s[8]) if s[7] else None, label(s[9], s[10]) if len(s) > 9 else None) for s in S]
        S = [s[:9] for s in S]
        if os.environ.get("PREVIEW"):
            o = Image.new("RGB", (len(S) * 270, 480))
            for i, s in enumerate(S): o.paste(cuadro(s, i, 1.5, labs[i]).resize((270, 480)), (i * 270, 0))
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
