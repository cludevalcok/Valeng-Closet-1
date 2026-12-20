import sys, os, math
from engine import *

TMP = os.path.join(os.path.dirname(__file__), 'tmp'); os.makedirs(TMP, exist_ok=True)
DISC = 'Looks de referencia · Visualización con IA'
FR_HOOK = (72, 600, 936, 1000, IVORY)  # ventana editorial

class Custom:
    def __init__(self, dur, fn): self.dur, self.fn = dur, fn
    def render(self, t): return self.fn(t)

def title(lines, size=88, color=NAVY, fp=P400, align='left'):
    return layer_text(lines, fp, size, color, align=align)

def disclosure(y=1580, color=NAVY, t0=0, t1=99):
    return Overlay(layer_text([DISC], J400, 28, color, width=936), 72, y, t0, t1, 'fade')

def num_badge(n, d=150, bg=NAVY, fg=WHITE):
    L = Image.new('RGBA', (d, d), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    dr.ellipse((0, 0, d - 1, d - 1), fill=bg + (255,)); f = font(P700, int(d * .62))
    tw = dr.textlength(str(n), font=f); asc, des = f.getmetrics()
    dr.text(((d - tw) / 2, (d - asc - des) / 2 - d * .02), str(n), font=f, fill=fg)
    return L

def logo_layer(width=240, name='logo_principal_transparente.png'):
    lg = logo_trim(name); h = int(lg.size[1] * width / lg.size[0]); return lg.resize((width, h), Image.LANCZOS)

def end_card(photo, box, lines, sub, cta, t_len, bg=IVORY):
    """Tarjeta final: logo, foto en ventana, mensaje y CTA."""
    def fn(t):
        k = ease(t / t_len)
        sh = Shot(photo, 1, (box[0], box[1], box[2]), (box[0], box[1] + .02, box[2] * .9), frame=(162, 420, 756, 760, bg))
        return sh.render(k)
    return fn

# ====================================================================== REEL 1
def reel1():
    o = P['out']; T = 22.0
    tl, ov, tr, ev = [], [], [], []
    tl.append((0.0, Shot(o + 'CEO_Outfit_06_Ocasion_Especial.jpg', 2.0, (.5, .30, .66), (.5, .33, .54), frame=FR_HOOK)))
    ov.append(Overlay(title(['Un look para cada', 'plan de diciembre'], 88), 72, 270, .05, 2.0, 'up', tout=.15))
    ov.append(disclosure(1625, t1=2.0))
    seq = [('CEO_Outfit_03_Almuerzo.jpg', '01 · Almuerzo', (.5, .25, .42), (.5, .29, .36)),
           ('CEO_Outfit_04_Cena.jpg', '02 · Cena', (.5, .30, .36), (.5, .26, .42)),
           ('CEO_Outfit_05_Cena_Romantica.jpg', '03 · Cita', (.5, .25, .42), (.5, .29, .36)),
           ('CEO_Outfit_09_Casual.jpg', '04 · Casual', (.5, .30, .36), (.5, .26, .42)),
           ('CEO_Outfit_08_Deportiva.jpg', '05 · Activa', (.5, .25, .42), (.5, .29, .36)),
           ('CEO_Outfit_06_Ocasion_Especial.jpg', '06 · Gala', (.5, .30, .36), (.5, .26, .42))]
    kinds = ['flash', 'whip', 'whipL', 'zoom', 'whip', 'flash']
    t = 2.0
    for i, (f, lab, da, db) in enumerate(seq):
        up = i % 2 == 0
        tl.append((t, Shot(o + f, 1.5, (.5, .52 if up else .46, 1.0), (.5, .47 if up else .50, .88))))
        tl.append((t + 1.5, Shot(o + f, 1.0, da, db)))
        ov.append(Overlay(pill(lab, size=40), 72, 250, t + .1, t + 1.45, 'left', dist=60, tin=.3, tout=.15))
        tr.append((t, kinds[i], .3)); ev.append((t - .2, sfx_whoosh(.4, seed=i))); ev.append((t + 1.5, sfx_shutter(i)))
        ev.append((t + .1, sfx_pop()))
        t += 2.5
    # cierre 17.0–22.0
    tl.append((17.0, Shot(P['out'] + 'CEO_Outfit_10_Closet_Sale.jpg', 5.0, (.5, .36, .62), (.5, .38, .52), frame=(162, 470, 756, 760, IVORY))))
    tr.append((17.0, 'whipL', .3)); ev.append((16.8, sfx_whoosh(.4, seed=9)))
    ov.append(Overlay(logo_layer(250), 'c', 262, 17.2, T, 'fade'))
    ov.append(Overlay(title(['Las prendas disponibles', 'se publican en historias'], 60, align='center'), 'c', 1262, 17.4, T, 'up'))
    ov.append(Overlay(pill('Activa las notificaciones', size=42), 'c', 1440, 17.8, T, 'pop')); ev.append((17.8, sfx_pop()))
    ov.append(Overlay(layer_text([DISC], J400, 28, NAVY, align='center'), 'c', 1565, 18.0, T, 'fade'))
    ev.append((0.0, sfx_hit())); ev.append((17.8, sfx_ding()))
    a = f'{TMP}/r1.wav'; write_audio(a, T, ev, bpm=120, seed=11)
    render(tl, ov, T, f'{OUT}/reel_01_deseo_looks_diciembre.mp4', a, tr)

# ====================================================================== REEL 2
def grid_fn(files, labels):
    cells = []
    def fn(t):
        c = Image.new('RGB', (W, H), IVORY)
        pat = rgba(P['id'] + 'patrones/pattern_marfil.png').resize((1080, 1080)); al = pat.split()[3].point(lambda v: int(v * .1))
        c.paste(pat, (0, 0), al); c.paste(pat, (0, 1080), al)
        cw, ch, gx, gy, x0, y0 = 456, 580, 24, 24, 72, 430
        for i, f in enumerate(files):
            k = ease_out((t - i * .12) / .35)
            if k <= 0: continue
            src = img(f); z = .62 - .04 * min(1, t / 4)
            win = camera(src, .5, .36, z, cw, ch)
            x = x0 + (i % 2) * (cw + gx); y = y0 + (i // 2) * (ch + gy) + int((1 - k) * 60)
            m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 22, fill=int(255 * k))
            c.paste(win, (x, y), m)
            s = 1 + .08 * max(0, math.sin((t - 1.2 - i * .5) * math.pi * 2)) if t > 1.2 else 1
            b = num_badge(i + 1, int(92 * s)); c.paste(b, (x + 18, y + 18), b)
        return c
    return fn

def reel2():
    o = P['out']; T = 22.0
    tl, ov, tr, ev = [], [], [], []
    tl.append((0.0, Shot(P['ceo'] + 'CEO_05_Sonrisa.jpg', 2.0, (.5, .30, .62), (.5, .27, .48), frame=FR_HOOK)))
    ov.append(Overlay(title(['Tú vistes a', 'nuestra CEO'], 96), 72, 262, .05, 2.0, 'up', tout=.15))
    ov.append(Overlay(pill('Plan: Nochebuena', size=40), 72, 1500, .4, 2.0, 'left'))
    # reglas sobre el set de arco azul (sin persona)
    tl.append((2.0, Shot(P['est'] + '05_Set_arco_azul.png', 1.5, (.5, .55, .80), (.5, .50, .70))))
    tr.append((2.0, 'flash', .3)); ev.append((1.85, sfx_whoosh(.35, seed=3)))
    card = boxed(stack(title(['4 opciones.'], 80), layer_text(['Comenta el número', 'del look que elijas'], J700, 46, NAVY, width=800)), alpha=240)
    ov.append(Overlay(card, 'c', 1150, 2.1, 3.45, 'pop', tout=.1)); ev.append((2.1, sfx_pop()))
    opts = [('CEO_Outfit_04_Cena.jpg', 'Elegante'), ('CEO_Outfit_05_Cena_Romantica.jpg', 'Romántico'),
            ('CEO_Outfit_06_Ocasion_Especial.jpg', 'De gala'), ('CEO_Outfit_09_Casual.jpg', 'Relajado')]
    kinds = ['whip', 'whipL', 'zoom', 'whip']
    t = 3.5
    for i, (f, lab) in enumerate(opts):
        tl.append((t, Shot(o + f, 1.75, (.5, .50, 1.0), (.5, .47, .86))))
        tl.append((t + 1.75, Shot(o + f, 1.0, (.5, .25, .42), (.5, .29, .36))))
        ov.append(Overlay(num_badge(i + 1, 150), 72, 250, t + .05, t + 1.7, 'pop', tout=.12))
        ov.append(Overlay(pill(lab, size=42), 240, 290, t + .2, t + 1.7, 'left', tout=.12))
        tr.append((t, kinds[i], .3)); ev += [(t - .2, sfx_whoosh(.4, seed=10 + i)), (t + .05, sfx_pop()), (t + 1.75, sfx_shutter(i))]
        t += 2.75
    files = [o + f for f, _ in opts]
    tl.append((14.5, Custom(4.0, grid_fn(files, [l for _, l in opts]))))
    tr.append((14.5, 'flash', .3))
    ov.append(Overlay(title(['¿1, 2, 3 o 4?'], 96, align='center'), 'c', 262, 14.6, 18.4, 'up', tout=.15))
    for k in range(4): ev.append((14.6 + k * .12, sfx_pop()))
    tl.append((18.5, Shot(P['ceo'] + 'CEO_05_Sonrisa.jpg', 3.5, (.5, .30, .60), (.5, .30, .50), frame=(162, 470, 756, 760, IVORY))))
    tr.append((18.5, 'whipL', .3)); ev.append((18.3, sfx_whoosh(.4, seed=20)))
    ov.append(Overlay(logo_layer(250), 'c', 262, 18.6, T, 'fade'))
    ov.append(Overlay(title(['Comenta tu número'], 72, align='center'), 'c', 1262, 18.8, T, 'up'))
    ov.append(Overlay(layer_text(['y etiqueta a quien te acompaña', 'en Nochebuena'], J400, 40, NAVY, align='center'), 'c', 1370, 19.1, T, 'up'))
    ov.append(Overlay(layer_text([DISC], J400, 28, NAVY, align='center'), 'c', 1520, 19.3, T, 'fade'))
    ev += [(0.0, sfx_hit()), (18.8, sfx_ding())]
    a = f'{TMP}/r2.wav'; write_audio(a, T, ev, bpm=118, seed=22, prog=((57, 60, 64, 67), (53, 57, 60, 64), (48, 52, 55, 59), (55, 59, 62, 65)))
    render(tl, ov, T, f'{OUT}/reel_02_engagement_viste_a_la_ceo.mp4', a, tr)

# ====================================================================== REEL 3
def step_card(n, head, sub):
    b = num_badge(n, 110)
    h = layer_text(head, P400, 64, NAVY, width=740)
    s = layer_text(sub, J400, 36, NAVY, width=740, spacing=1.3)
    txt = stack(h, s, gap=6)
    row = Image.new('RGBA', (110 + 30 + txt.size[0], max(110, txt.size[1])), (0, 0, 0, 0))
    row.alpha_composite(b, (0, 0)); row.alpha_composite(txt, (140, 0))
    return boxed(row, pad=(40, 36), alpha=246)

def timer_layer(t, t0, dur):
    d = 180; L = Image.new('RGBA', (d, d), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    k = max(0, min(1, (t - t0) / dur))
    dr.ellipse((6, 6, d - 6, d - 6), outline=SKY + (255,), width=12)
    dr.arc((6, 6, d - 6, d - 6), -90, -90 + 360 * (1 - k * .25), fill=NAVY + (255,), width=12)
    f = font(J700, 54); s = '5 min'; tw = dr.textlength(s, font=f)
    dr.text(((d - tw) / 2, d / 2 - 36), s, font=f, fill=NAVY)
    return L

class TimerOverlay:
    def __init__(self, x, y, t0, t1): self.x, self.y, self.t0, self.t1 = x, y, t0, t1
    def apply(self, fr, t):
        if self.t0 <= t <= self.t1:
            L = timer_layer(t, self.t0, self.t1 - self.t0)
            a = ease_out((t - self.t0) / .3); L.putalpha(L.split()[3].point(lambda v: int(v * a))); fr.paste(L, (self.x, self.y), L)

def price_fn(T0):
    def fn(t):
        c = Image.new('RGB', (W, H), NAVY)
        pat = rgba(P['id'] + 'patrones/pattern_azul.png').resize((1080, 1080)); al = pat.split()[3].point(lambda v: int(v * .35))
        c.paste(pat, (0, 0), al); c.paste(pat, (0, 1080), al)
        return c
    return fn

def reel3():
    o = P['out']; T = 24.0
    tl, ov, tr, ev = [], [], [], []
    tl.append((0.0, Shot(o + 'CEO_Outfit_10_Closet_Sale.jpg', 2.0, (.5, .32, .64), (.5, .34, .52), frame=FR_HOOK)))
    ov.append(Overlay(title(['¿Te gustó una prenda', 'de nuestras historias?'], 76), 72, 262, .05, 2.0, 'up', tout=.15))
    ov.append(Overlay(pill('Así la haces tuya en 5 pasos', size=40, bg=SKY, fg=NAVY), 72, 1500, .45, 2.0, 'left'))
    steps = [
        (2.0, Shot(P['est'] + '01_Vista_principal.png', 3.0, (.30, .5, 1.0), (.70, .5, 1.0), curve=lambda x: x), 1, ['Mira las historias'], ['Cada prenda tiene código,', 'talla y precio.'], 'flash'),
        (5.0, Shot(o + 'CEO_Outfit_02_Reunion.jpg', 3.0, (.5, .34, .62), (.5, .30, .50), frame=(72, 250, 936, 900, IVORY)), 2, ['Escríbenos por DM'], ['con el código de la prenda.'], 'whip'),
        (8.0, Shot(P['est'] + '06_Zona_checkout.png', 3.0, (.5, .50, .80), (.5, .46, .66), frame=(72, 250, 936, 900, IVORY)), 3, ['Te la reservamos'], ['durante 5 minutos desde que', 'te enviamos el método de compra.'], 'whipL'),
        (11.0, Shot(P['tienda'] + '06_Recibo.png', 3.0, (.5, .45, .74), (.5, .40, .60), frame=(72, 250, 936, 900, IVORY)), 4, ['Pagas por Nequi'], ['y nos envías el comprobante.', 'Lo verificamos y confirmamos.'], 'zoom'),
        (14.0, Shot(P['coque'] + 'Coque_03_Coordinador_Closet.jpg', 1.5, (.5, .34, .60), (.5, .32, .52), frame=(72, 250, 936, 900, IVORY)), 5, ['Empacamos y enviamos'], ['por Interrapidísimo', 'a toda Colombia.'], 'whip'),
    ]
    for (t0, sh, n, head, sub, k) in steps:
        tl.append((t0, sh)); tr.append((t0, k, .3)); ev += [(t0 - .2, sfx_whoosh(.4, seed=30 + n)), (t0 + .25, sfx_pop())]
        y = 1200 if n == 1 else 1185
        ov.append(Overlay(step_card(n, head, sub), 72, y, t0 + .2, t0 + 2.85, 'up', tout=.12))
    tl.append((15.5, Shot(P['tienda'] + '07_Empaques.png', 1.5, (.5, .45, .70), (.5, .50, .58), frame=(72, 250, 936, 900, IVORY))))
    ev.append((15.5, sfx_shutter(7)))
    ov.append(TimerOverlay(830, 1205, 8.3, 10.95))
    # precios de la dinámica
    tl.append((17.0, Custom(3.5, price_fn(17.0)))); tr.append((17.0, 'flash', .3))
    ov.append(Overlay(logo_layer(250, 'logo_monocromatico_blanco.png'), 'c', 262, 17.1, 20.45, 'fade', tout=.1))
    ov.append(Overlay(title(['Closet Sale'], 104, WHITE, align='center'), 'c', 500, 17.15, 20.45, 'up', tout=.1))
    c1 = boxed(stack(layer_text(['SEGUNDA MANO'], J700, 40, NAVY, align='center', width=760),
                     layer_text(['$22.000'], J700, 108, NAVY, align='center', width=760),
                     layer_text(['por prenda de la dinámica'], J400, 36, NAVY, align='center', width=760), gap=0, align='center'), pad=(48, 30))
    c2 = boxed(stack(layer_text(['PRENDAS NUEVAS'], J700, 40, NAVY, align='center', width=760),
                     layer_text(['Precio individual', 'en cada historia'], J400, 44, NAVY, align='center', width=760), gap=4, align='center'), bg=SKY, pad=(48, 30))
    ov.append(Overlay(c1, 'c', 700, 17.4, 20.45, 'pop', tout=.1)); ev += [(17.4, sfx_pop()), (17.5, sfx_ding())]
    ov.append(Overlay(c2, 'c', 1110, 17.9, 20.45, 'pop', tout=.1)); ev.append((17.9, sfx_pop()))
    # cierre
    tl.append((20.5, Shot(P['ceo'] + 'CEO_05_Sonrisa.jpg', 3.5, (.5, .30, .60), (.5, .30, .50), frame=(162, 470, 756, 760, IVORY))))
    tr.append((20.5, 'whipL', .3)); ev.append((20.3, sfx_whoosh(.4, seed=40)))
    ov.append(Overlay(logo_layer(250), 'c', 262, 20.6, T, 'fade'))
    ov.append(Overlay(title(['Activa las notificaciones'], 64, align='center'), 'c', 1262, 20.8, T, 'up'))
    ov.append(Overlay(pill('Escríbenos por DM con el código', size=40), 'c', 1370, 21.1, T, 'pop')); ev.append((21.1, sfx_pop()))
    ov.append(Overlay(layer_text(['Imágenes de referencia · Visualización con IA'], J400, 28, NAVY, align='center'), 'c', 1490, 21.3, T, 'fade'))
    ev += [(0.0, sfx_hit())]
    a = f'{TMP}/r3.wav'; write_audio(a, T, ev, bpm=122, seed=33, prog=((50, 53, 57, 60), (55, 58, 62, 65), (48, 52, 55, 59), (53, 57, 60, 64)))
    render(tl, ov, T, f'{OUT}/reel_03_conversion_como_comprar.mp4', a, tr)

if __name__ == '__main__':
  OUT = sys.argv[1]; which = sys.argv[2:] or ['1', '2', '3']; os.makedirs(OUT, exist_ok=True)
  for w in which:
      {'1': reel1, '2': reel2, '3': reel3}[w]()
      print('reel', w, 'ok', flush=True)
