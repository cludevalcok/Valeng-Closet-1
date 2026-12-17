# -*- coding: utf-8 -*-
"""Historias (8) y portadas (3) del 17-12-2026. Ejecutar: python3 produccion/2026-12-17/_fuente/historias_portadas.py"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "_motor"))
from motor import *

extraer_recursos()
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HIS = os.path.join(BASE, "historias"); POR = os.path.join(BASE, "portadas")
os.makedirs(HIS, exist_ok=True); os.makedirs(POR, exist_ok=True)

O = lambda n: f"07_ceo_outfits/modelos/CEO_Outfit_{n}.jpg"
CEO_SONRISA = "06_ceo_v4/modelos/CEO_05_Sonrisa.jpg"
AVISO = "Looks conceptuales creados con IA · no disponibles a la venta"


def bg_photo(rel, cx=0.5, cy=0.45, z=1.0):
    return Photo(rel, 1, (cx, cy, z), (cx, cy, z)).frame(0).convert("RGBA")


def bg_card(color, pattern, op=0.10):
    return Card(1, color, pattern, op).frame(0).convert("RGBA")


def put(im, layer, x, y):
    if x == "c":
        x = (W - layer.width) // 2
    im.alpha_composite(layer, (int(x), int(y)))
    return layer.height


def fit_photo(rel, w, h, cy=0.3):
    src = Image.open(R(rel)).convert("RGB")
    s = max(w / src.width, h / src.height)
    r = src.resize((math.ceil(src.width * s), math.ceil(src.height * s)), Image.LANCZOS)
    x0 = (r.width - w) // 2; y0 = int((r.height - h) * cy)
    r = r.crop((x0, y0, x0 + w, y0 + h)).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=255)
    r.putalpha(m)
    return r


def logo_chip(im, dark=False, y=262):
    lg = logo(220, "logo_monocromatico_blanco" if dark else "logo_principal_transparente")
    if dark:
        put(im, lg, "c", y)
    else:
        put(im, panel(lg, IVORY + (235,), pad=(24, 14), radius=22), "c", y - 14)


def aviso(im, y=1550, dark=False):
    t = text_layer(AVISO, "body", 26, WHITE, maxw=900)
    put(im, panel(t, NAVY + (210,), pad=(18, 6), radius=14), "c", y)


def zona(im, box, label):
    """Versión guía: recuadro discontinuo donde va el sticker nativo."""
    g = im.copy(); d = ImageDraw.Draw(g)
    x0, y0, x1, y1 = box
    for x in range(x0, x1, 28):
        d.line((x, y0, min(x + 16, x1), y0), fill=(220, 40, 90), width=5); d.line((x, y1, min(x + 16, x1), y1), fill=(220, 40, 90), width=5)
    for y in range(y0, y1, 28):
        d.line((x0, y, x0, min(y + 16, y1)), fill=(220, 40, 90), width=5); d.line((x1, y, x1, min(y + 16, y1)), fill=(220, 40, 90), width=5)
    t = text_layer("ZONA STICKER: " + label, "body_b", 30, WHITE, maxw=x1 - x0 - 20)
    g.alpha_composite(panel(t, (220, 40, 90, 230), pad=(14, 6), radius=10), (x0 + 10, y0 + 10))
    return g


historias = []

def save(n, slug, im, box=None, sticker=None):
    f = os.path.join(HIS, f"H{n}_{slug}.png"); im.convert("RGB").save(f, optimize=True)
    rec = {"archivo": os.path.basename(f), "sticker": sticker, "zona_px": box}
    if box:
        g = os.path.join(HIS, "guias", f"H{n}_{slug}_GUIA.jpg"); os.makedirs(os.path.dirname(g), exist_ok=True)
        zona(im, box, sticker).convert("RGB").save(g, quality=85)
        rec["guia"] = "guias/" + os.path.basename(g)
    historias.append(rec)


# H1 · Gancho
im = bg_photo(O("06_Ocasion_Especial"), cy=0.42, z=1.05)
blk = stack([text_layer("Valentina tiene 4 looks para la cena del 24…", "title", 74, NAVY, maxw=860),
             text_layer("…y no sabe cuál elegir. ¿La ayudas?", "body_b", 46, NAVY, maxw=860)], gap=22)
put(im, panel(blk, IVORY + (240,), pad=(44, 36)), "c", 1130)
put(im, pill("Toca para seguir  →", size=40), "c", 1478)
aviso(im, 1560)
save(1, "gancho_cena_del_24", im)

# H2 · Encuesta entre dos prendas (looks)
im = bg_card(IVORY, "pattern_marfil")
put(im, text_layer("¿Azul profundo o vino?", "title", 86, NAVY, maxw=930), "c", 262)
put(im, text_layer("Look para la cena del 24", "body", 40, NAVY), "c", 372)
a = fit_photo(O("04_Cena"), 450, 760, 0.08); b = fit_photo(O("05_Cena_Romantica"), 450, 760, 0.08)
put(im, a, 72, 450); put(im, b, W - 72 - 450, 450)
put(im, pill("AZUL", size=36), 72 + 24, 450 + 760 - 86); put(im, pill("VINO", size=36), W - 72 - 450 + 24, 450 + 760 - 86)
aviso(im, 1560)
save(2, "encuesta_azul_o_vino", im, (190, 1250, 890, 1520), "ENCUESTA (Azul / Vino)")

# H3 · Presentación de producto → formato educativo (sin inventario cargado aún)
im = bg_card(IVORY, "pattern_marfil")
logo_chip(im)
put(im, text_layer("Así se ve una prenda en nuestras historias", "title", 72, NAVY, maxw=900), "c", 400)
ph = fit_photo("05_recursos_tienda/fotografias/03_Rack.png", 936, 470, 0.4); put(im, ph, 72, 600)
rows = [pill("SEGUNDA MANO  ·  NUEVA", size=34),
        text_layer("Nombre de la prenda", "body", 56, NAVY),
        text_layer("Precio en COP", "body_b", 78, NAVY),
        text_layer("Talla  ·  Código de la prenda", "body", 36, NAVY),
        text_layer("Escríbenos por DM con el código", "body_b", 40, NAVY)]
hh = put(im, panel(stack(rows, gap=12), WHITE, pad=(56, 30), outline=SKY), "c", 1100)
put(im, text_layer("Ejemplo de formato: no es una prenda disponible", "body", 28, NAVY), "c", 1100 + hh + 20)
save(3, "asi_se_ve_una_prenda_formato", im)

# H4 · Deslizador de emojis
im = bg_photo(O("06_Ocasion_Especial"), cy=0.4, z=1.12)
put(im, panel(text_layer("Califica el look de gala de nuestra CEO", "title", 64, NAVY, maxw=860), IVORY + (240,), pad=(40, 26)), "c", 262)
aviso(im, 1560)
save(4, "slider_look_de_gala", im, (190, 1300, 890, 1500), "DESLIZADOR DE EMOJI 😍")

# H5 · Caja de preguntas
im = bg_card(NAVY, "pattern_azul", 0.12)
logo_chip(im, dark=True)
face = Image.open(R(CEO_SONRISA)).convert("RGB")
face = face.crop((112, 160, 912, 960)).resize((400, 400), Image.LANCZOS).convert("RGBA")
m = Image.new("L", (400, 400), 0); ImageDraw.Draw(m).ellipse((0, 0, 399, 399), fill=255); face.putalpha(m)
ring = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, 419, 419), fill=SKY); ring.alpha_composite(face, (10, 10))
put(im, ring, "c", 420)
put(im, text_layer("¿Qué prendas quieres ver en el próximo Closet Sale?", "title", 66, WHITE, maxw=880), "c", 880)
put(im, text_layer("Valentina lee todas las respuestas", "body", 38, IVORY, maxw=880), "c", 1110)
put(im, text_layer("Imagen creada con IA", "body", 26, IVORY), "c", 1560)
save(5, "caja_preguntas_proximo_closet_sale", im, (190, 1180, 890, 1500), "CAJA DE PREGUNTAS")

# H6 · Juego: quiz de looks
im = bg_card(IVORY, "pattern_marfil")
put(im, text_layer("Adivina: ¿cuál usó para su reunión de negocios?", "title", 64, NAVY, maxw=930), "c", 262)
xs = [72, 72 + 300 + 18, 72 + 2 * (300 + 18)]
for x, (lk, l) in zip(xs, [("01_Pijama", "A"), ("02_Reunion", "B"), ("08_Deportiva", "C")]):
    p = fit_photo(O(lk), 300, 560, 0.05); put(im, p, x, 470)
    put(im, pill(l, size=40), x + 18, 470 + 560 - 84)
aviso(im, 1560)
save(6, "quiz_look_reunion", im, (190, 1080, 890, 1520), "QUIZ (A / B / C · correcta: B)")

# H7 · Oferta comercial vigente (regla de precio confirmada en manual v3)
im = bg_card(IVORY, "pattern_marfil")
y = 262 + put(im, text_layer("Así funcionan nuestros precios", "title", 72, NAVY, maxw=940), "c", 262) + 30
b1 = stack([pill("SEGUNDA MANO", size=36), text_layer("$22.000", "body_b", 108, NAVY),
            text_layer("por prenda en la dinámica Closet Sale", "body", 36, NAVY)], gap=8)
b2 = stack([pill("NUEVA", fill=SKY, color=NAVY, size=36), text_layer("Precio individual", "body_b", 66, NAVY),
            text_layer("confirmado en cada historia", "body", 36, NAVY)], gap=8)
bw = max(b1.width, b2.width)
y += put(im, panel(b1, WHITE, pad=(56 + (bw - b1.width) // 2, 26), outline=SKY), "c", y) + 24
y += put(im, panel(b2, WHITE, pad=(56 + (bw - b2.width) // 2, 26), outline=SKY), "c", y) + 20
y += put(im, text_layer("Envíos a toda Colombia por Interrapidísimo", "body", 34, NAVY), "c", y) + 30
print("H7 zona desde", y)
save(7, "precios_closet_sale", im, (190, max(y, 1330), 890, 1560), "CUENTA REGRESIVA (solo con fecha confirmada)")

# H8 · Cierre CTA
im = bg_card(NAVY, "pattern_azul", 0.12)
logo_chip(im, dark=True)
put(im, text_layer("¿Te ayudamos a elegir tu look de fin de año?", "title", 80, WHITE, maxw=880), "c", 560)
put(im, text_layer("Escríbenos por DM o responde esta historia con la palabra", "body", 42, IVORY, maxw=860), "c", 850)
put(im, panel(text_layer("CLOSET", "body_b", 96, NAVY), IVORY, pad=(60, 14), radius=40), "c", 990)
put(im, text_layer("Te mostramos las prendas disponibles con precio y talla confirmados.", "body", 36, IVORY, maxw=860), "c", 1170)
save(8, "cierre_dm_closet", im, (190, 1330, 890, 1500), "ENLACE (opcional) → ig.me/m/valengcloset")

# --------------------------------------------------- Portadas (texto dentro de la zona central 4:5 / 3:4)
def portada(n, slug, im):
    f = os.path.join(POR, f"P{n}_{slug}.jpg"); im.convert("RGB").save(f, quality=92)

im = bg_photo(O("06_Ocasion_Especial"), cy=0.42, z=1.05)
blk = stack([text_layer("Un closet.", "title_b", 100, NAVY), text_layer("Todas tus ocasiones.", "title", 76, NAVY, maxw=860)], gap=6)
put(im, panel(blk, IVORY + (240,), pad=(50, 34)), "c", 1180)
put(im, text_layer("Creado con IA · looks conceptuales", "body", 26, WHITE), "c", 1560)
portada(1, "R1_un_closet_todas_tus_ocasiones", im)

im = bg_card(IVORY, "pattern_marfil")
put(im, pill("VISTE A NUESTRA CEO", size=40), "c", 262)
put(im, text_layer("¿Qué se pone para la cena del 24?", "title", 60, NAVY, maxw=940), "c", 360)
for i, lk in enumerate(["04_Cena", "05_Cena_Romantica", "06_Ocasion_Especial", "09_Casual"]):
    p = fit_photo(O(lk), 459, 520, 0.05); x = 72 + (i % 2) * (459 + 18); y = 470 + (i // 2) * (520 + 18)
    put(im, p, x, y); put(im, panel(text_layer(str(i + 1), "body_b", 48, WHITE), NAVY, pad=(26, 4), radius=36), x + 16, y + 520 - 80)
portada(2, "R2_viste_a_nuestra_ceo", im)

im = bg_photo(O("10_Closet_Sale"), cy=0.45, z=1.0)
blk = stack([text_layer("Así compras en", "title", 70, NAVY), text_layer("Valeng Closet", "title_b", 96, NAVY),
             pill("5 PASOS", size=40)], gap=12)
put(im, panel(blk, IVORY + (240,), pad=(50, 34)), "c", 1110)
put(im, text_layer("Imagen creada con IA", "body", 26, WHITE), "c", 1560)
portada(3, "R3_asi_compras", im)

json.dump(historias, open(os.path.join(HIS, "historias_manifest.json"), "w"), ensure_ascii=False, indent=1)
print("OK historias y portadas")
