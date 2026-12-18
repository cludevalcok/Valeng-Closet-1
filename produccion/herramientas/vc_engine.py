"""Valeng Closet - motor de render de reels/historias (1080x1920).

Uso: lo importan los guiones diarios. Lee los recursos desde una carpeta
extraida de los ZIP oficiales (no modifica los originales).
Tipografias: Playfair Display (titulares) y Jost (datos/CTA), segun manual v3.
Audio: musica y efectos ORIGINALES sintetizados por codigo (sin muestras de
terceros), por lo que su uso comercial no depende de licencias externas.
"""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
NAVY = (16, 59, 101); SKY = (158, 183, 208); IVORY = (244, 240, 229); WHITE = (255, 255, 255)

ASSETS = os.environ.get("VC_ASSETS", "")

def A(p):
    return os.path.join(ASSETS, p)

_font_cache = {}
def font(kind, size):
    paths = {
        "title": "01_identidad/fuentes/playfair-display/PlayfairDisplay_400Regular.ttf",
        "titleb": "01_identidad/fuentes/playfair-display/PlayfairDisplay_700Bold.ttf",
        "body": "01_identidad/fuentes/jost/Jost_400Regular.ttf",
        "bold": "01_identidad/fuentes/jost/Jost_700Bold.ttf",
    }
    k = (kind, size)
    if k not in _font_cache:
        _font_cache[k] = ImageFont.truetype(A(paths[kind]), size)
    return _font_cache[k]

_img_cache = {}
def img(p):
    if p not in _img_cache:
        _img_cache[p] = Image.open(A(p)).convert("RGB")
    return _img_cache[p]

_logo_cache = {}
def logo(p, width):
    k = (p, width)
    if k not in _logo_cache:
        im = Image.open(A(p)).convert("RGBA")
        bb = im.getbbox()  # recorta lienzo transparente, sin alterar el arte
        im = im.crop(bb)
        h = round(im.height * width / im.width)
        _logo_cache[k] = im.resize((width, h), Image.LANCZOS)
    return _logo_cache[k]

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))
def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x):
    x = clamp(x); return 3 * x * x - 2 * x * x * x
def lerp(a, b, t):
    return a + (b - a) * t

# ---------- camara ----------
def kenburns(src, t, z0=1.0, z1=1.12, c0=(0.5, 0.5), c1=(0.5, 0.5), size=(W, H)):
    """Encuadre 'cover' con zoom/paneo suave. c = centro normalizado."""
    tw, th = size
    iw, ih = src.size
    e = ease_io(t)
    z = lerp(z0, z1, e)
    cx = lerp(c0[0], c1[0], e); cy = lerp(c0[1], c1[1], e)
    s = max(tw / iw, th / ih) * z
    cw, ch = tw / s, th / s
    x0 = clamp(cx * iw - cw / 2, 0, iw - cw); y0 = clamp(cy * ih - ch / 2, 0, ih - ch)
    return src.transform((tw, th), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)

def hblur(im, k=14):
    w, h = im.size
    return im.resize((max(1, w // k), h), Image.BILINEAR).resize((w, h), Image.BILINEAR)

def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m

# ---------- texto ----------
def text_w(f, s):
    return f.getbbox(s)[2] - f.getbbox(s)[0] if s else 0

def draw_text(layer, xy, s, f, fill, alpha=1.0, anchor="la"):
    if alpha <= 0:
        return
    d = ImageDraw.Draw(layer)
    c = tuple(fill[:3]) + (int(255 * clamp(alpha)),)
    d.text(xy, s, font=f, fill=c, anchor=anchor)

def words_in(layer, cx, y, s, f, fill, t, start, per=0.12, rise=26, anchor_center=True):
    """Texto palabra por palabra (fade + subida)."""
    words = s.split(" ")
    space = text_w(f, " ")
    widths = [text_w(f, w_) for w_ in words]
    total = sum(widths) + space * (len(words) - 1)
    x = cx - total / 2 if anchor_center else cx
    for i, w_ in enumerate(words):
        p = ease_out((t - start - i * per) / 0.35)
        if p > 0:
            draw_text(layer, (x, y + rise * (1 - p)), w_, f, fill, p)
        x += widths[i] + space

def fade_text(layer, xy, s, f, fill, t, start, dur=0.4, rise=20, anchor="ma"):
    p = ease_out((t - start) / dur)
    if p > 0:
        draw_text(layer, (xy[0], xy[1] + rise * (1 - p)), s, f, fill, p, anchor)

def panel(layer, box, fill, alpha=1.0, r=24, outline=None):
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, r, fill=tuple(fill) + (int(255 * alpha),),
                        outline=(tuple(outline) + (int(255 * alpha),)) if outline else None,
                        width=3 if outline else 0)

def star(layer, cx, cy, r, fill, alpha=1.0):
    """Estrella de cuatro puntas (lenguaje grafico del manual)."""
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.28
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    ImageDraw.Draw(layer).polygon(pts, fill=tuple(fill) + (int(255 * alpha),))

def paste_logo(frame_rgba, path, width, cx, y, alpha=1.0):
    lg = logo(path, width)
    if alpha < 1:
        lg = lg.copy(); a = lg.split()[3].point(lambda v: int(v * alpha)); lg.putalpha(a)
    frame_rgba.alpha_composite(lg, (int(cx - lg.width / 2), int(y)))

def ai_tag(layer, text="Visualización con IA · looks conceptuales, no son prendas a la venta", y=1560, dark=True, alpha=1.0):
    f = font("body", 26)
    w_ = text_w(f, text) + 40
    x0 = (W - w_) / 2
    panel(layer, (x0, y, x0 + w_, y + 46), NAVY if dark else IVORY, 0.82 * alpha, r=23)
    draw_text(layer, (W / 2, y + 23), text, f, WHITE if dark else NAVY, alpha, "mm")

# ---------- linea de tiempo ----------
class Shot:
    def __init__(self, dur, fn, trans=None, tdur=0.3):
        self.dur, self.fn, self.trans, self.tdur = dur, fn, trans, tdur

def compose(shots, t_global):
    t0 = 0.0
    for i, sh in enumerate(shots):
        if t_global < t0 + sh.dur or i == len(shots) - 1:
            lt = t_global - t0
            fr = sh.fn(lt, sh.dur)
            if sh.trans and i > 0 and lt < sh.tdur:
                p = lt / sh.tdur
                prev = shots[i - 1]
                pf = prev.fn(prev.dur + lt, prev.dur)
                fr = transition(sh.trans, pf, fr, p)
            return fr, i, lt
        t0 += sh.dur

def transition(kind, a, b, p):
    a = a.convert("RGB"); b = b.convert("RGB")
    if kind == "fade":
        return Image.blend(a, b, ease_io(p))
    if kind == "flash":
        if p < 0.5:
            return Image.blend(a, Image.new("RGB", (W, H), WHITE), ease_io(p * 2))
        return Image.blend(Image.new("RGB", (W, H), WHITE), b, ease_io((p - 0.5) * 2))
    if kind in ("whip", "whipl"):
        sgn = -1 if kind == "whip" else 1
        e = ease_io(p)
        canvas = Image.new("RGB", (W, H))
        canvas.paste(hblur(a, 18), (int(sgn * W * e), 0))
        canvas.paste(hblur(b, 18), (int(sgn * W * e - sgn * W), 0))
        if p > 0.8:
            canvas = Image.blend(canvas, b, (p - 0.8) / 0.2)
        return canvas
    if kind == "zoom":
        if p < 0.5:
            z = 1 + ease_io(p * 2) * 0.35
            fr = kenburns(a, 0, z, z)
            return Image.blend(fr, Image.new("RGB", (W, H), WHITE), ease_io(p * 2) * 0.6)
        z = 1.35 - ease_io((p - 0.5) * 2) * 0.35
        fr = kenburns(b, 0, z, z)
        return Image.blend(Image.new("RGB", (W, H), WHITE), fr, 0.4 + 0.6 * ease_io((p - 0.5) * 2))
    if kind == "slideup":
        e = ease_io(p); c = a.copy(); c.paste(b, (0, int(H * (1 - e)))); return c
    return b

def grain(frame, amount=6, seed=0):
    rng = np.random.default_rng(seed)
    arr = np.asarray(frame, dtype=np.int16)
    n = rng.integers(-amount, amount + 1, size=(H // 2, W // 2, 1), dtype=np.int16)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)
    return Image.fromarray(np.clip(arr + n, 0, 255).astype(np.uint8))

def render_video(shots, out_mp4, wav_path, grain_amt=4, preview_dir=None, preview_times=()):
    total = sum(s.dur for s in shots)
    n = int(round(total * FPS))
    tmp = out_mp4 + ".video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "22", "-maxrate", "7M", "-bufsize", "14M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", tmp],
                         stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS
        fr, _, _ = compose(shots, t)
        fr = fr.convert("RGB")
        if grain_amt:
            fr = grain(fr, grain_amt, seed=k)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav_path, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    os.remove(tmp)
    return total

# ---------- audio original ----------
SR = 44100

def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e

def note_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[f > cutoff] *= np.exp(-((f[f > cutoff] - cutoff) / (cutoff * 0.5)) ** 2)
    return np.fft.irfft(X, len(x))

def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))

def music(dur, bpm, prog, seed=1, style="pop"):
    """Pista original: pads + bajo + bombo + hi-hat + pluck. prog: lista de acordes (midi)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR); out = np.zeros(n)
    beat = 60 / bpm; bar = beat * 4
    t_all = np.arange(n) / SR
    # pads
    for bi in range(int(dur / bar) + 1):
        ch = prog[bi % len(prog)]
        s0 = int(bi * bar * SR); s1 = min(n, int((bi + 1) * bar * SR))
        if s0 >= n: break
        tt = np.arange(s1 - s0) / SR
        env = np.minimum(1, tt / 0.25) * np.minimum(1, (bar - tt) / 0.2)
        for m in ch:
            f = note_hz(m)
            out[s0:s1] += 0.035 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.3)
                                          + 0.15 * np.sin(2 * np.pi * f * 1.004 * tt))
        # bajo en corcheas
        root = ch[0] - 12
        for k in range(8):
            st = s0 + int(k * beat / 2 * SR)
            if st >= n: break
            ln = int(beat / 2 * SR * 0.9); ln = min(ln, n - st)
            tt2 = np.arange(ln) / SR
            m = root + (12 if (style == "house" and k % 2) else 0)
            out[st:st + ln] += 0.11 * _env(ln, 0.004, 0.12) * np.sin(2 * np.pi * note_hz(m) * tt2)
        # pluck melodico (arpegio)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12]
        for k in range(8):
            if rng.random() < 0.25: continue
            st = s0 + int(k * beat / 2 * SR)
            if st >= n: break
            ln = min(int(0.35 * SR), n - st)
            tt2 = np.arange(ln) / SR
            f = note_hz(arp[k % 4])
            out[st:st + ln] += 0.045 * _env(ln, 0.002, 0.09) * (np.sin(2 * np.pi * f * tt2) + 0.4 * np.sin(4 * np.pi * f * tt2))
    # bateria
    nb = int(dur / beat) + 1
    kl = int(0.25 * SR); tk = np.arange(kl) / SR
    kick = np.sin(2 * np.pi * (45 * tk + 60 * (1 - np.exp(-tk * 30)) / 30)) * np.exp(-tk * 9)
    hl = int(0.05 * SR); hat = np.diff(rng.standard_normal(hl + 1)) * np.exp(-np.arange(hl) / SR * 80)
    cl = int(0.18 * SR); clap = bandpass(rng.standard_normal(cl), 900, 4000) * np.exp(-np.arange(cl) / SR * 22)
    for b in range(nb):
        st = int(b * beat * SR)
        if st >= n: break
        L = min(kl, n - st); out[st:st + L] += 0.42 * kick[:L]
        if b % 2 == 1:
            L = min(cl, n - st); out[st:st + L] += 0.16 * clap[:L]
        for hh in (0.5,) if style == "pop" else (0.25, 0.5, 0.75):
            s2 = int((b + hh) * beat * SR)
            if s2 < n:
                L = min(hl, n - s2); out[s2:s2 + L] += 0.05 * hat[:L]
    # fade in/out
    fi = int(0.4 * SR); fo = int(1.2 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out

def sfx(kind, seed=0):
    rng = np.random.default_rng(seed)
    if kind == "whoosh":
        ln = int(0.45 * SR); t = np.arange(ln) / SR
        x = rng.standard_normal(ln)
        x = bandpass(x, 300, 5000)
        env = np.sin(np.pi * t / t[-1]) ** 2
        return 0.35 * x * env / (np.abs(x).max() + 1e-9)
    if kind == "pop":
        ln = int(0.12 * SR); t = np.arange(ln) / SR
        f = 900 * np.exp(-t * 18) + 500
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35)
    if kind == "click":
        ln = int(0.06 * SR); t = np.arange(ln) / SR
        return 0.4 * bandpass(rng.standard_normal(ln), 2000, 9000) * np.exp(-t * 90)
    if kind == "shimmer":
        ln = int(0.9 * SR); t = np.arange(ln) / SR; x = np.zeros(ln)
        for i, m in enumerate([84, 88, 91, 96]):
            st = int(i * 0.07 * SR); tt = t[: ln - st]
            x[st:] += 0.08 * np.sin(2 * np.pi * note_hz(m) * tt) * np.exp(-tt * 4)
        return x
    if kind == "impact":
        ln = int(0.5 * SR); t = np.arange(ln) / SR
        return 0.5 * np.sin(2 * np.pi * (50 * t + 80 * (1 - np.exp(-t * 20)) / 20)) * np.exp(-t * 7) + \
            0.08 * lowpass(rng.standard_normal(ln), 1500) * np.exp(-t * 12)
    raise ValueError(kind)

def mix_and_write(dur, mus, events, path):
    n = int(dur * SR); out = np.zeros(n)
    out[:min(n, len(mus))] += mus[:n]
    for (t, kind) in events:
        s = sfx(kind, seed=int(t * 100)); st = int(t * SR)
        if st >= n: continue
        L = min(len(s), n - st); out[st:st + L] += s[:L]
    # normalizacion aproximada (RMS objetivo ~ -16 dBFS, pico -1 dBFS)
    rms = np.sqrt(np.mean(out ** 2)) + 1e-9
    out *= (10 ** (-16 / 20)) / rms
    pk = np.abs(out).max()
    if pk > 0.89:
        out = np.tanh(out / pk * 1.2) / np.tanh(1.2) * 0.89
    st = np.stack([out, out], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
