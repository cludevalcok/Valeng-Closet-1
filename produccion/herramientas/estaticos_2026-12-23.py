"""Valeng Closet - historias (8 + guias) y portadas del 23-12-2026. Historias sin modelos.
Uso: VC_ASSETS=... VC_CLIP=... python3 estaticos_2026-12-23.py <carpeta_fecha>
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
_s = importlib.util.spec_from_file_location("r23", os.path.join(os.path.dirname(__file__), "reels_2026-12-23.py"))
r23 = importlib.util.module_from_spec(_s); _s.loader.exec_module(r23)
from vc_engine import *  # noqa
OUT = sys.argv[1]
HD, GD, PD = (os.path.join(OUT, x) for x in ("historias", "historias/guias_stickers", "portadas"))
for d_ in (HD, GD, PD): os.makedirs(d_, exist_ok=True)
PINK = (236, 72, 153); C = W / 2

def canvas(bg, logo_=True):
    c = Image.new("RGBA", (W, H), bg + (255,))
    if logo_: paste_logo(c, r23.LOGO_W if bg == NAVY else "01_identidad/logotipos/logo_monocromatico_azul.png" if bg == SKY else r23.LOGO, 200, C, 250)
    return c
def T(c, y, s, kind, size, fill, x=C, a="ma"):
    f = font(kind, size)
    assert a != "ma" or text_w(f, s) <= 960, (s, text_w(f, s))
    draw_text(c, (x, y), s, f, fill, 1.0, a)
def SP(c, y, s, size, fill, x=C, t=6): r23.spaced(c, x, y, s, font("bold", size), fill, 1.0, t)
def save(c, name, zone=None):
    c.convert("RGB").save(os.path.join(HD, name + ".jpg"), quality=92)
    if zone:
        x0, y0, x1, y1, lab = zone; g = c.copy(); d = ImageDraw.Draw(g)
        d.rounded_rectangle((x0, y0, x1, y1), 24, outline=PINK, width=5)
        f = font("bold", 30); d.rectangle((x0, y0 - 46, x0 + text_w(f, lab) + 24, y0), fill=PINK)
        d.text((x0 + 12, y0 - 42), lab, font=f, fill=WHITE)
        g.convert("RGB").save(os.path.join(GD, name + "_GUIA.jpg"), quality=88)

c = canvas(NAVY); SP(c, 560, "MIÉRCOLES 23", 36, SKY)
T(c, 650, "Mañana es 24.", "title", 116, WHITE); T(c, 850, "¿Ya sabes qué te vas a poner", "body", 48, WHITE); T(c, 912, "o seguimos en veremos?", "body", 48, WHITE)
star(c, C, 1130, 44, SKY); SP(c, 1400, "TOCA Y RESPONDE", 36, WHITE); save(c, "H1_Gancho")

c = canvas(IVORY); SP(c, 440, "ESTADO ACTUAL", 34, NAVY)
T(c, 510, "Tu look del 24", "title", 104, NAVY); d = ImageDraw.Draw(c)
for x, bg, fg, a, b in ((72, NAVY, WHITE, "Listo", "desde hace días"), (552, SKY, NAVY, "Caos", "sobre la cama")):
    d.rounded_rectangle((x, 720, x + 456, 1160), 28, fill=bg)
    T(c, 840, a, "title", 104, fg, x + 228); T(c, 1000, b, "body", 40, fg, x + 228)
save(c, "H2_Encuesta_listo_o_caos", (140, 1270, 940, 1500, "ENCUESTA"))

c = canvas(IVORY); SP(c, 420, "LO QUE ENCUENTRAS EN VALENG CLOSET", 32, NAVY, t=4)
T(c, 490, "Dos formas de comprar", "title", 84, NAVY); d = ImageDraw.Draw(c)
for y, bg, fg, h, l1, l2 in ((660, NAVY, WHITE, "SEGUNDA MANO", "$22.000 por prenda", "Dinámica Closet Sale. Te contamos su estado."),
                             (1050, SKY, NAVY, "NUEVA", "Precio por prenda", "Lo ves en la historia de cada una.")):
    d.rounded_rectangle((72, y, 1008, y + 350), 28, fill=bg); SP(c, y + 50, h, 36, fg)
    T(c, y + 115, l1, "bold", 72, fg); T(c, y + 235, l2, "body", 38, fg)
T(c, 1470, "Siempre te decimos cuál es cuál.", "body", 40, NAVY); save(c, "H3_Presentacion_segunda_mano_o_nueva")

c = canvas(SKY); SP(c, 440, "SIN MENTIR", 36, NAVY); T(c, 520, "¿Cuánto te demoras", "title", 92, NAVY); T(c, 630, "en decidir qué ponerte?", "title", 82, NAVY)
d = ImageDraw.Draw(c); cy = 960; d.ellipse((C - 170, cy - 170, C + 170, cy + 170), outline=NAVY, width=6)
for k in range(12):
    a = math.pi / 6 * k; d.line((C + 140 * math.cos(a), cy + 140 * math.sin(a), C + 156 * math.cos(a), cy + 156 * math.sin(a)), fill=NAVY, width=5)
d.line((C, cy, C, cy - 115), fill=NAVY, width=7); d.line((C, cy, C + 70, cy + 40), fill=NAVY, width=7)
save(c, "H4_Deslizador_cuanto_te_demoras", (140, 1240, 940, 1420, "DESLIZADOR"))

c = canvas(NAVY); SP(c, 470, "CONSULTORIO DE LOOKS", 36, SKY); T(c, 560, "Dinos qué prenda tienes", "title", 82, WHITE); T(c, 665, "y no sabes combinar", "title", 82, WHITE)
T(c, 820, "Elegimos algunas y respondemos en historias.", "body", 40, WHITE); save(c, "H5_Caja_consultorio", (140, 1000, 940, 1360, "PREGUNTAS"))

c = canvas(IVORY); SP(c, 430, "RANKING DEL 31", 36, NAVY); T(c, 500, "¿Qué va primero?", "title", 104, NAVY); d = ImageDraw.Draw(c)
for k, s in enumerate(("La comodidad", "El brillo", "El color de la suerte", "Los zapatos")):
    y = 690 + k * 112; d.rounded_rectangle((140, y, 940, y + 92), 24, fill=NAVY if k % 2 == 0 else SKY)
    T(c, y + 16, s, "body", 46, WHITE if k % 2 == 0 else NAVY)
save(c, "H6_Ranking_que_va_primero", (140, 1220, 940, 1580, "ENCUESTA · 4 OPCIONES"))

c = canvas(NAVY); SP(c, 430, "DINÁMICA CLOSET SALE", 36, SKY); T(c, 500, "$22.000", "bold", 200, WHITE); SP(c, 760, "POR PRENDA DE SEGUNDA MANO", 38, WHITE, t=4)
d = ImageDraw.Draw(c)
for k, (a, b) in enumerate((("1", "Escríbenos por DM con el código"), ("2", "Te confirmamos talla y estado"), ("3", "Reserva de 5 minutos y pago por Nequi"))):
    y = 920 + k * 130; d.ellipse((130, y, 210, y + 80), outline=SKY, width=3); draw_text(c, (170, y + 40), a, font("bold", 40), WHITE, 1, "mm")
    draw_text(c, (245, y + 40), b, font("body", 42), WHITE, 1, "lm")
T(c, 1350, "Las prendas nuevas tienen precio individual.", "body", 36, SKY); T(c, 1400, "Disponibilidad y envío: te los confirmamos por DM.", "body", 36, SKY)
save(c, "H7_Oferta_como_funciona")

c = canvas(IVORY); T(c, 560, "Que el 31 no te agarre", "title", 88, NAVY); T(c, 670, "sin look.", "title", 88, NAVY)
T(c, 870, "Responde esta historia con", "body", 46, NAVY); ImageDraw.Draw(c).rounded_rectangle((240, 970, 840, 1170), 28, fill=NAVY)
draw_text(c, (C, 1070), "MI LOOK", font("bold", 110), WHITE, 1, "mm"); T(c, 1230, "y dinos prenda, color y talla.", "body", 46, NAVY)
SP(c, 1430, "@VALENGCLOSET", 34, NAVY); save(c, "H8_Cierre_DM_MI_LOOK")

def P(im, n): im.convert("RGB").save(os.path.join(PD, n + ".jpg"), quality=92)
S1, S2, S3 = r23.reel1()[0], r23.reel2()[0], r23.reel3()[0]
P(r23.num_video("24", .45)(1.6, 3.0), "Portada_Reel1_Manana_es_24")
P(S2[0].fn(1.7, 2.6), "Portada_Reel2_Pausa_el_video")
c = canvas(NAVY, False); SP(c, 330, "PASO A PASO", 36, SKY); T(c, 400, "Así se compra", "title", 124, WHITE); T(c, 545, "por DM", "title", 124, WHITE)
for who, ls, y in (("c", ["¡La quiero!"], 800), ("v", ["Te la reservamos", "5 minutos."], 960), ("c", ["Listo, pagué por Nequi."], 1180)):
    f = font("body", 52); w = max(text_w(f, s) for s in ls) + 90; x = 110 if who == "v" else W - 110 - w
    panel(c, (x, y, x + w, y + 60 + 66 * len(ls)), IVORY if who == "v" else SKY, 1, 28)
    for i, s in enumerate(ls): draw_text(c, (x + 45, y + 24 + 66 * i), s, f, NAVY)
T(c, 1400, "Conversación de ejemplo", "body", 30, WHITE); P(c, "Portada_Reel3_Asi_se_compra_por_DM")
print("ok")
