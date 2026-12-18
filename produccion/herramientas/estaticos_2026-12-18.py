"""Portadas e historias del 18-12-2026. VC_ASSETS=<carpeta> python3 estaticos_2026-12-18.py <salida>"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *

OUT = sys.argv[1]
for d in ("portadas", "historias", "historias/guias_stickers"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
V = "07_ceo_outfits/modelos/"
LOGO = "01_identidad/logotipos/logo_principal_transparente.png"
LOGO_W = "01_identidad/logotipos/logo_monocromatico_blanco.png"
TAG_CEO = "Visualización con IA · looks conceptuales, no son prendas a la venta"

def wrap(s, f, maxw):
    lines, cur = [], ""
    for w_ in s.split():
        test = (cur + " " + w_).strip()
        if text_w(f, test) <= maxw: cur = test
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def ctext(L, y, s, f, fill, maxw=900, lh=1.18):
    lines = wrap(s, f, maxw)
    for i, ln in enumerate(lines):
        draw_text(L, (W / 2, y + i * f.size * lh), ln, f, fill, 1, "ma")
    return y + len(lines) * f.size * lh

def photo(fr, path, box, z=1.0, c=(0.5, 0.45), r=28):
    x0, y0, x1, y1 = box
    im = kenburns(img(path), 0, z, z, c, c, size=(x1 - x0, y1 - y0))
    fr.paste(im, (x0, y0), rounded_mask((x1 - x0, y1 - y0), r))

def base(bg=IVORY):
    return Image.new("RGBA", (W, H), bg + (255,))

def finish(fr, L, name, zones=()):
    fr.alpha_composite(L)
    fr.convert("RGB").save(os.path.join(OUT, name), quality=95)
    g = fr.copy(); gd = ImageDraw.Draw(g)
    for (box, label) in zones:
        x0, y0, x1, y1 = box
        for x in range(int(x0), int(x1), 28):
            gd.line((x, y0, min(x + 14, x1), y0), fill=(220, 40, 90), width=5); gd.line((x, y1, min(x + 14, x1), y1), fill=(220, 40, 90), width=5)
        for y in range(int(y0), int(y1), 28):
            gd.line((x0, y, x0, min(y + 14, y1)), fill=(220, 40, 90), width=5); gd.line((x1, y, x1, min(y + 14, y1)), fill=(220, 40, 90), width=5)
        gd.text(((x0 + x1) / 2, (y0 + y1) / 2), label, font=font("bold", 36), fill=(220, 40, 90), anchor="mm")
    if zones:
        g.convert("RGB").save(os.path.join(OUT, "historias/guias_stickers", name.split("/")[-1].replace(".jpg", "_GUIA.jpg")), quality=85)

# ================= PORTADAS (zona segura de grilla 3:4 y 1:1 centrada) =================
def cover(name, path, c, kicker, title, sub, z=1.0):
    fr = kenburns(img(path), 0, z, z, c, c).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font("title", 100); lines = wrap(title, f, 860)
    h = 70 + 60 + len(lines) * 118 + 80 + 120
    y0 = 1100
    panel(L, (72, y0, W - 72, y0 + h), NAVY, 0.92, r=32)
    fr.alpha_composite(L); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 210, W / 2, y0 + 34)
    y0 += 120
    draw_text(L, (W / 2, y0 + 50), kicker, font("bold", 38), SKY, 1, "ma")
    for i, ln in enumerate(lines):
        draw_text(L, (W / 2, y0 + 110 + i * 118), ln, f, WHITE, 1, "ma")
    draw_text(L, (W / 2, y0 + 130 + len(lines) * 118), sub, font("body", 38), WHITE, 1, "ma")
    fr.alpha_composite(L)
    fr.convert("RGB").save(os.path.join(OUT, "portadas", name), quality=95)

# ================= HISTORIAS =================
def s1():
    fr = kenburns(img("06_ceo_v4/modelos/CEO_05_Sonrisa.jpg"), 0, 1.08, 1.08, (0.5, 0.36), (0.5, 0.36)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 1060, W - 72, 1530), NAVY, 0.92, r=32)
    fr.alpha_composite(L); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 200, W / 2, 1095)
    draw_text(L, (W / 2, 1225), "ESTA SEMANA", font("bold", 40), SKY, 1, "ma")
    ctext(L, 1290, "Tú vistes a nuestra CEO", font("title", 84), WHITE)
    draw_text(L, (W / 2, 1465), "Toca para ver los looks  →", font("body", 40), WHITE, 1, "ma")
    ai_tag(L, "Valentina, CEO de Valeng Closet · imagen con IA", y=1560)
    finish(fr, L, "historias/H1_Gancho.jpg")

def s2():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO, 200, W / 2, 255)
    ctext(L, 400, "Cena de fin de año:", font("title", 80), NAVY)
    photo(fr, V + "CEO_Outfit_04_Cena.jpg", (72, 560, 532, 1250), 1.05, (0.5, 0.5))
    photo(fr, V + "CEO_Outfit_05_Cena_Romantica.jpg", (548, 560, 1008, 1250), 1.05, (0.5, 0.5))
    for x, t in ((302, "A · Azul"), (778, "B · Vino")):
        panel(L, (x - 130, 1215, x + 130, 1285), NAVY, 1, r=35)
        draw_text(L, (x, 1250), t, font("bold", 38), WHITE, 1, "mm")
    ai_tag(L, TAG_CEO, y=1560)
    finish(fr, L, "historias/H2_Encuesta.jpg", [((190, 1320, 890, 1520), "STICKER ENCUESTA")])

def s3():
    fr = base(NAVY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 200, W / 2, 255)
    photo(fr, V + "CEO_Outfit_08_Deportiva.jpg", (300, 400, 780, 1120), 1.0, (0.5, 0.5))
    draw_text(L, (W / 2, 1150), "CATEGORÍA PROTAGONISTA", font("bold", 40), SKY, 1, "ma")
    ctext(L, 1200, "Shorts deportivos", font("title", 88), WHITE)
    ctext(L, 1320, "Revisamos largo, pretina y costuras antes de publicar. Talla, medidas y precio en la historia de cada prenda.", font("body", 36), WHITE, maxw=880, lh=1.3)
    draw_text(L, (W / 2, 1490), "Disponibilidad según cada dinámica", font("body", 30), SKY, 1, "ma")
    ai_tag(L, TAG_CEO, y=1570, dark=False)
    finish(fr, L, "historias/H3_Presentacion_categoria.jpg")

def s4():
    fr = kenburns(img(V + "CEO_Outfit_09_Casual.jpg"), 0, 1.0, 1.0, (0.5, 0.45), (0.5, 0.45)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 250, W - 72, 430), NAVY, 0.92, r=32)
    ctext(L, 280, "Califica este look casual", font("title", 70), WHITE)
    draw_text(L, (W / 2, 368), "Denim + básico marfil", font("body", 36), SKY, 1, "ma")
    ai_tag(L, TAG_CEO, y=1560)
    finish(fr, L, "historias/H4_Deslizador.jpg", [((140, 1340, 940, 1520), "STICKER DESLIZADOR")])

def s5():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    photo(fr, "06_ceo_v4/modelos/CEO_02_Retrato_Tatuajes.jpg", (72, 250, 1008, 900), 1.1, (0.5, 0.3))
    ctext(L, 950, "Pregúntanos lo que quieras", font("title", 78), NAVY)
    ctext(L, 1150, "Tallas · cómo comprar · envíos · estado de las prendas", font("body", 36), NAVY)
    ai_tag(L, "Valentina, CEO de Valeng Closet · imagen con IA", y=1560)
    finish(fr, L, "historias/H5_Caja_preguntas.jpg", [((170, 1230, 910, 1530), "STICKER PREGUNTAS")])

def s6():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ctext(L, 255, "Tu look de diciembre", font("title", 80), NAVY)
    looks = [("CEO_Outfit_03_Almuerzo.jpg", "1"), ("CEO_Outfit_09_Casual.jpg", "2"), ("CEO_Outfit_04_Cena.jpg", "3"), ("CEO_Outfit_06_Ocasion_Especial.jpg", "4")]
    pw, ph = 452, 470
    for i, (p, n) in enumerate(looks):
        x0 = 72 + (i % 2) * (pw + 32); y0 = 380 + (i // 2) * (ph + 24)
        photo(fr, V + p, (x0, y0, x0 + pw, y0 + ph), 1.15, (0.5, 0.4), r=24)
        ImageDraw.Draw(L).ellipse((x0 + 18, y0 + 18, x0 + 98, y0 + 98), fill=NAVY + (255,))
        draw_text(L, (x0 + 58, y0 + 58), n, font("titleb", 54), WHITE, 1, "mm")
    ai_tag(L, TAG_CEO, y=1560)
    finish(fr, L, "historias/H6_Juego_elige_look.jpg", [((140, 1380, 940, 1545), "STICKER ENCUESTA 4 OPCIONES")])

def s7():
    fr = base(NAVY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 220, W / 2, 255)
    draw_text(L, (W / 2, 450), "ASÍ FUNCIONA NUESTRA DINÁMICA", font("bold", 38), SKY, 1, "ma")
    draw_text(L, (W / 2, 510), "Closet Sale", font("title", 104), WHITE, 1, "ma")
    panel(L, (100, 700, W - 100, 1030), IVORY, 1, r=28)
    draw_text(L, (W / 2, 750), "SEGUNDA MANO", font("bold", 42), NAVY, 1, "ma")
    draw_text(L, (W / 2, 810), "$22.000", font("bold", 108), NAVY, 1, "ma")
    draw_text(L, (W / 2, 950), "COP por prenda", font("body", 40), NAVY, 1, "ma")
    panel(L, (100, 1060, W - 100, 1240), NAVY, 1, r=28, outline=SKY)
    draw_text(L, (W / 2, 1090), "NUEVAS", font("bold", 42), WHITE, 1, "ma")
    draw_text(L, (W / 2, 1150), "precio en cada historia", font("title", 58), WHITE, 1, "ma")
    draw_text(L, (W / 2, 1275), "Reserva de 5 min · pago por Nequi · envíos a todo Colombia", font("body", 32), WHITE, 1, "ma")
    finish(fr, L, "historias/H7_Dinamica_Closet_Sale.jpg", [((190, 1350, 890, 1530), "STICKER RECORDATORIO*")])

def s8():
    fr = kenburns(img(V + "CEO_Outfit_10_Closet_Sale.jpg"), 0, 1.05, 1.05, (0.5, 0.4), (0.5, 0.4)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 1080, W - 72, 1540), IVORY, 0.95, r=32)
    ctext(L, 1115, "¿Quieres que te avisemos primero?", font("title", 64), NAVY)
    draw_text(L, (W / 2, 1290), "Responde esta historia con", font("body", 40), NAVY, 1, "ma")
    panel(L, (330, 1350, 750, 1450), NAVY, 1, r=50)
    draw_text(L, (W / 2, 1400), "CLOSET", font("bold", 52), WHITE, 1, "mm")
    draw_text(L, (W / 2, 1475), "y te escribimos por DM", font("body", 36), NAVY, 1, "ma")
    ai_tag(L, "Valentina, CEO · imagen con IA", y=1560)
    finish(fr, L, "historias/H8_Cierre_DM.jpg")

if __name__ == "__main__":
    cover("Portada_Reel1_Deseo.jpg", "06_ceo_v4/modelos/CEO_04_Tres_Cuartos.jpg", (0.5, 0.42), "EDITORIAL", "Tu próximo look favorito", "Moda para tu estilo, a tu ritmo")
    cover("Portada_Reel2_Viste_a_la_CEO.jpg", V + "CEO_Outfit_05_Cena_Romantica.jpg", (0.5, 0.4), "TÚ DECIDES", "Viste a nuestra CEO", "Cena de fin de año · ¿1, 2 o 3?")
    cover("Portada_Reel3_Como_comprar.jpg", V + "CEO_Outfit_10_Closet_Sale.jpg", (0.5, 0.42), "GUÍA RÁPIDA", "Así compras en el Closet Sale", "5 pasos · envíos a todo Colombia")
    for f in (s1, s2, s3, s4, s5, s6, s7, s8): f()
    print("ok")
