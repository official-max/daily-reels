"""Scene tools for the new look (2026-12-27, user approved the 'halka' sample). Use them inside a shot:

    look.mood("raat")                          # "din" (default, the old look) | "sandhya" | "raat"   (lookfx.MOODS)
    look.light(c, x, y, rgb=(255,160,70), r=260, k=1.)   # emissive light source at a canvas point (diya, mashaal, fire)
    look.water(c, y_top, y_line, rgb=(10, 60, 70))       # water below y_top, mirrors what stands on y_line
    look.particles(c, "ember", T, n=40, area=(x0, y0, x1, y1), seed=1)   # ONLY where the scene needs it (see AGENT.md)
    look.place(c, look.stambh(), x, y_floor, s, haze)    # instancing: a model recorded once, drawn many times
    look.row(c, look.stambh(), xs, y_floor, s0, s1)      # a row going back: smaller and hazier with depth
    look.diya(c, x, y, s, T, seed)                       # lamp model + live flame + its light
    look.kamal(c, x, y, s, seed)                         # lotus on water
Cast shadows of people are automatic (rig.body calls cast(); direction from SUN, look.sun() changes it per shot).
All positions are canvas (world) coordinates; the canvas matrix turns them into screen pixels for lookfx."""
import math
import skia
import lookfx
from lab import col, fill, line, mix, poly, smooth, oval

# ---------------- per-shot state (lookfx.STATE is reset by lab.frame before every shot)
def mood(name): lookfx.STATE["mood"] = name if name in lookfx.MOODS else "din"
def _scr(c, x, y): p = c.getTotalMatrix().mapXY(x, y); return p.fX, p.fY
def _scale(c): m = c.getTotalMatrix(); return math.hypot(m.getScaleX(), m.getSkewY()) or 1.
def light(c, x, y, rgb=(255, 160, 70), r=260, k=1.):
    sx, sy = _scr(c, x, y); lookfx.STATE["lights"].append((sx, sy, rgb, r * _scale(c), k))
def water(c, y_top, y_line, rgb=(10, 60, 70)):
    lookfx.STATE["water"] = (_scr(c, 0, y_top)[1], _scr(c, 0, y_line)[1], rgb)

# ---------------- cast shadows (planar projection of the figure onto the ground, soft with distance)
SUN = dict(ax=.45, by=.13, a=.32)       # shadow goes right and towards the camera; a = darkness
def sun(ax=.45, by=.13, a=.32): lookfx.STATE["sun"] = dict(ax=ax, by=by, a=a)       # this shot only (a=0: no cast shadows)
def cast(c, draw, x, y, s=1., h=900.):
    """draw() paints the figure standing on line y (around x) in the current canvas; its shadow is painted first."""
    S = lookfx.STATE.get("sun") or SUN; ax, by, a = S["ax"], S["by"], S["a"]
    if a <= 0: return
    hh = h * s; r = skia.Rect.MakeLTRB(x - 420 * s + min(0, ax * hh), y - 40, x + 420 * s + max(0, ax * hh), y + by * hh + 80)
    p = skia.Paint(ImageFilter=skia.ImageFilters.Blur(7 * s + 3, 5 * s + 2), ColorFilter=skia.ColorFilters.Blend(col((20, 12, 40), 1), skia.BlendMode.kSrcIn)); p.setAlphaf(a)
    c.saveLayer(r, p); c.concat(skia.Matrix.MakeAll(1, -ax, ax * y, 0, -by, y * (1 + by), 0, 0, 1)); draw(); c.restore()

# ---------------- instancing: a model is recorded once per process (skia.Picture) and drawn many times
_PIC = {}
def model(key, w, h, build):
    if key not in _PIC:
        rec = skia.PictureRecorder(); cv = rec.beginRecording(skia.Rect.MakeWH(w, h)); build(cv); _PIC[key] = (rec.finishRecordingAsPicture(), w, h)
    return _PIC[key]
def place(c, m, x, y, s=1., haze=0., hc=(200, 190, 220), flip=False):
    """Instance of model m with its bottom centre at (x, y), scale s; haze 0..1 fades it into the air colour hc."""
    pic, w, h = m; c.save(); c.translate(x, y); c.scale(-s if flip else s, s); c.translate(-w / 2, -h)
    if haze > 0: c.saveLayer(skia.Rect.MakeWH(w, h), skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(hc, min(1, haze)), skia.BlendMode.kSrcATop))); c.drawPicture(pic); c.restore()
    else: c.drawPicture(pic)
    c.restore()
def row(c, m, xs, y, s0=1., s1=.6, hc=(200, 190, 220), dy=0.):
    """Instances going back in depth: xs from front to back; size s0 -> s1, haze grows, base moves up by dy."""
    n = max(1, len(xs) - 1)
    for i, x in reversed(list(enumerate(xs))):
        u = i / n; place(c, m, x, y - dy * u, s0 + (s1 - s0) * u, .35 * u, hc)
def _cyl(x0, x1, base, hi=(255, 250, 225), lo=None):
    """Horizontal gradient that makes a flat strip look like a lit cylinder (light from the upper left)."""
    lo = lo or mix(base, (40, 20, 50), .55)
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
        [col(mix(base, lo, .3)), col(mix(base, hi, .55)), col(base), col(mix(base, lo, .45)), col(lo)], [0, .28, .5, .8, 1]))
def stambh(rgb=(250, 244, 236), trim=(240, 190, 70), w=150, h=1100):
    """Procedural pillar: plinth, base torus, fluted tapering shaft, ring, capital, abacus (one model per colour)."""
    def build(c):
        cx = w / 2
        def band(y0, y1, half, rg): c.drawRect(skia.Rect.MakeLTRB(cx - half, y0, cx + half, y1), _cyl(cx - half, cx + half, rg)); c.drawRect(skia.Rect.MakeLTRB(cx - half, y0, cx + half, y1), line((70, 40, 50), 3, .5))
        band(0, 30, 74, trim); band(30, 66, 62, rgb); band(66, 80, 52, trim)
        sh = poly([(cx - 46, 80), (cx + 46, 80), (cx + 50, h - 116), (cx - 50, h - 116)]); c.drawPath(sh, _cyl(cx - 50, cx + 50, rgb))
        for i in range(-3, 4): x = cx + i * 13; c.drawLine(x, 90, x * 1.0 + i * .6, h - 124, line(mix(rgb, (60, 40, 70), .25), 3, .5))
        band(h - 116, h - 100, 54, trim); band(h - 100, h - 50, 60, rgb); band(h - 50, h, 74, trim)
    return model(("stambh", rgb, trim, w, h), w, h, build)
def _diya_bowl():
    def build(c):
        q = skia.Path(); q.moveTo(4, 30); q.quadTo(30, 64, 56, 30); q.close(); c.drawPath(q, _cyl(4, 56, (190, 100, 40))); c.drawPath(q, line((70, 30, 20), 3))
        c.drawOval(skia.Rect.MakeLTRB(2, 24, 58, 36), fill((120, 60, 30))); c.drawOval(skia.Rect.MakeLTRB(2, 24, 58, 36), line((70, 30, 20), 2))
    return model("diya", 60, 60, build)
def diya(c, x, y, s=1., T=0., seed=0, k=1.):
    """Clay lamp (instanced bowl) with a live flickering flame; registers its emissive light."""
    place(c, _diya_bowl(), x, y, s)
    fl = 1 + .12 * math.sin(T * 13 + seed * 1.7) + .07 * math.sin(T * 29 + seed); fh = 30 * s * fl; fx = x + 3 * s * math.sin(T * 7 + seed); fy = y - 30 * s
    c.drawPath(smooth([(fx - 9 * s, fy), (fx, fy - fh), (fx + 9 * s, fy), (fx, fy + 6 * s)]), fill((255, 170, 40), .95))
    c.drawPath(smooth([(fx - 4 * s, fy), (fx, fy - fh * .6), (fx + 4 * s, fy), (fx, fy + 3 * s)]), fill((255, 245, 200)))
    light(c, fx, fy - fh * .4, (255, 160, 70), 200 * s, k * fl)
def _kamal(seed):
    def build(c):
        c.drawOval(skia.Rect.MakeLTRB(4, 44, 106, 58), fill((40, 120, 70))); c.drawOval(skia.Rect.MakeLTRB(4, 44, 106, 58), line((20, 60, 40), 2))
        for ang in (-55, 55, -28, 28, 0):
            c.save(); c.translate(55, 48); c.rotate(ang); p = smooth([(0, 0), (-12, -16), (0, -40), (12, -16)])
            c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, -40)], [col((235, 110, 150)), col((255, 225, 235))])))
            c.drawPath(p, line((150, 50, 90), 2)); c.restore()
    return model(("kamal", seed % 3), 110, 60, build)
def kamal(c, x, y, s=1., seed=0): place(c, _kamal(seed), x, y, s, flip=seed % 2 == 1)

# ---------------- particles: deterministic (same frame = same picture), only where the scene needs them
def _h(i, k): return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0
def particles(c, kind, T, n=40, area=(-200, 0, 1280, 1920), seed=1, a=1.):
    """kind: dust (motes in light), ember (rising sparks of fire/battle), jugnu (fireflies, night), petal (flower rain),
    ash (grey flakes after destruction), rain. area = (x0, y0, x1, y1) in canvas coordinates."""
    x0, y0, x1, y1 = area; w, h = x1 - x0, y1 - y0
    for i in range(n):
        r1, r2, r3, r4 = _h(i + seed * 97, 1), _h(i + seed * 97, 2), _h(i + seed * 97, 3), _h(i + seed * 97, 4); sz = .5 + r3
        if kind == "dust":
            x = x0 + (r1 * w + 18 * math.sin(T * .4 + i)) % w; y = y0 + (r2 * h - T * 12 * sz) % h
            c.drawCircle(x, y, 2 + 2.5 * sz, fill((255, 245, 215), .35 * a * (.6 + .4 * math.sin(T * 1.3 + i))))
        elif kind == "ember":
            x = x0 + (r1 * w + 30 * math.sin(T * 1.1 + i * 2)) % w; y = y1 - (r2 * h + T * (90 + 80 * r4)) % h; f = .55 + .45 * math.sin(T * 9 + i * 3)
            c.drawLine(x, y, x - 5 * sz, y + 18 * sz, line((255, 170, 60), 3 * sz + 1, .9 * a * f)); c.drawCircle(x, y, 7 * sz, fill((255, 120, 40), .25 * a * f, 4))
        elif kind == "jugnu":
            x = x0 + (r1 * w + 40 * math.sin(T * .7 + i * 1.3)) % w; y = y0 + (r2 * h + 30 * math.sin(T * .9 + i)) % h; f = max(0., math.sin(T * 2.2 + i * 2.7)) ** 2
            c.drawCircle(x, y, 10 * sz, fill((230, 255, 140), .3 * a * f, 6)); c.drawCircle(x, y, 2.5 * sz, fill((250, 255, 200), a * f))
        elif kind == "petal":
            x = x0 + (r1 * w + 50 * math.sin(T * .9 + i)) % w; y = y0 + (r2 * h + T * (60 + 40 * r4)) % h
            c.save(); c.translate(x, y); c.rotate(T * 90 * (r4 - .5) + i * 40); c.drawOval(skia.Rect.MakeLTRB(-10 * sz, -5 * sz, 10 * sz, 5 * sz), fill(mix((255, 120, 160), (255, 210, 120), r3 * .5), .9 * a)); c.restore()
        elif kind == "ash":
            x = x0 + (r1 * w + 25 * math.sin(T * .8 + i)) % w; y = y0 + (r2 * h + T * 25 * sz) % h
            c.drawCircle(x, y, 3 * sz, fill((150, 140, 140), .6 * a))
        elif kind == "rain":
            x = x0 + (r1 * w - T * 120) % w; y = y0 + (r2 * h + T * 1400) % h
            c.drawLine(x, y, x - 6, y + 40, line((200, 215, 240), 2, .45 * a))
