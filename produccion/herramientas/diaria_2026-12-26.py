"""Valeng Closet - produccion organica del 26-12-2026: 3 reels, 3 portadas, 8 historias + guias.

Reutiliza el motor del 24-12 (prendas de la tienda, casual, sin modelo IA ni logos).
Nuevo: duelo A/B en pantalla dividida (reel 2), arranque en primer plano (reel 1) y volumen medido a -14 LUFS.
Musica: guitarra sintetizada; el reel 3 usa «Auld Lang Syne» (melodia tradicional escocesa, dominio publico).
Uso: VC_ASSETS VC_PRENDAS VC_MASK [PREVIEW=1] python3 diaria_2026-12-26.py <salida> [1 2 3 | fijas]
"""
import os, sys, re, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("d24", os.path.join(D, "diaria_2026-12-24.py"))
d = importlib.util.module_from_spec(_s); _s.loader.exec_module(d)
e, org, label, foto, pon = d.e, d.org, d.label, d.foto, d.pon
import prendas_fisica as pf
from PIL import Image, ImageDraw
W, H, FPS, PINK = 1080, 1920, 30, d.PINK
CX = {5170: .44, 5171: .50, 5172: .53, 5175: .60, 5176: .56, 5177: .58, 5178: .54, 5179: .54}  # centro de cada prenda
CW, CH = 537, 1412   # celda del duelo: 68,4 % del ancho del cuadro

# (prenda | (A, B), dur, x, y, zoom ini, zoom fin, amplitud, texto, y_texto)
V = {
 1: ("VC_20261226_Reel1_Deseo_Que_dia_es", [
   (5170, 1.8, .42, .78, 2.05, 1.95, 2.0, ["hoy es 26"], 1480),
   (5179, 2.8, .53, .5, 1.04, 1.08, 4.2, ["y ya nadie sabe", "qué día es"], 215),
   (5178, 2.4, .52, .5, 1.04, 1.08, -4.0, ["¿es lunes? ¿es domingo?"], 290),
   (5172, 2.4, .54, .5, 1.04, 1.08, 4.0, ["¿ya me quité la pijama?"], 230),
   (5171, 2.6, .55, .6, 1.05, 1.10, -4.0, ["lo único seguro", "es que el 31 hay fiesta"], 300),
   (5171, 1.8, .50, .80, 1.95, 2.02, 1.8, None, 0),
   (5170, 3.4, .46, .6, 1.08, 1.04, 3.4, ["¿rosada o negra?", "escríbenos por DM"], 230)]),
 2: ("VC_20261226_Reel2_Engagement_A_o_B", [
   (5176, 2.2, .54, .5, 1.02, 1.05, -4.0, ["juguemos A o B", "y no vale decir «las dos»"], 1390),
   ((5175, 5170), 3.6, 0, 0, 0, 0, 4.2, ["para la noche del 31", "¿A o B?"], 0),
   ((5172, 5179), 3.6, 0, 0, 0, 0, -4.0, ["para dormir todo el 1", "¿A o B?"], 0),
   ((5176, 5177), 3.6, 0, 0, 0, 0, 4.0, ["para volver al gym", "¿A o B?"], 0),
   (5178, 3.6, .52, .5, 1.03, 1.06, 3.4, ["comenta tus tres letras", "así: A, B, A"], 290)]),
 3: ("VC_20261226_Reel3_Conversion_Faltan_5_dias", [
   (5175, 2.8, .56, .5, 1.03, 1.07, 4.4, ["hoy es 26 y", "faltan 5 días para el 31"], 1330),
   (5175, 1.8, .58, .32, 1.80, 1.72, 2.2, ["no lo dejes para el 30"], 1520),
   (5171, 2.5, .55, .6, 1.05, 1.10, -4.0, ["1. mándanos pantallazo", "de la que te gustó"], 300),
   (5176, 2.3, .54, .5, 1.02, 1.05, -3.6, ["2. dinos tu ciudad"], 1420),
   (5172, 3.2, .54, .5, 1.03, 1.07, 4.0, ["3. te decimos si queda,", "talla, estado, precio", "y cómo va el envío"], 170),
   (5170, 4.2, .46, .6, 1.04, 1.08, 3.4, ["¿es segunda mano", "del closet sale? $22.000", "¿es nueva? te damos el precio"], 230),
   (5179, 3.0, .53, .5, 1.06, 1.03, -3.4, ["escríbenos hoy por DM"], 215)]),
}
ALS = [(72,1),(76,1),(74,1),(67,1),(72,1.5),(72,.5),(72,1),(76,1),(74,1.5),(72,.5),(74,1),(76,1),(72,1.5),(72,.5),(76,1),(79,1),(81,3),
       (81,1),(79,1.5),(76,.5),(76,1),(72,1),(74,1.5),(72,.5),(74,1),(76,1),(72,1.5),(69,.5),(69,1),(67,1),(72,4)]
_C, _G, _F = (48, 60, 64, 67), (43, 59, 62, 67), (41, 60, 65, 69)
ALC = [_C, _C, _G, _C, _F, _C, _G, _F, _C]

def musica(v, tot):
    if v == 1: return org.guitar(tot, 41, [[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]], 70)
    if v == 2: return org.guitar(tot, 43, [[55,59,62,64],[52,55,59,62],[57,60,64,67],[50,54,57,60]], 104)
    return d.villancico(tot, ALS, ALC, tot / 36, 4, 6)

def letra(im, s, x, y):
    r = ImageDraw.Draw(im); r.ellipse((x-46, y-46, x+46, y+46), fill=(255,)*3); r.text((x, y), s, font=e.font("bold", 56), fill=e.NAVY, anchor="mm")

def celda(k, t, A, i=0):
    cw = CW / CH * H; dx, dy, _ = org.hand(t + i * 5.1, i + 2.3) if A else (0, 0, 0)
    f = Image.fromarray(pf.frame(k, t + .1, .5 + dx * .5, .5 + dy, 1.02, A))
    x0 = min(max(CX[k] * W - cw / 2, 0), W - cw)
    return f.crop((round(x0), 0, round(x0 + cw), H)).resize((CW, CH), Image.LANCZOS)

def duelo(a, b, t, A, lines, y=1500):
    im = Image.new("RGB", (W, H), e.IVORY)
    im.paste(celda(a, t, A, 1), (0, 0)); im.paste(celda(b, t, -A, 2), (W - CW, 0))
    letra(im, "A", 74, 250); letra(im, "B", W - CW + 74, 250)
    r = ImageDraw.Draw(im); f = e.font("body", 60)
    for i, s in enumerate(lines): r.text((W / 2, y + i * 80), s, font=f, fill=e.NAVY, anchor="mm")
    return im

def cuadro(s, i, t, lab):
    return duelo(*s[0], t, s[6], s[7]) if isinstance(s[0], tuple) else d.fin(s, i, t, lab)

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
    save(pon(foto(5178, .52), ["hoy es 26… creo", "¿alguien sabe qué día es?"], 290), "H1_Gancho")
    save(duelo(5170, 5179, .9, 3, ["¿hoy sales o te quedas?"], 1475), "H2_Encuesta_sales_o_te_quedas", (190, 1575, 890, 1770, "ENCUESTA"))
    save(pon(foto(5171, .52, .75, 1.16), ["la rosada tiene", "tiras anchas y brillitos"], 170), "H3_Producto_blusa_rosada")
    save(pon(foto(5176, .54, z=1.02), ["¿qué tan listo tienes", "tu look del 31?"], 1270), "H4_Deslizador_look_del_31", (190, 1460, 890, 1600, "DESLIZADOR"))
    save(pon(foto(5177, .57), ["¿y esto con qué me lo pongo?"], 170), "H5_Caja_con_que_me_lo_pongo", (190, 310, 890, 500, "PREGUNTAS"))
    save(pon(foto(5175, .60, .345, 3.0), ["adivina qué es esto", "la respuesta, en la última historia"], 260), "H6_Juego_adivina_la_prenda", (190, 1230, 890, 1620, "QUIZ"))
    save(pon(foto(5170, .46, .6, 1.03), ["segunda mano del closet sale:", "$22.000 por prenda", "¿es nueva? te damos el precio"], 215), "H7_Oferta_closet_sale")
    save(pon(foto(5175, .56), ["¡era este conjunto amarillo!", "¿lo quieres? responde «amarillo»", "y dinos tu ciudad"], 1290), "H8_Cierre_responde_amarillo")
    pon(foto(5179, .53), ["hoy es 26 y ya", "nadie sabe qué día es"], 230).save(f"{pd}/Portada_Reel1_Que_dia_es.jpg", quality=92)
    duelo(5175, 5170, .9, 3, ["¿A o B?"], 1490).save(f"{pd}/Portada_Reel2_A_o_B.jpg", quality=92)
    pon(foto(5172, .54), ["faltan 5 días", "para el 31"], 320).save(f"{pd}/Portada_Reel3_Faltan_5_dias.jpg", quality=92)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); args = sys.argv[2:]
    if "fijas" in args: fijas(out); print("OK fijas")
    for v in [int(a) for a in args if a.isdigit()]:
        name, S = V[v]; tot = sum(s[1] for s in S)
        labs = [label(s[7], s[8]) if s[7] and not isinstance(s[0], tuple) else None for s in S]
        if os.environ.get("PREVIEW"):
            o = Image.new("RGB", (len(S) * 270, 480))
            for i, s in enumerate(S): o.paste(cuadro(s, i, .4, labs[i]).resize((270, 480)), (i * 270, 0))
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
