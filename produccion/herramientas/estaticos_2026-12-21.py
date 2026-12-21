"""Valeng Closet - historias (8 + guias de stickers) y portadas del 21-12-2026.

Feedback 17-12: encuestas SIN modelos (7 de 8 historias sin personas; H4 solo muestra
el bajo del vestido), estetica limpia de pasarela, sin palabras de lujo.

Uso: VC_ASSETS=... VC_CLIP=... python3 estaticos_2026-12-21.py <carpeta_fecha>
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
def _load(name, fn):
    sp = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(__file__), fn))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
r20 = _load("r20", "reels_2026-12-20.py")
e20 = None
from vc_engine import *  # noqa

OUT = sys.argv[1]
HD, GD, PD = (os.path.join(OUT, x) for x in ("historias", "historias/guias_stickers", "portadas"))
for d in (HD, GD, PD): os.makedirs(d, exist_ok=True)
PINK = (236, 72, 153)
LOGO, LOGO_W = r20.LOGO, r20.LOGO_W
GOLD = (214, 178, 84)

def canvas(bg):
    return Image.new("RGBA", (W, H), bg + (255,))

def T(c, xy, s, kind, size, fill, anchor="ma"):
    draw_text(c, xy, s, font(kind, size), fill, 1.0, anchor)

def spaced(c, y, s, kind, size, fill, track=6):
    r20.spaced(c, W / 2, y, s, font(kind, size), fill, 1.0, track)

def save(c, name, zones=()):
    c.convert("RGB").save(os.path.join(HD, name + ".jpg"), quality=92)
    if zones:
        g = c.copy(); d = ImageDraw.Draw(g)
        for (x0, y0, x1, y1, lab) in zones:
            for x in range(int(x0), int(x1), 28):
                d.line((x, y0, min(x + 14, x1), y0), fill=PINK, width=5); d.line((x, y1, min(x + 14, x1), y1), fill=PINK, width=5)
            for y in range(int(y0), int(y1), 28):
                d.line((x0, y, x0, min(y + 14, y1)), fill=PINK, width=5); d.line((x1, y, x1, min(y + 14, y1)), fill=PINK, width=5)
            f = font("bold", 30); tw = text_w(f, lab)
            d.rectangle((x0, y0 - 46, x0 + tw + 24, y0), fill=PINK)
            d.text((x0 + 12, y0 - 42), lab, font=f, fill=WHITE)
        g.convert("RGB").save(os.path.join(GD, name + "_GUIA.jpg"), quality=88)

def small_logo(c, dark=False):
    paste_logo(c, LOGO_W if dark else LOGO, 200, W / 2, 150)

# H1 · Gancho
c = canvas(NAVY); small_logo(c, True)
spaced(c, 540, "LUNES 21 DE DICIEMBRE", "body", 32, SKY)
T(c, (W / 2, 640), "Faltan 3 días", "title", 108, WHITE)
T(c, (W / 2, 765), "para Navidad.", "title", 108, WHITE)
T(c, (W / 2, 925), "Y 10 para Año Nuevo.", "body", 48, SKY)
ImageDraw.Draw(c).line((W / 2 - 60, 1050, W / 2 + 60, 1050), fill=SKY, width=2)
T(c, (W / 2, 1090), "Hoy decides tú: 3 votaciones rápidas.", "body", 40, WHITE)
spaced(c, 1450, "TOCA PARA SEGUIR", "bold", 34, WHITE)
save(c, "H1_Gancho")

# H2 · Encuesta: brillo o mate para el 31 (sin modelos)
c = canvas(IVORY); small_logo(c)
spaced(c, 380, "NOCHE DEL 31", "bold", 34, NAVY)
T(c, (W / 2, 450), "¿Brillo", "title", 104, NAVY); T(c, (W / 2, 565), "o mate?", "title", 104, NAVY)
d = ImageDraw.Draw(c)
# A: bloque navy con destellos (estrellas de la marca)
d.rounded_rectangle((72, 760, 528, 1220), 28, fill=NAVY)
for (x, y, r) in [(200, 880, 30), (390, 940, 20), (290, 1040, 38), (430, 1090, 16), (160, 1080, 14), (420, 830, 12)]:
    star(c, x, y, r, GOLD if r > 18 else WHITE)
T(c, (300, 1150), "A · BRILLO", "bold", 34, WHITE)
# B: bloque cielo con textura mate (lineas finas)
d.rounded_rectangle((552, 760, 1008, 1220), 28, fill=SKY)
for y in range(800, 1110, 14):
    d.line((592, y, 968, y), fill=(146, 171, 196), width=2)
T(c, (780, 1150), "B · MATE", "bold", 34, NAVY)
save(c, "H2_Encuesta_brillo_o_mate", [(140, 1300, 940, 1520, "ENCUESTA")])

# H3 · Presentacion educativa: como leer una ficha (sin modelos, sin producto real)
c = canvas(IVORY); small_logo(c)
spaced(c, 330, "ANTES DE ESCRIBIRNOS", "bold", 34, NAVY)
T(c, (W / 2, 390), "Así se lee", "title", 96, NAVY); T(c, (W / 2, 500), "una prenda", "title", 96, NAVY)
d = ImageDraw.Draw(c)
d.rounded_rectangle((110, 680, 970, 1440), 28, fill=WHITE, outline=SKY, width=3)
rows = [("ESTADO", "Segunda mano o nueva"), ("TALLA", "Etiqueta + medidas reales en cm"),
        ("DETALLES", "Color, tela y cualquier marca de uso"), ("PRECIO", "Segunda mano: $22.000 · nueva: el suyo"),
        ("CÓDIGO", "Escríbelo por DM para pedirla")]
for k, (a, b) in enumerate(rows):
    y = 730 + k * 138
    T(c, (160, y), a, "bold", 30, NAVY, "la")
    T(c, (160, y + 44), b, "body", 38, NAVY, "la")
    if k < len(rows) - 1:
        d.line((160, y + 110, 920, y + 110), fill=(225, 220, 208), width=2)
T(c, (W / 2, 1490), "Todo esto lo verás en cada historia de prenda.", "body", 34, NAVY)
T(c, (W / 2, 1545), "Si falta un dato, pregúntanos: te respondemos por DM.", "body", 30, NAVY)
save(c, "H3_Presentacion_asi_se_lee_una_prenda")

# H4 · Deslizador (solo bajo del vestido en movimiento, sin rostro ni torso)
c = canvas(IVORY)
tex = r20.crop(r20.src(1.6), .5, .92, 2.3, (W, 1100)); c.paste(tex, (0, 0))
d = ImageDraw.Draw(c); d.rectangle((0, 1100, W, H), fill=IVORY)
small_logo(c, True)
T(c, (W / 2, 1150), "¿Qué tanto te ayuda ver", "title", 66, NAVY)
T(c, (W / 2, 1230), "la prenda en movimiento?", "title", 66, NAVY)
T(c, (W / 2, 1050), "Visualización con IA", "body", 24, WHITE)
save(c, "H4_Deslizador_movimiento", [(140, 1370, 940, 1550, "DESLIZADOR 🎬")])

# H5 · Caja de preguntas
c = canvas(SKY); small_logo(c)
spaced(c, 470, "PARA EL 24 O EL 31", "bold", 34, NAVY)
T(c, (W / 2, 540), "¿Qué te falta", "title", 100, NAVY); T(c, (W / 2, 655), "para tu look?", "title", 100, NAVY)
T(c, (W / 2, 830), "Cuéntanos prenda + color + talla.", "body", 40, NAVY)
T(c, (W / 2, 880), "Con tus respuestas elegimos las próximas prendas.", "body", 32, NAVY)
save(c, "H5_Caja_preguntas", [(140, 1050, 940, 1400, "PREGUNTAS")])

# H6 · Juego: quiz de tradicion de Año Nuevo
c = canvas(IVORY); small_logo(c)
spaced(c, 340, "QUIZ DE AÑO NUEVO", "bold", 34, NAVY)
T(c, (W / 2, 400), "Según la tradición,", "title", 80, NAVY)
T(c, (W / 2, 495), "¿qué color se usa el 31", "title", 72, NAVY)
T(c, (W / 2, 580), "para la buena suerte?", "title", 72, NAVY)
d = ImageDraw.Draw(c)
for k, (col, lab) in enumerate([((178, 34, 52), "Rojo"), ((236, 196, 48), "Amarillo"), ((46, 125, 80), "Verde")]):
    cx = 220 + k * 320
    d.ellipse((cx - 85, 760, cx + 85, 930), fill=col, outline=(200, 196, 186), width=2)
    T(c, (cx, 950), lab, "bold", 34, NAVY)
T(c, (W / 2, 1600), "La respuesta, mañana en historias.", "body", 32, NAVY)
save(c, "H6_Quiz_color_del_31", [(140, 1100, 940, 1500, "QUIZ")])

# H7 · Oferta vigente (regla del manual) + medidor de demanda
c = canvas(NAVY); small_logo(c, True)
spaced(c, 400, "CLOSET SALE", "bold", 36, SKY)
T(c, (W / 2, 480), "$22.000", "bold", 200, WHITE)
spaced(c, 740, "POR PRENDA · SEGUNDA MANO", "bold", 40, WHITE)
T(c, (W / 2, 830), "Las prendas nuevas tienen su precio en cada historia.", "body", 34, WHITE)
T(c, (W / 2, 900), "Compra por DM con el código · reserva de 5 minutos", "body", 34, SKY)
T(c, (W / 2, 948), "Pago por Nequi · envíos a todo Colombia", "body", 34, SKY)
T(c, (W / 2, 1070), "¿Quieres un Closet Sale antes del 31?", "title", 58, WHITE)
save(c, "H7_Oferta_Closet_Sale", [(140, 1200, 940, 1440, "ENCUESTA")])

# H8 · Cierre DM
c = canvas(IVORY); paste_logo(c, LOGO, 300, W / 2, 380)
T(c, (W / 2, 700), "Responde esta historia con", "body", 44, NAVY)
T(c, (W / 2, 770), "31", "bold", 220, NAVY)
T(c, (W / 2, 1040), "y te mostramos lo disponible en tu talla.", "body", 40, NAVY)
ImageDraw.Draw(c).line((W / 2 - 60, 1150, W / 2 + 60, 1150), fill=NAVY, width=2)
T(c, (W / 2, 1190), "Moda para tu estilo, a tu ritmo.", "title", 54, NAVY)
spaced(c, 1450, "@VALENGCLOSET", "bold", 34, NAVY)
save(c, "H8_Cierre_DM_31")

# ---------------- Portadas
def portada(base, lines, kicker, name, size=120):
    c = r20.top_scrim(base.convert("RGBA"), 900, .6)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    spaced(L, 330, kicker, "bold", 36, WHITE)
    for i, s in enumerate(lines):
        T(L, (W / 2, 400 + i * 130), s, "title", size, WHITE)
    T(L, (W / 2, 1600), "Visualización con IA · look de referencia", "body", 26, WHITE)
    c.alpha_composite(L); c.convert("RGB").save(os.path.join(PD, name + ".jpg"), quality=92)

# Portada 1: navy + cuerpo entero reducido (sin plano medio del torso)
c = canvas(NAVY)
c.paste(r20.src(1.2).resize((560, 996), Image.LANCZOS), ((W - 560) // 2, 840))
spaced(c, 250, "CUENTA REGRESIVA AL 24", "bold", 36, SKY)
T(c, (W / 2, 330), "Faltan", "title", 140, WHITE); T(c, (W / 2, 485), "3 días", "title", 140, WHITE)
T(c, (W / 2, 690), "¿Y tu look?", "body", 46, WHITE)
T(c, (W / 2, 1860), "Visualización con IA · look de referencia", "body", 24, WHITE)
c.convert("RGB").save(os.path.join(PD, "Portada_Reel1_Faltan_3_dias.jpg"), quality=92)
portada(r20.crop(r20.src(4.4), .5, .80, 2.4), ["¿A dónde", "lo llevas?"], "1 · 2 · 3 — VOTA", "Portada_Reel2_A_donde_lo_llevas")
# Portada 3: fondo marfil + ventana de rostro (por encima del escote)
c = canvas(IVORY); fx, fy = r20.face_c(3.4)
c.paste(r20.crop(r20.src(3.4), fx, fy + .01, 1.9, (W, 860)), (0, 1060))
spaced(c, 300, "5 PREGUNTAS · 5 RESPUESTAS", "bold", 36, NAVY)
T(c, (W / 2, 380), "Antes de", "title", 130, NAVY); T(c, (W / 2, 520), "comprar", "title", 130, NAVY)
T(c, (W / 2, 720), "Precio, pago, reserva y envío.", "body", 40, NAVY)
T(c, (W - 40, 1880), "Visualización con IA", "body", 24, WHITE, "ra")
c.convert("RGB").save(os.path.join(PD, "Portada_Reel3_Preguntas_antes_de_comprar.jpg"), quality=92)
print("ok")
