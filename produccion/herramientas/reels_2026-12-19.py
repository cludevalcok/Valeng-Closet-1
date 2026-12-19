"""Reels del 19-12-2026. Ejecutar: VC_ASSETS=<carpeta extraida> python3 reels_2026-12-19.py <salida> [1 2 3]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
V = "07_ceo_outfits/modelos/"
M = "02_modelos/casting/"
LOGO = "01_identidad/logotipos/logo_principal_transparente.png"
LOGO_W = "01_identidad/logotipos/logo_monocromatico_blanco.png"
TAG_CEO = "Visualización con IA · looks conceptuales, no son prendas a la venta"
TAG_MOD = "Modelos virtuales con IA · imagen de referencia"
TAG_CONC = "Imagen conceptual generada con IA"


def wrap(s, f, maxw):
    lines, cur = [], ""
    for w_ in s.split():
        test = (cur + " " + w_).strip()
        if text_w(f, test) <= maxw: cur = test
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines


def title_panel(layer, s, t, start=0.0, size=84, y=1280, bg=NAVY, fg=WHITE, alpha_bg=0.9, kicker=None):
    f = font("title", size)
    lines = wrap(s, f, 860)
    lh = int(size * 1.18)
    kh = 56 if kicker else 0
    h = lh * len(lines) + 56 + kh
    p = ease_out((t - start) / 0.3)
    if p <= 0: return
    panel(layer, (72, y, W - 72, y + h), bg, alpha_bg * p, r=28)
    if kicker:
        draw_text(layer, (W / 2, y + 30), kicker, font("bold", 34), SKY, p, "ma")
    for i, ln in enumerate(lines):
        words_in(layer, W / 2, y + 28 + kh + i * lh, ln, f, fg, t, start + 0.08 + i * 0.25, per=0.09)


def chip(layer, s, t, start=0.0, y=280, x=None, size=40, bg=IVORY, fg=NAVY):
    f = font("bold", size)
    w_ = text_w(f, s) + 56
    p = ease_out((t - start) / 0.3)
    if p <= 0: return
    x0 = (W - w_) / 2 if x is None else x
    panel(layer, (x0, y - 8 * (1 - p), x0 + w_, y + size + 34 - 8 * (1 - p)), bg, 0.94 * p, r=(size + 34) // 2)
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


def cuts_of(shots):
    acc, out = 0, []
    for s in shots[:-1]:
        acc += s.dur; out.append(acc)
    return out


def cop(v):
    return "$" + f"{int(v):,}".replace(",", ".")


# =============== REEL 1 · DESEO: UN BÁSICO, MIL ESTILOS ===============
def r1():
    shots = []
    hook = [M + p for p in ("06_Mia.png", "03_Naia.png", "10_Renata.png", "04_Zoe.png", "16_Andrea.png", "20_Sol.png", "12_Elena.png", "09_Kira.png")]
    def hook_ov(L, t, d, k):
        title_panel(L, "Un básico, mil estilos", t, 0.55, 96, y=1150, kicker="JEAN + CAMISETA BLANCA")
    shots.append(Shot(2.2, multi(hook, 0.275, [(1.18, 1.08)] * 8, [((0.5, 0.42), (0.5, 0.44))] * 8, overlay=hook_ov, tag=TAG_MOD)))

    # detalles: textura del denim y los tenis (primeros planos)
    def det(t, d):
        if t < 1.5:
            fr = kenburns(img(M + "02_Luna.png"), t / 1.5, 2.6, 2.9, (0.5, 0.66), (0.5, 0.70))
            lbl = "Denim de tiro alto"
        else:
            fr = kenburns(img(M + "15_Marina.png"), (t - 1.5) / 1.5, 3.0, 2.7, (0.5, 0.93), (0.5, 0.91))
            lbl = "Tenis blancos"
        fr = fr.convert("RGBA"); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        chip(L, lbl, t - (0 if t < 1.5 else 1.5), 0.1, 300, size=46)
        ai_tag(L, TAG_MOD); fr.alpha_composite(L); return fr
    shots.append(Shot(3.0, det, "zoom", 0.35))

    # pantalla dividida en tres columnas con parallax
    cols = [M + "13_Ariana.png", M + "07_Eva.png", M + "17_Camila.png"]
    def split(t, d):
        fr = Image.new("RGBA", (W, H), IVORY + (255,))
        cw = 348
        for i, p in enumerate(cols):
            e = ease_out((t - i * 0.15) / 0.6)
            off = int((1 - e) * (H if i % 2 == 0 else -H))
            im = kenburns(img(p), t / d, 1.0, 1.08, (0.5, 0.45), (0.5, 0.42), size=(cw, H)).convert("RGBA")
            fr.paste(im, (i * (cw + 18), off))
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        title_panel(L, "Cada una a su manera", t, 0.6, 84, y=1290)
        ai_tag(L, TAG_MOD); fr.alpha_composite(L); return fr
    shots.append(Shot(3.0, split, "whip", 0.3))

    # súbele el nivel: Valentina del casual a la noche
    looks = [V + "CEO_Outfit_09_Casual.jpg", V + "CEO_Outfit_03_Almuerzo.jpg", V + "CEO_Outfit_04_Cena.jpg", V + "CEO_Outfit_06_Ocasion_Especial.jpg"]
    names = ["Día de compras", "Almuerzo navideño", "Cena con amigas", "Noche de fin de año"]
    zs = [(1.05, 1.18), (1.22, 1.05), (1.05, 1.2), (1.25, 1.06)]
    cs = [((0.5, 0.5), (0.5, 0.42)), ((0.5, 0.36), (0.5, 0.5)), ((0.5, 0.55), (0.5, 0.42)), ((0.5, 0.3), (0.5, 0.48))]
    def lv_ov(L, t, d, k):
        chip(L, "Súbele el nivel", t, 0.0, 270, size=36, bg=NAVY, fg=WHITE)
        chip(L, names[k], t - k * 1.15, 0.05, 360, size=48)
    shots.append(Shot(4.6, multi(looks, 1.15, zs, cs, overlay=lv_ov, tag=TAG_CEO), "flash", 0.25))

    # detalle de textura (satín y brillo)
    def tex(t, d):
        if t < 1.3:
            fr = kenburns(img(V + "CEO_Outfit_04_Cena.jpg"), t / 1.3, 2.7, 3.0, (0.5, 0.6), (0.52, 0.58)); lbl = "Satín que cae"
        else:
            fr = kenburns(img(V + "CEO_Outfit_06_Ocasion_Especial.jpg"), (t - 1.3) / 1.3, 3.0, 2.7, (0.5, 0.7), (0.5, 0.66)); lbl = "Brillo de noche"
        fr = fr.convert("RGBA"); L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        chip(L, lbl, t - (0 if t < 1.3 else 1.3), 0.1, 300, size=46)
        ai_tag(L, TAG_CEO); fr.alpha_composite(L); return fr
    shots.append(Shot(2.6, tex, "zoom", 0.35))

    def navy_card(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        star(L, W / 2, 520, 46 * ease_out(t / 0.4), SKY)
        fade_text(L, (W / 2, 640), "Encuentra tu versión", font("title", 82), WHITE, t, 0.15)
        fade_text(L, (W / 2, 750), "en nuestras historias", font("title", 82), WHITE, t, 0.3)
        fade_text(L, (W / 2, 960), "Segunda mano y prendas nuevas", font("bold", 46), SKY, t, 0.65)
        fade_text(L, (W / 2, 1030), "revisadas antes de publicarlas", font("body", 42), WHITE, t, 0.8)
        fade_text(L, (W / 2, 1150), "Envíos a todo Colombia", font("body", 42), WHITE, t, 1.0)
        fr.alpha_composite(L)
    shots.append(Shot(2.8, card(NAVY, navy_card), "slideup", 0.35))

    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO, 560, W / 2, 400, ease_out(t / 0.5))
        fade_text(L, (W / 2, 800), "¿Qué prenda buscas", font("title", 78), NAVY, t, 0.3)
        fade_text(L, (W / 2, 900), "para diciembre?", font("title", 78), NAVY, t, 0.45)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            panel(L, (140, 1090, W - 140, 1200), NAVY, p, r=55)
            draw_text(L, (W / 2, 1145), "Cuéntanos por DM", font("bold", 46), WHITE, p, "mm")
        fade_text(L, (W / 2, 1260), "Activa las notificaciones de historias", font("body", 38), NAVY, t, 1.2)
        fade_text(L, (W / 2, 1320), "@valengcloset", font("bold", 40), NAVY, t, 1.4)
        fr.alpha_composite(L)
    shots.append(Shot(3.4, card(IVORY, end), "zoom", 0.4))

    total = sum(s.dur for s in shots); cuts = cuts_of(shots)
    ev = [(0.0, "impact")] + [(0.275 * i, "click") for i in range(1, 8)] + [(c - 0.15, "whoosh") for c in cuts]
    ev += [(cuts[2] + 1.15 * i, "pop") for i in range(4)] + [(cuts[1] + 0.5 + 0.15 * i, "pop") for i in range(3)] + [(cuts[-1] + 0.9, "shimmer")]
    mus = music(total, 120, [[57, 60, 64], [62, 65, 69], [55, 59, 62], [60, 64, 67]], seed=41, style="house")
    mix_and_write(total, mus, ev, OUT + "/r1.wav")
    return shots


# =============== REEL 2 · ENGAGEMENT: ADIVINA EL PLAN ===============
ROUNDS = [
    (V + "CEO_Outfit_01_Pijama.jpg", ["Cena romántica", "Dormir", "Almuerzo"], 1),
    (V + "CEO_Outfit_02_Reunion.jpg", ["Reunión de trabajo", "Día deportivo", "Cena de gala"], 0),
    (V + "CEO_Outfit_05_Cena_Romantica.jpg", ["Conferencia", "Almuerzo", "Cena romántica"], 2),
    (V + "CEO_Outfit_07_Conferencia.jpg", ["Cena social", "Conferencia", "Día de compras"], 1),
]


def r2():
    shots = []
    shots.append(Shot(2.2, full("06_ceo_v4/modelos/CEO_05_Sonrisa.jpg", 1.35, 1.08, (0.5, 0.33), (0.5, 0.36),
                                overlay=lambda L, t, d: title_panel(L, "¿Adivinas para qué plan es cada look?", t, 0.05, 84, y=1180, kicker="JUEGO · 4 RONDAS"),
                                tag="Valentina, CEO de Valeng Closet · imagen con IA")))

    def rules(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fade_text(L, (W / 2, 560), "Reglas", font("body", 52), SKY, t, 0.05)
        fade_text(L, (W / 2, 650), "4 looks · 3 segundos", font("title", 88), WHITE, t, 0.2)
        for i, lt in enumerate("ABC"):
            p = ease_out((t - 0.55 - i * 0.15) / 0.3)
            if p > 0:
                cx = W / 2 + (i - 1) * 220
                ImageDraw.Draw(L).ellipse((cx - 76, 900 - 76 * p, cx + 76, 900 + 76 * p), outline=SKY + (255,), width=5)
                draw_text(L, (cx, 900), lt, font("titleb", 88), WHITE, p, "mm")
        fade_text(L, (W / 2, 1070), "Cuenta tus aciertos", font("bold", 50), WHITE, t, 1.0)
        fade_text(L, (W / 2, 1145), "y comenta tu puntaje al final", font("body", 44), SKY, t, 1.2)
        fr.alpha_composite(L)
    shots.append(Shot(2.3, card(NAVY, rules), "flash", 0.25))

    RD = 4.2  # 3 s de cuenta regresiva + revelación
    for r, (pth, opts, ok) in enumerate(ROUNDS):
        def fn(t, d, pth=pth, opts=opts, ok=ok, r=r):
            fr = Image.new("RGBA", (W, H), IVORY + (255,))
            pw, ph = 936, 900
            zz = 1.02 + 0.08 * (t / d) if t < 3.0 else 1.55
            cy = 0.36 if t < 3.0 else 0.56
            ph_img = kenburns(img(pth), 0, zz, zz, (0.5, cy), (0.5, cy), size=(pw, ph)).convert("RGBA")
            fr.paste(ph_img, (72, 250), rounded_mask((pw, ph), 28))
            L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            p = ease_out(t / 0.3)
            panel(L, (96, 274, 330, 340), NAVY, 0.92 * p, r=33)
            draw_text(L, (213, 307), f"RONDA {r + 1}/4", font("bold", 34), WHITE, p, "mm")
            # cuenta regresiva circular
            if t < 3.0:
                n = 3 - int(t)
                cx, cy2 = W - 160, 320
                ImageDraw.Draw(L).ellipse((cx - 62, cy2 - 62, cx + 62, cy2 + 62), fill=NAVY + (230,))
                frac = 1 - (t % 1.0)
                ImageDraw.Draw(L).arc((cx - 56, cy2 - 56, cx + 56, cy2 + 56), -90, -90 + 360 * frac, fill=SKY + (255,), width=8)
                draw_text(L, (cx, cy2), str(n), font("titleb", 72), WHITE, 1, "mm")
            draw_text(L, (W / 2, 1165), "¿Para qué plan es este look?", font("title", 56), NAVY, ease_out((t - 0.1) / 0.3), "ma")
            for i, o in enumerate(opts):
                pp = ease_out((t - 0.25 - i * 0.12) / 0.3)
                if pp <= 0: continue
                y0 = 1260 + i * 104
                win = t >= 3.0 and i == ok
                lose = t >= 3.0 and i != ok
                bg = NAVY if win else WHITE
                panel(L, (120, y0, W - 120, y0 + 88), bg, (0.45 if lose else 1.0) * pp, r=44, outline=None if win else NAVY)
                fg = WHITE if win else NAVY
                draw_text(L, (190, y0 + 44), "ABC"[i], font("bold", 44), fg, (0.45 if lose else 1.0) * pp, "mm")
                draw_text(L, (250, y0 + 44), o, font("body", 42), fg, (0.45 if lose else 1.0) * pp, "lm")
                if win:
                    q = ease_out((t - 3.0) / 0.25)
                    draw_text(L, (W - 180, y0 + 44), "+1", font("bold", 44), SKY, q, "mm")
            ai_tag(L, TAG_CEO, y=1590)
            fr.alpha_composite(L)
            return fr
        shots.append(Shot(RD, fn, "whip" if r % 2 == 0 else "whipl", 0.3))

    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO_W, 480, W / 2, 330, ease_out(t / 0.5))
        fade_text(L, (W / 2, 690), "¿Cuántas acertaste?", font("title", 88), WHITE, t, 0.2)
        for i, s in enumerate(["0/4", "1/4", "2/4", "3/4", "4/4"]):
            p = ease_out((t - 0.5 - i * 0.1) / 0.3)
            if p > 0:
                x = W / 2 + (i - 2) * 178
                panel(L, (x - 76, 860, x + 76, 960), IVORY if i == 4 else NAVY, p, r=50, outline=SKY)
                draw_text(L, (x, 910), s, font("bold", 44), NAVY if i == 4 else WHITE, p, "mm")
        fade_text(L, (W / 2, 1040), "Comenta tu puntaje", font("bold", 52), SKY, t, 1.0)
        fade_text(L, (W / 2, 1130), "y reta a tu amiga a superarte", font("title", 62), WHITE, t, 1.2)
        p = ease_out((t - 1.5) / 0.4)
        if p > 0:
            panel(L, (180, 1290, W - 180, 1390), IVORY, p, r=50)
            draw_text(L, (W / 2, 1340), "Sigue a @valengcloset", font("bold", 42), NAVY, p, "mm")
        fr.alpha_composite(L)
    shots.append(Shot(3.4, card(NAVY, end), "slideup", 0.35))

    total = sum(s.dur for s in shots); cuts = cuts_of(shots)
    ev = [(0.0, "impact")] + [(c - 0.15, "whoosh") for c in cuts]
    ev += [(cuts[0] + 0.55 + 0.15 * i, "pop") for i in range(3)]
    for k in range(4):
        st = cuts[1] + RD * k
        ev += [(st + 1.0, "click"), (st + 2.0, "click"), (st + 3.0, "shimmer")]
    ev += [(cuts[-1] + 0.5 + 0.1 * i, "pop") for i in range(5)]
    mus = music(total, 112, [[60, 64, 67], [64, 67, 71], [57, 60, 64], [65, 69, 72]], seed=52, style="pop")
    mix_and_write(total, mus, ev, OUT + "/r2.wav")
    return shots


# =============== REEL 3 · CONVERSIÓN: HAZ LA CUENTA ===============
def r3():
    shots = []
    shots.append(Shot(2.3, full(V + "CEO_Outfit_10_Closet_Sale.jpg", 1.3, 1.05, (0.5, 0.36), (0.5, 0.45),
                                overlay=lambda L, t, d: title_panel(L, "¿Cuánto cuesta un look de 3 prendas?", t, 0.05, 84, y=1180, kicker="CLOSET SALE · HAZ LA CUENTA"),
                                tag="Valentina, CEO · imagen con IA")))

    def counter(t, d):
        fr = Image.new("RGBA", (W, H), NAVY + (255,))
        pw, ph = 936, 640
        ph_img = kenburns(img("05_recursos_tienda/fotografias/03_Rack.png"), t / d, 1.05, 1.18, (0.5, 0.5), (0.5, 0.46), size=(pw, ph)).convert("RGBA")
        fr.paste(ph_img, (72, 250), rounded_mask((pw, ph), 28))
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw_text(L, (W / 2, 862), "Imagen conceptual con IA", font("body", 26), WHITE, 0.8, "mm")
        draw_text(L, (W / 2, 930), "ROPA DE SEGUNDA MANO · DINÁMICA CLOSET SALE", font("bold", 32), SKY, ease_out(t / 0.3), "ma")
        # tres prendas que se suman
        step = [0.4, 1.4, 2.4]
        n = sum(1 for s in step if t >= s)
        for i in range(3):
            p = ease_out((t - step[i]) / 0.3)
            x = W / 2 + (i - 1) * 300
            panel(L, (x - 130, 1010, x + 130, 1150), IVORY if p > 0 else NAVY, max(p, 0.0) if p > 0 else 1, r=24, outline=SKY)
            if p > 0:
                draw_text(L, (x, 1050), f"Prenda {i + 1}", font("bold", 34), NAVY, p, "mm")
                draw_text(L, (x, 1105), "$22.000", font("bold", 44), NAVY, p, "mm")
        # contador que rueda
        target = 22000 * n
        val = target  # sin valores intermedios: solo aparecen sumas reales de $22.000
        draw_text(L, (W / 2, 1210), "Total", font("body", 44), SKY, 1, "ma")
        draw_text(L, (W / 2, 1270), cop(val), font("bold", 140), WHITE, 1, "ma")
        draw_text(L, (W / 2, 1440), "COP · 3 prendas × $22.000", font("body", 40), WHITE, ease_out((t - 2.7) / 0.3), "ma")
        draw_text(L, (W / 2, 1500), "El envío te lo confirmamos por DM", font("body", 32), SKY, ease_out((t - 2.9) / 0.3), "ma")
        fr.alpha_composite(L); return fr
    shots.append(Shot(4.4, counter, "flash", 0.25))

    def nuevas(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fade_text(L, (W / 2, 560), "¿Y las prendas nuevas?", font("title", 84), NAVY, t, 0.05)
        p = ease_out((t - 0.35) / 0.4)
        if p > 0:
            panel(L, (100, 740, W - 100, 1060), NAVY, p, r=28)
            draw_text(L, (W / 2, 800), "NUEVAS", font("bold", 44), SKY, p, "mm")
            draw_text(L, (W / 2, 900), "Precio individual", font("title", 76), WHITE, p, "mm")
            draw_text(L, (W / 2, 990), "publicado en cada historia", font("body", 42), WHITE, p, "mm")
        fade_text(L, (W / 2, 1140), "Cada prenda va marcada:", font("body", 42), NAVY, t, 0.9)
        for i, s in enumerate(["SEGUNDA MANO", "NUEVA"]):
            pp = ease_out((t - 1.1 - i * 0.15) / 0.3)
            if pp > 0:
                x = W / 2 + (i - 0.5) * 420
                panel(L, (x - 190, 1220, x + 190, 1310), IVORY if i else NAVY, pp, r=45, outline=NAVY)
                draw_text(L, (x, 1265), s, font("bold", 40), NAVY if i else WHITE, pp, "mm")
        fr.alpha_composite(L)
    shots.append(Shot(3.0, card(IVORY, nuevas), "whip", 0.3))

    steps = [
        ("04_direccion_creativa/estudio_valeng/06_Zona_checkout.png", "Escríbenos por DM", "con el código de la prenda", "Imagen conceptual con IA", 0.47),
        ("08_socio_coque/modelos/Coque_03_Coordinador_Closet.jpg", "Te la reservamos 5 min", "y pagas por Nequi", "Coque, socio de Valeng Closet · imagen con IA", 0.32),
        ("04_direccion_creativa/estudio_valeng/07_Zona_empaque.png", "Llega a tu ciudad", "envíos a todo Colombia por Interrapidísimo", "Imagen conceptual con IA", 0.47),
    ]
    def steps_fn(t, d):
        k = min(int(t // 1.6), 2); lt = t - k * 1.6
        pth, h1, h2, lbl, cy = steps[k]
        fr = Image.new("RGBA", (W, H), IVORY + (255,))
        pw, ph = 936, 860
        ph_img = kenburns(img(pth), lt / 1.6, 1.05, 1.16, (0.5, cy), (0.5, cy + 0.03), size=(pw, ph)).convert("RGBA")
        fr.paste(ph_img, (72, 250), rounded_mask((pw, ph), 28))
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw_text(L, (W / 2, 1150), lbl, font("body", 26), NAVY, 0.75, "mm")
        chip(L, "ASÍ LA ASEGURAS", t, 0.0, 1200, size=34, bg=NAVY, fg=WHITE)
        p = ease_out(lt / 0.3)
        ImageDraw.Draw(L).ellipse((W / 2 - 52, 1290, W / 2 + 52, 1394), fill=NAVY + (int(255 * p),))
        draw_text(L, (W / 2, 1342), str(k + 1), font("titleb", 64), WHITE, p, "mm")
        words_in(L, W / 2, 1410, h1, font("title", 70), NAVY, lt, 0.1, per=0.07)
        fade_text(L, (W / 2, 1510), h2, font("body", 38), NAVY, lt, 0.35)
        fr.alpha_composite(L); return fr
    shots.append(Shot(4.8, steps_fn, "slideup", 0.3))

    def end(fr, t, d):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_logo(fr, LOGO, 520, W / 2, 360, ease_out(t / 0.5))
        fade_text(L, (W / 2, 730), "¿Quieres enterarte primero", font("title", 70), NAVY, t, 0.25)
        fade_text(L, (W / 2, 820), "del próximo Closet Sale?", font("title", 70), NAVY, t, 0.4)
        fade_text(L, (W / 2, 960), "Escríbenos por DM la palabra", font("body", 42), NAVY, t, 0.7)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            panel(L, (300, 1030, W - 300, 1150), NAVY, p, r=60)
            draw_text(L, (W / 2, 1090), "LISTA", font("bold", 64), WHITE, p, "mm")
        fade_text(L, (W / 2, 1210), "y te avisamos por mensaje", font("body", 42), NAVY, t, 1.1)
        fade_text(L, (W / 2, 1300), "@valengcloset · envíos a todo Colombia", font("body", 36), NAVY, t, 1.3)
        fr.alpha_composite(L)
    shots.append(Shot(3.6, card(IVORY, end), "zoom", 0.4))

    total = sum(s.dur for s in shots); cuts = cuts_of(shots)
    ev = [(0.0, "impact")] + [(c - 0.15, "whoosh") for c in cuts]
    ev += [(cuts[0] + s, "pop") for s in (0.4, 1.4, 2.4)] + [(cuts[0] + 2.85, "impact")]
    ev += [(cuts[1] + 1.1, "pop"), (cuts[1] + 1.25, "pop")]
    ev += [(cuts[2] + 1.6 * k + 0.05, "click") for k in range(3)] + [(cuts[-1] + 0.95, "shimmer")]
    mus = music(total, 124, [[62, 65, 69], [58, 62, 65], [60, 64, 67], [57, 60, 64]], seed=63, style="house")
    mix_and_write(total, mus, ev, OUT + "/r3.wav")
    return shots


if __name__ == "__main__":
    which = sys.argv[2:] or ["1", "2", "3"]
    names = {"1": "Reel1_Deseo_Un_basico_mil_estilos", "2": "Reel2_Engagement_Adivina_el_plan", "3": "Reel3_Conversion_Haz_la_cuenta"}
    for w_ in which:
        shots = {"1": r1, "2": r2, "3": r3}[w_]()
        d = render_video(shots, f"{OUT}/VC_20261219_{names[w_]}.mp4", f"{OUT}/r{w_}.wav")
        os.remove(f"{OUT}/r{w_}.wav")
        print(w_, round(d, 2), "s")
