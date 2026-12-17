# -*- coding: utf-8 -*-
"""Motor de producción audiovisual de Valeng Closet.

Construye reels 1080x1920 (H.264/AAC, 30 fps) e imágenes de historias/portadas
a partir de los recursos aprobados del repositorio (ZIP originales intactos).
Uso: ver produccion/_motor/README.md
"""
import os, sys, math, subprocess, zipfile, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
NAVY = (16, 59, 101); SKY = (158, 183, 208); IVORY = (244, 240, 229); WHITE = (255, 255, 255)
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 72, 1008, 250, 1600

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.environ.get("VALENG_CACHE", "/tmp/valeng_recursos")


# ---------------------------------------------------------------- recursos
def extraer_recursos():
    """Extrae los ZIP oficiales a una caché temporal (no toca los originales)."""
    os.makedirs(CACHE, exist_ok=True)
    for z in sorted(os.listdir(REPO)):
        if z.endswith(".zip"):
            dst = os.path.join(CACHE, z[:-4])
            if not os.path.isdir(dst):
                with zipfile.ZipFile(os.path.join(REPO, z)) as zf:
                    zf.extractall(dst)
    return CACHE


def R(rel):
    """Busca una ruta relativa del banco dentro de cualquier paquete extraído."""
    for pkg in sorted(os.listdir(CACHE), reverse=True):
        p = os.path.join(CACHE, pkg, rel)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(rel)


_fonts = {}
def F(kind, size):
    files = {"title": "playfair-display/PlayfairDisplay_400Regular.ttf",
             "title_b": "playfair-display/PlayfairDisplay_700Bold.ttf",
             "body": "jost/Jost_400Regular.ttf", "body_b": "jost/Jost_700Bold.ttf"}
    k = (kind, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(R("01_identidad/fuentes/" + files[kind]), size)
    return _fonts[k]


def logo(width, variant="logo_principal_transparente"):
    im = Image.open(R(f"01_identidad/logotipos/{variant}.png")).convert("RGBA")
    bb = im.getbbox(); im = im.crop(bb)  # medir sobre arte visible
    h = round(im.height * width / im.width)
    return im.resize((width, h), Image.LANCZOS)


def isotipo(width, variant="isotipo_celestial_azul"):
    im = Image.open(R(f"01_identidad/isotipos/{variant}.png")).convert("RGBA")
    im = im.crop(im.getbbox())
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


# ---------------------------------------------------------------- texto
def wrap(text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if font.getlength(t) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return lines


def text_layer(text, kind, size, color, maxw=SAFE_X1 - SAFE_X0, align="center", lh=1.18, words_visible=None):
    font = F(kind, size)
    lines = wrap(text, font, maxw)
    asc, desc = font.getmetrics()
    lhpx = int(size * lh)
    w = int(max(font.getlength(l) for l in lines)) + 8
    h = lhpx * (len(lines) - 1) + asc + desc + 8
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    n = 0
    for i, l in enumerate(lines):
        lw = font.getlength(l)
        x = {"center": (w - lw) / 2, "left": 4, "right": w - lw - 4}[align]
        y = i * lhpx + 4
        for word in l.split(" "):
            if words_visible is not None and n >= words_visible:
                break
            d.text((x, y), word, font=font, fill=color)
            x += font.getlength(word + " "); n += 1
    return im


def count_words(text):
    return len(text.split())


def panel(content, fill, pad=(44, 30), radius=26, outline=None):
    w, h = content.width + 2 * pad[0], content.height + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=fill, outline=outline, width=3 if outline else 0)
    im.alpha_composite(content, (pad[0], pad[1]))
    return im


def stack(layers, gap=18, align="center"):
    w = max(l.width for l in layers); h = sum(l.height for l in layers) + gap * (len(layers) - 1)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); y = 0
    for l in layers:
        x = {"center": (w - l.width) // 2, "left": 0}[align]
        im.alpha_composite(l, (x, y)); y += l.height + gap
    return im


def pill(text, fill=NAVY, color=WHITE, size=38, kind="body_b"):
    return panel(text_layer(text, kind, size, color), fill, pad=(34, 14), radius=40)


# ---------------------------------------------------------------- easing
def ease(t):
    t = min(max(t, 0), 1); return t * t * (3 - 2 * t)

def ease_out(t):
    t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

def lerp(a, b, t):
    return a + (b - a) * t


# ---------------------------------------------------------------- planos
class Photo:
    """Plano fotográfico con movimiento de cámara (push-in, paneo, detalle)."""
    def __init__(self, rel, dur, start=(0.5, 0.5, 1.0), end=(0.5, 0.5, 1.08), fit="cover", bg=IVORY):
        self.rel, self.dur, self.start, self.end, self.fit, self.bg = rel, dur, start, end, fit, bg
        src = Image.open(R(rel)).convert("RGB")
        # pre-escalado de alta calidad para que los acercamientos no pierdan nitidez
        s = max(1.0, 1600 / src.width)
        self.src = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS) if s > 1 else src

    def frame(self, t):
        u = ease(t / self.dur)
        cx = lerp(self.start[0], self.end[0], u); cy = lerp(self.start[1], self.end[1], u)
        z = lerp(self.start[2], self.end[2], u)
        sw, sh = self.src.size
        cw = min(sw, sh * W / H) / z; ch = cw * H / W
        x0 = min(max(cx * sw - cw / 2, 0), sw - cw); y0 = min(max(cy * sh - ch / 2, 0), sh - ch)
        return self.src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


class Card:
    """Fondo de marca liso o con patrón (8–15 % detrás de texto)."""
    def __init__(self, dur, color=NAVY, pattern=None, opacity=0.10):
        self.dur = dur
        im = Image.new("RGB", (W, H), color)
        if pattern:
            p = Image.open(R(f"01_identidad/patrones/{pattern}.png")).convert("RGBA").resize((1600, 1600))
            tile = Image.new("RGBA", (W, H))
            for x in range(0, W, 1600):
                for y in range(0, H, 1600):
                    tile.alpha_composite(p, (x, y))
            a = tile.getchannel("A").point(lambda v: int(v * opacity)); tile.putalpha(a)
            im = Image.alpha_composite(im.convert("RGBA"), tile).convert("RGB")
        self.im = im

    def frame(self, t):
        return self.im


class Grid:
    """Rejilla 2x2 de looks numerados (para votaciones)."""
    def __init__(self, rels, dur, labels=None, bg=IVORY):
        self.dur = dur; g = 18; top = 494; cw = (W - 3 * g) // 2; ch = 540
        im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
        self.cells = []
        for i, rel in enumerate(rels):
            src = Image.open(R(rel)).convert("RGB")
            s = max(cw / src.width, ch / src.height)
            r = src.resize((math.ceil(src.width * s), math.ceil(src.height * s)), Image.LANCZOS)
            x0 = (r.width - cw) // 2; y0 = int((r.height - ch) * 0.05)
            r = r.crop((x0, y0, x0 + cw, y0 + ch))
            m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 24, fill=255)
            px = g + (i % 2) * (cw + g); py = top + (i // 2) * (ch + g)
            im.paste(r, (px, py), m)
            self.cells.append((px, py, cw, ch))
            if labels:
                b = panel(text_layer(labels[i], "body_b", 52, WHITE), NAVY, pad=(26, 6), radius=40)
                im.paste(b, (px + 18, py + ch - b.height - 18), b)
        self.im = im

    def frame(self, t):
        return self.im


# ---------------------------------------------------------------- capas animadas
class Layer:
    def __init__(self, im, t0, t1, pos, anim="up", out="fade", words_text=None, words_kw=None):
        self.im, self.t0, self.t1, self.pos, self.anim, self.out = im, t0, t1, pos, anim, out
        self.words_text, self.words_kw = words_text, words_kw
        self._wcache = {}

    def draw(self, frame, t):
        if t < self.t0 or t > self.t1:
            return
        a_in = ease_out((t - self.t0) / 0.35); a_out = 1 - ease((t - (self.t1 - 0.25)) / 0.25) if self.out else 1
        alpha = min(a_in, a_out)
        im = self.im; x, y = self.pos
        if x == "c":
            x = (W - im.width) // 2
        if self.anim == "up":
            y = y + int(36 * (1 - a_in))
        elif self.anim == "pop":
            s = 0.86 + 0.14 * ease_out((t - self.t0) / 0.28)
            if s < 0.999:
                nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
                x += (im.width - nw) // 2; y += (im.height - nh) // 2
                im = im.resize((nw, nh), Image.BILINEAR)
        elif self.anim == "left":
            x = x - int(60 * (1 - a_in))
        elif self.anim == "words":
            n = count_words(self.words_text)
            k = min(n, 1 + int((t - self.t0) / 0.09))
            if k not in self._wcache:
                self._wcache[k] = text_layer(self.words_text, words_visible=k, **self.words_kw)
            im = self._wcache[k]; alpha = a_out
        if alpha <= 0.01:
            return
        if alpha < 0.999:
            im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
        frame.alpha_composite(im, (int(x), int(y)))


# ---------------------------------------------------------------- transiciones
def hblur(im, amount):
    if amount < 2:
        return im
    small = im.resize((max(8, int(W / amount)), H), Image.BILINEAR)
    return small.resize((W, H), Image.BILINEAR)


def transition(kind, a, b, p):
    """p: 0→1 a lo largo de la transición."""
    if kind == "fade":
        return Image.blend(a, b, ease(p))
    if kind == "flash":
        base = a if p < 0.5 else b
        k = 1 - abs(p - 0.5) * 2
        return Image.blend(base, Image.new("RGB", (W, H), WHITE), 0.85 * k)
    if kind == "whip":
        e = ease(p); off = int(e * W)
        bl = 6 + 40 * math.sin(math.pi * p)
        out = Image.new("RGB", (W, H))
        out.paste(hblur(a, bl), (-off, 0)); out.paste(hblur(b, bl), (W - off, 0))
        return out
    if kind == "zoom":
        if p < 0.5:
            z = 1 + 0.35 * ease(p * 2); src = a
        else:
            z = 1.35 - 0.35 * ease((p - 0.5) * 2); src = b
        cw, ch = W / z, H / z
        im = src.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
        return im.filter(ImageFilter.GaussianBlur(10 * math.sin(math.pi * p)))
    return b


# ---------------------------------------------------------------- grano
_grain = None
def grain(im, strength=4):
    global _grain
    if _grain is None:
        rng = np.random.default_rng(7)
        _grain = [rng.normal(0, strength, (H // 2, W // 2, 1)).astype(np.int16) for _ in range(6)]
    g = _grain[random.randrange(6)].repeat(2, 0).repeat(2, 1)
    a = np.asarray(im, dtype=np.int16) + g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- render
def render(shots, layers, out_mp4, audio_wav, trans=None, td=0.32):
    """shots: lista de planos; trans: lista de tipos de transición entre planos."""
    trans = trans or ["cut"] * (len(shots) - 1)
    starts = [0]
    for s in shots[:-1]:
        starts.append(starts[-1] + s.dur)
    total = starts[-1] + shots[-1].dur
    nfr = int(round(total * FPS))
    tmp = out_mp4 + ".video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-maxrate", "7000k", "-bufsize", "14000k", "-profile:v", "high",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    random.seed(3)
    for f in range(nfr):
        t = f / FPS
        i = max(k for k in range(len(shots)) if starts[k] <= t + 1e-9)
        lt = t - starts[i]
        fr = shots[i].frame(min(lt, shots[i].dur))
        # transición centrada en el corte
        if i + 1 < len(shots) and trans[i] != "cut" and lt > shots[i].dur - td / 2:
            p_ = (lt - (shots[i].dur - td / 2)) / td
            fr = transition(trans[i], fr, shots[i + 1].frame(0), p_)
        elif i > 0 and trans[i - 1] != "cut" and lt < td / 2:
            p_ = 0.5 + lt / td
            fr = transition(trans[i - 1], shots[i - 1].frame(shots[i - 1].dur), fr, p_)
        fr = grain(fr).convert("RGBA")
        for L in layers:
            L.draw(fr, t)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", audio_wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    os.remove(tmp)
    return total, starts


# ---------------------------------------------------------------- audio original (composición propia, uso comercial libre)
SR = 48000
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}

def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


def lowpass(x, cutoff):
    """Paso bajo FIR (ventana de Hann) sin dependencias externas."""
    k = max(3, int(SR / cutoff) | 1)
    win = np.hanning(k); win /= win.sum()
    return np.convolve(x, win, mode="same")


def compose(total, bpm=112, chords=None, seed=1, style="pop"):
    """Pista original: pad + bajo + arpegio + batería sintetizada."""
    rng = np.random.default_rng(seed)
    n = int(total * SR) + SR; t = np.arange(n) / SR
    mix = np.zeros(n)
    beat = 60 / bpm; bar = 4 * beat
    chords = chords or [("F", ["F", "A", "C", "E"]), ("A", ["A", "C", "E", "G"]), ("D", ["D", "F", "A", "C"]), ("A#", ["A#", "D", "F", "A"])]
    nb = int(total / bar) + 2
    for b in range(nb):
        root, notes = chords[b % len(chords)]
        s0 = int(b * bar * SR); s1 = min(n, int((b + 1) * bar * SR))
        tt = t[s0:s1] - b * bar
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.3 + 0.05)
        pad = sum(np.sin(2 * math.pi * hz(x, 4) * (1 + d) * tt) for x in notes for d in (-0.003, 0.003))
        mix[s0:s1] += 0.035 * pad * env
        # bajo en corcheas sincopadas
        for k, off in enumerate([0, 0.75, 1.5, 2, 2.75, 3.5]):
            q0 = s0 + int(off * beat * SR); ql = int(0.4 * beat * SR)
            if q0 + ql > n: continue
            qt = np.arange(ql) / SR
            mix[q0:q0 + ql] += 0.16 * np.sin(2 * math.pi * hz(root, 2) * qt) * np.exp(-qt * 5)
        # arpegio pluck
        for k in range(8):
            q0 = s0 + int(k * beat / 2 * SR); ql = int(beat / 2 * SR)
            if q0 + ql > n: continue
            qt = np.arange(ql) / SR; f = hz(notes[(k * (2 if style == "pop" else 3)) % 4], 5)
            mix[q0:q0 + ql] += 0.05 * (np.sin(2 * math.pi * f * qt) + 0.3 * np.sin(4 * math.pi * f * qt)) * np.exp(-qt * 9)
    # batería
    nbeats = int(total / beat) + 4
    for k in range(nbeats):
        q0 = int(k * beat * SR)
        if q0 + SR // 2 > n: break
        qt = np.arange(SR // 3) / SR
        if style != "soft" or k % 2 == 0:
            kick = np.sin(2 * math.pi * (50 + 90 * np.exp(-qt * 30)) * qt) * np.exp(-qt * 9)
            mix[q0:q0 + len(qt)] += 0.38 * kick
        if k % 2 == 1:
            nz = rng.normal(0, 1, len(qt)) * np.exp(-qt * 22)
            mix[q0:q0 + len(qt)] += 0.10 * lowpass(nz, 4000) + 0.06 * np.sin(2 * math.pi * 190 * qt) * np.exp(-qt * 25)
        for h in (0, 0.5):
            h0 = q0 + int(h * beat * SR); hl = int(0.05 * SR)
            hn = rng.normal(0, 1, hl); hn = hn - lowpass(hn, 7000)
            mix[h0:h0 + hl] += 0.05 * hn * np.exp(-np.arange(hl) / SR * 60)
    # entrada/salida
    fade = int(0.8 * SR)
    mix[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
    end = int(total * SR); mix[end - fade:end] *= np.linspace(1, 0, fade); mix[end:] = 0
    return mix[:end]


def sfx(kind, rng=np.random.default_rng(5)):
    if kind == "whoosh":
        l = int(0.45 * SR); tt = np.arange(l) / SR
        nz = rng.normal(0, 1, l); env = np.sin(np.pi * tt / tt[-1]) ** 2
        lo = lowpass(nz, 2500); return 0.5 * (lo - lowpass(lo, 300)) * env
    if kind == "pop":
        l = int(0.15 * SR); tt = np.arange(l) / SR
        return 0.45 * np.sin(2 * math.pi * (900 * np.exp(-tt * 25) + 300) * tt) * np.exp(-tt * 35)
    if kind == "shimmer":
        l = int(1.2 * SR); tt = np.arange(l) / SR
        return 0.06 * sum(np.sin(2 * math.pi * f * tt) for f in (2093, 2637, 3136, 4186)) * np.exp(-tt * 3.2)
    if kind == "click":
        l = int(0.04 * SR); tt = np.arange(l) / SR
        return 0.35 * np.sin(2 * math.pi * 2400 * tt) * np.exp(-tt * 120)
    if kind == "hit":
        l = int(0.6 * SR); tt = np.arange(l) / SR
        return 0.6 * np.sin(2 * math.pi * (45 + 60 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 6)
    raise ValueError(kind)


def write_audio(path, total, music_kw, events):
    mix = compose(total, **music_kw)
    for (tm, kind) in events:
        s = sfx(kind); i0 = int(tm * SR); i1 = min(len(mix), i0 + len(s))
        if i0 < len(mix):
            mix[i0:i1] += s[:i1 - i0]
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.89
    st = np.stack([mix, mix], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
