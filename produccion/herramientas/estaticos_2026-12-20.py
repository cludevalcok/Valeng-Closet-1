"""Valeng Closet - historias (8 + guias de stickers) y portadas del 20-12-2026.

Feedback 17-12: encuestas SIN modelos, estetica limpia de pasarela, sin palabras de lujo.
Solo H3 y las portadas usan cuadros del clip aprobado, siempre con encuadres que no
recortan el busto y con el aviso de IA.

Uso: VC_ASSETS=... VC_CLIP=... python3 estaticos_2026-12-20.py <carpeta_fecha>
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import importlib.util
spec = importlib.util.spec_from_file_location("r20", os.path.join(os.path.dirname(__file__), "reels_2026-12-20.py"))
r20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r20)
from vc_engine import *  # noqa

OUT = sys.argv[1]
HD, GD, PD = (os.path.join(OUT, x) for x in ("historias", "historias/guias_stickers", "portadas"))
for d in (HD, GD, PD): os.makedirs(d, exist_ok=True)
PINK = (236, 72, 153)
LOGO, LOGO_W = r20.LOGO, r20.LOGO_W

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
spaced(c, 560, "DOMINGO 20 DE DICIEMBRE", "body", 32, SKY)
T(c, (W / 2, 660), "Faltan 5 días", "title", 104, WHITE)
T(c, (W / 2, 780), "para Navidad.", "title", 104, WHITE)
ImageDraw.Draw(c).line((W / 2 - 60, 960, W / 2 + 60, 960), fill=SKY, width=2)
T(c, (W / 2, 1010), "¿Ya tienes tu look del 24?", "body", 46, WHITE)
spaced(c, 1450, "TOCA PARA SEGUIR", "bold", 34, WHITE)
save(c, "H1_Gancho")

# H2 · Encuesta (sin modelos): vestido o dos piezas
c = canvas(IVORY); small_logo(c)
spaced(c, 380, "CENA DEL 24", "bold", 34, NAVY)
T(c, (W / 2, 450), "¿Vestido o", "title", 96, NAVY); T(c, (W / 2, 560), "dos piezas?", "title", 96, NAVY)
d = ImageDraw.Draw(c)
for k, (lab, bg, fg) in enumerate([("A · VESTIDO", NAVY, WHITE), ("B · DOS PIEZAS", SKY, NAVY)]):
    x0 = 72 + k * 480
    d.rounded_rectangle((x0, 760, x0 + 456, 1220), 28, fill=bg)
    cx = x0 + 228
    if k == 0:  # silueta lineal de vestido
        d.line([(cx - 40, 830), (cx - 50, 900), (cx - 95, 1120), (cx + 95, 1120), (cx + 50, 900), (cx + 40, 830)], fill=fg, width=5, joint="curve")
        d.line([(cx - 40, 830), (cx - 40, 800)], fill=fg, width=4); d.line([(cx + 40, 830), (cx + 40, 800)], fill=fg, width=4)
    else:  # top + falda/pantalon
        d.rounded_rectangle((cx - 60, 810, cx + 60, 930), 14, outline=fg, width=5)
        d.line([(cx - 65, 960), (cx - 90, 1120), (cx - 10, 1120), (cx, 1010), (cx + 10, 1120), (cx + 90, 1120), (cx + 65, 960), (cx - 65, 960)], fill=fg, width=5)
    T(c, (cx, 1150), lab, "bold", 34, fg)
save(c, "H2_Encuesta_vestido_o_dos_piezas", [(140, 1300, 940, 1520, "ENCUESTA")])

# H3 · Presentacion (look de referencia, no producto)
c = canvas(IVORY); small_logo(c)
fr = r20.crop(r20.src(0.6), .5, .45, 1.15, (700, 1000))
c.paste(fr, (190, 300))
T(c, (W / 2, 1345), "Satín + bolso claro", "title", 72, NAVY)
T(c, (W / 2, 1440), "Un look de referencia para el 24.", "body", 38, NAVY)
T(c, (W / 2, 1495), "Cuando lleguen las prendas del Closet Sale,", "body", 32, NAVY)
T(c, (W / 2, 1537), "aquí verás talla, estado y precio.", "body", 32, NAVY)
T(c, (W / 2, 1610), "Look de referencia · Visualización con IA · no es una prenda a la venta", "body", 24, NAVY)
save(c, "H3_Presentacion_look_de_referencia", [(190, 1680, 890, 1790, "MENCIÓN (opcional)")])

# H4 · Deslizador (textura, sin rostro)
c = canvas(IVORY)
tex = r20.crop(r20.src(2.2), .5, .86, 1.7, (W, 1100)); c.paste(tex, (0, 0))
d = ImageDraw.Draw(c); d.rectangle((0, 1100, W, H), fill=IVORY)
small_logo(c, True)
T(c, (W / 2, 1150), "¿Cuánto te gusta el satín", "title", 70, NAVY)
T(c, (W / 2, 1235), "para las fiestas?", "title", 70, NAVY)
T(c, (W / 2, 1050), "Visualización con IA", "body", 24, WHITE)
save(c, "H4_Deslizador_satin", [(140, 1370, 940, 1550, "DESLIZADOR 😍")])

# H5 · Caja de preguntas
c = canvas(SKY); small_logo(c)
spaced(c, 470, "PARA REGALAR O ESTRENAR", "bold", 34, NAVY)
T(c, (W / 2, 540), "¿Qué prenda", "title", 100, NAVY); T(c, (W / 2, 655), "estás buscando?", "title", 100, NAVY)
T(c, (W / 2, 830), "Cuéntanos prenda + color + talla.", "body", 40, NAVY)
T(c, (W / 2, 880), "Tus respuestas nos ayudan a elegir las próximas prendas.", "body", 32, NAVY)
save(c, "H5_Caja_preguntas", [(140, 1050, 940, 1400, "PREGUNTAS")])

# H6 · Juego: paleta para el 31 (encuesta de 4 opciones)
c = canvas(IVORY); small_logo(c)
spaced(c, 340, "JUEGO DE AÑO NUEVO", "bold", 34, NAVY)
T(c, (W / 2, 400), "Elige tu paleta", "title", 96, NAVY); T(c, (W / 2, 510), "para el 31", "title", 96, NAVY)
pal = [("A", "Negro + dorado", (22, 22, 24), (196, 160, 84)), ("B", "Blanco total", (250, 250, 247), (232, 228, 218)),
       ("C", "Azul noche + plata", NAVY, (192, 196, 204)), ("D", "Champaña + nude", (231, 214, 182), (214, 180, 156))]
d = ImageDraw.Draw(c)
for k, (L_, name, c1, c2) in enumerate(pal):
    x0 = 72 + (k % 2) * 480; y0 = 690 + (k // 2) * 330
    d.rounded_rectangle((x0, y0, x0 + 456, y0 + 230), 24, fill=c1, outline=(200, 196, 186), width=2)
    d.rounded_rectangle((x0 + 300, y0 + 30, x0 + 426, y0 + 200), 18, fill=c2, outline=(200, 196, 186), width=2)
    T(c, (x0 + 40, y0 + 40), L_, "title", 90, WHITE if k in (0, 2) else NAVY, "la")
    T(c, (x0 + 228, y0 + 245), name, "bold", 32, NAVY)
save(c, "H6_Juego_paleta_del_31", [(140, 1380, 940, 1640, "ENCUESTA 4 OPCIONES")])

# H7 · Oferta vigente (regla del manual)
c = canvas(NAVY); small_logo(c, True)
spaced(c, 430, "CLOSET SALE", "bold", 36, SKY)
T(c, (W / 2, 520), "$22.000", "bold", 200, WHITE)
spaced(c, 780, "POR PRENDA · SEGUNDA MANO", "bold", 40, WHITE)
T(c, (W / 2, 880), "Las prendas nuevas tienen su precio en cada historia.", "body", 34, WHITE)
T(c, (W / 2, 960), "Compra por DM con el código · reserva de 5 minutos", "body", 34, SKY)
T(c, (W / 2, 1008), "Pago por Nequi · envíos a todo Colombia", "body", 34, SKY)
save(c, "H7_Oferta_Closet_Sale", [(140, 1180, 940, 1420, "ENCUESTA")])

# H8 · Cierre DM
c = canvas(IVORY); paste_logo(c, LOGO, 300, W / 2, 380)
T(c, (W / 2, 700), "Responde esta historia con", "body", 44, NAVY)
T(c, (W / 2, 780), "REGALO", "bold", 150, NAVY)
T(c, (W / 2, 990), "y te mostramos lo disponible en tu talla.", "body", 40, NAVY)
ImageDraw.Draw(c).line((W / 2 - 60, 1100, W / 2 + 60, 1100), fill=NAVY, width=2)
T(c, (W / 2, 1140), "Moda para tu estilo, a tu ritmo.", "title", 54, NAVY)
spaced(c, 1450, "@VALENGCLOSET", "bold", 34, NAVY)
save(c, "H8_Cierre_DM_REGALO")

# ---------------- Portadas
def portada(base, lines, kicker, name, dark_scrim=True):
    c = base.convert("RGBA")
    if dark_scrim: c = r20.top_scrim(c, 900, .6)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    spaced(L, 330, kicker, "bold", 36, WHITE)
    for i, s in enumerate(lines):
        T(L, (W / 2, 400 + i * 130), s, "title", 120, WHITE)
    T(L, (W / 2, 1600), "Visualización con IA", "body", 26, WHITE)
    c.alpha_composite(L); c.convert("RGB").save(os.path.join(PD, name + ".jpg"), quality=92)

portada(r20.crop(r20.src(2.4), .5, .84, 2.0), ["Pasarela", "de domingo"], "VALENG CLOSET", "Portada_Reel1_Pasarela_de_domingo")
portada(r20.crop(r20.src(0.3), .5, .47, 1.0), ["5 errores", "para el 24"], "GUÁRDALO", "Portada_Reel2_5_errores_para_el_24")
portada(r20.crop(r20.src(4.6), .5, .80, 2.5), ["Regalos del", "Closet Sale"], "SEGUNDA MANO · $22.000 POR PRENDA", "Portada_Reel3_Regalos_Closet_Sale")
print("ok")
