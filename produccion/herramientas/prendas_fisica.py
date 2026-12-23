"""Valeng Closet - movimiento real de prendas colgadas a partir de las fotos de la tienda.

Separa prenda + gancho de la pared (mascara ISNet), rellena la pared y simula el
pendulo del gancho con la tela atrasada. No altera forma, color ni detalles de la prenda;
a las fotos oscuras solo se les sube la exposicion de toda la imagen.
Variables: VC_PRENDAS (fotos prenda_51xx.jpg), VC_MASK (mascaras 51xx.png).
"""
import os, math
import cv2, numpy as np
W, H = 1080, 1920
# pivote(x,y), brazo(sup_y mano, y0/y1 en borde derecho), gancho (xl,xr,yt,ys), exposicion
P = {
 5170: ((442, 556), (430, 520, 735), (402, 482, 640, 670), 1.45),
 5171: ((527, 678), (565, 615, 780), (487, 567, 740, 770), 1.45),
 5172: ((567, 515), (430, 460, 620), (508, 590, 570, 600), 1.0),
 5173: ((596, 578), (500, 560, 720), (533, 613, 650, 690), 1.0),
 5174: ((596, 611), (545, 600, 735), (569, 649, 700, 730), 1.0),
 5175: ((604, 166), (130, 400, 590), (400, 830, 300, 480), 1.3),
 5176: ((559, 335), (262, 395, 625), (350, 745, 515, 700), 1.4),
 5177: ((592, 493), (417, 545, 700), (390, 793, 630, 860), 1.0),
 5178: ((523, 445), (373, 490, 715), (323, 740, 578, 750), 1.0),
 5179: ((548, 369), (312, 500, 660), (328, 755, 510, 740), 1.0),
}
_c = {}

def load(k):
    if k in _c: return _c[k]
    (px, py), (at, r0, r1), (xl, xr, yt, ys), ex = P[k]
    im = cv2.imread(f"{os.environ['VC_PRENDAS']}/prenda_{k}.jpg")[14:]  # quita el borde de la captura
    m = cv2.imread(f"{os.environ['VC_MASK']}/{k}.png", 0)[14:].astype(np.float32) / 255
    py -= 14; at -= 14; r0 -= 14; r1 -= 14; yt -= 14; ys -= 14
    h, w = m.shape
    a = np.clip((m - .3) / .4, 0, 1)
    if k == 5174:
        b = np.clip((m - .12) / .15, 0, 1); a[690:1070, 440:920] = b[690:1070, 440:920]
        q = np.zeros((h, w), np.uint8)
        cv2.fillPoly(q, [np.array([(472, 770), (742, 742), (780, 985), (630, 1010), (490, 1025)], np.int32)], 255)
        a = np.maximum(a, cv2.GaussianBlur(q, (0, 0), 4).astype(np.float32) / 255)
    arm = np.zeros((h, w), np.uint8)
    cv2.fillPoly(arm, [np.array([(px + 12, at), (w, r0 - 25), (w, r1 + 15), (px + 110, py + 85), (px + 12, py + 30)], np.int32)], 255)
    arm = cv2.GaussianBlur(arm, (0, 0), 3).astype(np.float32) / 255
    # dedos: piel junto al pivote; la mano no se mueve ni se borra
    ycc = cv2.cvtColor(im, cv2.COLOR_BGR2YCrCb).astype(int); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    skin = ((ycc[..., 1] - ycc[..., 2] > 14) & (hsv[..., 1] > 60)).astype(np.uint8)
    near = np.zeros((h, w), np.uint8)
    cv2.fillPoly(near, [np.array([(px - 25, at - 25), (w, r0 - 60), (w, r1 + 45), (px + 125, py + 110), (px + 60, py + 60), (px - 25, py + 32)], np.int32)], 1)
    skin = cv2.morphologyEx(skin * near, cv2.MORPH_OPEN, np.ones((5, 5)))
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((21, 21)))
    hand = cv2.dilate(skin, np.ones((7, 7)))
    arm = np.maximum(arm, cv2.GaussianBlur(hand.astype(np.float32), (0, 0), 2))
    a *= 1 - arm
    if k == 5172:  # la planta esta delante: no se mueve con la camisa
        g = (im[..., 1].astype(int) > im[..., 2].astype(int) + 6); g[:1200] = False
        g = cv2.dilate(g.astype(np.uint8), np.ones((9, 9))); a[g > 0] = 0; a[1278:] = 0
    # solo el componente principal
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .3).astype(np.uint8))
    keep = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 2500])
    a *= cv2.dilate(keep.astype(np.uint8), np.ones((7, 7)))
    # gancho con un poco de pared alrededor (casi no se desplaza: esta junto al pivote)
    hk = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(hk, cv2.convexHull(np.array([(px - 40, py - 30), (px + 25, py - 30), (xr, yt), (xr, ys), (xl, ys), (xl, yt)], np.int32)), 255)
    hk = cv2.GaussianBlur(hk, (0, 0), 9).astype(np.float32) / 255
    al = np.maximum(a, hk * (1 - arm))
    # pared detras: textura limpia de la misma foto, reflejada y fundida
    hole = cv2.dilate((al > .02).astype(np.uint8) * 255, np.ones((25, 25)))
    hole[hand > 0] = 0; hole[:3] = 0; hole[:, :3] = 0; hole[:, -3:] = 0
    xs = np.where(a.max(0) > .5)[0]; x0 = max(170, xs[0] - 45)
    yy, xx = np.mgrid[0:h, 0:w]; tri = np.abs((xx + x0) % (2 * x0) - x0)
    lim = int(h * .70); src = im[np.clip(lim - np.abs(yy - lim), 4, lim), np.clip(tri, 4, x0)]
    plate = im.copy(); f = cv2.GaussianBlur(hole, (0, 0), 5).astype(np.float32)[..., None] / 255 * (1 - cv2.GaussianBlur(hand.astype(np.float32), (0, 0), 1.5))[..., None]
    sm = lambda z: cv2.GaussianBlur(z.astype(np.float32), (0, 0), 40)
    known = 1 - np.maximum(hole > 0, cv2.dilate((arm > .05).astype(np.uint8), np.ones((9, 9))) > 0).astype(np.float32); base = sm(im * known[..., None]) / (sm(known)[..., None] + 1e-3)
    base = np.where(sm(known)[..., None] > .02, base, sm(src))
    fill = src.astype(np.float32) - sm(src) + base
    plate = np.clip(plate * (1 - f) + fill * f, 0, 255).astype(np.float32)
    def expo(z):  # sube exposicion con hombro suave
        z = z.astype(np.float32) / 255 * ex
        return np.where(z > .8, .8 + .2 * np.tanh((z - .8) / .2), z) * 255 if ex > 1 else z * 255
    _c[k] = dict(plate=expo(plate), rgb=expo(im) * al[..., None], a=al, ga=a, piv=(px, py), size=(w, h),
                 box=(xs[0], np.where(a.max(1) > .5)[0][0], xs[-1], np.where(a.max(1) > .5)[0][-1]))
    return _c[k]

def swing(t, A=3.6, freq=.52, decay=.35, ph=0.0):
    return A * math.exp(-decay * max(t, 0)) * math.cos(2 * math.pi * freq * t + ph) + .7 * math.sin(1.7 * t)

def frame(k, t, cx=.5, cy=.5, z=1.0, A=3.6, ph=0.0, lag=.20, dy=0.0, ang=None):
    """Cuadro RGB 1080x1920. cx,cy,z: camara en la foto (z=1 ocupa todo el alto)."""
    g = load(k); w, h = g["size"]; px, py = g["piv"]
    s = max(H / h, W / w) * z
    vw, vh = W / s, H / s
    x0 = min(max(cx * w - vw / 2, 0), w - vw); y0 = min(max(cy * h - vh / 2, 0), h - vh)
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32) / s + x0, np.arange(H, dtype=np.float32) / s + y0)
    bg = cv2.warpAffine(g["plate"], np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    r = np.clip((Y[:, 0] - py) / 900, 0, 1.2)
    f = ang or (lambda q: swing(q, A, ph=ph))
    a = np.radians(np.array([f(t - lag * u * u) for u in r], np.float32))[:, None]
    dx, dY = X - px, Y - py - dy
    sx = np.cos(a) * dx + np.sin(a) * dY + px; sy = -np.sin(a) * dx + np.cos(a) * dY + py
    sx += (r[:, None] ** 2) * 5 * np.sin(5.2 * t - 5 * r[:, None] + dx / 130)  # onda leve de la tela
    M = dict(interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    sx, sy = sx.astype(np.float32), sy.astype(np.float32)
    al = np.clip(cv2.remap(g["a"], sx, sy, **M), 0, 1); rgb = cv2.remap(g["rgb"], sx, sy, **M)
    # sombra que acompana a la prenda
    q = cv2.resize(cv2.remap(g["ga"], sx, sy, cv2.INTER_LINEAR), (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    q = cv2.GaussianBlur(np.roll(np.roll(q, 3, 1), 3, 0), (0, 0), 3.5); sh = cv2.resize(q, (W, H))
    out = bg * (1 - .28 * np.clip(sh, 0, 1)[..., None]) * (1 - al[..., None]) + rgb
    return np.clip(out, 0, 255).astype(np.uint8)[..., ::-1]
