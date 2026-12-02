"""Front view of a factory character (looking at the camera): a king on his throne, rising, walking straight towards
the camera, greeting. The side-view rig (rig.body) can only show people in profile; a king on a throne faces the court.

    front(c, who, x, y, s, T, sit=1, arms="knees")   # y = ground line under the feet, s = scale (like rig.body)
    sit: 1 = seated (hips 150 above the feet), 0 = standing; values between = rising.
    arms: "knees" (hands on the knees), "rest" (hanging), "namaste", "abhay" (right hand raised in blessing),
          "talk" (one hand open to the side), or a tuple (a, b, w) = mix of two of them.
    step: walking phase in radians (feet lift in turn); 0 = still.
Works from the same design dict as factory.make (rig.CAST[name]["spec"]), so the faces match the side view.
"""
import math, skia
from math import sin, cos
from lab import col, mix, fill, line, poly, smooth, oval
import rig
from rig import shape, INK, blink, limb2
import factory as fa


def P(a, b, w): return (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w)


def turn(c, x, u, draw_front, draw_side):
    """Turn from the front view to the side view around x (u: 0 = front, 1 = side): the front figure narrows, the side
    figure widens (a quick cartoon turn, about 0.3 s). Turn a person to the side whenever he talks to or greets someone
    beside him."""
    u = max(0., min(1., u))
    if u >= 1: draw_side(); return
    if u <= 0: draw_front(); return
    k = max(.04, 1 - u * 2) if u < .5 else max(.04, u * 2 - 1)
    c.save(); c.translate(x, 0); c.scale(k, 1); c.translate(-x, 0); (draw_front if u < .5 else draw_side)(); c.restore()


# ---------------- head, neck at (0, 0), looking at the camera
def _eyes(c, sp, t, mood, sk):
    e, sex, k = sp.get("eyes", "calm"), sp.get("sex", "m"), sp.get("kind", "human")
    l = max(blink(t), {"calm": .12, "kind": 0, "sleepy": .58, "wise": .28}.get(e, 0))
    iris = (200, 40, 30) if k == "rakshas" and e == "fierce" else (60, 30, 24)
    b = 1 if e == "fierce" or mood == "angry" else -1 if mood == "sad" else 0
    bc = fa._c(sp.get("brow"), fa._c(sp.get("hair_rgb"), (30, 20, 30))); bw = (6 if sex == "f" else 8) if sp.get("age") != "old" else 10
    for d in (-1, 1):
        x, r, ry = 30 * d, 19, 14 if e != "fierce" else 11
        q = smooth([(x - r, -92), (x - r * .3, -92 - ry * 1.2), (x + r * .5, -92 - ry * 1.1), (x + r, -92), (x + r * .3, -92 + ry * .8), (x - r * .5, -92 + ry * .7)])
        c.save(); c.clipPath(q, True); c.drawPaint(fill((255, 252, 246))); c.drawCircle(x, -93, 11.5, fill(mix(iris, (20, 10, 10), .5))); c.drawCircle(x, -91, 8, fill(iris)); c.drawCircle(x, -93, 5, fill((14, 6, 8))); c.drawCircle(x + 4, -98, 3.4, fill((255, 255, 255)))
        if l > 0: c.drawRect(skia.Rect.MakeLTRB(x - r - 4, -112, x + r + 4, -112 + 24 * l + 4), fill(sk))
        c.restore()
        c.drawPath(smooth([(x - r * 1.1, -90), (x, -92 - ry * 1.3 + 24 * l), (x + r * 1.1, -90)], False), line((50, 24, 20), 4.5 if sex == "m" else 6.5))
        if sex == "f": c.drawPath(smooth([(x + d * r * 1.05, -91), (x + d * r * 1.5, -98)], False), line(INK, 4))
        if b == 1: c.drawPath(smooth([(x + d * 22, -126), (x + d * 4, -120), (x - d * 16, -112)], False), line(bc, bw))
        elif b == -1: c.drawPath(smooth([(x + d * 20, -114), (x, -124), (x - d * 18, -122)], False), line(bc, bw - 3))
        else: c.drawPath(smooth([(x - 20, -120), (x, -128), (x + 20, -120)], False), line(bc, bw - (4 if sex == "f" else 3)))
    if sp.get("age") == "old":
        for i in range(3): c.drawPath(smooth([(-30, -142 + i * 8), (0, -146 + i * 8), (30, -142 + i * 8)], False), line(mix(sk, INK, .35), 3))


def _mouth(c, sp, talk, mood, sk):
    m = talk * 16; k = sp.get("kind", "human")
    if m > 1: q = smooth([(-18, -38), (0, -42), (18, -38), (0, -30 + m)]); c.drawPath(q, fill((150, 30, 50))); c.drawPath(q, line((110, 24, 40), 3))
    else:
        down = mood == "sad" or sp.get("eyes") == "fierce"; c.drawPath(smooth([(-17, -37), (0, -42 if down else -31), (17, -37)], False), line((150, 40, 56), 5))
    if sp.get("fangs") or k == "rakshas":
        for x in (-12, 12): t = poly([(x - 5, -37), (x + 5, -37), (x, -24 - m * .3)]); c.drawPath(t, fill((255, 250, 232))); c.drawPath(t, line(INK, 2))
    if sp.get("tusks"):
        for d in (-1, 1): q = smooth([(d * 16, -32), (d * 28, -32), (d * 30, -70), (d * 22, -84)]); c.drawPath(q, fill((250, 244, 220))); c.drawPath(q, line(INK, 3))


def _hair_back(c, sp, hr):
    s = sp.get("hair", "long")
    if s in ("long", "crown", "braid"): shape(c, smooth([(-60, -170), (-94, -110), (-96, 10), (-80, 80), (-40, 40), (40, 40), (80, 80), (96, 10), (94, -110), (60, -170)]), hr)
    elif s == "jata": shape(c, smooth([(-60, -176), (-100, -110), (-104, 50), (-80, 120), (-40, 60), (40, 60), (80, 120), (104, 50), (100, -110), (60, -176)]), hr)
    elif s == "wild": shape(c, poly([(0, -210), (-60, -224), (-70, -186), (-136, -190), (-112, -140), (-170, -110), (-124, -80), (-160, -20), (-110, -10), (-120, 50), (-60, 20), (60, 20), (120, 50), (110, -10), (160, -20), (124, -80), (170, -110), (112, -140), (136, -190), (70, -186), (60, -224)]), hr)


def _hair_front(c, sp, hr):
    s = sp.get("hair", "long")
    if s == "bald":
        for d in (-1, 1): c.drawPath(smooth([(d * 54, -140), (d * 70, -120), (d * 72, -96)], False), line(hr, 14))
        return
    if s == "tuft": shape(c, smooth([(-10, -160), (-14, -196), (10, -214), (14, -170)]), hr, 4); return
    if s == "wild": shape(c, poly([(-70, -96), (-64, -170), (-30, -200), (-10, -176), (10, -214), (30, -176), (60, -196), (70, -130), (40, -146), (0, -134), (-40, -146)]), hr); return
    if s == "short": shape(c, smooth([(-68, -100), (-64, -160), (0, -182), (64, -160), (68, -100), (44, -140), (0, -150), (-44, -140)]), hr); return
    shape(c, smooth([(-70, -92), (-64, -162), (0, -188), (64, -162), (70, -92), (46, -136), (0, -152), (-46, -136)]), hr)
    if s == "jata": shape(c, smooth([(-36, -176), (-38, -240), (0, -276), (38, -240), (36, -176)]), hr); c.drawLine(-34, -192, 34, -192, line(mix(hr, (200, 160, 120), .6), 9)); [c.drawPath(smooth([(-24 + i * 16, -246), (-20 + i * 14, -204)], False), line(mix(hr, INK, .3), 4)) for i in range(4)]
    if s == "braid":
        for d in (-1, 1): c.drawCircle(d * 56, -150, 8, fill((255, 250, 250)))


def _beard(c, sp, m, hr):
    b = sp.get("beard", "none")
    if b in ("long", "short"):
        L = 150 if b == "long" else 50
        q = smooth([(-66, -70), (-40, -26), (-20, -24 + m), (0, -20 + m), (20, -24 + m), (40, -26), (66, -70), (62, 0 + m), (36, L * .7 + m), (0, L + m), (-36, L * .7 + m), (-62, 0 + m)])
        shape(c, q, hr, 5); [c.drawPath(smooth([(-30 + i * 20, -10 + m), (-24 + i * 16, L * .6 + m)], False), line(mix(hr, INK, .22), 3)) for i in range(4)]
    if b == "stubble": c.drawPath(smooth([(-50, -50), (0, -6), (50, -50)], False), line(mix(hr, (200, 160, 140), .5), 14, .5))
    if b in ("moustache", "curled", "long", "short"):
        w = 8 if b != "curled" else 11
        for d in (-1, 1):
            c.drawPath(smooth([(0, -50), (d * 18, -50), (d * 36, -44)], False), line(hr, w + 2))
            if b == "curled": c.drawPath(smooth([(d * 36, -44), (d * 50, -50), (d * 52, -64), (d * 42, -66)], False), line(hr, w))


def _tilak(c, sp):
    t = sp.get("tilak", "none")
    if t == "u": c.drawPath(smooth([(-7, -152), (0, -118), (7, -152)], False), line((255, 240, 200), 7)); c.drawLine(0, -150, 0, -122, line((220, 30, 40), 5))
    elif t == "tripund": [c.drawLine(-30, -146 + i * 8, 30, -146 + i * 8, line((250, 248, 240), 4)) for i in range(3)]; c.drawCircle(0, -138, 5, fill((220, 30, 40)))
    elif t == "dot": c.drawCircle(0, -128, 6, fill((220, 30, 40)))
    elif t == "bindi": c.drawCircle(0, -124, 7, fill((210, 20, 50))); c.drawCircle(0, -124, 2.5, fill((255, 230, 150)))


def _crown(c, sp):
    cr, g = sp.get("crown", "none"), fa._c(sp.get("edge_gold"), fa.GOLD); j = fa._c(sp.get("jewel"), (220, 40, 60))
    if cr == "tall":
        shape(c, poly([(-72, -134), (72, -134), (70, -178), (48, -196), (34, -250), (0, -300), (-34, -250), (-48, -196), (-70, -178)]), g, 6)
        for y in (-152, -188): c.drawLine(-66, y, 66, y, line(mix(g, INK, .4), 4))
        c.drawCircle(0, -222, 13, fill(j)); [c.drawCircle(d * 40, -168, 8, fill(j)) for d in (-1, 1)]; [c.drawCircle(-48 + i * 24, -143, 5, fill((255, 250, 220))) for i in range(5)]
    elif cr == "low":
        shape(c, poly([(-72, -134), (72, -134), (70, -166), (44, -178), (22, -206), (0, -222), (-22, -206), (-44, -178), (-70, -166)]), g, 6); c.drawCircle(0, -172, 10, fill(j))
    elif cr == "rakshas":
        pts = [(-78, -132), (78, -132)] + [(78 - i * 26, -170 - (40 if i % 2 else 0) - (34 if i == 3 else 0)) for i in range(7)]
        shape(c, poly(pts), mix(g, (90, 30, 40), .08), 6); [c.drawCircle(-52 + i * 26, -150, 7, fill(j)) for i in range(5)]
    elif cr == "helmet":
        shape(c, smooth([(-76, -108), (-72, -170), (0, -204), (72, -170), (76, -108), (0, -146)]), g, 6); shape(c, poly([(-12, -196), (0, -252), (12, -196)]), j, 4); c.drawLine(-72, -128, 72, -128, line(mix(g, INK, .4), 8))
    elif cr == "tiara":
        c.drawPath(smooth([(-62, -138), (0, -170), (62, -138)], False), line(g, 8)); c.drawLine(0, -168, 0, -146, line(g, 4)); c.drawCircle(0, -140, 8, fill(j))
    elif cr == "vanar":
        shape(c, poly([(-84, -146), (-74, -196), (-48, -174), (-24, -236), (0, -196), (24, -236), (48, -174), (74, -196), (84, -146)]), g); shape(c, poly([(-88, -164), (88, -164), (86, -134), (-86, -134)]), j, 5)
    elif cr == "turban":
        shape(c, smooth([(-76, -108), (-80, -170), (0, -212), (80, -170), (76, -108), (0, -146)]), fa._c(sp.get("turban_rgb"), (240, 240, 230)), 6); c.drawCircle(0, -172, 10, fill(j))


def _ears(c, sp, sk):
    g = fa._c(sp.get("edge_gold"), fa.GOLD)
    for d in (-1, 1):
        if sp.get("kind") == "rakshas": shape(c, smooth([(d * 60, -108), (d * 104, -134), (d * 84, -84), (d * 62, -60)]), sk, 4)
        else: shape(c, oval(d * 68, -84, 13, 21), sk, 4)
        if sp.get("crown") != "tiara": c.drawCircle(d * 70, -54, 10, fill(g))


def _vanar(c, sp, p, t, talk, mood):
    sk, fur = p["skin"], fa._c(sp.get("fur"), (190, 78, 34)); muz = mix(sk, (255, 240, 210), .4); m = talk * 18
    shape(c, smooth([(-96, -40), (-104, -120), (-60, -184), (0, -194), (60, -184), (104, -120), (96, -40), (50, 14), (-50, 14)]), fur)
    for d in (-1, 1): shape(c, oval(d * 92, -96, 22, 28), sk, 5)
    shape(c, smooth([(-70, -60), (-76, -120), (-40, -160), (0, -166), (40, -160), (76, -120), (70, -60), (0, -40)]), sk, 5)
    shape(c, smooth([(-56, -40), (-50, -76), (0, -86), (50, -76), (56, -40), (30, -2 + m), (-30, -2 + m)]), muz, 5)
    c.drawPath(smooth([(-12, -74), (0, -66), (12, -74)]), fill((120, 40, 30))); c.drawPath(smooth([(-28, -34), (0, -24 + (m if mood != "angry" else -6)), (28, -34)], False), line(INK, 5))
    l = blink(t)
    for d in (-1, 1): rig.eye(c, d * 30, -112, 18, 20, look=0, lid=max(l, .15 if sp.get("eyes") == "calm" else 0), brow=1 if sp.get("eyes") == "fierce" else 0)
    _tilak(c, sp); _crown(c, sp)


def front_head(sp):
    def h(c, t, talk, mood, p):
        if sp.get("kind") == "vanar": return _vanar(c, sp, p, t, talk, mood)
        sk = p["skin"]; hr = fa._c(sp.get("hair_rgb"), (30, 20, 34)); m = talk * 14
        jw = (1.12 if sp.get("kind") == "rakshas" else 1.0) * (.92 if sp.get("sex") == "f" else 1) * (1.05 if sp.get("build") in ("strong", "huge") else 1)
        _hair_back(c, sp, hr); _ears(c, sp, sk)
        shape(c, smooth([(0, 4 + m * .5), (46 * jw, -14), (66 * jw, -58), (70, -110), (54, -152), (0, -168), (-54, -152), (-70, -110), (-66 * jw, -58), (-46 * jw, -14)]), sk)
        c.drawPath(smooth([(-2, -86), (-8, -64), (4, -58)], False), line(mix(sk, (90, 20, 30), .5), 5))
        if sp.get("sex") == "f": [c.drawOval(skia.Rect.MakeLTRB(d * 44 - 16, -72, d * 44 + 16, -54), fill((255, 110, 120), .3, 6)) for d in (-1, 1)]
        _eyes(c, sp, t, mood, sk); _mouth(c, sp, talk, mood, sk); _beard(c, sp, m, hr); _hair_front(c, sp, hr); _tilak(c, sp); _crown(c, sp)
    n = sp.get("heads", 1)
    if n <= 1: return h
    def many(c, t, talk, mood, p):
        side = [(-1) ** i * (i // 2 + 1) for i in range(n - 1)]
        for k in sorted(side, key=lambda q: -abs(q)):
            c.save(); c.translate(k * 74, -24 - abs(k) * 12); c.scale(.72, .72); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(col((40, 10, 40), .12), skia.BlendMode.kSrcATop))); h(c, t + abs(k) * .7, 0, mood, p); c.restore(); c.restore()
        h(c, t, talk, mood, p)
    return many


# ---------------- body. Units like rig.body: feet at y = 0, standing hip 282 above the feet, neck 218 above the hip.
ARMS = dict(   # (elbow, hand) of the figure's right arm (left on screen), relative to its shoulder; the left arm mirrors it
    knees=((-34, 104), (24, 186)), rest=((-22, 110), (-26, 214)), namaste=((-20, 112), (78, 70)),
    abhay=((-40, 100), (-46, 6)), talk=((-70, 90), (-150, 120)))


def _arm(name, side, sit):
    if isinstance(name, tuple): a, b, w = name; e1, h1 = _arm(a, side, sit); e2, h2 = _arm(b, side, sit); return P(e1, e2, w), P(h1, h2, w)
    if name == "abhay" and side > 0: name = "knees" if sit > .5 else "rest"
    if name == "talk" and side > 0: name = "knees" if sit > .5 else "rest"
    if name == "knees" and sit < .5: name = "rest"
    e, h = ARMS[name]; return (e[0] * -side if side > 0 else e[0], e[1]), (h[0] * -side if side > 0 else h[0], h[1])


def front(c, who, x, y, s, T, sit=1., arms="knees", talk=0., mood="n", step=0., shadow=True):
    """Draw a factory character facing the camera. who: rig.CAST key or character dict (needs "spec")."""
    p = rig.CAST[who] if isinstance(who, str) else who; sp = p["spec"]; B = p["bulk"]; sk, cl, eg = p["skin"], p["cloth"], p["edge"]
    if "front_head" not in p: p["front_head"] = front_head(sp)
    long_ = p.get("long") or p.get("skirt"); sit = max(0., min(1., sit))
    lift = (max(0., sin(step)) * 26, max(0., -sin(step)) * 26) if step else (0, 0); bob = -abs(sin(step)) * 6 if step else 0
    breath = sin(T * 2.4) * 3
    hipy = -(282 + (150 - 282) * sit) + bob + breath * .3
    if shadow: c.drawOval(skia.Rect.MakeLTRB(x - 150 * s, y - 18 * s, x + 150 * s, y + 22 * s), fill((0, 0, 0), .38, 14))
    c.save(); c.translate(x, y); c.scale(s, s)
    far = mix(sk, (50, 10, 70), .22)
    # legs: hip joint -> knee -> ankle. Seated: the thigh comes towards the camera (short), the knee a bit wider and lower.
    legs = []
    for d, lf in ((-1, lift[0]), (1, lift[1])):
        hp = (d * 30 * B, hipy + 10)
        kn = P((d * 34 * B, -146 - lf * .8), (d * 72 * B, -116), sit)
        an = P((d * 36 * B, -16 - lf), (d * 66 * B, -16), sit)
        legs.append((hp, kn, an, d))
    for hp, kn, an, d in legs:
        if not long_ or sit > .3: shape(c, limb2(hp, kn, an, (44 * B, 32 * B, 22 * B)), sk if d < 0 else mix(sk, far, .3))
        shape(c, smooth([(an[0] - 24 * B, an[1] + 2), (an[0] + d * 34 * B, an[1] + 4), (an[0] + d * 40 * B, an[1] + 18), (an[0] - 18 * B * d, an[1] + 20)]), sk, 5)
        c.drawLine(an[0] - 22 * B, an[1] - 6, an[0] + 22 * B, an[1] - 6, line(eg, 7))
    # lower cloth: waist -> over the thighs to the knees (dhoti) or to the ankles (long, saree)
    wy = hipy - 24; (_, k1, a1, _), (_, k2, a2, _) = legs
    if long_:
        hem = max(a1[1], a2[1]) - 6
        q = poly([(-64 * B, wy), (64 * B, wy), (P((84, 0), (104, 0), sit)[0] * B, P((0, -150), (0, -126), sit)[1]), (94 * B, hem), (-94 * B, hem), (-P((84, 0), (104, 0), sit)[0] * B, P((0, -150), (0, -126), sit)[1])])
    else:
        kb = max(k1[1], k2[1])
        q = poly([(-64 * B, wy), (64 * B, wy), (k2[0] + 40 * B, kb - 30), (k2[0] + 36 * B, kb + 24), (k2[0] - 26 * B, kb + 30), (0, kb + 6), (k1[0] + 26 * B, kb + 30), (k1[0] - 36 * B, kb + 24), (k1[0] - 40 * B, kb - 30)])
    pe = skia.CornerPathEffect.Make(30)
    c.drawPath(q, skia.Paint(Color=col(INK), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, PathEffect=pe)); c.drawPath(q, skia.Paint(Color=col(cl), AntiAlias=True, PathEffect=pe))
    c.save(); c.clipPath(q, True)
    for i in range(4): c.drawLine(-30 + i * 20, wy + 10, -40 + i * 26, 0, line(mix(cl, INK, .3), 4))
    c.restore()
    if not long_:   # the front pleats of the dhoti fall between the legs
        pb = max(a1[1], a2[1]) - 30 - 40 * sit; pw = (26 + 12 * sit) * B   # seated: shorter and fanned, so it is not a strip
        pl = poly([(-18 * B, wy + 20), (18 * B, wy + 20), (pw, pb), (-pw, pb)])
        c.drawPath(pl, skia.Paint(Color=col(INK), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10, PathEffect=pe)); c.drawPath(pl, skia.Paint(Color=col(mix(cl, (255, 255, 255), .08)), AntiAlias=True, PathEffect=pe))
        for i in range(3): c.drawLine(-10 * B + i * 10 * B, wy + 30, (-1 + i) * pw * .55, pb - 6, line(mix(cl, INK, .3), 3))
    if sit > .3:     # seated: the knees come forward under the cloth, so the lap reads as sitting
        for k in (k1, k2): shape(c, oval(k[0], k[1] - 6, 46 * B * sit, 38 * sit), cl if not long_ else mix(cl, (255, 255, 255), .06), 5)
    c.drawLine(-64 * B, wy + 4, 64 * B, wy + 4, line(eg, 12))
    # torso
    ty = hipy; sh = ty - 186; nk = ty - 218
    tor = smooth([(-60 * B, ty), (-62 * B, ty - 60), (-84 * B, ty - 140), (-92 * B, sh + 6), (-62 * B, nk + 4), (62 * B, nk + 4), (92 * B, sh + 6), (84 * B, ty - 140), (62 * B, ty - 60), (60 * B, ty)])
    shape(c, tor, sk, 6)
    if B > 1: [c.drawPath(smooth([(-36 * B, ty - 120 + i * 0), (0, ty - 108), (36 * B, ty - 120)], False), line(mix(sk, INK, .35), 4)) for i in range(1)]
    top = sp.get("top", "bare")
    if top == "kavach":
        k = smooth([(-64 * B, ty - 30), (-84 * B, ty - 140), (-70 * B, sh + 2), (70 * B, sh + 2), (84 * B, ty - 140), (64 * B, ty - 30)]); shape(c, k, mix(eg, (120, 120, 140), .35), 6)
        c.save(); c.clipPath(k, True); [c.drawPath(smooth([(-90 * B, ty - 50 - i * 30), (0, ty - 40 - i * 30), (90 * B, ty - 50 - i * 30)], False), line(mix(eg, INK, .4), 5)) for i in range(5)]; c.restore()
        shape(c, oval(0, ty - 150, 24), eg, 5); c.drawCircle(0, ty - 150, 9, fill(p["jewel"]))
    elif top in ("robe", "bark"):
        rc = (150, 110, 70) if top == "bark" else cl
        for d in (-1, 1): shape(c, smooth([(d * 6, ty), (d * 62 * B, ty - 4), (d * 88 * B, ty - 140), (d * 90 * B, sh + 6), (d * 60 * B, nk + 4), (d * 24, nk + 8), (d * 10, ty - 120)]), rc)
        c.drawPath(smooth([(-24, nk + 8), (-6, ty - 110), (-4, ty)], False), line(eg, 8)); c.drawPath(smooth([(24, nk + 8), (6, ty - 110), (4, ty)], False), line(eg, 8))
    elif top == "blouse":
        shape(c, smooth([(-62 * B, ty - 40), (-88 * B, ty - 150), (-70 * B, sh + 4), (70 * B, sh + 4), (88 * B, ty - 150), (62 * B, ty - 40)]), cl)
        c.drawPath(smooth([(-70 * B, sh + 6), (10, ty - 110), (66 * B, ty - 10)], False), line(INK, 40)); c.drawPath(smooth([(-70 * B, sh + 6), (10, ty - 110), (66 * B, ty - 10)], False), line(mix(cl, (255, 255, 255), .12), 30)); c.drawPath(smooth([(-66 * B, sh + 22), (14, ty - 96), (66 * B, ty + 4)], False), line(eg, 7))
    if p.get("sash", True) and top in ("bare", "uttariya"):
        c.drawPath(smooth([(-62 * B, sh + 2), (-6, ty - 100), (56 * B, ty - 10)], False), line(INK, 26)); c.drawPath(smooth([(-62 * B, sh + 2), (-6, ty - 100), (56 * B, ty - 10)], False), line(eg, 16))
    if top == "uttariya":
        for w, r in ((38, INK), (28, cl)): c.drawPath(smooth([(-96 * B, sh + 40), (-60 * B, sh - 2), (0, sh + 26), (60 * B, sh - 2), (96 * B, sh + 40)], False), line(r, w))
        c.drawPath(smooth([(-96 * B, sh + 40), (-60 * B, sh + 2), (0, sh + 30), (60 * B, sh + 2), (96 * B, sh + 40)], False), line(eg, 5))
    for i, (rgb, w) in enumerate(p.get("necklace", ((eg, 9), ((250, 240, 220), 7)))):
        q = smooth([(-44, nk + 10), (0, nk + 64 + i * 22), (44, nk + 10)], False); c.drawPath(q, line(INK, w + 6)); c.drawPath(q, line(rgb, w))
    # arms
    for side in (-1, 1):
        S = (side * 84 * B, sh + 12); e, h = _arm(arms, side, sit)
        if arms == "talk" or (isinstance(arms, tuple) and "talk" in arms[:2]): h = (h[0], h[1] + sin(T * 3) * 8)
        E, Hh = (S[0] + e[0] * B, S[1] + e[1]), (S[0] + h[0] * B, S[1] + h[1] + breath)
        shape(c, limb2(S, E, Hh, (32 * B, 25 * B, 19 * B)), sk); shape(c, oval(Hh[0], Hh[1], 24 * B, 26 * B), sk, 5)
        for a, b_, u, w in ((S, E, .42, 27), (E, Hh, .8, 21)):   # gold armband and bracelet: short bands across the arm
            m = P(a, b_, u); dx, dy = b_[0] - a[0], b_[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w * B, dx / L * w * B
            c.drawLine(m[0] - nx, m[1] - ny, m[0] + nx, m[1] + ny, line(INK, 13)); c.drawLine(m[0] - nx, m[1] - ny, m[0] + nx, m[1] + ny, line(fa.GOLD, 8))
    # neck and head
    shape(c, poly([(-24, nk + 10), (24, nk + 10), (26, nk - 34), (-26, nk - 34)]), far, 5)
    c.save(); c.translate(0, nk - 6); c.scale(p["hs"], p["hs"]); c.rotate(sin(T * 1.1) * 1.5); p["front_head"](c, T, talk, mood, p); c.restore()
    c.restore()
