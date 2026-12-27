"""Frame-level look (2026-12-27, user approved the 'halka' sample): water, emissive light, bloom and colour grading.
Numpy + PIL only (no Skia), so it can be tested on any machine. A shot fills STATE while it draws (look.py does that
with the canvas matrix, so positions are already in screen pixels); lab.frame calls post() on the finished shot.

STATE: mood   "din" (no change, the old look), "sandhya" (warm golden hour), "raat" (night: darker, lamps glow)
       lights [(x, y, rgb, r, k)]  light sources in screen px: diya, mashaal, fire, glowing weapon...
       water  (y_top, y_line, rgb) the picture below y_top is water and mirrors what stands on y_line
       t      time in the video (ripples move)
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageChops

W, H = 1080, 1920
STATE = dict(mood="din", lights=[], water=None, t=0., sun=None)
MOODS = {
    "din":     dict(amb=1.0, bloom=0.,  thr=.8,  gain=(1, 1, 1),         lift=(0, 0, 0),       sat=1.,   sh=(0, 0, 0),         hi=(0, 0, 0)),
    "sandhya": dict(amb=.95, bloom=.35, thr=.7,  gain=(1.07, .99, .88),  lift=(.02, 0, .02),    sat=1.08, sh=(-.03, 0, .05),    hi=(.06, .03, -.03)),
    "raat":    dict(amb=.62, bloom=.55, thr=.55, gain=(.95, 1., 1.08),   lift=(0, .01, .04),    sat=1.02, sh=(-.02, .01, .07),  hi=(.08, .04, -.02)),
}
_G = {}

def begin(t):
    STATE.update(mood="din", lights=[], water=None, t=t, sun=None)

def _grid():
    if "yx" not in _G: _G["yx"] = np.mgrid[0:H, 0:W].astype(np.float32)
    return _G["yx"]

def _water(a, y_top, y_line, rgb, t):
    """a: uint8 HxWx3 (changed in place). Below y_top: the picture mirrored about y_line, moving ripples,
    fresnel (stronger far away), glints, a bright edge at the bank."""
    y0 = int(max(0, min(H - 1, y_top)))
    if y0 >= H - 2: return
    yy, xx = _grid(); yy, xx = yy[y0:], xx[y0:]
    dep = (yy[:, :1] - y0) / max(1, H - y0)
    rip = (np.sin(yy[:, :1] * .22 - t * 3.0 + np.sin(xx[:1] * .013 + t * .7) * 2.2) * (1.5 + 5 * dep)).astype(np.float32)
    sx = np.clip(xx + rip, 0, W - 1).astype(np.int32); sy = np.clip(2 * y_line - yy + 30 + rip * .4, 0, H - 1).astype(np.int32)
    refl = a[sy, sx].astype(np.float32) * (1 / 255); refl *= refl
    fres = (.72 - .38 * dep)[..., None]; deep = (np.array(rgb, np.float32) / 255) ** 2
    wat = deep * (1 - fres) + refl * fres * np.array([.85, .95, 1.], np.float32)
    gl = np.clip(np.sin(xx * .09 + rip * .8 + t) * np.sin(yy * .35 - t * 1.3), 0, 1) ** 30 * (1 - dep) * 1.2
    wat += gl[..., None] * np.array([1., .9, .7], np.float32)
    wat += np.exp(-((yy[:, :1] - y0) / 4) ** 2)[..., None] * .18          # bright edge where water meets the bank
    a[y0:] = (np.sqrt(np.clip(wat, 0, 1)) * 255 + .5).astype(np.uint8)

def _lights(a, lights, k):
    """a: uint8 HxWx3 (changed in place). Lights brighten what is near them (inverse-square falloff, coloured).
    All lights make one field on a 1/4 size grid inside their joint box, then one pass over that box."""
    box = [(max(0, x - r * 1.8), min(W, x + r * 1.8), max(0, y - r * 1.6), min(H, y + r * 1.6)) for x, y, rgb, r, al in lights]
    x0, x1, y0, y1 = int(min(b[0] for b in box)), int(max(b[1] for b in box)), int(min(b[2] for b in box)), int(max(b[3] for b in box))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    gy, gx = np.mgrid[y0:y1:4, x0:x1:4].astype(np.float32); F = np.zeros(gx.shape + (3,), np.float32)
    for x, y, rgb, r, al in lights:
        d2 = ((gx - x) ** 2 + ((gy - y) * 1.25) ** 2) / (r * r)
        F += (1 / (1 + d2 * 6) * np.clip(1.2 - d2 * .2, 0, 1))[..., None] * (np.array(rgb, np.float32) / 255 * al)
    mx = max(1e-6, float(F.max()))
    F = np.asarray(Image.fromarray((F / mx * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.BILINEAR), np.float32) * (mx / 255)
    lin = a[y0:y1, x0:x1].astype(np.float32) * (1 / 255); lin *= lin
    lin += lin * F * (k * 1.4) + F * F * (k * .05)
    a[y0:y1, x0:x1] = (np.sqrt(np.clip(lin, 0, 1)) * 255 + .5).astype(np.uint8)

def _lut(name):
    """Per-channel curve of a mood (ambient, soft shoulder, gain/lift, split toning by value) as a PIL point table."""
    if name not in _G:
        m = MOODS[name]; v = np.arange(256, dtype=np.float32) / 255; out = []
        for ch in range(3):
            lin = v * v * m["amb"]; d = np.sqrt(lin / (1 + lin * .1))
            d = np.clip(d * m["gain"][ch] + m["lift"][ch] * (1 - d), 0, 1); d = d + m["sh"][ch] * (1 - d) ** 2 + m["hi"][ch] * d ** 2
            out += list((np.clip(d, 0, 1) * 255 + .5).astype(np.uint8))
        _G[name] = out
    return _G[name]

def post(im):
    """PIL RGB in, PIL RGB out. With mood 'din', no lights and no water the picture is returned unchanged."""
    st = STATE; name = st["mood"] if st["mood"] in MOODS else "din"; m = MOODS[name]
    if name == "din" and not st["lights"] and not st["water"]: return im
    if st["water"] or st["lights"]:
        a = np.array(im)
        if st["water"]: _water(a, *st["water"], st["t"])
        if st["lights"]: _lights(a, st["lights"], 1.0 if name != "raat" else 1.8)
        im = Image.fromarray(a)
    if name == "din": return im
    im = im.point(_lut(name))
    if m["sat"] != 1: im = ImageEnhance.Color(im).enhance(m["sat"])
    if m["bloom"]:                                    # bright parts found and blurred on a 1/4 size copy, added back
        sm = np.asarray(im.resize((W // 4, H // 4), Image.BILINEAR), np.float32) * (1 / 255); sm *= sm
        br = np.clip(sm - m["thr"] * m["amb"], 0, None)
        if br.max() > 1e-3:
            b = Image.fromarray((np.clip(br * 2, 0, 1) * 255).astype(np.uint8))
            bb = np.asarray(b.filter(ImageFilter.GaussianBlur(2)), np.float32) * .5 + np.asarray(b.filter(ImageFilter.GaussianBlur(6.5)), np.float32) * .35 + np.asarray(b.filter(ImageFilter.GaussianBlur(16)), np.float32) * .25
            glow = Image.fromarray(np.clip(bb * m["bloom"] * 1.6, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
            im = ImageChops.screen(im, glow)
    return im
