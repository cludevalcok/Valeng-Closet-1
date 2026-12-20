"""Historias de encuesta SIN modelos · estética lujo silencioso (mucho aire, serif grande, líneas finas)."""
import sys, os
from engine import *

OUT = sys.argv[1]; G = f'{OUT}/guias_stickers'
os.makedirs(G, exist_ok=True)
BLACK = (22, 22, 24)

def base(bg=IVORY):
    c = Image.new('RGBA', (W, H), bg + (255,)); d = ImageDraw.Draw(c)
    col = NAVY if bg != NAVY else IVORY
    d.rectangle((40, 40, W - 41, H - 41), outline=col + (255,), width=2)  # marco fino tipo editorial
    lg = logo_trim('logo_principal_transparente.png' if bg != NAVY else 'logo_monocromatico_blanco.png')
    lg = lg.resize((170, int(lg.size[1] * 170 / lg.size[0])), Image.LANCZOS); c.alpha_composite(lg, ((W - 170) // 2, 110))
    return c

def kicker(c, txt, y, color=NAVY):
    f = font(J400, 30); d = ImageDraw.Draw(c)
    s = '   '.join(txt.upper())  # tracking amplio
    s = txt.upper(); x = 0
    # tracking manual
    widths = [d.textlength(ch, font=f) + 7 for ch in s]; tw = sum(widths) - 7; x = (W - tw) / 2
    for ch, w in zip(s, widths): d.text((x, y), ch, font=f, fill=color); x += w
    d.line(((W - 80) / 2, y + 62, (W + 80) / 2, y + 62), fill=color, width=2)

def headline(c, lines, y, size=104, color=NAVY):
    L = layer_text(lines, P400, size, color, align='center', width=936, spacing=1.08); c.alpha_composite(L, (72, y)); return y + L.size[1]

def small(c, lines, y, size=36, color=NAVY, fp=J400):
    L = layer_text(lines, fp, size, color, align='center', width=936, spacing=1.35); c.alpha_composite(L, (72, y)); return y + L.size[1]

def photo(c, path, box, cx=.5, cy=.5, hf=.9):
    x, y, w, h = box; win = camera(img(path), cx, cy, hf, w, h).convert('RGBA'); c.alpha_composite(win, (x, y))

def swatch(c, box, color, label, lab_color):
    d = ImageDraw.Draw(c); x0, y0, x1, y1 = box
    d.rectangle(box, fill=color + (255,), outline=NAVY + (255,), width=2)
    f = font(J700, 34); tw = d.textlength(label, font=f); d.text(((x0 + x1 - tw) / 2, y1 - 80), label, font=f, fill=lab_color)

def zone(c, box, label):
    g = c.copy(); d = ImageDraw.Draw(g); x0, y0, x1, y1 = box
    for x in range(x0, x1, 28): d.line((x, y0, min(x + 14, x1), y0), fill=SKY, width=5); d.line((x, y1, min(x + 14, x1), y1), fill=SKY, width=5)
    for y in range(y0, y1, 28): d.line((x0, y, x0, min(y + 14, y1)), fill=SKY, width=5); d.line((x1, y, x1, min(y + 14, y1)), fill=SKY, width=5)
    f = font(J700, 32); tw = d.textlength(label, font=f)
    d.rounded_rectangle(((x0 + x1 - tw) / 2 - 20, (y0 + y1) / 2 - 30, (x0 + x1 + tw) / 2 + 20, (y0 + y1) / 2 + 30), 30, fill=NAVY)
    d.text(((x0 + x1 - tw) / 2, (y0 + y1) / 2 - 22), label, font=f, fill=WHITE)
    return g

def save(c, name, zones=()):
    c.convert('RGB').save(f'{OUT}/{name}.png', optimize=True)
    g = c
    for b, l in zones: g = zone(g, b, l)
    g.convert('RGB').save(f'{G}/{name}_GUIA.jpg', quality=88)

T = P['tienda']
# 1 · Gancho tipográfico
c = base(NAVY); kicker(c, 'Closet Sale · Diciembre', 420, IVORY)
headline(c, ['Tu estilo,', 'tu voto.'], 600, 140, WHITE)
small(c, ['Esta semana, tú decides', 'qué estilo manda.'], 1000, 44, IVORY)
small(c, ['Toca para votar  →'], 1450, 38, IVORY, J700)
save(c, 'encuesta_01_gancho')
# 2 · Encuesta de color (bloques de color, sin modelo)
c = base(); kicker(c, 'Encuesta · Cena de Navidad', 330)
headline(c, ['¿Negro o', 'azul marino?'], 440, 100)
swatch(c, (110, 720, 520, 1250), BLACK, 'NEGRO', WHITE)
swatch(c, (560, 720, 970, 1250), NAVY, 'AZUL MARINO', WHITE)
save(c, 'encuesta_02_color', [((160, 1330, 920, 1500), 'STICKER: ENCUESTA')])
# 3 · Encuesta tipográfica pura
c = base(); kicker(c, 'Encuesta · Con vestido', 380)
headline(c, ['¿Tacón', 'o tenis?'], 520, 150)
small(c, ['Sin respuestas incorrectas.', 'Solo estilo.'], 930, 40)
save(c, 'encuesta_03_tacon_tenis', [((160, 1180, 920, 1360), 'STICKER: ENCUESTA')])
# 4 · Deslizador con maniquíes (sin personas)
c = base(); kicker(c, 'Califica', 330)
headline(c, ['Del 1 al 10'], 430, 100)
photo(c, T + '04_Maniquies.png', (110, 620, 860, 700), cy=.5, hf=.62)
small(c, ['¿Cuánto te gusta el estilo minimalista', 'en marfil y azul?'], 1350, 38)
save(c, 'encuesta_04_deslizador', [((160, 1460, 920, 1590), 'STICKER: DESLIZADOR')])
# 5 · Encuesta de 4 opciones (tipográfica)
c = base(); kicker(c, 'La prenda más atemporal', 330)
headline(c, ['Elige', 'solo una.'], 440, 110)
y = 760; d = ImageDraw.Draw(c); f = font(P400, 64)
for i, s in enumerate(['Camisa blanca', 'Blazer azul marino', 'Jean recto', 'Vestido negro']):
    d.line((180, y, 900, y), fill=NAVY, width=1); d.text((180, y + 28), f'{i + 1}.', font=font(J700, 44), fill=NAVY)
    d.text((270, y + 18), s, font=f, fill=NAVY); y += 130
d.line((180, y, 900, y), fill=NAVY, width=1)
save(c, 'encuesta_05_cuatro_opciones', [((160, 1340, 920, 1590), 'STICKER: ENCUESTA (4 opciones)')])
# 6 · Caja de preguntas con detalle de etiquetas (sin personas)
c = base(); kicker(c, 'Tú pides', 330)
headline(c, ['¿Qué prenda', 'buscas para', 'fin de año?'], 430, 96)
photo(c, T + '08_Etiquetas_y_control.png', (110, 790, 860, 520), cy=.6, hf=.5)
save(c, 'encuesta_06_preguntas', [((160, 1360, 920, 1590), 'STICKER: PREGUNTAS')])
# 7 · Encuesta con empaque
c = base(); kicker(c, 'Temporada de regalos', 330)
headline(c, ['¿Regalas ropa', 'en diciembre?'], 430, 96)
photo(c, T + '07_Empaques.png', (110, 690, 860, 640), cy=.45, hf=.6)
save(c, 'encuesta_07_regalos', [((160, 1380, 920, 1560), 'STICKER: ENCUESTA')])
# 8 · Cierre
c = base(NAVY); kicker(c, 'Gracias por votar', 420, IVORY)
headline(c, ['Tu estilo', 'nos inspira.'], 560, 120, WHITE)
small(c, ['Tus votos nos ayudan a elegir qué mostrar', 'en el próximo Closet Sale.'], 900, 38, IVORY)
small(c, ['Escríbenos por DM · Activa las notificaciones'], 1400, 36, IVORY, J700)
save(c, 'encuesta_08_cierre')
print('ok')
