# -*- coding: utf-8 -*-
"""Reels del 17-12-2026. Ejecutar: python3 produccion/2026-12-17/_fuente/reels.py"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "_motor"))
from motor import *

extraer_recursos()
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reels")); os.makedirs(OUT, exist_ok=True)
TMP = os.environ.get("VALENG_TMP", "/tmp/valeng_tmp"); os.makedirs(TMP, exist_ok=True)

O = lambda n: f"07_ceo_outfits/modelos/CEO_Outfit_{n}.jpg"
CEO_SONRISA = "06_ceo_v4/modelos/CEO_05_Sonrisa.jpg"
EST = lambda n: f"04_direccion_creativa/estudio_valeng/{n}.png"
TIE = lambda n: f"05_recursos_tienda/fotografias/{n}.png"

AVISO_IA = "Looks conceptuales creados con IA · no son inventario a la venta"


def lower(text, t0, t1, y=1330, size=46, fill=IVORY, color=NAVY, kind="body_b"):
    return Layer(panel(text_layer(text, kind, size, color, maxw=820), fill + (240,)), t0, t1, ("c", y), "up")


def aviso(t0, t1, text=AVISO_IA, y=1540, dark=False):
    c = WHITE if dark else NAVY
    bg = NAVY + (200,) if not dark else (0, 0, 0, 0)
    return Layer(panel(text_layer(text, "body", 26, c if dark else WHITE, maxw=900), bg if not dark else (0, 0, 0, 0), pad=(18, 6), radius=14), t0, t1, ("c", y), "fade")


def hook(text, t0, t1, y=1150, size=84):
    kw = dict(kind="title", size=size, color=NAVY, maxw=860)
    full = text_layer(text, **kw)
    bg = panel(Image.new("RGBA", full.size, (0, 0, 0, 0)), IVORY + (235,), pad=(40, 26))
    L1 = Layer(bg, t0, t1, ("c", y), "fade")
    L2 = Layer(full, t0, t1, ((W - full.width) // 2, y + 26), "words", words_text=text, words_kw=kw)
    return [L1, L2]


def label(text, t0, t1, y=300, x=72):
    return Layer(pill(text, size=40), t0, t1, (x, y), "left")


def end_card(t0, t1, lines, dark=True, disclosure=None):
    c = WHITE if dark else NAVY
    L = [Layer(logo(330, "logo_monocromatico_blanco" if dark else "logo_principal_transparente"), t0, t1 + 1, ("c", 330), "pop", out=None)]
    y = 620
    for txt, kind, size in lines:
        im = text_layer(txt, kind, size, c, maxw=880)
        L.append(Layer(im, t0 + 0.15, t1 + 1, ("c", y), "up", out=None)); y += im.height + 44
    if disclosure:
        im = text_layer(disclosure, "body", 26, c, maxw=880)
        L.append(Layer(im, t0 + 0.3, t1 + 1, ("c", 1520), "fade", out=None))
    return L


def build(name, shots, trans, layers_fn, music, sfx_fn):
    starts = [0]
    for s in shots[:-1]:
        starts.append(starts[-1] + s.dur)
    total = starts[-1] + shots[-1].dur
    layers = layers_fn(starts, total)
    wav = os.path.join(TMP, name + ".wav")
    write_audio(wav, total, music, sfx_fn(starts, total))
    out = os.path.join(OUT, name + ".mp4")
    render(shots, layers, out, wav, trans)
    print("OK", out, round(total, 2), "s")
    return out, total, starts


def whooshes(starts, trans, extra=()):
    ev = []
    for i, k in enumerate(trans):
        tc = starts[i + 1]
        ev.append((tc - 0.22, "whoosh" if k in ("whip", "zoom") else "shimmer" if k == "flash" else "click"))
    return ev + list(extra)


# ======================================================= REEL 1 · Deseo
def reel1():
    shots = [
        Photo(O("06_Ocasion_Especial"), 1.9, (0.5, 0.3, 1.8), (0.5, 0.45, 1.0)),
        Photo(O("04_Cena"), 2.1, (0.5, 0.36, 1.45), (0.5, 0.42, 1.2)),
        Photo(O("04_Cena"), 1.5, (0.5, 0.5, 1.0), (0.5, 0.48, 1.08)),
        Photo(O("05_Cena_Romantica"), 1.6, (0.5, 0.34, 1.45), (0.5, 0.38, 1.25)),
        Photo(O("05_Cena_Romantica"), 1.5, (0.5, 0.5, 1.02), (0.5, 0.5, 1.1)),
        Photo(O("03_Almuerzo"), 2.0, (0.5, 0.3, 1.45), (0.5, 0.5, 1.15)),
        Photo(O("09_Casual"), 1.8, (0.5, 0.5, 1.05), (0.5, 0.45, 1.25)),
        Photo(O("08_Deportiva"), 1.8, (0.5, 0.45, 1.0), (0.5, 0.42, 1.15)),
        Photo(O("02_Reunion"), 1.8, (0.45, 0.45, 1.3), (0.5, 0.5, 1.05)),
        Photo(O("06_Ocasion_Especial"), 2.3, (0.5, 0.5, 1.0), (0.5, 0.4, 1.3)),
        Card(4.0, NAVY, "pattern_azul", 0.12),
    ]
    trans = ["whip", "cut", "flash", "cut", "zoom", "whip", "cut", "flash", "fade", "fade"]

    def layers(s, total):
        L = hook("Un closet. Todas tus ocasiones.", 0.05, s[1] - 0.05, size=88)
        L.append(aviso(0.3, s[1] - 0.1))
        tags = [(1, "CENA"), (3, "CITA"), (5, "ALMUERZO"), (6, "CASUAL"), (7, "DEPORTIVO"), (8, "REUNIÓN"), (9, "GALA")]
        for i, tx in tags:
            end = s[i + 1] if i + 1 < len(s) else total
            if i in (1, 3):
                end = s[i + 2]
            L.append(label(tx, s[i] + 0.1, end - 0.15))
        L.append(Layer(panel(text_layer("Moda para tu estilo, a tu ritmo.", "title", 54, NAVY, maxw=940), IVORY + (240,)), s[9] + 0.5, s[10] - 0.1, ("c", 1330), "up"))
        L += end_card(s[10] + 0.1, total, [
            ("¿Cuál es tu ocasión favorita?", "title", 76),
            ("Cuéntanos en comentarios y activa las notificaciones: las prendas disponibles salen en nuestras historias.", "body", 42),
            ("@valengcloset", "body_b", 46),
        ], disclosure=AVISO_IA)
        return L

    def ev(s, total):
        e = whooshes(s, trans, [(0.0, "hit"), (s[10] + 0.1, "shimmer")])
        e += [(s[i] + 0.1, "pop") for i in (1, 3, 5, 6, 7, 8, 9)]
        return e

    return build("R1_deseo_un_closet_todas_tus_ocasiones", shots, trans, layers,
                 dict(bpm=116, seed=11, style="pop"), ev)


# ======================================================= REEL 2 · Engagement
def reel2():
    looks = ["04_Cena", "05_Cena_Romantica", "06_Ocasion_Especial", "09_Casual"]
    shots = [Photo(CEO_SONRISA, 2.3, (0.5, 0.36, 1.0), (0.5, 0.32, 1.2))]
    for lk in looks:
        shots.append(Photo(O(lk), 2.6, (0.5, 0.36, 1.45), (0.5, 0.48, 1.0)))
    shots.append(Grid([O(x) for x in looks], 4.2, labels=["1", "2", "3", "4"]))
    shots.append(Card(3.6, IVORY, "pattern_marfil", 0.10))
    trans = ["whip", "whip", "whip", "whip", "flash", "fade"]

    def layers(s, total):
        L = [Layer(pill("VISTE A NUESTRA CEO", size=38), 0.05, s[1] - 0.1, ("c", 1060), "pop")]
        L += hook("Tú eliges el look de Valentina para la cena del 24", 0.05, s[1] - 0.05, size=78)
        L.append(aviso(0.4, s[1] - 0.1))
        for k in range(4):
            big = panel(text_layer(f"LOOK {k + 1}", "body_b", 64, WHITE), NAVY + (235,), pad=(36, 10), radius=40)
            L.append(Layer(big, s[k + 1] + 0.1, s[k + 2] - 0.1, (72, 300), "pop"))
        L.append(Layer(text_layer("¿Cuál se pone Valentina?", "title", 74, NAVY, maxw=940), s[5] + 0.1, s[6] - 0.05, ("c", 255), "up"))
        L.append(Layer(panel(text_layer("Comenta 1, 2, 3 o 4", "body_b", 52, WHITE), NAVY, pad=(44, 18), radius=40), s[5] + 0.5, s[6] - 0.05, ("c", 372), "pop"))
        L += end_card(s[6] + 0.1, total, [
            ("El look más votado lo revelamos en historias", "title", 70),
            ("Etiqueta a la amiga que siempre te pide consejo de outfit.", "body", 44),
            ("@valengcloset", "body_b", 46),
        ], dark=False, disclosure=AVISO_IA)
        return L

    def ev(s, total):
        e = whooshes(s, trans, [(0.0, "hit")])
        e += [(s[k] + 0.1, "pop") for k in range(1, 5)] + [(s[5] + 0.5, "pop")]
        return e

    return build("R2_engagement_viste_a_nuestra_ceo_cena_24", shots, trans, layers,
                 dict(bpm=104, seed=23, style="soft",
                      chords=[("C", ["C", "E", "G", "B"]), ("A", ["A", "C", "E", "G"]), ("F", ["F", "A", "C", "E"]), ("G", ["G", "B", "D", "F#"])]), ev)


# ======================================================= REEL 3 · Conversión
def reel3():
    steps = [
        (TIE("03_Rack"), "Mira nuestras historias: cada prenda publicada tiene código, talla y precio."),
        (CEO_SONRISA, "Escríbenos por DM con el código de la prenda que te gustó."),
        (EST("06_Zona_checkout"), "Te la reservamos 5 minutos desde que te enviamos los datos de pago."),
        (TIE("08_Etiquetas_y_control"), "Pagas por Nequi, nos envías el comprobante y verificamos tu pago."),
        (TIE("07_Empaques"), "Empacamos y despachamos a toda Colombia por Interrapidísimo."),
    ]
    shots = [Photo(O("10_Closet_Sale"), 2.3, (0.5, 0.42, 1.6), (0.5, 0.5, 1.0))]
    moves = [((0.5, 0.45, 1.05), (0.5, 0.5, 1.25)), ((0.5, 0.3, 1.3), (0.5, 0.36, 1.5)), ((0.45, 0.5, 1.0), (0.55, 0.5, 1.15)),
             ((0.5, 0.55, 1.25), (0.5, 0.48, 1.05)), ((0.5, 0.5, 1.0), (0.5, 0.5, 1.2))]
    for (img, _), (a, b) in zip(steps, moves):
        shots.append(Photo(img, 2.9, a, b))
    shots.append(Card(4.4, IVORY, "pattern_marfil", 0.10))
    shots.append(Card(3.4, NAVY, "pattern_azul", 0.12))
    trans = ["whip"] * 5 + ["flash", "fade"]

    def step_layer(n, txt):
        num = Image.new("RGBA", (96, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(num)
        d.ellipse((0, 0, 95, 95), fill=NAVY); f = F("body_b", 56)
        d.text((48, 50), str(n), font=f, fill=WHITE, anchor="mm")
        t = text_layer(txt, "body_b", 44, NAVY, maxw=720, align="left")
        row = Image.new("RGBA", (96 + 28 + t.width, max(96, t.height)), (0, 0, 0, 0))
        row.alpha_composite(num, (0, (row.height - 96) // 2)); row.alpha_composite(t, (124, (row.height - t.height) // 2))
        return panel(row, IVORY + (245,), pad=(36, 30))

    def layers(s, total):
        L = hook("¿Te gustó una prenda de nuestras historias? Así la haces tuya", 0.05, s[1] - 0.05, size=74)
        L.append(aviso(0.4, s[1] - 0.1, "Imagen conceptual creada con IA"))
        for k, (_, txt) in enumerate(steps):
            L.append(Layer(step_layer(k + 1, txt), s[k + 1] + 0.15, s[k + 2] - 0.1, ("c", 1240), "up"))
            L.append(Layer(pill(f"PASO {k + 1} DE 5", size=36), s[k + 1] + 0.05, s[k + 2] - 0.1, (72, 290), "left"))
            L.append(aviso(s[k + 1] + 0.3, s[k + 2] - 0.1, "Imagen ilustrativa creada con IA", y=1560))
        # tarjeta de precios (regla confirmada del manual v3)
        t0, t1 = s[6] + 0.1, s[7] - 0.05
        L.append(Layer(text_layer("Precios claros", "title", 92, NAVY), t0, t1, ("c", 300), "up"))
        b1 = stack([pill("SEGUNDA MANO", size=38), text_layer("$22.000", "body_b", 108, NAVY),
                    text_layer("por prenda en la dinámica Closet Sale", "body", 38, NAVY, maxw=780)], gap=10)
        b2 = stack([pill("NUEVA", fill=SKY, color=NAVY, size=38), text_layer("Precio individual", "body_b", 70, NAVY),
                    text_layer("confirmado en cada historia", "body", 38, NAVY, maxw=780)], gap=10)
        bw = max(b1.width, b2.width)
        b1 = panel(b1, WHITE, pad=(60 + (bw - b1.width) // 2, 40), outline=SKY); b2 = panel(b2, WHITE, pad=(60 + (bw - b2.width) // 2, 40), outline=SKY)
        L.append(Layer(b1, t0 + 0.25, t1, ("c", 520), "up"))
        L.append(Layer(b2, t0 + 0.6, t1, ("c", 1000), "up"))
        L.append(Layer(text_layer("Envíos a toda Colombia por Interrapidísimo", "body", 36, NAVY, maxw=880), t0 + 0.9, t1, ("c", 1420), "fade"))
        L += end_card(s[7] + 0.1, total, [
            ("Activa las notificaciones de nuestras historias", "title", 70),
            ("Escríbenos por DM con el código de la prenda.", "body_b", 46),
        ])
        return L

    def ev(s, total):
        e = whooshes(s, trans, [(0.0, "hit"), (s[6] + 0.35, "pop"), (s[6] + 0.7, "pop")])
        e += [(s[k] + 0.15, "click") for k in range(1, 6)]
        return e

    return build("R3_conversion_asi_compras_en_valeng_closet", shots, trans, layers,
                 dict(bpm=120, seed=37, style="pop",
                      chords=[("D", ["D", "F#", "A", "C#"]), ("B", ["B", "D", "F#", "A"]), ("G", ["G", "B", "D", "F#"]), ("A", ["A", "C#", "E", "G"])]), ev)


if __name__ == "__main__":
    which = sys.argv[1:] or ["1", "2", "3"]
    res = {}
    for k in which:
        out, total, starts = {"1": reel1, "2": reel2, "3": reel3}[k]()
        res[os.path.basename(out)] = {"duracion_s": round(total, 2), "cortes_s": [round(x, 2) for x in starts]}
    print(json.dumps(res, indent=1))
