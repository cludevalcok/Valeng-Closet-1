import sys, os
from engine import *
from reels import title, num_badge, logo_layer, DISC

BASE = sys.argv[1]
HS = f'{BASE}/historias'; PO = f'{BASE}/portadas'
for d in (HS, f'{HS}/guias_stickers', PO): os.makedirs(d, exist_ok=True)

def canvas(bg=IVORY, pattern=True):
    c = Image.new('RGBA', (W, H), bg + (255,))
    if pattern:
        pat = rgba(P['id'] + ('patrones/pattern_marfil.png' if bg != NAVY else 'patrones/pattern_azul.png')).resize((1080, 1080))
        al = pat.split()[3].point(lambda v: int(v * (.10 if bg != NAVY else .35)))
        p2 = pat.copy(); p2.putalpha(al); c.alpha_composite(p2, (0, 0)); c.alpha_composite(p2, (0, 1080))
    return c

def window(c, path, box, cx=.5, cy=.4, hf=.7, r=24):
    x, y, w, h = box
    win = camera(img(path), cx, cy, hf, w, h).convert('RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    win.putalpha(m); c.alpha_composite(win, (x, y))

def put(c, L, x, y):
    if x == 'c': x = (W - L.size[0]) // 2
    c.alpha_composite(L, (x, y))

def logo_top(c, name='logo_principal_transparente.png'):
    put(c, logo_layer(200, name), 'c', 120)

def zone(c, box, label):
    g = c.copy(); d = ImageDraw.Draw(g); x0, y0, x1, y1 = box
    for x in range(x0, x1, 28): d.line((x, y0, min(x + 14, x1), y0), fill=NAVY, width=4); d.line((x, y1, min(x + 14, x1), y1), fill=NAVY, width=4)
    for y in range(y0, y1, 28): d.line((x0, y, x0, min(y + 14, y1)), fill=NAVY, width=4); d.line((x1, y, x1, min(y + 14, y1)), fill=NAVY, width=4)
    f = font(J700, 34); tw = d.textlength(label, font=f)
    d.rounded_rectangle(((x0 + x1 - tw) / 2 - 20, (y0 + y1) / 2 - 30, (x0 + x1 + tw) / 2 + 20, (y0 + y1) / 2 + 30), 30, fill=SKY)
    d.text(((x0 + x1 - tw) / 2, (y0 + y1) / 2 - 24), label, font=f, fill=NAVY)
    return g

def save(c, name, zones=()):
    c.convert('RGB').save(f'{HS}/{name}.png', optimize=True)
    g = c
    for b, l in zones: g = zone(g, b, l)
    g.convert('RGB').save(f'{HS}/guias_stickers/{name}_GUIA.jpg', quality=88)

def body(lines, size=40, fp=J400, align='left', color=NAVY, width=936):
    return layer_text(lines, fp, size, color, align=align, width=width, spacing=1.3)

o = P['out']
# 1 · Gancho
c = canvas(); logo_top(c)
put(c, title(['Algo se está', 'preparando para', 'diciembre…'], 96), 72, 300)
window(c, P['est'] + '05_Set_arco_azul.png', (72, 680, 936, 900), cy=.5, hf=.85)
put(c, pill('Toca para ver lo que viene  →', size=40), 'c', 1640 - 90)
save(c, 'historia_01_gancho')
# 2 · Encuesta
c = canvas(); logo_top(c)
put(c, title(['¿Cuál usarías', 'en Nochebuena?'], 92, align='center'), 'c', 300)
window(c, o + 'CEO_Outfit_04_Cena.jpg', (72, 560, 456, 760), cy=.42, hf=.82)
window(c, o + 'CEO_Outfit_06_Ocasion_Especial.jpg', (552, 560, 456, 760), cy=.42, hf=.82)
put(c, num_badge('A', 90), 96, 584); put(c, num_badge('B', 90), 576, 584)
put(c, body([DISC], 28, align='center'), 'c', 1580)
save(c, 'historia_02_encuesta', [((140, 1370, 940, 1550), 'STICKER: ENCUESTA')])
# 3 · Presentación (educativa, sin inventario)
c = canvas(); logo_top(c)
put(c, title(['Shorts deportivos:', 'así los revisamos'], 84), 72, 290)
window(c, o + 'CEO_Outfit_08_Deportiva.jpg', (72, 540, 400, 820), cy=.45, hf=.80)
items = ['Largo', 'Pretina y elástico', 'Tipo de tiro', 'Bolsillos', 'Talla y medidas', 'Estado de la prenda']
y = 560
for it in items:
    put(c, num_badge('•', 46), 500, y + 8)
    put(c, body([it], 38, J700, width=480), 560, y + 8); y += 92
put(c, boxed(body(['¿Quieres ver los disponibles?', 'Respóndenos SHORTS y te avisamos.'], 38, J700, width=860), bg=WHITE, border=NAVY), 72, 1420)
save(c, 'historia_03_producto_educativo')
# 4 · Deslizador de emojis
c = canvas(); logo_top(c)
put(c, title(['Califica este', 'look casual'], 96), 72, 290)
window(c, o + 'CEO_Outfit_09_Casual.jpg', (72, 560, 936, 780), cy=.42, hf=.62)
put(c, body([DISC], 28), 72, 1580)
save(c, 'historia_04_deslizador', [((140, 1380, 940, 1540), 'STICKER: DESLIZADOR DE EMOJI')])
# 5 · Caja de preguntas
c = canvas(); logo_top(c)
put(c, title(['Tú pides,', 'nosotras buscamos'], 92), 72, 300)
window(c, P['ceo'] + 'CEO_05_Sonrisa.jpg', (72, 560, 936, 620), cy=.32, hf=.48)
put(c, body(['¿Qué prenda quieres encontrar', 'en el próximo Closet Sale?'], 44, J700), 72, 1210)
save(c, 'historia_05_preguntas', [((140, 1360, 940, 1580), 'STICKER: PREGUNTAS')])
# 6 · Juego / quiz
c = canvas(); logo_top(c)
put(c, title(['Juego: ¿cuál es', 'el look de conferencia?'], 76, align='center'), 'c', 300)
for i, (f, cy) in enumerate([('CEO_Outfit_08_Deportiva.jpg', .42), ('CEO_Outfit_07_Conferencia.jpg', .42), ('CEO_Outfit_01_Pijama.jpg', .42)]):
    window(c, o + f, (72 + i * 320, 560, 296, 640), cy=cy, hf=.85)
    put(c, num_badge('ABC'[i], 74), 88 + i * 320, 576)
put(c, body([DISC], 28, align='center'), 'c', 1580)
save(c, 'historia_06_juego_quiz', [((140, 1240, 940, 1560), 'STICKER: QUIZ (A · B · C)')])
# 7 · Oferta vigente: dinámica Closet Sale
c = canvas(NAVY); logo_top(c, 'logo_monocromatico_blanco.png')
put(c, title(['Closet Sale'], 104, WHITE, align='center'), 'c', 330)
put(c, body(['Así funcionan nuestros precios'], 40, J400, 'center', WHITE), 'c', 480)
c1 = boxed(stack(body(['SEGUNDA MANO'], 40, J700, 'center', width=760), body(['$22.000'], 108, J700, 'center', width=760),
                 body(['por prenda de la dinámica'], 36, J400, 'center', width=760), gap=0, align='center'), pad=(48, 30))
c2 = boxed(stack(body(['PRENDAS NUEVAS'], 40, J700, 'center', width=760), body(['Precio individual', 'en cada historia'], 44, J400, 'center', width=760), gap=4, align='center'), bg=SKY, pad=(48, 30))
put(c, c1, 'c', 610); put(c, c2, 'c', 1010)
put(c, body(['Activa las notificaciones de historias', 'para enterarte primero.'], 38, J700, 'center', WHITE), 'c', 1340)
save(c, 'historia_07_oferta_closet_sale', [((240, 1470, 840, 1590), 'STICKER: CUENTA REGRESIVA (solo con fecha confirmada)')])
# 8 · Cierre
c = canvas(); logo_top(c)
put(c, title(['Diciembre se viste', 'en Valeng Closet'], 88, align='center'), 'c', 300)
window(c, o + 'CEO_Outfit_10_Closet_Sale.jpg', (162, 540, 756, 700), cy=.36, hf=.62)
put(c, boxed(body(['Escríbenos DICIEMBRE por DM', 'y te avisamos cuando se publiquen', 'las prendas disponibles.'], 40, J700, 'center', WHITE, width=860), bg=NAVY), 'c', 1290)
# texto del recuadro navy en blanco
save(c, 'historia_08_cierre_dm')

# ---------------- portadas de reels (zona 4:5 centrada y≈285–1635 para la cuadrícula)
def cover(name, photo, cy, hf, lines, kicker):
    c = canvas()
    put(c, pill(kicker, size=38, bg=SKY, fg=NAVY), 'c', 320)
    put(c, title(lines, 96, align='center'), 'c', 420)
    window(c, photo, (122, 700, 836, 900), cy=cy, hf=hf)
    put(c, logo_layer(220), 'c', 1650)
    c.convert('RGB').save(f'{PO}/{name}.png', optimize=True)
cover('portada_reel_01_deseo', o + 'CEO_Outfit_06_Ocasion_Especial.jpg', .40, .70, ['Un look para cada', 'plan de diciembre'], '6 LOOKS DE REFERENCIA')
cover('portada_reel_02_engagement', P['ceo'] + 'CEO_05_Sonrisa.jpg', .32, .55, ['Tú vistes a', 'nuestra CEO'], 'TÚ DECIDES · NOCHEBUENA')
cover('portada_reel_03_conversion', o + 'CEO_Outfit_10_Closet_Sale.jpg', .38, .66, ['Cómo comprar', 'en el Closet Sale'], 'GUÍA EN 5 PASOS')
print('ok')
