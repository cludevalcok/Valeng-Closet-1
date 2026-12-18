"""Reels del 18-12-2026. Ejecutar: VC_ASSETS=<carpeta extraida> python3 reels_2026-12-18.py <salida>"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
V = "07_ceo_outfits/modelos/"
LOGO = "01_identidad/logotipos/logo_principal_transparente.png"
LOGO_W = "01_identidad/logotipos/logo_monocromatico_blanco.png"

def wrap(s, f, maxw):
    lines, cur = [], ""
    for w_ in s.split():
        test = (cur + " " + w_).strip()
        if text_w(f, test) <= maxw: cur = test
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def top_title(layer, s, t, start=0.0, size=84, y=270, bg=NAVY, fg=WHITE, alpha_bg=0.88):
    f = font("title", size)
    lines = wrap(s, f, 860)
    lh = int(size * 1.18)
    h = lh * len(lines) + 56
    p = ease_out((t - start) / 0.3)
    if p <= 0: return
    panel(layer, (72, y, W - 72, y + h), bg, alpha_bg * p, r=28)
    for i, ln in enumerate(lines):
        words_in(layer, W / 2, y + 28 + i * lh, ln, f, fg, t, start + 0.08 + i * 0.25, per=0.09)

def chip(layer, s, t, start=0.0, y=280, x=None, size=40, bg=IVORY, fg=NAVY):
    f = font("bold", size)
    w_ = text_w(f, s) + 56
    p = ease_out((t - start) / 0.3)
    if p <= 0: return
    x0 = (W - w_) / 2 if x is None else x
    panel(layer, (x0, y - 8 * (1 - p), x0 + w_, y + size + 34 - 8 * (1 - p)), bg, 0.92 * p, r=(size + 34) // 2)
    draw_text(layer, (x0 + w_ / 2, y + (size + 34) / 2 - 8 * (1 - p)), s, f, fg, p, "mm")

def full(path, z0, z1, c0=(0.5, 0.45), c1=(0.5, 0.45), overlay=None, tag=None):
    def fn(t, d):
        fr = kenburns(img(path), t / d, z0, z1, c0, c1).convert("RGBA")
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if overlay: overlay(layer, t, d)
        if tag: ai_tag(layer, tag, alpha=ease_out(t / 0.3))
        fr.alpha_composite(layer)
        return fr
    return fn

def multi(paths, each, zs, cs, overlay=None, tag=None):
    def fn(t, d):
        k = min(int(t // each), len(paths) - 1)
        lt = (t - k * each) / each
        fr = kenburns(img(paths[k]), lt, zs[k][0], zs[k][1], cs[k][0], cs[k][1]).convert("RGBA")
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if overlay: overlay(layer, t, d, k)
        if tag: ai_tag(layer, tag)
        fr.alpha_composite(layer)
        return fr
    return fn

def card(bg, draw):
    def fn(t, d):
        fr = Image.new("RGBA", (W, H), bg + (255,))
        draw(fr, t, d)
        return fr
    return fn

TAG_CEO = "Visualización con IA · looks conceptuales, no son prendas a la venta"
TAG_CONC = "Imagen conceptual generada con IA"

# =============== REEL 1 · DESEO / EDITORIAL DE MARCA ===============
def r1():
    shots = []
    shots.append(Shot(2.2, full(V + "../../06_ceo_v4/modelos/CEO_04_Tres_Cuartos.jpg", 1.32, 1.06, (0.5, 0.38), (0.5, 0.42),
                                overlay=lambda L, t, d: top_title(L, "Tu próximo look favorito", t, 0.1, 92, y=1280), tag=TAG_CEO)))
    shots.append(Shot(2.3, full("04_direccion_creativa/estudio_valeng/01_Vista_principal.png", 1.0, 1.06, (0.2, 0.5), (0.8, 0.5),
                                overlay=lambda L, t, d: top_title(L, "Pensado para ti", t, 0.15, 86), tag=TAG_CONC), "whip", 0.35))
    models = ["02_modelos/casting/06_Mia.png", "02_modelos/casting/02_Luna.png", "02_modelos/casting/12_Elena.png", "02_modelos/casting/15_Marina.png"]
    shots.append(Shot(2.8, multi(models, 0.7, [(1.12, 1.0), (1.0, 1.1), (1.12, 1.0), (1.0, 1.1)], [((0.5, 0.4), (0.5, 0.45))] * 4,
                                 overlay=lambda L, t, d, k: top_title(L, "Para todos tus estilos", t, 0.0, 84, y=1360),
                                 tag="Modelos virtuales con IA · imagen de referencia"), "flash", 0.25))
    looks = [V + "CEO_Outfit_03_Almuerzo.jpg", V + "CEO_Outfit_09_Casual.jpg", V + "CEO_Outfit_04_Cena.jpg", V + "CEO_Outfit_08_Deportiva.jpg"]
    names = ["De día", "Casual", "De noche", "Deportiva"]
    shots.append(Shot(4.0, multi(looks, 1.0, [(1.25, 1.05), (1.05, 1.2), (1.3, 1.08), (1.05, 1.22)],
                                 [((0.5, 0.35), (0.5, 0.5)), ((0.5, 0.55), (0.5, 0.42)), ((0.5, 0.3), (0.5, 0.48)), ((0.5, 0.6), (0.5, 0.45))],
                                 overlay=lambda L, t, d, k: chip(L, names[k], t - k * 1.0, 0.0, 290, size=46), tag=TAG_CEO), "whip", 0.3))
    shots.append(Shot(2.6, full(V + "CEO_Outfit_06_Ocasion_Especial.jpg", 2.4, 1.7, (0.5, 0.62), (0.5, 0.55),
                                overlay=lambda L, t, d: top_title(L, "Detalles que enamoran", t, 0.2, 84), tag=TAG_CEO), "zoom", 0.4))
    def store_ov(L, t, d, k):
        top_title(L, "Prendas seleccionadas y revisadas" if k == 0 else "Empacadas para ti", t - (0 if k == 0 else 1.4), 0.05, 78)
    shots.append(Shot(2.8, multi(["05_recursos_tienda/fotografias/08_Etiquetas_y_control.png", "05_recursos_tienda/fotografias/07_Empaques.png"], 1.4,
                                 [(1.15, 1.0), (1.0, 1.15)], [((0.5, 0.5), (0.5, 0.5))] * 2, overlay=store_ov, tag=TAG_CONC), "whipl", 0.3))
    def navy_card(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        star(L, W / 2, 560, 46 * ease_out(t / 0.4), SKY)
        fade_text(L, (W / 2, 680), "Ropa de segunda mano", font("title", 80), WHITE, t, 0.15)
        fade_text(L, (W / 2, 790), "y prendas nuevas", font("title", 80), WHITE, t, 0.35)
        fade_text(L, (W / 2, 1000), "Envíos a todo Colombia", font("bold", 48), SKY, t, 0.7)
        fade_text(L, (W / 2, 1070), "por Interrapidísimo", font("body", 42), WHITE, t, 0.85)
        fr.alpha_composite(L)
    shots.append(Shot(2.6, card(NAVY, navy_card), "slideup", 0.35))
    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO, 560, W / 2, 420, ease_out(t / 0.5))
        fade_text(L, (W / 2, 820), "Moda para tu estilo,", font("title", 76), NAVY, t, 0.3)
        fade_text(L, (W / 2, 920), "a tu ritmo.", font("title", 76), NAVY, t, 0.45)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            panel(L, (140, 1110, W - 140, 1220), NAVY, p, r=55)
            draw_text(L, (W / 2, 1165), "Escríbenos por DM", font("bold", 46), WHITE, p, "mm")
        fade_text(L, (W / 2, 1270), "Activa las notificaciones de historias", font("body", 38), NAVY, t, 1.2)
        fade_text(L, (W / 2, 1330), "@valengcloset", font("bold", 40), NAVY, t, 1.4)
        fr.alpha_composite(L)
    shots.append(Shot(3.4, card(IVORY, end), "zoom", 0.4))
    total = sum(s.dur for s in shots)
    cuts = [0]; acc = 0
    for s in shots[:-1]:
        acc += s.dur; cuts.append(acc)
    ev = [(0.0, "impact")] + [(c - 0.15, "whoosh") for c in cuts[1:]] + [(6.6 + 0.7 * i, "click") for i in range(1, 4)] + \
         [(cuts[3] + i, "click") for i in range(1, 4)] + [(cuts[-1] + 0.9, "shimmer")]
    mus = music(total, 118, [[60, 64, 67], [57, 60, 64], [65, 69, 72], [67, 71, 74]], seed=11, style="house")
    mix_and_write(total, mus, ev, OUT + "/r1.wav")
    return shots

# =============== REEL 2 · ENGAGEMENT: VISTE A NUESTRA CEO ===============
def r2():
    shots = []
    shots.append(Shot(2.2, full("06_ceo_v4/modelos/CEO_05_Sonrisa.jpg", 1.35, 1.08, (0.5, 0.33), (0.5, 0.36),
                                overlay=lambda L, t, d: top_title(L, "Tú eliges el look de nuestra CEO", t, 0.05, 86, y=1280), tag="Valentina, CEO de Valeng Closet · imagen con IA")))
    def plan(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fade_text(L, (W / 2, 560), "Plan:", font("body", 52), SKY, t, 0.05)
        fade_text(L, (W / 2, 650), "cena de fin de año", font("title", 92), WHITE, t, 0.2)
        for i in range(3):
            p = ease_out((t - 0.6 - i * 0.18) / 0.3)
            if p > 0:
                cx = W / 2 + (i - 1) * 220
                ImageDraw.Draw(L).ellipse((cx - 80, 900 - 80 * p, cx + 80, 900 + 80 * p), outline=SKY + (255,), width=5)
                draw_text(L, (cx, 900), str(i + 1), font("titleb", 96), WHITE, p, "mm")
        fade_text(L, (W / 2, 1080), "3 looks · 1 ganador", font("bold", 48), WHITE, t, 1.1)
        fade_text(L, (W / 2, 1160), "Comenta 1, 2 o 3", font("body", 44), SKY, t, 1.3)
        fr.alpha_composite(L)
    shots.append(Shot(2.2, card(NAVY, plan), "flash", 0.25))
    looks = [(V + "CEO_Outfit_04_Cena.jpg", "Azul satinado"), (V + "CEO_Outfit_05_Cena_Romantica.jpg", "Vino elegante"),
             (V + "CEO_Outfit_06_Ocasion_Especial.jpg", "Brillo de gala")]
    for i, (pth, nm) in enumerate(looks):
        def ov(L, t, d, i=i, nm=nm):
            p = ease_out(t / 0.3)
            d_ = ImageDraw.Draw(L)
            d_.ellipse((90, 270, 250, 430), fill=NAVY + (int(235 * p),))
            draw_text(L, (170, 350), str(i + 1), font("titleb", 100), WHITE, p, "mm")
            chip(L, nm, t, 0.2, 310, x=280, size=44)
        def fn(t, d, pth=pth, ov=ov):
            # plano 1: cuerpo entero empujando; plano 2 (corte): detalle subiendo
            if t < 1.7:
                fr = kenburns(img(pth), t / 1.7, 1.02, 1.12, (0.5, 0.5), (0.5, 0.46))
            else:
                fr = kenburns(img(pth), (t - 1.7) / 1.7, 1.9, 1.75, (0.5, 0.62), (0.5, 0.34))
            fr = fr.convert("RGBA"); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ov(L, t, d); ai_tag(L, TAG_CEO); fr.alpha_composite(L); return fr
        shots.append(Shot(3.4, fn, "whip" if i % 2 == 0 else "whipl", 0.3))
    def tri(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fade_text(L, (W / 2, 300), "¿1, 2 o 3?", font("title", 104), NAVY, t, 0.05)
        for i, (pth, _) in enumerate(looks):
            p = ease_out((t - 0.2 - i * 0.15) / 0.4)
            if p <= 0: continue
            pw, ph = 312, 780
            x0 = 72 + i * (pw + 12); y0 = 480 + int(40 * (1 - p))
            ph_img = kenburns(img(pth), t / d, 1.0, 1.06, (0.5, 0.5), (0.5, 0.5), size=(pw, ph)).convert("RGBA")
            m = rounded_mask((pw, ph), 22).point(lambda v: int(v * p))
            fr.paste(ph_img, (x0, y0), m)
            ImageDraw.Draw(L).ellipse((x0 + pw / 2 - 48, y0 + ph - 60, x0 + pw / 2 + 48, y0 + ph + 36), fill=NAVY + (int(255 * p),))
            draw_text(L, (x0 + pw / 2, y0 + ph - 12), str(i + 1), font("titleb", 66), WHITE, p, "mm")
        fade_text(L, (W / 2, 1360), "Comenta tu número", font("bold", 52), NAVY, t, 0.8)
        fade_text(L, (W / 2, 1430), "El más votado lo revelamos en historias", font("body", 38), NAVY, t, 1.0)
        ai_tag(L, TAG_CEO, y=1530)
        fr.alpha_composite(L)
    shots.append(Shot(3.8, card(IVORY, tri), "flash", 0.25))
    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO_W, 520, W / 2, 470, ease_out(t / 0.5))
        fade_text(L, (W / 2, 900), "Guárdalo y compártelo", font("title", 76), WHITE, t, 0.3)
        fade_text(L, (W / 2, 995), "con tu amiga indecisa", font("title", 76), WHITE, t, 0.45)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            panel(L, (160, 1150, W - 160, 1260), IVORY, p, r=55)
            draw_text(L, (W / 2, 1205), "Sigue a @valengcloset", font("bold", 44), NAVY, p, "mm")
        fr.alpha_composite(L)
    shots.append(Shot(3.0, card(NAVY, end), "slideup", 0.35))
    total = sum(s.dur for s in shots)
    acc = 0; ev = [(0.0, "impact")]
    for s in shots[:-1]:
        acc += s.dur; ev.append((acc - 0.15, "whoosh"))
    ev += [(2.8 + i * 0.18, "pop") for i in range(3)]
    for k in range(3):
        st = 4.4 + 3.4 * k; ev += [(st + 0.05, "pop"), (st + 1.7, "click")]
    ev.append((acc + 0.8, "shimmer"))
    mus = music(total, 104, [[57, 60, 64], [65, 69, 72], [60, 64, 67], [67, 71, 74]], seed=22, style="pop")
    mix_and_write(total, mus, ev, OUT + "/r2.wav")
    return shots

# =============== REEL 3 · CONVERSIÓN: CÓMO COMPRAR ===============
def r3():
    shots = []
    shots.append(Shot(2.3, full(V + "CEO_Outfit_10_Closet_Sale.jpg", 1.3, 1.05, (0.5, 0.36), (0.5, 0.45),
                                overlay=lambda L, t, d: top_title(L, "Así compras en el Closet Sale", t, 0.05, 88, y=1280), tag="Valentina, CEO · imagen con IA")))
    steps = [
        ("05_recursos_tienda/fotografias/03_Rack.png", "Mira nuestras historias", "Cada prenda: código, talla y precio"),
        ("04_direccion_creativa/estudio_valeng/06_Zona_checkout.png", "Escríbenos por DM", "con el código de la prenda"),
        ("05_recursos_tienda/fotografias/08_Etiquetas_y_control.png", "Te la reservamos 5 minutos", "desde que te enviamos el método de pago"),
        ("08_socio_coque/modelos/Coque_03_Coordinador_Closet.jpg", "Pagas por Nequi", "envías el comprobante y verificamos tu pago"),
        ("04_direccion_creativa/estudio_valeng/07_Zona_empaque.png", "Enviamos a todo Colombia", "por Interrapidísimo · guía por DM"),
    ]
    for i, (pth, h1, h2) in enumerate(steps):
        def fn(t, d, pth=pth, h1=h1, h2=h2, i=i):
            fr = Image.new("RGBA", (W, H), IVORY + (255,))
            pw, ph = 936, 860
            cy = 0.32 if "Coque" in pth else 0.47
            ph_img = kenburns(img(pth), t / d, 1.05, 1.15, (0.5, cy), (0.5, cy + 0.03), size=(pw, ph)).convert("RGBA")
            fr.paste(ph_img, (72, 250), rounded_mask((pw, ph), 28))
            L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            # progreso de pasos
            for k in range(5):
                x = W / 2 + (k - 2) * 64
                ImageDraw.Draw(L).ellipse((x - 11, 1205 - 11, x + 11, 1205 + 11), fill=(NAVY if k <= i else SKY) + (255,))
            p = ease_out(t / 0.35)
            ImageDraw.Draw(L).ellipse((W / 2 - 58, 1250, W / 2 + 58, 1366), fill=NAVY + (int(255 * p),))
            draw_text(L, (W / 2, 1306), str(i + 1), font("titleb", 72), WHITE, p, "mm")
            words_in(L, W / 2, 1390, h1, font("title", 70), NAVY, t, 0.15, per=0.08)
            fade_text(L, (W / 2, 1490), h2, font("body", 38), NAVY, t, 0.5)
            lbl = "Coque, socio de Valeng Closet · imagen con IA" if "Coque" in pth else "Imagen conceptual con IA"
            draw_text(L, (W / 2, 1150), lbl, font("body", 26), NAVY, 0.75, "mm")
            fr.alpha_composite(L); return fr
        shots.append(Shot(3.0, fn, "slideup" if i == 0 else ("whip" if i % 2 else "whipl"), 0.3))
    def price(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fade_text(L, (W / 2, 330), "En nuestra dinámica", font("body", 46), SKY, t, 0.05)
        fade_text(L, (W / 2, 400), "Closet Sale", font("title", 100), WHITE, t, 0.15)
        p = ease_out((t - 0.4) / 0.4)
        if p > 0:
            panel(L, (100, 620, W - 100, 1000), IVORY, p, r=28)
            draw_text(L, (W / 2, 690), "SEGUNDA MANO", font("bold", 42), NAVY, p, "mm")
            draw_text(L, (W / 2, 810), "$22.000", font("bold", 108), NAVY, p, "mm")
            draw_text(L, (W / 2, 920), "COP por prenda", font("body", 40), NAVY, p, "mm")
        p2 = ease_out((t - 0.9) / 0.4)
        if p2 > 0:
            panel(L, (100, 1050, W - 100, 1300), NAVY, p2, r=28, outline=SKY)
            draw_text(L, (W / 2, 1120), "NUEVAS", font("bold", 42), WHITE, p2, "mm")
            draw_text(L, (W / 2, 1210), "precio en cada historia", font("title", 62), WHITE, p2, "mm")
        fr.alpha_composite(L)
    shots.append(Shot(3.4, card(NAVY, price), "flash", 0.25))
    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO, 540, W / 2, 400, ease_out(t / 0.5))
        fade_text(L, (W / 2, 800), "Que no te la ganen:", font("title", 80), NAVY, t, 0.25)
        fade_text(L, (W / 2, 900), "activa las notificaciones", font("title", 76), NAVY, t, 0.45)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            panel(L, (140, 1080, W - 140, 1190), NAVY, p, r=55)
            draw_text(L, (W / 2, 1135), "Escríbenos por DM", font("bold", 46), WHITE, p, "mm")
        fade_text(L, (W / 2, 1250), "@valengcloset · envíos a todo Colombia", font("body", 36), NAVY, t, 1.2)
        fr.alpha_composite(L)
    shots.append(Shot(3.4, card(IVORY, end), "zoom", 0.4))
    total = sum(s.dur for s in shots)
    acc = 0; ev = [(0.0, "impact")]
    for s in shots[:-1]:
        acc += s.dur; ev.append((acc - 0.15, "whoosh"))
    ev += [(2.3 + 3 * k + 0.05, "pop") for k in range(5)] + [(17.7, "click"), (18.2, "impact"), (acc + 0.9, "shimmer")]
    mus = music(total, 122, [[62, 65, 69], [58, 62, 65], [60, 64, 67], [57, 60, 64]], seed=33, style="house")
    mix_and_write(total, mus, ev, OUT + "/r3.wav")
    return shots

if __name__ == "__main__":
    which = sys.argv[2:] or ["1", "2", "3"]
    names = {"1": "Reel1_Deseo_Editorial_de_marca", "2": "Reel2_Engagement_Viste_a_nuestra_CEO", "3": "Reel3_Conversion_Como_comprar"}
    for w_ in which:
        shots = {"1": r1, "2": r2, "3": r3}[w_]()
        d = render_video(shots, f"{OUT}/VC_20261218_{names[w_]}.mp4", f"{OUT}/r{w_}.wav")
        os.remove(f"{OUT}/r{w_}.wav")
        print(w_, round(d, 2), "s")
