"""Valeng Closet - reels del 21-12-2026 (lunes, 3 dias para Navidad).

Siguen producciones/_tarea/FEEDBACK.md: movimiento real (unico clip aprobado, interpolado
a 72 fps), estetica de pasarela, 0 creditos, sin palabras de "lujo".
Tecnicas nuevas respecto al 20-12: revelado de color (B/N -> color con barrido),
pantalla dividida en dos tiempos, congelado con marco, ventanas con marco de color,
FAQ animada. Encuadres: nunca se recorta el busto (cerrados: rostro, bajo del vestido,
manos con bolso).

Uso:
  VC_ASSETS=<carpeta extraida de los ZIP> VC_CLIP=<cuadros JPG a 72 fps> \
  python3 reels_2026-12-21.py <salida> [1 2 3]
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *  # noqa

_spec = importlib.util.spec_from_file_location("r20", os.path.join(os.path.dirname(__file__), "reels_2026-12-20.py"))
r20 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(r20)
src, crop, face_c, tmap, ramp, cam, full = r20.src, r20.crop, r20.face_c, r20.tmap, r20.ramp, r20.cam, r20.full
layer, spaced, ai_small, top_scrim, with_overlay, end_card, curtain = (
    r20.layer, r20.spaced, r20.ai_small, r20.top_scrim, r20.with_overlay, r20.end_card, r20.curtain)
LOGO, LOGO_W = r20.LOGO, r20.LOGO_W
AIS = "Visualización con IA · look de referencia"

def gray(im):
    return ImageOps_gray(im)

def ImageOps_gray(im):
    g = im.convert("L").convert("RGB")
    return g

def color_reveal(tm, cm, start=.6, dur=1.0):
    """Arranca en B/N y un barrido diagonal revela el color."""
    def fn(lt, d):
        t = tm(lt, d); cx, cy, z = cm(lt, d)
        col = crop(src(t), cx, cy, z)
        g = gray(col)
        p = ease_io((lt - start) / dur)
        if p <= 0: return g.convert("RGBA")
        if p >= 1: return col.convert("RGBA")
        m = Image.new("L", (W, H), 0)
        y = int(-400 + (H + 800) * p)
        ImageDraw.Draw(m).polygon([(0, 0), (W, 0), (W, y - 400), (0, y)], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(30))
        out = g.copy(); out.paste(col, (0, 0), m)
        return out.convert("RGBA")
    return fn

def split_two(t0a, t0b, rate=.55):
    """Pantalla dividida vertical: la misma pasarela en dos tiempos."""
    def fn(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,))
        for k, t0 in enumerate((t0a, t0b)):
            p = ease_out((lt - k * .25) / .45)
            if p <= 0: continue
            t = min(t0 + rate * lt, 5.0)
            band = crop(src(t), .5, .5, 1.0 if k == 0 else 1.0, (532, H))
            y = int((1 - p) * (H * .25) * (1 if k == 0 else -1))
            c.paste(band, (k * 548, y))
        L = layer(); ai_small(L, 1588); c.alpha_composite(L)
        return c
    return fn

def freeze(t_src, cm, at=.9):
    """Corre en camara lenta y se congela con un marco fino."""
    def fn(lt, d):
        t = t_src + .45 * min(lt, at)
        cx, cy, z = cm
        fr = crop(src(t), cx, cy, z).convert("RGBA")
        if lt > at:
            p = ease_out((lt - at) / .35)
            m = int(40 + 30 * p)
            dr = ImageDraw.Draw(fr)
            dr.rectangle((m, m + 160, W - m, H - m - 160), outline=WHITE + (int(255 * p),), width=3)
            if lt < at + .12:  # destello de "foto"
                fr = Image.blend(fr.convert("RGB"), Image.new("RGB", (W, H), WHITE), .5 * (1 - (lt - at) / .12)).convert("RGBA")
        return fr
    return fn

def window(tm, cx, cy, z, box, bg, zoom_to=None):
    x, y, w, h = box
    def fn(lt, d):
        t = tm(lt, d); zz = z if zoom_to is None else lerp(z, zoom_to, ease_io(lt / d))
        c = Image.new("RGBA", (W, H), bg + (255,))
        if cx == "face":
            fx, fy = face_c(t); c.paste(crop(src(t), fx, fy + .01, zz, (w, h)), (x, y))
        else:
            c.paste(crop(src(t), cx, cy, zz, (w, h)), (x, y))
        return c
    return fn

# ===================================================================== REEL 1
def reel1():
    """Deseo · Faltan 3 dias (~17 s)."""
    S = []
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 700, .55)
        words_in(L, W / 2, 300, "Faltan 3 días.", font("title", 104), WHITE, lt, .3, .12)
        words_in(L, W / 2, 425, "¿Y tu look?", font("title", 104), WHITE, lt, .7, .12)
        spaced(L, W / 2, 585, "CUENTA REGRESIVA AL 24", font("body", 30), WHITE, ease_out((lt - 1.2) / .5), 6)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.6, with_overlay(color_reveal(ramp(0.0, 1.6, .4), cam((.5, .5, 1.0), (.5, .47, 1.12)), .5, 1.2), o1)))
    # 2 · Pantalla dividida: dos tiempos de la misma pasarela
    S.append(Shot(3.0, split_two(0.2, 2.4), "whip", .3))
    # 3 · Bajo del vestido en camara muy lenta + texto
    def o3(L, lt, d, fr):
        fr = top_scrim(fr, 560, .5)
        words_in(L, W / 2, 300, "Que se mueva contigo.", font("title", 84), WHITE, lt, .25, .1)
        ai_small(L)
        return fr
    S.append(Shot(2.6, with_overlay(full(tmap(1.2, 1.9), cam((.5, .92, 2.3), (.5, .91, 2.15))), o3), "flash", .3))
    # 4 · Congelado tipo foto
    def o4(L, lt, d, fr):
        if lt > 1.0:
            spaced(L, W / 2, 250, "GUARDA ESTA IDEA", font("bold", 34), WHITE, ease_out((lt - 1.0) / .4), 6)
        ai_small(L)
    S.append(Shot(2.4, with_overlay(freeze(2.6, (.5, .48, 1.05)), o4), "whipl", .3))
    # 5 · Rostro en ventana con marco cielo
    def o5(L, lt, d, fr):
        words_in(L, W / 2, 1160, "Sin afán.", font("title", 96), NAVY, lt, .25, .12)
        words_in(L, W / 2, 1275, "Con estilo.", font("title", 96), NAVY, lt, .55, .12)
        ai_small(L, 1560, NAVY, .85, shadow=False)
    S.append(Shot(2.8, with_overlay(window(tmap(3.2, 4.4), "face", 0, 1.95, (110, 260, 860, 780), SKY, 2.15), o5), "fade", .35))
    S.append(Shot(3.6, end_card(["Moda para tu estilo,", "a tu ritmo."], "CLOSET SALE · DICIEMBRE",
                                "ESCRÍBENOS POR DM", "Cuéntanos qué buscas para el 24.", AIS), "fade", .45))
    ev = [(0.0, "whoosh"), (0.6, "shimmer"), (2.45, "whoosh"), (2.7, "pop"), (2.95, "pop"),
          (5.45, "impact"), (8.0, "whoosh"), (9.05, "click"), (10.6, "whoosh"), (13.4, "shimmer"), (14.8, "pop")]
    return S, ev, dict(bpm=96, prog=[[52, 55, 59, 64], [48, 52, 55, 60], [53, 57, 60, 64], [55, 59, 62, 67]], seed=21, style="pop")

# ===================================================================== REEL 2
OCASIONES = [
    ("1", "Cena del 24", "con la familia", IVORY, NAVY, ("face", 0, 1.9), tmap(2.8, 4.0)),
    ("2", "Primera cita", "de diciembre", SKY, NAVY, (.5, .5, 1.0), ramp(0.1, 1.6, .5)),
    ("3", "Noche del 31", "para recibir el año", NAVY, WHITE, (.5, .82, 2.3), tmap(3.9, 4.9)),
]

def ocasion(n, a, b, bg, fg, framing, tm):
    box = (140, 420, 800, 1000)
    def fn(lt, d):
        cx, cy, z = framing
        base = window(tm, cx, cy, z, box, bg, z * 1.08)(lt, d)
        L = layer(); dr = ImageDraw.Draw(L)
        p = ease_out(lt / .4)
        draw_text(L, (W / 2, 150), n, font("title", 170), fg, p, "ma")
        dr.rectangle((140 - 6, 420 - 6, 940 + 6, 1420 + 6), outline=fg + (int(255 * p),), width=2)
        fade_text(L, (W / 2, 1490), a, font("title", 84), fg, lt, .3, .45)
        fade_text(L, (W / 2, 1600), b, font("body", 40), fg, lt, .5, .45)
        draw_text(L, (W / 2, 1700), AIS, font("body", 24), fg, .8 * p, "ma")
        base.alpha_composite(L); return base
    return fn

def reel2():
    """Engagement · ¿A donde llevarias este look? (~18 s)."""
    S = []
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 760, .6)
        words_in(L, W / 2, 290, "Un solo look.", font("title", 96), WHITE, lt, .2, .1)
        words_in(L, W / 2, 410, "¿A dónde lo llevas?", font("title", 88), WHITE, lt, .55, .1)
        spaced(L, W / 2, 560, "VOTA EN LOS COMENTARIOS", font("bold", 30), WHITE, ease_out((lt - 1.1) / .5), 5)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.6, curtain(with_overlay(full(ramp(0.0, 1.5, .45), cam((.5, .47, 1.05), (.5, .45, 1.15))), o1), .55)))
    kinds = ["flash", "whip", "whipl"]
    for i, o in enumerate(OCASIONES):
        S.append(Shot(3.2, ocasion(*o), kinds[i], .3))
    def end(lt, d):
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        paste_logo(c, LOGO_W, 260, W / 2, 360, ease_out(lt / .5))
        words_in(L, W / 2, 680, "¿1, 2 o 3?", font("title", 120), WHITE, lt, .2, .1)
        for k in range(3):
            p = ease_out((lt - .7 - k * .15) / .35)
            if p <= 0: continue
            cx = W / 2 + (k - 1) * 220; cy = 960; r = 72 * (0.6 + 0.4 * p)
            ImageDraw.Draw(L).ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE + (int(255 * p),), width=3)
            draw_text(L, (cx, cy), str(k + 1), font("title", 72), WHITE, p, "mm")
        spaced(L, W / 2, 1120, "COMENTA TU NÚMERO", font("bold", 40), WHITE, ease_out((lt - 1.3) / .4), 5)
        fade_text(L, (W / 2, 1210), "Y etiqueta a quien te acompaña ese día.", font("body", 34), WHITE, lt, 1.6, .5)
        draw_text(L, (W / 2, 1560), AIS, font("body", 26), WHITE, .8 * ease_out((lt - 1.8) / .5), "ma")
        c.alpha_composite(L); return c
    S.append(Shot(3.8, end, "fade", .4))
    ev = [(0.0, "whoosh"), (0.3, "shimmer")]
    t = 2.6
    for i in range(3):
        ev += [(t - .15, "whoosh"), (t + .1, "impact" if i == 0 else "pop"), (t + .35, "click")]
        t += 3.2
    ev += [(t + .7 + k * .15, "pop") for k in range(3)] + [(t + 1.3, "shimmer")]
    return S, ev, dict(bpm=100, prog=[[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]], seed=12, style="house")

# ===================================================================== REEL 3
FAQ = [
    ("¿Cuánto cuesta?", ["Segunda mano del Closet Sale:", "$22.000 por prenda.", "Las nuevas: precio en cada historia."]),
    ("¿Cómo compro?", ["Escríbenos por DM", "con el código de la prenda."]),
    ("¿Me la apartan?", ["Sí: 5 minutos desde que", "te enviamos los datos de pago."]),
    ("¿Cómo pago?", ["Por Nequi.", "Te enviamos los datos por DM."]),
    ("¿Envían a mi ciudad?", ["Envíos nacionales por Interrapidísimo.", "Costo y tiempo: te los confirmamos por DM."]),
]
FAQ_FRAMES = [((.5, .92, 2.3), tmap(1.4, 2.4)), (("face",), tmap(2.9, 3.9)), ((.5, .80, 2.4), tmap(3.9, 4.8)),
              (("fit",), ramp(0.2, 1.4, .5)), (("face",), tmap(3.6, 4.6))]

def faq_shot(k, q, ans, framing, tm):
    def fn(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,))
        t = tm(lt, d)
        if framing[0] == "face":
            fx, fy = face_c(t); c.paste(crop(src(t), fx, fy + .01, 1.9, (W, 820)), (0, 0))
        elif framing[0] == "fit":  # cuerpo entero reducido, sin recortar el torso
            ImageDraw.Draw(c).rectangle((0, 0, W, 820), fill=NAVY)
            c.paste(src(t).resize((461, 820), Image.LANCZOS), ((W - 461) // 2, 0))
        else:
            c.paste(crop(src(t), *framing, (W, 820)), (0, 0))
        L = layer(); dr = ImageDraw.Draw(L)
        draw_text(L, (W - 40, 780), AIS, font("body", 22), WHITE, .85, "ra")
        p = ease_out(lt / .35)
        spaced(L, W / 2, 900, f"PREGUNTA {k + 1} DE 5", font("bold", 30), NAVY, p, 6)
        fade_text(L, (W / 2, 975), q, font("title", 86), NAVY, lt, .1, .4)
        q2 = ease_out((lt - .6) / .3)
        if q2 > 0:
            dr.line((W / 2 - 60 * q2, 1135, W / 2 + 60 * q2, 1135), fill=NAVY + (255,), width=2)
        for i, s in enumerate(ans):
            bold = "$" in s
            fade_text(L, (W / 2, 1185 + i * 64), s, font("bold" if bold else "body", 46 if bold else 40), NAVY, lt, .7 + i * .2, .4, 14)
        c.alpha_composite(L); return c
    return fn

def reel3():
    """Conversion · Lo que nos preguntan antes de comprar (~22 s)."""
    S = []
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 720, .6)
        words_in(L, W / 2, 290, "Lo que nos preguntan", font("title", 88), WHITE, lt, .2, .1)
        words_in(L, W / 2, 400, "antes de comprar", font("title", 88), WHITE, lt, .5, .1)
        spaced(L, W / 2, 545, "5 RESPUESTAS EN 20 SEGUNDOS", font("bold", 30), WHITE, ease_out((lt - 1.0) / .5), 5)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.4, curtain(with_overlay(full(tmap(0.0, 1.0), cam((.5, .48, 1.0), (.5, .46, 1.1))), o1), .5)))
    kinds = ["flash", "whip", "whipl", "whip", "whipl"]
    for k, ((q, ans), (fr, tm)) in enumerate(zip(FAQ, FAQ_FRAMES)):
        S.append(Shot(3.1, faq_shot(k, q, ans, fr, tm), kinds[k], .3))
    S.append(Shot(3.8, end_card(["¿Otra duda?", "Escríbenos por DM"], "TE RESPONDEMOS CON TALLA Y PRECIO",
                                "@VALENGCLOSET", "Segunda mano: $22.000 por prenda.", AIS), "fade", .4))
    ev = [(0.0, "whoosh"), (0.3, "shimmer")]
    t = 2.4
    for k in range(5):
        ev += [(t - .15, "whoosh"), (t + .15, "pop"), (t + .75, "click")]
        t += 3.1
    ev += [(t + .1, "shimmer"), (t + 1.3, "pop")]
    return S, ev, dict(bpm=108, prog=[[50, 54, 57, 62], [55, 59, 62, 67], [52, 55, 59, 64], [57, 61, 64, 69]], seed=31, style="house")

NAMES = {1: ("VC_20261221_Reel1_Deseo_Faltan_3_dias", reel1),
         2: ("VC_20261221_Reel2_Engagement_A_donde_lo_llevas", reel2),
         3: ("VC_20261221_Reel3_Conversion_Preguntas_antes_de_comprar", reel3)}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    which = [int(x) for x in sys.argv[2:]] or [1, 2, 3]
    prev = os.environ.get("PREVIEW")
    for k in which:
        name, f = NAMES[k]
        shots, ev, mk = f()
        total = sum(s.dur for s in shots)
        if prev:
            ts = [i * 0.5 for i in range(int(total * 2))]
            ims = [compose(shots, t)[0].convert("RGB").resize((270, 480)) for t in ts]
            cols = 8; rows = (len(ims) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * 270, rows * 480), "white")
            for i, im in enumerate(ims):
                sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
            sheet.save(os.path.join(out, f"preview_{k}.jpg")); print(name, total); continue
        wav = os.path.join(out, name + ".wav")
        mus = music(total, mk["bpm"], mk["prog"], mk["seed"], mk["style"])
        mix_and_write(total, mus, ev, wav)
        render_video(shots, os.path.join(out, name + ".mp4"), wav, grain_amt=3)
        os.remove(wav)
        print("OK", name, round(total, 2))
