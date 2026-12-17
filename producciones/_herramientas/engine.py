"""Valeng Closet — motor de edición (cámara cinematográfica, transiciones, tipografía de marca, audio original)."""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = os.path.join(os.path.dirname(__file__), '..', 'src')
W, H, FPS = 1080, 1920, 30
NAVY = (16, 59, 101); SKY = (158, 183, 208); IVORY = (244, 240, 229); WHITE = (255, 255, 255)
FDIR = f'{SRC}/Valeng_Closet_Manual_de_Marca_IA_v3/01_identidad/fuentes'
P400 = f'{FDIR}/playfair-display/PlayfairDisplay_400Regular.ttf'
P700 = f'{FDIR}/playfair-display/PlayfairDisplay_700Bold.ttf'
J400 = f'{FDIR}/jost/Jost_400Regular.ttf'
J700 = f'{FDIR}/jost/Jost_700Bold.ttf'
P = {
    'ceo': f'{SRC}/Valeng_Closet_Personajes_Valentina_y_Coque/06_ceo_v4/modelos/',
    'out': f'{SRC}/Valeng_Closet_Personajes_Valentina_y_Coque/07_ceo_outfits/modelos/',
    'coque': f'{SRC}/Valeng_Closet_Personajes_Valentina_y_Coque/08_socio_coque/modelos/',
    'est': f'{SRC}/Valeng_Closet_V2_04_Estudio_y_escenarios/04_direccion_creativa/estudio_valeng/',
    'esc': f'{SRC}/Valeng_Closet_V2_04_Estudio_y_escenarios/04_direccion_creativa/escenarios/',
    'tienda': f'{SRC}/Valeng_Closet_V2_05_Recursos_de_tienda/05_recursos_tienda/fotografias/',
    'id': f'{SRC}/Valeng_Closet_V2_01_Identidad_y_plantillas/01_identidad/',
}
_cache = {}

def img(path):
    if path not in _cache:
        _cache[path] = Image.open(path).convert('RGB')
    return _cache[path]

def rgba(path):
    k = 'A' + path
    if k not in _cache:
        _cache[k] = Image.open(path).convert('RGBA')
    return _cache[k]

def font(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size)
    return _cache[k]

def ease(t):  # easeInOutCubic
    t = max(0.0, min(1.0, t))
    return 4*t*t*t if t < .5 else 1 - (-2*t+2)**3/2

def ease_out(t):
    t = max(0.0, min(1.0, t)); return 1 - (1-t)**3

def logo_trim(name='logo_principal_transparente.png'):
    im = rgba(P['id'] + 'logotipos/' + name)
    return im.crop(im.getbbox())

# ---------------------------------------------------------------- cámara
def camera(src, cx, cy, hf, out_w=W, out_h=H):
    """Recorte con centro normalizado (cx,cy) y altura relativa hf; resample subpíxel."""
    sw, sh = src.size
    ar = out_w / out_h
    bh = hf * sh; bw = bh * ar
    if bw > sw:  # imagen apaisada estrecha: limitar por ancho
        bw = sw; bh = bw / ar
    x0 = cx * sw - bw / 2; y0 = cy * sh - bh / 2
    x0 = max(0, min(sw - bw, x0)); y0 = max(0, min(sh - bh, y0))
    return src.resize((out_w, out_h), Image.BICUBIC, box=(x0, y0, x0 + bw, y0 + bh))

class Shot:
    def __init__(self, path, dur, a, b, frame=None, curve=ease):
        self.path, self.dur, self.a, self.b, self.frame, self.curve = path, dur, a, b, frame, curve
    def render(self, t):
        k = self.curve(t / self.dur)
        cx, cy, hf = [self.a[i] + (self.b[i] - self.a[i]) * k for i in range(3)]
        src = img(self.path)
        if self.frame is None:
            return camera(src, cx, cy, hf)
        # composición editorial: lienzo marfil + ventana de foto con esquinas redondeadas
        x, y, w, h, bg = self.frame
        canvas = Image.new('RGB', (W, H), bg)
        pattern = rgba(P['id'] + 'patrones/pattern_marfil.png' if bg == IVORY else P['id'] + 'patrones/pattern_azul.png')
        pat = pattern.resize((1080, 1080)); a = pat.split()[3].point(lambda v: int(v * .10))
        canvas.paste(pat, (0, 0), a); canvas.paste(pat, (0, 1080), a)
        win = camera(src, cx, cy, hf, w, h)
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 24, fill=255)
        canvas.paste(win, (x, y), m)
        return canvas

# ---------------------------------------------------------------- textos
def text_size(txt, f):
    b = f.getbbox(txt); return b[2] - b[0], b[3] - b[1], b

def layer_text(lines, fpath, size, color, align='left', width=W - 144, spacing=1.12):
    f = font(fpath, size)
    lh = int(size * spacing)
    hgt = lh * len(lines) + int(size * .35)
    L = Image.new('RGBA', (width, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        x = 0 if align == 'left' else (width - tw) / 2 if align == 'center' else width - tw
        d.text((x, i * lh), ln, font=f, fill=color)
    return L

def pill(txt, fpath=J700, size=40, fg=WHITE, bg=NAVY, padx=34, pady=18, radius=40, border=None):
    f = font(fpath, size)
    tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f))
    asc, desc = f.getmetrics()
    w, h = tw + 2 * padx, asc + desc + 2 * pady - 8
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=bg + (255,), outline=border, width=3 if border else 0)
    d.text((padx, pady - 6), txt, font=f, fill=fg)
    return L

def panel(w, h, bg=IVORY, radius=28, border=None, alpha=255):
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=bg + (alpha,), outline=border, width=3 if border else 0)
    return L

def stack(*layers, gap=18, align='left'):
    w = max(l.size[0] for l in layers); h = sum(l.size[1] for l in layers) + gap * (len(layers) - 1)
    L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for l in layers:
        x = 0 if align == 'left' else (w - l.size[0]) // 2
        L.alpha_composite(l, (x, y)); y += l.size[1] + gap
    return L

def boxed(layer, bg=IVORY, pad=(44, 34), radius=28, alpha=245, border=None):
    w, h = layer.size[0] + 2 * pad[0], layer.size[1] + 2 * pad[1]
    L = panel(w, h, bg, radius, border, alpha); L.alpha_composite(layer, pad); return L

class Overlay:
    """Elemento gráfico con entrada/salida animadas. anim: fade|up|left|pop"""
    def __init__(self, layer, x, y, t0, t1, anim='up', dist=50, tin=.35, tout=.25):
        self.l, self.x, self.y, self.t0, self.t1, self.anim, self.dist, self.tin, self.tout = layer, x, y, t0, t1, anim, dist, tin, tout
        if x == 'c': self.x = (W - layer.size[0]) // 2
    def apply(self, frame, t):
        if t < self.t0 or t > self.t1: return
        ki = ease_out((t - self.t0) / self.tin); ko = ease_out((self.t1 - t) / self.tout) if self.tout else 1
        a = min(ki, ko); dx = dy = 0; L = self.l
        if self.anim == 'up': dy = int((1 - ki) * self.dist)
        elif self.anim == 'left': dx = int(-(1 - ki) * self.dist)
        elif self.anim == 'right': dx = int((1 - ki) * self.dist)
        elif self.anim == 'pop':
            s = .7 + .3 * ease_out((t - self.t0) / self.tin) + .06 * math.sin(min(1, (t - self.t0) / self.tin) * math.pi)
            L = L.resize((max(1, int(L.size[0] * s)), max(1, int(L.size[1] * s))), Image.BICUBIC)
            dx = (self.l.size[0] - L.size[0]) // 2; dy = (self.l.size[1] - L.size[1]) // 2
        if a < 1:
            al = L.split()[3].point(lambda v, a=a: int(v * a)); L = L.copy(); L.putalpha(al)
        frame.paste(L, (self.x + dx, self.y + dy), L)

# ---------------------------------------------------------------- transiciones
def whip(a, b, k, direction=1):
    """Barrido (whip pan): A sale y B entra como una tira continua, con desenfoque de movimiento."""
    A = np.asarray(a, dtype=np.float32); B = np.asarray(b, dtype=np.float32)
    strip = np.concatenate([A, B], axis=1) if direction > 0 else np.concatenate([B, A], axis=1)
    p = int(ease(k) * W)
    x0 = p if direction > 0 else W - p
    blur = int(90 * math.sin(k * math.pi)) + 1
    n = 9; acc = np.zeros((H, W, 3), np.float32)
    for i in range(n):
        o = int((i - n // 2) * blur / n)
        xs = max(0, min(W, x0 + o))
        acc += strip[:, xs:xs + W]
    return Image.fromarray(np.clip(acc / n, 0, 255).astype(np.uint8))

def flash(fr, k):
    return Image.blend(fr, Image.new('RGB', (W, H), WHITE), max(0, min(1, k)))

def zoom_punch(fr, k):
    s = 1 + .12 * math.sin(k * math.pi)
    w2, h2 = int(W / s), int(H / s)
    return fr.resize((W, H), Image.BICUBIC, box=((W - w2) / 2, (H - h2) / 2, (W + w2) / 2, (H + h2) / 2))

def grain(fr, amt=5, seed=None):
    rng = np.random.default_rng(seed)
    a = np.asarray(fr, dtype=np.int16)
    n = rng.integers(-amt, amt + 1, size=(H // 2, W // 2, 1), dtype=np.int16).repeat(2, 0).repeat(2, 1)
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- render
def render(timeline, overlays, total, out, audio, trans=(), post=None):
    """timeline: lista de (t_inicio, Shot). trans: lista (t_corte, tipo, duración)."""
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', audio, '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    starts = [s for s, _ in timeline]
    def shot_frame(t):
        i = max(j for j, s in enumerate(starts) if s <= t + 1e-9)
        s, sh = timeline[i]
        return sh.render(min(t - s, sh.dur))
    nf = int(round(total * FPS))
    for f in range(nf):
        t = f / FPS
        fr = None
        for (tc, kind, d) in trans:
            if tc - d / 2 <= t < tc + d / 2:
                k = (t - (tc - d / 2)) / d
                if kind == 'whip' or kind == 'whipL':
                    a = shot_frame(min(t, tc - 1 / FPS)); b = shot_frame(max(t, tc))
                    fr = whip(a, b, k, 1 if kind == 'whip' else -1)
                elif kind == 'flash':
                    fr = flash(shot_frame(t), 1 - abs(k - .5) * 2)
                elif kind == 'zoom':
                    fr = zoom_punch(shot_frame(t), k)
                break
        if fr is None: fr = shot_frame(t)
        if post: fr = post(fr, t)
        for o in overlays: o.apply(fr, t)
        fr = grain(fr, 3, f)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    assert pr.returncode == 0

# ---------------------------------------------------------------- audio original (composición propia, uso comercial libre)
SR = 44100
def lp_fast(x, cut):
    # suavizado por FFT (pasa-bajos ideal suave)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (fr / cut) ** 4); return np.fft.irfft(X, len(x))

def hp_fast(x, cut):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (cut / np.maximum(fr, 1)) ** 4); return np.fft.irfft(X, len(x))

def note(m): return 440 * 2 ** ((m - 69) / 12)

def music(total, bpm=120, prog=((53, 57, 60, 64), (52, 55, 59, 62), (50, 53, 57, 60), (48, 52, 55, 59)), seed=1, mood='house', intro_beats=4):
    rng = np.random.default_rng(seed)
    n = int(total * SR) + SR; t = np.arange(n) / SR; beat = 60 / bpm
    mix = np.zeros(n); pads = np.zeros(n); duck = np.ones(n)
    # kick + duck
    kl = int(.4 * SR); kt = np.arange(kl) / SR
    kick = np.sin(2 * np.pi * (45 * kt + (120 - 45) * (1 - np.exp(-kt * 25)) / 25)) * np.exp(-kt * 7)
    nb = int(total / beat) + 1
    for b in range(nb):
        s = int(b * beat * SR)
        if s + kl > n: break
        if b >= intro_beats or mood != 'house':
            mix[s:s + kl] += kick * (.9 if mood == 'house' else .6)
            dl = min(int(beat * SR), n - s); duck[s:s + dl] = np.minimum(duck[s:s + dl], .45 + .55 * np.minimum(1, np.arange(dl) / (.18 * SR)))
        # hats en contratiempo
        hs = int((b + .5) * beat * SR); hl = int(.06 * SR)
        if hs + hl < n:
            mix[hs:hs + hl] += rng.normal(0, 1, hl) * np.exp(-np.arange(hl) / SR * 60) * .12
        # clap en 2 y 4
        if b % 2 == 1 and b >= intro_beats:
            cl = int(.18 * SR); c = rng.normal(0, 1, cl) * np.exp(-np.arange(cl) / SR * 22) * .25
            mix[s:s + cl] += c
    mix = hp_fast(mix, 30)
    # acordes (pad) y bajo, 1 compás = 4 tiempos
    bar = 4 * beat
    for i in range(int(total / bar) + 2):
        ch = prog[i % len(prog)]; s = int(i * bar * SR); e = min(n, int((i + 1) * bar * SR))
        if s >= n: break
        tt = np.arange(e - s) / SR
        env = np.minimum(1, tt / .25) * np.minimum(1, (e - s - np.arange(e - s)) / (.15 * SR))
        for m in ch:
            f = note(m + 12)
            for det in (-.12, .12):
                ff = f * 2 ** (det / 12)
                pads[s:e] += (np.sin(2 * np.pi * ff * tt) + .3 * np.sin(4 * np.pi * ff * tt) + .12 * np.sin(6 * np.pi * ff * tt)) * env * .05
        # bajo en corcheas
        root = note(ch[0] - 12)
        for k8 in range(8):
            bs = s + int(k8 * beat / 2 * SR); bl = int(beat / 2 * SR * .9)
            if bs + bl > n: break
            bt = np.arange(bl) / SR
            mix[bs:bs + bl] += np.tanh(2 * np.sin(2 * np.pi * root * bt)) * np.exp(-bt * 4) * .22 * (1 if i * 4 >= intro_beats else .4)
        # arpegio pluck
        for k16 in range(8):
            ps = s + int(k16 * beat / 2 * SR); pl = int(.25 * SR)
            if ps + pl > n: break
            pt = np.arange(pl) / SR; m = ch[[0, 2, 1, 3, 2, 1, 3, 2][k16]] + 24
            mix[ps:ps + pl] += np.sin(2 * np.pi * note(m) * pt) * np.exp(-pt * 14) * .06
    pads = lp_fast(pads, 2500)
    mix = mix + pads * duck
    return mix[:int(total * SR)]

def sfx_whoosh(d=.45, up=True, seed=2):
    rng = np.random.default_rng(seed); l = int(d * SR); x = rng.normal(0, 1, l)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(l, 1 / SR); X *= np.exp(-((np.log(np.maximum(fr, 1)) - np.log(1800)) ** 2) / 1.2); x = np.fft.irfft(X, l)
    env = np.sin(np.linspace(0, np.pi, l)) ** 2
    return x / np.max(np.abs(x)) * env * .35

def sfx_hit():
    l = int(.7 * SR); tt = np.arange(l) / SR
    return (np.sin(2 * np.pi * (40 * tt + 80 * (1 - np.exp(-tt * 18)) / 18)) * np.exp(-tt * 5) * .8)

def sfx_pop():
    l = int(.09 * SR); tt = np.arange(l) / SR
    return np.sin(2 * np.pi * (600 + 900 * np.exp(-tt * 60)) * tt) * np.exp(-tt * 45) * .28

def sfx_ding():
    l = int(1.2 * SR); tt = np.arange(l) / SR
    return (np.sin(2 * np.pi * 1568 * tt) + .6 * np.sin(2 * np.pi * 2349 * tt) + .3 * np.sin(2 * np.pi * 3136 * tt)) * np.exp(-tt * 4) * .14

def sfx_shutter(seed=3):
    rng = np.random.default_rng(seed); l = int(.12 * SR); x = hp_fast(rng.normal(0, 1, l), 2000)
    e = np.zeros(l); e[:int(.02 * SR)] = 1; e[int(.06 * SR):int(.08 * SR)] = .7
    return x / np.max(np.abs(x)) * e * .3

def sfx_tick():
    l = int(.03 * SR); tt = np.arange(l) / SR
    return np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 200) * .25

def write_audio(path, total, events, **mk):
    m = music(total, **mk) * .55
    for (t0, s) in events:
        i = int(t0 * SR); j = min(len(m), i + len(s)); m[i:j] += s[:j - i]
    # fade in/out
    fi = int(.08 * SR); fo = int(1.2 * SR)
    m[:fi] *= np.linspace(0, 1, fi); m[-fo:] *= np.linspace(1, 0, fo)
    # normalización aprox. -14 LUFS (RMS ≈ -16 dBFS) y techo -1 dBFS
    rms = np.sqrt(np.mean(m ** 2)); m *= 10 ** (-16 / 20) / rms
    m = np.tanh(m * 1.2) / 1.2
    m *= min(1, 10 ** (-1 / 20) / np.max(np.abs(m)))
    st = np.stack([m, m], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())

# ---------------------------------------------------------------- revisión: hoja de contacto
_render_video = render
def render(timeline, overlays, total, out, audio, trans=(), post=None):
    if not os.environ.get('PREVIEW'):
        return _render_video(timeline, overlays, total, out, audio, trans, post)
    times = [float(x) for x in os.environ['PREVIEW'].split(',')]
    starts = [s for s, _ in timeline]
    thumbs = []
    for t in times:
        i = max(j for j, s in enumerate(starts) if s <= t + 1e-9); s, sh = timeline[i]
        fr = sh.render(min(t - s, sh.dur))
        for o in overlays: o.apply(fr, t)
        thumbs.append(fr.resize((360, 640)))
    cols = 6; rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 370, rows * 650), (40, 40, 40))
    for k, th in enumerate(thumbs): sheet.paste(th, ((k % cols) * 370 + 5, (k // cols) * 650 + 5))
    sheet.save(out.replace('.mp4', '_preview.jpg'), quality=85)
