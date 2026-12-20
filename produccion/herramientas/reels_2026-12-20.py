"""Valeng Closet - reels del 20-12-2026 (domingo).

Siguiendo producciones/_tarea/FEEDBACK.md (17-12): nada de fotos fijas con zoom;
estetica de pasarela con movimiento real; sin gastar creditos; sin palabras de "lujo".
Material de movimiento: el unico clip aprobado por Valentina
(producciones/2026-12-17/prueba_video_ia/prueba_kling_editorial_5s.mp4), interpolado
a 72 fps para camara lenta real y re-encuadrado con cortes nuevos.

Encuadres: nunca se recorta el busto. Los planos cerrados son rostro (borde inferior
por encima del escote), bajo del vestido y manos con bolso.

Uso:
  VC_ASSETS=<carpeta con 01_identidad/fuentes y 01_identidad/logotipos> \
  VC_CLIP=<carpeta con los cuadros JPG del clip a 72 fps> \
  python3 reels_2026-12-20.py <salida> [1 2 3]
"""
import os, sys, glob
from functools import lru_cache
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *  # noqa

CLIP = sorted(glob.glob(os.path.join(os.environ.get("VC_CLIP", ""), "*.jpg")))
SRC_DUR = 5.0417
LOGO = "01_identidad/logotipos/logo_principal_transparente.png"
LOGO_W = "01_identidad/logotipos/logo_monocromatico_blanco.png"
AI = "Look de referencia · Visualización con IA · no es una prenda a la venta"

@lru_cache(maxsize=90)
def frame_at_idx(i):
    return Image.open(CLIP[i]).convert("RGB")

def src(t):
    i = int(round(clamp(t / SRC_DUR) * (len(CLIP) - 1)))
    return frame_at_idx(i)

def face_c(t):
    """Centro aproximado del rostro (normalizado) segun el tiempo del clip."""
    keys = [(0.0, .50, .25), (1.6, .50, .22), (3.1, .50, .20), (4.6, .52, .19), (5.05, .52, .195)]
    for (t0, x0, y0), (t1, x1, y1) in zip(keys, keys[1:]):
        if t <= t1:
            u = clamp((t - t0) / (t1 - t0)); return lerp(x0, x1, u), lerp(y0, y1, u)
    return keys[-1][1:]

def crop(im, cx, cy, z, size=(W, H)):
    """Recorte con zoom z (1 = ancho completo) al tamano dado."""
    tw, th = size
    cw = im.width / z; ch = cw * th / tw
    if ch > im.height:
        ch = im.height; cw = ch * tw / th
    x0 = clamp(cx * im.width - cw / 2, 0, im.width - cw)
    y0 = clamp(cy * im.height - ch / 2, 0, im.height - ch)
    return im.resize((tw, th), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

def tmap(s0, s1):
    return lambda lt, d: lerp(s0, s1, clamp(lt / d) if d else 0)

def ramp(s0, s1, slow=0.35):
    """Rampa de velocidad: normal -> camara lenta -> normal."""
    def f(lt, d):
        u = clamp(lt / d)
        # velocidad relativa 1 en extremos, 'slow' en el centro
        g = lambda x: x - (1 - slow) * (x - math.sin(2 * math.pi * x) / (2 * math.pi))
        return lerp(s0, s1, g(u) / g(1))
    return f

def cam(a, b):
    return lambda lt, d: tuple(lerp(x, y, ease_io(clamp(lt / d))) for x, y in zip(a, b))

def full(tm, cm):
    def fn(lt, d):
        t = tm(lt, d); cx, cy, z = cm(lt, d)
        return crop(src(t), cx, cy, z).convert("RGBA")
    return fn

def face_window(tm, z0, z1, box, bg=IVORY):
    x, y, w, h = box
    def fn(lt, d):
        t = tm(lt, d); cx, cy = face_c(t)
        z = lerp(z0, z1, ease_io(clamp(lt / d)))
        c = Image.new("RGBA", (W, H), bg + (255,))
        c.paste(crop(src(t), cx, cy + .005, z, (w, h)), (x, y))
        return c
    return fn

def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def spaced(layer_, cx, y, s, f, fill, alpha=1.0, track=6):
    ws = [text_w(f, ch) + track for ch in s]
    x = cx - (sum(ws) - track) / 2
    for ch, w_ in zip(s, ws):
        draw_text(layer_, (x, y), ch, f, fill, alpha); x += w_

def ai_small(L, y=1588, color=WHITE, alpha=1.0, text=AI, shadow=True):
    f = font("body", 26)
    if shadow:
        draw_text(L, (W / 2 + 2, y + 2), text, f, (0, 0, 0), alpha * .55, "ma")
    draw_text(L, (W / 2, y), text, f, color, alpha, "ma")

def top_scrim(fr, h=620, a=0.55):
    g = np.linspace(a, 0, h)[:, None]
    arr = np.asarray(fr.convert("RGB"), dtype=np.float32)
    arr[:h] *= (1 - g[..., None])
    return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")

def bottom_scrim(fr, h=520, a=0.5):
    g = np.linspace(0, a, h)[:, None]
    arr = np.asarray(fr.convert("RGB"), dtype=np.float32)
    arr[H - h:] *= (1 - g[..., None])
    return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")

def with_overlay(base, over):
    def fn(lt, d):
        fr = base(lt, d)
        L = layer(); r = over(L, lt, d, fr)
        if isinstance(r, Image.Image):
            fr = r
        fr.alpha_composite(L)
        return fr
    return fn

def end_card(lines, sub, cta, cta2, disclaimer, bg=IVORY):
    def fn(lt, d):
        c = Image.new("RGBA", (W, H), bg + (255,))
        L = layer()
        a = ease_out(lt / .6)
        paste_logo(c, LOGO, 300, W / 2, 520 - 20 * (1 - a), a)
        ft = font("title", 84)
        for i, s in enumerate(lines):
            fade_text(L, (W / 2, 800 + i * 100), s, ft, NAVY, lt, .35 + i * .15, .6)
        p = ease_out((lt - .9) / .5)
        if p > 0:
            ImageDraw.Draw(L).line((W / 2 - 60 * p, 1030, W / 2 + 60 * p, 1030), fill=NAVY + (255,), width=2)
        spaced(L, W / 2, 1065, sub, font("body", 30), NAVY, ease_out((lt - 1.0) / .5), 5)
        spaced(L, W / 2, 1250, cta, font("bold", 40), NAVY, ease_out((lt - 1.3) / .5), 5)
        if cta2:
            fade_text(L, (W / 2, 1318), cta2, font("body", 34), NAVY, lt, 1.5, .5)
        draw_text(L, (W / 2, 1560), disclaimer, font("body", 26), NAVY, .8 * ease_out((lt - 1.6) / .5), "ma")
        c.alpha_composite(L)
        return c
    return fn

def curtain(base, dur=.7):
    """Apertura de telon navy (gancho visual)."""
    def fn(lt, d):
        fr = base(lt, d)
        p = ease_io(lt / dur)
        if p < 1:
            dr = ImageDraw.Draw(fr); hh = int(H / 2 * (1 - p))
            dr.rectangle((0, 0, W, hh), fill=NAVY + (255,)); dr.rectangle((0, H - hh, W, H), fill=NAVY + (255,))
        return fr
    return fn

# ===================================================================== REEL 1
def reel1():
    """Deseo · Pasarela de domingo (~16 s)."""
    S = []
    # 1 · Gancho: telon + bajo del vestido en camara muy lenta
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 700, .5)
        words_in(L, W / 2, 300, "Diciembre", font("title", 104), WHITE, lt, .35, .12)
        words_in(L, W / 2, 420, "se camina así.", font("title", 104), WHITE, lt, .6, .12)
        spaced(L, W / 2, 575, "PASARELA DE DOMINGO", font("body", 30), WHITE, ease_out((lt - 1.0) / .5), 6)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.4, curtain(with_overlay(full(tmap(2.0, 2.75), cam((.5, .84, 2.0), (.5, .83, 1.9))), o1))))
    # 2 · Plano general caminando (rampa de velocidad)
    def o2(L, lt, d, fr):
        ai_small(L)
    S.append(Shot(2.8, with_overlay(full(ramp(0.0, 1.7, .4), cam((.5, .50, 1.0), (.5, .47, 1.10))), o2), "flash", .3))
    # 3 · Triptico horizontal: rostro / bajo del vestido / manos y bolso (nunca el busto)
    def trip(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,))
        bands = [("face", 3.0, 0.00, 2.1), ((.5, .86, 1.7), 1.6, 0.12, None), ((.5, .815, 1.9), 3.9, 0.24, None)]
        for k, (cm_, s0, delay, zf) in enumerate(bands):
            p = ease_out((lt - delay) / .45)
            if p <= 0: continue
            t = min(s0 + .4 * lt, 5.0)
            if cm_ == "face":
                cx, cy = face_c(t); band = crop(src(t), cx, cy + .01, zf, (W, 628))
            else:
                band = crop(src(t), *cm_, (W, 628))
            dx = int((1 - p) * (W if k % 2 == 0 else -W) * .35)
            m = Image.new("L", (W, 628), int(255 * p))
            c.paste(band, (dx, k * 646), m)
        L = layer(); ai_small(L, 1588); c.alpha_composite(L)
        return c
    S.append(Shot(3.0, trip, "whip", .32))
    # 4 · Rostro en ventana editorial (borde inferior por encima del escote)
    def o4(L, lt, d, fr):
        words_in(L, W / 2, 1150, "Tu estilo,", font("title", 92), NAVY, lt, .3, .12)
        words_in(L, W / 2, 1260, "a tu ritmo.", font("title", 92), NAVY, lt, .55, .12)
        ai_small(L, 1560, NAVY, .85, shadow=False)
    S.append(Shot(2.8, with_overlay(face_window(tmap(3.0, 4.3), 1.95, 2.15, (72, 250, 936, 800)), o4), "fade", .35))
    # 5 · Detalle: manos y bolso, camara lenta
    def o5(L, lt, d, fr):
        fr = top_scrim(fr, 520, .45)
        spaced(L, W / 2, 300, "EL DETALLE HACE EL LOOK", font("body", 34), WHITE, ease_out((lt - .3) / .5), 6)
        ai_small(L)
        return fr
    S.append(Shot(2.6, with_overlay(full(tmap(3.9, 5.0), cam((.5, .80, 2.5), (.5, .79, 2.35))), o5), "whipl", .3))
    # 6 · Cierre
    S.append(Shot(3.4, end_card(["Moda para tu estilo,", "a tu ritmo."], "CLOSET SALE · DICIEMBRE",
                                "ESCRÍBENOS POR DM", "¿Qué prenda quieres ver en la pasarela?",
                                "Visualización con IA · look de referencia"), "fade", .45))
    ev = [(0.0, "whoosh"), (0.35, "shimmer"), (2.3, "click"), (5.1, "whoosh"), (5.15, "pop"), (5.3, "pop"), (5.45, "pop"),
          (8.1, "shimmer"), (10.7, "whoosh"), (13.4, "impact"), (14.6, "shimmer")]
    return S, ev, dict(bpm=92, prog=[[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65], [52, 55, 59, 64]], seed=20, style="pop")

# ===================================================================== REEL 2
ERRORES = [
    ("Estrenar sin probarte", "el look completo.", "Pruébatelo con zapatos y bolso antes del 24.",
     full(tmap(0.4, 1.6), cam((.5, .80, 1.9), (.5, .78, 1.8)))),
    ("Que todo compita", "por atención.", "Elige una protagonista: la prenda, el brillo o el accesorio.",
     full(tmap(0.0, 1.3), cam((.5, .50, 1.0), (.5, .48, 1.08)))),
    ("Comprar solo", "por la foto.", "Pregunta talla y medidas reales por DM antes de pagar.",
     full(tmap(1.4, 2.6), cam((.40, .84, 2.4), (.42, .82, 2.2)))),
    ("Olvidar los", "accesorios.", "Un bolso claro ilumina un look oscuro.",
     full(tmap(3.9, 5.0), cam((.5, .90, 2.7), (.5, .90, 2.55)))),
    ("Dejarlo todo para", "el último día.", "Escoge hoy y llega tranquila al 24.",
     None),
]

def err_shot(n, l1, l2, tip, base):
    PANEL_Y = 1150
    def fn(lt, d):
        if base is None:
            t = lerp(3.0, 4.2, clamp(lt / d)); cx, cy = face_c(t)
            fr = crop(src(t), cx, cy + .04, 1.7).convert("RGBA")
        else:
            fr = base(lt, d)
        c = fr.copy(); dr = ImageDraw.Draw(c)
        p = ease_out(lt / .4)
        y0 = int(PANEL_Y + (H - PANEL_Y) * (1 - p))
        dr.rectangle((0, y0, W, H), fill=IVORY + (255,))
        L = layer()
        draw_text(L, (72, y0 + 50), f"0{n}", font("title", 120), NAVY, ease_out((lt - .2) / .4))
        draw_text(L, (260, y0 + 62), "ERROR", font("bold", 30), NAVY, ease_out((lt - .25) / .4))
        draw_text(L, (260, y0 + 100), "FRECUENTE", font("body", 30), NAVY, ease_out((lt - .25) / .4))
        fade_text(L, (72, y0 + 205), l1, font("title", 64), NAVY, lt, .35, .4, 16, "la")
        fade_text(L, (72, y0 + 280), l2, font("title", 64), NAVY, lt, .45, .4, 16, "la")
        # tip en Jost, maximo 2 lineas
        f = font("body", 36); words = tip.split(); lines = [""]
        for w_ in words:
            test = (lines[-1] + " " + w_).strip()
            if text_w(f, test) > 900: lines.append(w_)
            else: lines[-1] = test
        for i, s in enumerate(lines):
            fade_text(L, (72, y0 + 380 + i * 48), s, f, NAVY, lt, 1.0 + i * .1, .4, 12, "la")
        draw_text(L, (72, 1080), "Visualización con IA · look de referencia", font("body", 26), WHITE, .9 * p)
        c.alpha_composite(L)
        return c
    return fn

def reel2():
    """Engagement · 5 errores al vestirte para el 24 (~22 s)."""
    S = []
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 760, .6)
        words_in(L, W / 2, 290, "5 errores al vestirte", font("title", 88), WHITE, lt, .2, .1)
        words_in(L, W / 2, 400, "para el 24", font("title", 88), WHITE, lt, .5, .1)
        spaced(L, W / 2, 545, "GUÁRDALO ANTES DE LA CENA", font("bold", 30), WHITE, ease_out((lt - 1.0) / .5), 5)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.6, curtain(with_overlay(full(ramp(0.0, 1.5, .45), cam((.5, .46, 1.0), (.5, .44, 1.12))), o1), .55)))
    kinds = ["flash", "whip", "whipl", "whip", "flash"]
    for i, (l1, l2, tip, base) in enumerate(ERRORES):
        S.append(Shot(3.3, err_shot(i + 1, l1, l2, tip, base), kinds[i], .3))
    def end(lt, d):
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        paste_logo(c, LOGO_W, 260, W / 2, 360, ease_out(lt / .5))
        words_in(L, W / 2, 700, "¿Cuál has cometido?", font("title", 88), WHITE, lt, .25, .1)
        # numeros 1-5 que aparecen como opciones para comentar
        for k in range(5):
            p = ease_out((lt - .8 - k * .12) / .35)
            if p <= 0: continue
            cx = W / 2 + (k - 2) * 170; cy = 960
            r = 62 * (0.6 + 0.4 * p)
            ImageDraw.Draw(L).ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE + (int(255 * p),), width=3)
            draw_text(L, (cx, cy), str(k + 1), font("title", 64), WHITE, p, "mm")
        spaced(L, W / 2, 1110, "COMENTA EL NÚMERO", font("bold", 40), WHITE, ease_out((lt - 1.5) / .4), 5)
        fade_text(L, (W / 2, 1200), "Guárdalo y compártelo con quien va contigo al plan.", font("body", 34), WHITE, lt, 1.8, .5)
        draw_text(L, (W / 2, 1560), "Visualización con IA · look de referencia", font("body", 26), WHITE, .8 * ease_out((lt - 1.8) / .5), "ma")
        c.alpha_composite(L); return c
    S.append(Shot(3.6, end, "fade", .4))
    ev = [(0.0, "whoosh"), (0.25, "shimmer")]
    t = 2.6
    for i in range(5):
        ev += [(t - .15, "whoosh"), (t + .25, "impact" if i == 0 else "pop"), (t + 1.0, "click")]
        t += 3.3
    ev += [(t + .8 + k * .12, "pop") for k in range(5)] + [(t + 1.5, "shimmer")]
    return S, ev, dict(bpm=104, prog=[[50, 57, 62, 65], [46, 53, 58, 62], [53, 57, 60, 65], [48, 55, 60, 64]], seed=7, style="house")

# ===================================================================== REEL 3
def reel3():
    """Conversion · Regalos con el Closet Sale (~19 s)."""
    S = []
    def o1(L, lt, d, fr):
        fr = top_scrim(fr, 700, .55)
        words_in(L, W / 2, 300, "¿Regalo de", font("title", 100), WHITE, lt, .2, .1)
        words_in(L, W / 2, 415, "último momento?", font("title", 100), WHITE, lt, .45, .1)
        spaced(L, W / 2, 565, "5 DÍAS PARA NAVIDAD", font("bold", 32), WHITE, ease_out((lt - .9) / .5), 6)
        ai_small(L, alpha=ease_out((lt - .3) / .4))
        return fr
    S.append(Shot(2.4, curtain(with_overlay(full(tmap(3.85, 4.75), cam((.5, .80, 2.5), (.5, .79, 2.35))), o1), .5)))
    # Precio: regla del manual
    def price(lt, d):
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        spaced(L, W / 2, 470, "EN EL CLOSET SALE", font("body", 36), WHITE, ease_out((lt - .1) / .4), 6)
        p = ease_out((lt - .35) / .55)
        if p > 0:
            # el precio sube desde una mascara
            P = layer(); draw_text(P, (W / 2, 640), "$22.000", font("bold", 200), WHITE, 1.0, "ma")
            off = int(120 * (1 - p)); P = P.transform(P.size, Image.AFFINE, (1, 0, 0, 0, 1, -off))
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 600, W, 900), fill=int(255 * min(1, p * 1.4)))
            c.paste(P, (0, 0), ImageChops.multiply(P.split()[3], m))
        spaced(L, W / 2, 905, "POR PRENDA · SEGUNDA MANO", font("bold", 40), SKY, ease_out((lt - .9) / .4), 5)
        fade_text(L, (W / 2, 1060), "Las prendas nuevas tienen su precio", font("body", 36), WHITE, lt, 1.4, .5)
        fade_text(L, (W / 2, 1108), "en cada historia.", font("body", 36), WHITE, lt, 1.5, .5)
        star(L, W / 2, 1300, 26, SKY, ease_out((lt - 1.7) / .4))
        c.alpha_composite(L); return c
    S.append(Shot(3.4, price, "flash", .3))
    # Para quien: lista con ventana de pasarela
    who = ["Para mamá", "Para tu hermana", "Para el amigo secreto", "Para ti"]
    def lista(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,))
        t = lerp(0.2, 1.7, clamp(lt / d))
        c.paste(crop(src(t), .5, .50, 1.6, (440, 1090)), (568, 330))
        L = layer()
        words_in(L, 72, 330, "¿Para quién", font("title", 76), NAVY, lt, .1, .1, anchor_center=False)
        words_in(L, 72, 420, "es?", font("title", 76), NAVY, lt, .3, .1, anchor_center=False)
        for k, s in enumerate(who):
            p = ease_out((lt - .7 - k * .55) / .35)
            if p <= 0: continue
            y = 640 + k * 150
            dr = ImageDraw.Draw(L)
            dr.ellipse((72, y, 72 + 52, y + 52), outline=NAVY + (int(255 * p),), width=3)
            q = ease_out((lt - .95 - k * .55) / .25)
            if q > 0:
                dr.line([(86, y + 27), (96, y + 38), (112, y + 16)], fill=NAVY + (int(255 * q),), width=5)
            draw_text(L, (148 - 20 * (1 - p), y + 2), s, font("body", 40), NAVY, p)
        fade_text(L, (72, 1480), "Pregunta por DM las tallas disponibles.", font("body", 34), NAVY, lt, 3.0, .5, 10, "la")
        draw_text(L, (568, 1432), "Visualización con IA · look de referencia", font("body", 22), NAVY, .8)
        c.alpha_composite(L); return c
    S.append(Shot(4.4, lista, "whip", .3))
    # Pasos
    steps = [("1", "Mira las prendas", "en nuestras historias."), ("2", "Escríbenos por DM", "con el código de la prenda."),
             ("3", "Reserva de 5 minutos", "y pago por Nequi."), ("4", "Envíos a todo", "Colombia.")]
    def pasos(lt, d):
        fr = Image.new("RGBA", (W, H), IVORY + (255,))
        t = lerp(2.6, 3.9, clamp(lt / d)); cx, cy = face_c(t)
        fr.paste(crop(src(t), cx, cy + .01, 2.0, (W, 500)), (0, 0))
        fr.paste(crop(src(t), .5, .93, 1.7, (W, 280)), (0, 1640))
        draw_text(fr, (W / 2, 1600), "Visualización con IA · look de referencia", font("body", 22), NAVY, .8, "ma")
        L = layer()
        spaced(L, W / 2, 580, "ASÍ LA APARTAS", font("bold", 36), NAVY, ease_out(lt / .4), 6)
        for k, (n, a, b) in enumerate(steps):
            p = ease_out((lt - .4 - k * .6) / .4)
            if p <= 0: continue
            y = 700 + k * 215
            ImageDraw.Draw(L).ellipse((72, y, 72 + 96, y + 96), fill=NAVY + (int(255 * p),))
            draw_text(L, (120, y + 48), n, font("title", 56), WHITE, p, "mm")
            draw_text(L, (200 + 30 * (1 - p), y + 2), a, font("title", 56), NAVY, p)
            draw_text(L, (200 + 30 * (1 - p), y + 70), b, font("body", 36), NAVY, p)
        fr.alpha_composite(L); return fr
    S.append(Shot(4.0, pasos, "whipl", .3))
    S.append(Shot(3.8, end_card(["Escríbenos", "REGALO por DM"], "Y TE MOSTRAMOS LO DISPONIBLE",
                                "@VALENGCLOSET", "Prendas de segunda mano a $22.000 cada una.",
                                "Visualización con IA · look de referencia"), "fade", .4))
    ev = [(0.0, "whoosh"), (0.3, "shimmer"), (2.3, "impact"), (2.85, "click"), (3.3, "pop")]
    ev += [(5.8 + .7 + k * .55, "pop") for k in range(4)]
    ev += [(10.2, "whoosh")] + [(10.6 + k * .6, "click") for k in range(4)] + [(14.2, "whoosh"), (15.6, "shimmer")]
    return S, ev, dict(bpm=110, prog=[[55, 59, 62, 66], [52, 55, 59, 62], [48, 52, 55, 59], [50, 54, 57, 60]], seed=3, style="house")

NAMES = {1: ("VC_20261220_Reel1_Deseo_Pasarela_de_domingo", reel1),
         2: ("VC_20261220_Reel2_Engagement_5_errores_para_el_24", reel2),
         3: ("VC_20261220_Reel3_Conversion_Regalos_Closet_Sale", reel3)}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    which = [int(x) for x in sys.argv[2:]] or [1, 2, 3]
    prev = os.environ.get("PREVIEW")
    for k in which:
        name, f = NAMES[k]
        shots, ev, mk = f()
        total = sum(s.dur for s in shots)
        if prev:
            ts = [float(x) for x in prev.split(",")] if prev != "auto" else [i * 0.5 for i in range(int(total * 2))]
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
