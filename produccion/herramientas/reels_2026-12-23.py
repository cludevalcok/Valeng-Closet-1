"""Valeng Closet - reels del 23-12-2026 (miercoles, vispera del 24).

Sigue FEEDBACK.md: movimiento real (clip aprobado a 72 fps), 0 creditos, sin palabras
de "lujo". Tecnicas nuevas: numerales con video dentro, tira de pelicula, juego de
"pausa el video" y chat de compra animado (conversacion de ejemplo, no testimonio).
Uso: VC_ASSETS=... VC_CLIP=... [PREVIEW=1] python3 reels_2026-12-23.py <salida> [1 2 3]
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from vc_engine import *  # noqa
_s = importlib.util.spec_from_file_location("r20", os.path.join(os.path.dirname(__file__), "reels_2026-12-20.py"))
r20 = importlib.util.module_from_spec(_s); _s.loader.exec_module(r20)
src, crop, face_c, tmap, ramp, cam, full = r20.src, r20.crop, r20.face_c, r20.tmap, r20.ramp, r20.cam, r20.full
layer, spaced, ai_small, top_scrim, with_overlay, end_card = (
    r20.layer, r20.spaced, r20.ai_small, r20.top_scrim, r20.with_overlay, r20.end_card)
LOGO, LOGO_W = r20.LOGO, r20.LOGO_W
# El bajo del vestido usa solo cuadros originales (24 fps): interpolado mostraba artefactos en las piernas
SRC_K = (3 * 120 + 0) / (len(r20.CLIP) - 1) * r20.SRC_DUR / 5 if r20.CLIP else 1
AIS = "Visualización con IA · look de referencia"

def nat(t):
    """Cuadro original mas cercano (24 fps): el cuerpo se mueve a velocidad natural, sin
    interpolacion (a camara lenta la tela y las piernas mostraban cortes)."""
    return src(round(clamp(t, 0, 5) * 24) / 24 * SRC_K)

def portrait(t, size):
    """Rostro y hombros, con el borde inferior por encima del busto."""
    return crop(nat(t), .5, .2, 1080 / (.375 * 1920 * size[0] / size[1]), size)

def rounded_paste(c, im, xy, r=26):
    c.paste(im, xy, rounded_mask(im.size, r))

def face(t, z, size):
    fx, fy = face_c(t)
    return crop(src(t), fx, fy + .01, z, size)

def small_full(c, t, w, cx, y):
    rounded_paste(c, portrait(t, (w, round(w * 16 / 9))), (int(cx - w / 2), int(y)))

# ============================================================ REEL 1
def num_video(txt, t0, bg=IVORY):
    """Numeral gigante con la pasarela dentro; al final la camara lo atraviesa."""
    def fn(lt, d):
        base = crop(nat(t0 + lt), .5, .76, 2.0)
        go = ease_io((lt - (d - .75)) / .75)
        size = int(780 * (1 + .04 * lt) * (1 + 11 * go ** 2.6))
        m = Image.new("L", (W, H), 0)
        if size < 4200:
            ImageDraw.Draw(m).text((W / 2 - (size - 780) * .13 * go, 900), txt, font=font("titleb", size), fill=255, anchor="mm")
        if go > .6:
            m = Image.blend(m, Image.new("L", (W, H), 255), clamp((go - .6) / .3))
        c = Image.new("RGB", (W, H), bg); c.paste(base, (0, 0), m); c = c.convert("RGBA")
        a = ease_out(lt / .25) * (1 - clamp(go * 3))
        L = layer()
        draw_text(L, (W / 2, 330), "Mañana es", font("title", 108), NAVY, a, "ma")
        spaced(L, W / 2, 1450, "¿YA TIENES TU LOOK?", font("bold", 40), NAVY, ease_out((lt - .7) / .4) * (1 - clamp(go * 3)), 6)
        draw_text(L, (W / 2, 1560), AIS, font("body", 26), NAVY, a, "ma")
        c.alpha_composite(L); return c
    return fn

def film(lt, d):
    """Tira de pelicula: tres ventanas en movimiento que suben a distinto tiempo."""
    c = Image.new("RGBA", (W, H), NAVY + (255,))
    fw, fh, gap = 720, 640, 36
    off = 1500 * (1 - ease_out(lt / .8)) - 230 * lt
    for k in range(5):
        y = int(200 + off + k * (fh + gap))
        if y > H or y + fh < 0: continue
        t = min(.3 + k * .9 + .5 * lt, 5)
        if k % 2 == 0: im = face(max(t, 1.8), 2.0, (fw, fh))
        else: im = crop(nat(.6 + lt if k == 1 else 4.0 + .3 * lt), .5, .92 if k == 1 else .82, 2.1, (fw, fh))
        rounded_paste(c, im, ((W - fw) // 2, y), 18)
    dr = ImageDraw.Draw(c)
    for y in range(int((off) % 80) - 80, H, 80):
        for x in (70, W - 110): dr.rounded_rectangle((x, y, x + 40, y + 44), 8, fill=SKY)
    dr.rectangle((0, 1550, W, H), fill=NAVY)
    return c

def reel1():
    """Deseo · Mañana es 24 (~14 s)."""
    S = [Shot(3.0, num_video("24", 0))]
    def o2(L, lt, d, fr):
        fr = top_scrim(fr, 620, .5)
        words_in(L, W / 2, 290, "Que caiga suave.", font("title", 92), WHITE, lt, .1, .1)
        ai_small(L); return fr
    S.append(Shot(2.0, with_overlay(lambda lt, d: crop(nat(3 + lt), .5, .76, 2.0).convert("RGBA"), o2)))
    S.append(Shot(2.8, with_overlay(film, lambda L, lt, d, fr: ai_small(L, 1590)), "slideup", .35))
    def o5(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,)); t = lerp(3.4, 4.7, lt / d) if lt < d else 4.7
        e = ease_out(lt / .5)
        rounded_paste(c, face(t, 1.95, (600, 640)), (int(72 - 300 * (1 - e)), 250))
        rounded_paste(c, crop(src(max(t, 4.1)), .5, .82, 2.5, (600, 560)), (int(408 + 300 * (1 - e)), 930))
        L = layer()
        for i, s in enumerate(["Llega", "a tu", "ritmo."]):
            fade_text(L, (850, 360 + i * 105), s, font("title", 88), NAVY, lt, .3 + .15 * i)
        spaced(L, 236, 1130, "EL BOLSO", font("bold", 30), NAVY, ease_out((lt - .7) / .4), 4)
        spaced(L, 236, 1180, "HACE EL RESTO", font("body", 28), NAVY, ease_out((lt - .85) / .4), 3)
        draw_text(L, (W / 2, 1560), AIS, font("body", 26), NAVY, .9, "ma")
        c.alpha_composite(L); return c
    S.append(Shot(2.8, o5, "whipl", .3))
    S.append(Shot(3.6, end_card(["Moda para tu estilo,", "a tu ritmo."], "FELICES FIESTAS", "ESCRÍBENOS POR DM",
                                "¿Qué buscas para el 31?", AIS), "fade", .45))
    ev = [(0, "impact"), (.7, "pop"), (2.25, "whoosh"), (2.95, "impact"), (4.9, "whoosh"), (5.3, "click"),
          (7.65, "whoosh"), (8.1, "pop"), (10.6, "shimmer"), (11.9, "pop")]
    return S, ev, dict(bpm=100, prog=[[50, 54, 57, 61], [55, 59, 62, 66], [47, 50, 54, 57], [57, 61, 64, 67]], seed=23, style="house")

# ============================================================ REEL 2
CARDS = [("Vestido fluido", "bolso claro"), ("Jean oscuro", "blusa con brillo"), ("Blazer", "tenis blancos"),
         ("Falda midi", "botas"), ("Total negro", "un accesorio dorado"), ("Pantalón ancho", "top ajustado"),
         ("Camisa blanca", "aretes grandes"), ("Vestido corto", "blazer encima"), ("Conjunto de lino", "sandalias"),
         ("Falda larga", "tenis"), ("Jean claro", "camisa satinada"), ("Un toque amarillo", "para la suerte")]
PER = 4  # cuadros por tarjeta: ~7,5 combinaciones por segundo
PAL = [(IVORY, NAVY), (NAVY, WHITE), (SKY, NAVY)]

def card(k, pal):
    # Fondo fijo durante la ruleta: solo cambia el texto (evita destellos molestos)
    bg, fg = pal; a, b = CARDS[k % len(CARDS)]
    c = Image.new("RGBA", (W, H), bg + (255,)); L = layer()
    spaced(L, W / 2, 420, "TU LOOK DEL 31", font("bold", 36), fg, 1, 6)
    draw_text(L, (W / 2, 680), a, font("title", 106), fg, 1, "ma")
    draw_text(L, (W / 2, 840), "+", font("title", 90), fg, 1, "ma")
    draw_text(L, (W / 2, 990), b, font("title", 84), fg, 1, "ma")
    star(L, W / 2, 1230, 34, fg)
    spaced(L, W / 2, 1320, f"N.º {k % len(CARDS) + 1}", font("bold", 44), fg, 1, 4)
    c.alpha_composite(L); return c
_cards = {}
def roulette(start, pal):
    def fn(lt, d):
        k = start + int(lt * FPS + 1e-6) // PER
        k = (k * 5) % 12  # orden mezclado
        if (k, pal) not in _cards: _cards[(k, pal)] = card(k, pal)
        c = _cards[(k, pal)].copy(); L = layer()
        fg = pal[1]
        p = lt / d
        ImageDraw.Draw(L).rounded_rectangle((140, 1470, 140 + 800 * clamp(p), 1480), 5, fill=fg + (255,))
        spaced(L, W / 2, 1510, "¡PAUSA YA!", font("bold", 40), fg, 1, 6)
        c.alpha_composite(L); return c
    return fn

def reel2():
    """Engagement · Pausa y descubre tu look del 31 (~17 s)."""
    S = []
    def o1(lt, d):
        """Ventana en arco (eco del set aprobado) con la pasarela en movimiento."""
        c = Image.new("RGBA", (W, H), IVORY + (255,)); L = layer()
        w, h = 560, 900; m = Image.new("L", (w, h), 0); dm = ImageDraw.Draw(m)
        dm.ellipse((0, 0, w, w), fill=255); dm.rectangle((0, w // 2, w, h), fill=255)
        fr = portrait(.2 + lt, (w, h))
        c.paste(fr, ((W - w) // 2, int(660 + 80 * (1 - ease_out(lt / .4)))), m)
        words_in(L, W / 2, 260, "Pausa el video", font("title", 108), NAVY, lt, -.2, .08)
        words_in(L, W / 2, 390, "y descubre tu look", font("title", 92), NAVY, lt, .2, .08)
        spaced(L, W / 2, 545, "JUEGO PARA LA NOCHE DEL 31", font("bold", 34), NAVY, ease_out((lt - .7) / .4), 5)
        draw_text(L, (W / 2, 1600), AIS, font("body", 26), NAVY, ease_out((lt - .4) / .3), "ma")
        c.alpha_composite(L); return c
    S.append(Shot(2.6, o1))
    def cnt(lt, d):
        n = 3 - min(2, int(lt / .6)); u = (lt % .6) / .6
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        spaced(L, W / 2, 420, "DEDO LISTO", font("bold", 40), SKY, 1, 8)
        draw_text(L, (W / 2, 880), str(n), font("title", int(560 - 120 * ease_out(u))), WHITE, 1, "mm")
        ImageDraw.Draw(L).arc((230, 570, 850, 1190), -90, -90 + 360 * u, fill=SKY + (255,), width=5)
        c.alpha_composite(L); return c
    S.append(Shot(1.8, cnt, "flash", .2))
    S.append(Shot(4.8, roulette(0, PAL[0])))
    def mid(lt, d):
        c = Image.new("RGBA", (W, H), IVORY + (255,)); t = min(3.2 + .5 * lt, 5)
        rounded_paste(c, face(t, 1.95, (936, 760)), (72, 250)); L = layer()
        words_in(L, W / 2, 1090, "¿Qué te salió?", font("title", 104), NAVY, lt, .15, .1)
        fade_text(L, (W / 2, 1245), "Si no te gustó, tienes otra oportunidad.", font("body", 40), NAVY, lt, .6)
        draw_text(L, (W / 2, 1560), AIS, font("body", 26), NAVY, .9, "ma")
        c.alpha_composite(L); return c
    S.append(Shot(2.4, mid, "flash", .25))
    S.append(Shot(2.8, roulette(7, PAL[2]), "whip", .2))
    def end(lt, d):
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        paste_logo(c, LOGO_W, 260, W / 2, 360, ease_out(lt / .5))
        words_in(L, W / 2, 680, "Comenta", font("title", 120), WHITE, lt, .15, .1)
        words_in(L, W / 2, 825, "tu número", font("title", 120), WHITE, lt, .35, .1)
        spaced(L, W / 2, 1050, "Y RETA A UNA AMIGA", font("bold", 42), WHITE, ease_out((lt - .9) / .4), 5)
        fade_text(L, (W / 2, 1160), "Compártele el reel: que pause ella.", font("body", 40), WHITE, lt, 1.2)
        fade_text(L, (W / 2, 1530), "Ideas de combinación, no prendas a la venta.", font("body", 28), WHITE, lt, 1.4)
        c.alpha_composite(L); return c
    S.append(Shot(3.6, end, "fade", .35))
    ev = [(0, "whoosh"), (.9, "shimmer"), (2.6, "impact"), (3.2, "impact"), (3.8, "impact")]
    ev += [(4.4 + i * PER * 2 / FPS, "click") for i in range(18)] + [(9.2, "shimmer"), (11.5, "whoosh")]
    ev += [(11.6 + i * PER * 2 / FPS, "click") for i in range(10)] + [(14.4, "impact"), (15.3, "pop")]
    return S, ev, dict(bpm=112, prog=[[57, 60, 64, 67], [50, 53, 57, 60], [55, 59, 62, 65], [48, 52, 55, 59]], seed=5, style="house")

# ============================================================ REEL 3
CHAT = [  # (quien, lineas, segundo de entrada)
    ("c", ["Hola, vi una prenda en historias.", "Te paso el código."], .3),
    ("v", ["¡Hola! Revisamos y te confirmamos", "disponibilidad, estado y talla."], 1.9),
    ("v", ["Segunda mano del Closet Sale:", "$22.000 por prenda."], 3.6),
    ("c", ["¡La quiero!"], 5.2),
    ("v", ["Te la reservamos 5 minutos desde", "que te enviamos los datos de pago."], 6.4),
    ("c", ["Listo, pagué por Nequi.", "Te mando el comprobante."], 8.4),
    ("v", ["Verificamos el pago y despachamos", "por Interrapidísimo."], 10.1),
    ("v", ["Costo y tiempo del envío:", "te los confirmamos por aquí."], 11.8),
]
def chat(lt, d):
    c = Image.new("RGBA", (W, H), IVORY + (255,))
    body = layer(); hs = [44 + 52 * len(m[1]) + 24 for m in CHAT]
    tot = 0
    for (w_, ls, at), h in zip(CHAT, hs):
        tot += (h + 26) * ease_io((lt - at) / .3)
        if w_ == "v": tot += 102 * ease_io((lt - at + .75) / .25) * (1 - ease_io((lt - at) / .3))
    y = 470 - max(0, tot - 1030)
    f = font("body", 40); fb = font("bold", 42)
    for (who, ls, at), h in zip(CHAT, hs):
        p = ease_out((lt - at) / .3)
        if p > 0:
            ff = [fb if "$" in s or "5 minutos" in s else f for s in ls]
            bw = max(text_w(g, s) for g, s in zip(ff, ls)) + 72
            x = 72 if who == "v" else W - 72 - bw
            yy = y + 40 * (1 - p)
            panel(body, (x, yy, x + bw, yy + h), NAVY if who == "v" else SKY, p, 28)
            for i, s in enumerate(ls):
                draw_text(body, (x + 36, yy + 26 + i * 52), s, ff[i], WHITE if who == "v" else NAVY, p)
        # indicador "escribiendo" antes de cada respuesta de la tienda
        elif who == "v" and 0 < lt - (at - .7):
            yy = y; panel(body, (72, yy, 212, yy + 76), NAVY, 1, 28)
            for j in range(3):
                r = 8 + 3 * math.sin(lt * 9 - j)
                ImageDraw.Draw(body).ellipse((112 + j * 30 - r, yy + 38 - r, 112 + j * 30 + r, yy + 38 + r), fill=WHITE + (255,))
            break
        y += (h + 26) * ease_io((lt - at) / .3)
    # mascara: la conversacion no pasa sobre la cabecera ni el aviso
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 440, W, 1530), fill=255)
    a = ImageChops.multiply(body.split()[3], m); body.putalpha(a); c.alpha_composite(body)
    L = layer(); dr = ImageDraw.Draw(L)
    paste_logo(c, "01_identidad/logotipos/logo_circular_transparente.png", 150, 147, 250)
    draw_text(L, (250, 262), "Valeng Closet", font("title", 58), NAVY)
    draw_text(L, (250, 340), "Así se compra por DM", font("body", 36), NAVY)
    dr.line((72, 425, W - 72, 425), fill=SKY + (255,), width=3)
    draw_text(L, (W / 2, 1550), "Conversación de ejemplo", font("body", 28), NAVY, 1, "ma")
    c.alpha_composite(L); return c

def reel3():
    """Conversion · Asi se compra por DM (~21 s)."""
    S = []
    def o1(lt, d):
        c = Image.new("RGBA", (W, H), NAVY + (255,)); L = layer()
        small_full(c, 1.9 + lt, 500, W / 2, 680 + 60 * (1 - ease_out(lt / .5)))
        words_in(L, W / 2, 280, "¿Te da pena", font("title", 108), WHITE, lt, -.25, .08)
        words_in(L, W / 2, 410, "escribirnos?", font("title", 108), WHITE, lt, .3, .1)
        spaced(L, W / 2, 570, "MIRA QUÉ FÁCIL ES", font("bold", 36), SKY, ease_out((lt - .8) / .4), 6)
        draw_text(L, (W / 2, 1595), AIS, font("body", 26), WHITE, ease_out((lt - .5) / .3), "ma")
        c.alpha_composite(L); return c
    S.append(Shot(2.6, o1))
    S.append(Shot(14.2, chat, "slideup", .35))
    S.append(Shot(4.0, end_card(["Tu look del 31", "empieza con un DM"], "SEGUNDA MANO: $22.000 POR PRENDA", "ESCRÍBENOS POR DM",
                                "Las prendas nuevas tienen su propio precio.", AIS), "fade", .4))
    ev = [(0, "impact"), (.8, "shimmer"), (2.45, "whoosh")] + [(2.6 + m[2], "pop") for m in CHAT] + [(16.8, "shimmer"), (18.1, "pop")]
    return S, ev, dict(bpm=94, prog=[[53, 57, 60, 64], [48, 52, 55, 59], [50, 53, 57, 60], [46, 50, 53, 57]], seed=44, style="pop")

NAMES = {1: ("VC_20261223_Reel1_Deseo_Manana_es_24", reel1),
         2: ("VC_20261223_Reel2_Engagement_Pausa_tu_look_del_31", reel2),
         3: ("VC_20261223_Reel3_Conversion_Asi_se_compra_por_DM", reel3)}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k in [int(x) for x in sys.argv[2:]] or [1, 2, 3]:
        name, f = NAMES[k]; shots, ev, mk = f(); total = sum(s.dur for s in shots)
        if os.environ.get("PREVIEW"):
            ims = [compose(shots, i * .5)[0].convert("RGB").resize((270, 480)) for i in range(int(total * 2))]
            sh = Image.new("RGB", (8 * 270, (len(ims) + 7) // 8 * 480), "white")
            for i, im in enumerate(ims): sh.paste(im, (i % 8 * 270, i // 8 * 480))
            sh.save(os.path.join(out, f"preview_{k}.jpg")); print(name, total); continue
        wav = os.path.join(out, name + ".wav")
        mix_and_write(total, music(total, mk["bpm"], mk["prog"], mk["seed"], mk["style"]), ev, wav)
        render_video(shots, os.path.join(out, name + ".mp4"), wav, grain_amt=3)
        os.remove(wav); print("OK", name, round(total, 2))
