"""Portadas e historias del 19-12-2026. VC_ASSETS=<carpeta> python3 estaticos_2026-12-19.py <salida>"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *

OUT = sys.argv[1]
for d in ("portadas", "historias", "historias/guias_stickers"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
V = "07_ceo_outfits/modelos/"
M = "02_modelos/casting/"
LOGO = "01_identidad/logotipos/logo_principal_transparente.png"
LOGO_W = "01_identidad/logotipos/logo_monocromatico_blanco.png"
TAG_CEO = "Visualización con IA · looks conceptuales, no son prendas a la venta"
TAG_MOD = "Modelos virtuales con IA · imagen de referencia"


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


def cover(name, path, c, kicker, title, sub, z=1.0, tag=None):
    fr = kenburns(img(path), 0, z, z, c, c).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font("title", 100); lines = wrap(title, f, 860)
    h = 70 + 60 + len(lines) * 118 + 80 + 120
    y0 = 1080
    panel(L, (72, y0, W - 72, y0 + h), NAVY, 0.92, r=32)
    fr.alpha_composite(L); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 210, W / 2, y0 + 34)
    y0 += 120
    draw_text(L, (W / 2, y0 + 50), kicker, font("bold", 38), SKY, 1, "ma")
    for i, ln in enumerate(lines):
        draw_text(L, (W / 2, y0 + 110 + i * 118), ln, f, WHITE, 1, "ma")
    draw_text(L, (W / 2, y0 + 130 + len(lines) * 118), sub, font("body", 38), WHITE, 1, "ma")
    if tag:
        draw_text(L, (W / 2, 1830), tag, font("body", 24), WHITE, 0.85, "mm")
    fr.alpha_composite(L)
    fr.convert("RGB").save(os.path.join(OUT, "portadas", name), quality=95)


def cover_grid(name):
    """Portada del Reel 1: mosaico de 6 modelos + panel de titulo."""
    fr = base(IVORY)
    ms = ["06_Mia.png", "03_Naia.png", "10_Renata.png", "04_Zoe.png", "16_Andrea.png", "20_Sol.png"]
    cw, ch = 352, 560
    for i, m in enumerate(ms):
        x0 = (i % 3) * (cw + 12) + 0; y0 = (i // 3) * (ch + 12) + 0
        im = kenburns(img(M + m), 0, 1.35, 1.35, (0.5, 0.36), (0.5, 0.36), size=(cw, ch))
        fr.paste(im, (x0, y0))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font("title", 100)
    y0 = 1080
    panel(L, (72, y0, W - 72, y0 + 560), NAVY, 0.95, r=32)
    fr.alpha_composite(L); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 210, W / 2, y0 + 34)
    draw_text(L, (W / 2, y0 + 170), "JEAN + CAMISETA BLANCA", font("bold", 38), SKY, 1, "ma")
    draw_text(L, (W / 2, y0 + 230), "Un básico,", f, WHITE, 1, "ma")
    draw_text(L, (W / 2, y0 + 348), "mil estilos", f, WHITE, 1, "ma")
    draw_text(L, (W / 2, y0 + 480), "Y cómo llevarlo a tus planes de diciembre", font("body", 36), WHITE, 1, "ma")
    draw_text(L, (W / 2, 1830), "Modelos virtuales e imágenes con IA", font("body", 24), NAVY, 0.85, "mm")
    fr.alpha_composite(L)
    fr.convert("RGB").save(os.path.join(OUT, "portadas", name), quality=95)


# ================= HISTORIAS =================
def s1():
    fr = kenburns(img(V + "CEO_Outfit_07_Conferencia.jpg"), 0, 1.15, 1.15, (0.5, 0.36), (0.5, 0.36)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 1040, W - 72, 1530), NAVY, 0.93, r=32)
    fr.alpha_composite(L); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 200, W / 2, 1075)
    draw_text(L, (W / 2, 1200), "SÁBADO DE RETOS", font("bold", 40), SKY, 1, "ma")
    ctext(L, 1265, "¿Sabes vestirte para cada plan?", font("title", 76), WHITE)
    draw_text(L, (W / 2, 1470), "Hoy lo comprobamos  →", font("body", 40), WHITE, 1, "ma")
    ai_tag(L, "Valentina, CEO de Valeng Closet · imagen con IA", y=1560)
    finish(fr, L, "historias/H1_Gancho.jpg")


def s2():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO, 200, W / 2, 255)
    ctext(L, 400, "Navidad en familia:", font("title", 80), NAVY)
    photo(fr, V + "CEO_Outfit_03_Almuerzo.jpg", (72, 560, 532, 1250), 1.05, (0.5, 0.5))
    photo(fr, V + "CEO_Outfit_09_Casual.jpg", (548, 560, 1008, 1250), 1.05, (0.5, 0.5))
    for x, t in ((302, "A · Vestido"), (778, "B · Denim")):
        panel(L, (x - 150, 1215, x + 150, 1285), NAVY, 1, r=35)
        draw_text(L, (x, 1250), t, font("bold", 38), WHITE, 1, "mm")
    ai_tag(L, TAG_CEO, y=1560)
    finish(fr, L, "historias/H2_Encuesta.jpg", [((190, 1320, 890, 1520), "STICKER ENCUESTA")])


def s3():
    fr = base(NAVY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 200, W / 2, 230)
    photo(fr, M + "12_Elena.png", (290, 370, 790, 1060), 1.0, (0.5, 0.5))
    draw_text(L, (W / 2, 1090), "EL BÁSICO DE LA SEMANA", font("bold", 40), SKY, 1, "ma")
    ctext(L, 1140, "Jean + camiseta blanca", font("title", 80), WHITE)
    tips = ["Día: tenis blancos y bolso pequeño", "Almuerzo: blazer o camisa encima", "Noche: cambia la camiseta por satín"]
    for i, tp in enumerate(tips):
        y = 1265 + i * 62
        star(L, 150, y + 22, 16, SKY)
        draw_text(L, (185, y), tp, font("body", 38), WHITE, 1, "la")
    draw_text(L, (W / 2, 1470), "¿Lo tienes en tu clóset?", font("bold", 40), SKY, 1, "ma")
    ai_tag(L, TAG_MOD, y=1570, dark=False)
    finish(fr, L, "historias/H3_Presentacion_basico.jpg", [((240, 1615, 840, 1755), "ENCUESTA (opcional)")])


def s4():
    fr = kenburns(img(V + "CEO_Outfit_02_Reunion.jpg"), 0, 1.0, 1.0, (0.5, 0.45), (0.5, 0.45)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 250, W - 72, 450), NAVY, 0.93, r=32)
    ctext(L, 278, "Califica: look de oficina", font("title", 68), WHITE)
    draw_text(L, (W / 2, 375), "para la novena de la empresa", font("body", 36), SKY, 1, "ma")
    ai_tag(L, TAG_CEO, y=1560)
    finish(fr, L, "historias/H4_Deslizador.jpg", [((140, 1340, 940, 1520), "STICKER DESLIZADOR")])


def s5():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    photo(fr, "06_ceo_v4/modelos/CEO_01_Rostro.jpg", (72, 250, 1008, 880), 1.05, (0.5, 0.35))
    ctext(L, 930, "¿Qué prenda estás buscando para diciembre?", font("title", 70), NAVY)
    ctext(L, 1130, "Cuéntanos la prenda, el color y tu talla. Así sabemos qué buscar para las próximas dinámicas.", font("body", 34), NAVY, maxw=880, lh=1.3)
    ai_tag(L, "Valentina, CEO de Valeng Closet · imagen con IA", y=1570)
    finish(fr, L, "historias/H5_Caja_preguntas.jpg", [((170, 1300, 910, 1545), "STICKER PREGUNTAS")])


def s6():
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text(L, (W / 2, 250), "QUIZ · ADIVINA EL PLAN", font("bold", 40), NAVY, 1, "ma")
    ctext(L, 310, "¿Para qué es este look?", font("title", 78), NAVY)
    photo(fr, V + "CEO_Outfit_08_Deportiva.jpg", (190, 440, 890, 1270), 1.02, (0.5, 0.48))
    ai_tag(L, TAG_CEO, y=1580)
    finish(fr, L, "historias/H6_Quiz_adivina_el_plan.jpg", [((140, 1300, 940, 1560), "STICKER QUIZ")])


def s7():
    fr = base(NAVY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_logo(fr, LOGO_W, 220, W / 2, 240)
    draw_text(L, (W / 2, 420), "HAZ LA CUENTA EN EL", font("bold", 38), SKY, 1, "ma")
    draw_text(L, (W / 2, 470), "Closet Sale", font("title", 104), WHITE, 1, "ma")
    panel(L, (100, 650, W - 100, 1060), IVORY, 1, r=28)
    draw_text(L, (W / 2, 700), "SEGUNDA MANO · $22.000 C/U", font("bold", 40), NAVY, 1, "ma")
    for i in range(3):
        x = W / 2 + (i - 1) * 250
        panel(L, (x - 105, 770, x + 105, 860), NAVY, 1, r=20)
        draw_text(L, (x, 815), f"Prenda {i + 1}", font("bold", 34), WHITE, 1, "mm")
    draw_text(L, (W / 2, 880), "$66.000", font("bold", 108), NAVY, 1, "ma")
    draw_text(L, (W / 2, 1005), "COP por 3 prendas · el envío te lo confirmamos por DM", font("body", 30), NAVY, 1, "ma")
    panel(L, (100, 1090, W - 100, 1250), NAVY, 1, r=28, outline=SKY)
    draw_text(L, (W / 2, 1115), "NUEVAS", font("bold", 40), WHITE, 1, "ma")
    draw_text(L, (W / 2, 1170), "precio en cada historia", font("title", 54), WHITE, 1, "ma")
    finish(fr, L, "historias/H7_Oferta_Closet_Sale.jpg", [((190, 1320, 890, 1520), "STICKER RECORDATORIO*")])


def s8():
    fr = kenburns(img(V + "CEO_Outfit_10_Closet_Sale.jpg"), 0, 1.05, 1.05, (0.5, 0.4), (0.5, 0.4)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel(L, (72, 1060, W - 72, 1540), IVORY, 0.95, r=32)
    ctext(L, 1095, "Que no te ganen tu prenda", font("title", 66), NAVY)
    draw_text(L, (W / 2, 1270), "Responde esta historia con", font("body", 40), NAVY, 1, "ma")
    panel(L, (360, 1330, 720, 1430), NAVY, 1, r=50)
    draw_text(L, (W / 2, 1380), "LISTA", font("bold", 56), WHITE, 1, "mm")
    draw_text(L, (W / 2, 1460), "y te avisamos primero por DM", font("body", 36), NAVY, 1, "ma")
    ai_tag(L, "Valentina, CEO · imagen con IA", y=1565)
    finish(fr, L, "historias/H8_Cierre_DM.jpg")


def extra_resultado():
    """Opcional: resultado de la votacion del Reel 2 del 18-12 (el equipo escribe el ganador real)."""
    fr = base(IVORY); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text(L, (W / 2, 250), "RESULTADO · VISTE A NUESTRA CEO", font("bold", 38), NAVY, 1, "ma")
    ctext(L, 310, "Ustedes eligieron…", font("title", 82), NAVY)
    looks = ["CEO_Outfit_04_Cena.jpg", "CEO_Outfit_05_Cena_Romantica.jpg", "CEO_Outfit_06_Ocasion_Especial.jpg"]
    pw, ph = 300, 640
    for i, p in enumerate(looks):
        x0 = 72 + i * (pw + 18); y0 = 470
        photo(fr, V + p, (x0, y0, x0 + pw, y0 + ph), 1.0, (0.5, 0.5), r=22)
        ImageDraw.Draw(L).ellipse((x0 + pw / 2 - 46, y0 + ph - 58, x0 + pw / 2 + 46, y0 + ph + 34), fill=NAVY + (255,))
        draw_text(L, (x0 + pw / 2, y0 + ph - 12), str(i + 1), font("titleb", 62), WHITE, 1, "mm")
    ai_tag(L, TAG_CEO, y=1580)
    finish(fr, L, "historias/Extra_Resultado_votacion_18-12.jpg", [((140, 1200, 940, 1520), "TEXTO: GANADOR REAL")])


if __name__ == "__main__":
    cover_grid("Portada_Reel1_Un_basico_mil_estilos.jpg")
    cover("Portada_Reel2_Adivina_el_plan.jpg", V + "CEO_Outfit_01_Pijama.jpg", (0.5, 0.4), "JUEGO · 4 RONDAS", "¿Adivinas el plan?", "Comenta tu puntaje: ¿0/4 o 4/4?", tag="Valentina, CEO · imagen con IA")
    cover("Portada_Reel3_Haz_la_cuenta.jpg", V + "CEO_Outfit_10_Closet_Sale.jpg", (0.5, 0.42), "CLOSET SALE", "Un look de 3 prendas", "Segunda mano a $22.000 c/u · haz la cuenta", tag="Valentina, CEO · imagen con IA")
    for f in (s1, s2, s3, s4, s5, s6, s7, s8, extra_resultado): f()
    print("ok")
