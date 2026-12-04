"""Ramayan bhaag 12 (Uttar kaand, sarg 10): the penance of the three brothers and Brahma's boons. Kumbhakarna stands among
five fires in summer and in water in winter; Vibhishan stands on one leg for 5000 years, then with raised arms facing the
sun (flowers rain); Ravan fasts 10000 years and offers one head to Agni every 1000 years. Before the tenth, Brahma comes
with the gods. Ravan asks for immortality, is refused, then asks not to be slain by gods, demons, nagas, yakshas,
rakshasas (men he calls straws). Brahma grants it, gives back the heads and the power to take any form. Vibhishan asks
to stay firm in dharma; Brahma gives him immortality too. The gods fear Kumbhakarna; Sarasvati enters his speech and he
asks for sleep for countless years; afterwards he regrets it.
Script: scripts/012.md. New design in cast/ramayan.json: Saraswati. 60 fps.
    python engine/bhaag012.py preview   -> out/preview_bhaag012.jpg
    python engine/bhaag012.py           -> out/sample_bhaag012.mp4
Family-safe: the offered heads are never shown cut; a head simply turns into a ball of light that flies into the fire.
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, tree
import factory as fa
from bhaag001 import petals, shadow_of, bolt
from bhaag002 import rings
from bhaag003 import lotus_seat, sparkle, city, pushpak
from bhaag004 import cloud_seat
from bhaag005 import quake, fire
from bhaag006 import wgrad, cloudbank, floater
from bhaag009 import wind
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone named from the design file (Saraswati is new there); gods one-time
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
DEV = [fa.auto("sainik", k, CASTF, f"Dev {k}") for k in (2, 6, 9)]
for sp in CASTF + DEV: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
for n in range(1, 10): rig.CAST[f"ravan{n}"] = fa.make(dict(BY["Ravan"], name=f"Ravan{n}", heads=n))   # same design, fewer heads shown
rig.CAST["ravan10"] = rig.CAST["ravan"]
DEVS = tuple(s["name"].lower().replace(" ", "") for s in DEV)

# ---------------- places, painted once
def p_yagya(c):
    """Gokarna by night: a high rocky ledge over the sea, stars, a big fire pit in the middle."""
    r = random.Random(1201); wgrad(c, [(0, (8, 6, 26)), (.5, (40, 20, 60)), (.75, (110, 40, 50)), (1, (24, 10, 18))], -240, H + 240); stars(c, r, 110, 900)
    c.drawCircle(860, 300, 60, fill((240, 236, 220))); glow(c, 860, 300, 200, (220, 220, 255), .3)
    mountains(c, r, 1120, 240, (40, 26, 56), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1080, W + 240, 1250), fill((30, 34, 70)))
    for i in range(10): y = 1090 + i * 16; x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(150, 400), y, line((140, 150, 210), 3, .35))
    shape(c, smooth([(-240, 1260), (100, 1200), (540, 1180), (980, 1200), (1320, 1260), (1320, H + 240), (-240, H + 240)]), (60, 40, 50), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1420, W + 240, H + 240), fill((44, 30, 38)))
def p_grishm(c):
    """Burning summer: white-hot sky, a huge sun, cracked earth."""
    r = random.Random(1211); wgrad(c, [(0, (250, 150, 60)), (.5, (255, 220, 140)), (1, (180, 110, 60))], -240, H + 240)
    glow(c, 540, 330, 420, (255, 250, 200), .9); c.drawCircle(540, 330, 110, fill((255, 250, 220)))
    mountains(c, r, 1150, 180, (200, 120, 80), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1150, W + 240, H + 240), fill((200, 140, 80)))
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1180, 1900); c.drawPath(poly([(x, y), (x + 30, y + 10), (x + 50, y - 6), (x + 80, y + 4)], False), line((150, 90, 50), 4, .7))
def p_hima(c):
    """Cold winter: pale blue sky, snow peaks, an icy lake."""
    r = random.Random(1221); wgrad(c, [(0, (120, 150, 200)), (.6, (210, 226, 245)), (1, (150, 180, 210))], -240, H + 240)
    mountains(c, r, 1100, 320, (150, 170, 210), (250, 252, 255))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1100, W + 240, H + 240), fill((90, 140, 190)))
    for i in range(16): y = 1120 + i * 40; x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(150, 400), y, line((220, 240, 255), 4, .5))
def p_surya(c):
    """Vibhishan's dawn: a calm green hill, a rising golden sun, clear sky."""
    r = random.Random(1231); wgrad(c, [(0, (90, 140, 230)), (.55, (255, 210, 160)), (1, (120, 170, 100))], -240, H + 240)
    glow(c, 760, 760, 420, (255, 230, 150), .8); c.drawCircle(760, 760, 120, fill((255, 210, 90)))
    cloudbank(c, r, 6, 250, 450, (255, 255, 255), .6)
    mountains(c, r, 1180, 200, (110, 150, 120), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1260, W + 240, H + 240), fill((110, 170, 90)))
    tree(c, 40, 1430, 760, r, (60, 140, 70))
def p_swarna(c):
    """The ledge flooded with Brahma's golden light: gold sky, rays, the dark sea turned bright."""
    r = random.Random(1241); wgrad(c, [(0, (120, 60, 140)), (.35, (255, 190, 110)), (.65, (255, 236, 180)), (1, (120, 80, 70))], -240, H + 240)
    glow(c, 540, 400, 700, (255, 250, 220), .8)
    for i in range(18): a = i * pi / 9; c.drawPath(poly([(540, 400), (540 + cos(a) * 1600, 400 + sin(a) * 1600), (540 + cos(a + .06) * 1600, 400 + sin(a + .06) * 1600)]), fill((255, 250, 220), .18))
    cloudbank(c, r, 10, 150, 600, (255, 246, 230), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1080, W + 240, 1250), fill((200, 170, 160)))
    shape(c, smooth([(-240, 1260), (100, 1200), (540, 1180), (980, 1200), (1320, 1260), (1320, H + 240), (-240, H + 240)]), (130, 90, 80), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1420, W + 240, H + 240), fill((110, 76, 70)))
def p_bhay(c):
    """The gods' sky in fear: dark blue-grey storm clouds, a cold light."""
    r = random.Random(1251); wgrad(c, [(0, (20, 24, 60)), (.5, (70, 80, 130)), (1, (30, 30, 50))], -240, H + 240); stars(c, r, 40, 500)
    cloudbank(c, r, 14, 300, 900, (90, 100, 150), .7)
    cloudbank(c, r, 10, 1300, 1800, (60, 60, 100), .8, 1.2, 1.8)
def p_vani(c):
    """Sarasvati's sky: white and pale blue clouds, a lotus pond of light below."""
    r = random.Random(1261); wgrad(c, [(0, (150, 190, 250)), (.6, (240, 246, 255)), (1, (170, 210, 240))], -240, H + 240)
    glow(c, 540, 600, 600, (255, 255, 255), .8); cloudbank(c, r, 12, 200, 900, (255, 255, 255), .8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((130, 170, 210)))
    for _ in range(12):
        x, y = r.uniform(-200, W + 200), r.uniform(1340, 1900); shape(c, oval(x, y, 60, 18), (90, 160, 110), 4)
        for k in range(5): a = pi + (k + .5) * pi / 5; c.drawPath(smooth([(x, y), (x + cos(a) * 30 - 10, y + sin(a) * 30), (x + cos(a) * 40, y + sin(a) * 40 - 10), (x + cos(a) * 30 + 10, y + sin(a) * 30)]), fill((255, 200, 220)))
def p_raat(c):
    """Night after the boons: deep violet sky, a dim moon, the ledge with the dead fire pit."""
    r = random.Random(1271); wgrad(c, [(0, (10, 10, 30)), (.6, (50, 40, 90)), (1, (20, 16, 30))], -240, H + 240); stars(c, r, 120, 1000)
    glow(c, 260, 300, 240, (200, 210, 255), .4); c.drawCircle(260, 300, 70, fill((230, 230, 245)))
    mountains(c, r, 1160, 220, (36, 30, 60), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1260, W + 240, H + 240), fill((40, 34, 50)))
def p_lanka12(c):
    """Teaser: golden Lanka on Trikut at dusk, seen from across the sea."""
    r = random.Random(1281); wgrad(c, [(0, (40, 20, 70)), (.5, (230, 120, 90)), (.7, (255, 190, 120)), (1, (40, 40, 80))], -240, H + 240)
    glow(c, 540, 720, 600, (255, 210, 120), .6)
    shape(c, poly([(-200, 1180), (120, 960), (250, 780), (330, 860), (420, 760), (540, 640), (660, 760), (750, 850), (830, 780), (960, 960), (1280, 1180)]), (90, 70, 90), 6)
    city(c, r, 540, 460, 300)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1170, W + 240, H + 240), fill((40, 60, 110)))
    for y in range(1190, 1500, 22): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(200, 500), y, line((255, 200, 140), 4, .4))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1440, W + 240, H + 240), fill((50, 36, 46)))

# ---------------- things
def orb(c, x, y, k=1., a=1.):
    """An offered head as pure light: a glowing ball, no face."""
    glow(c, x, y, 90 * k, (255, 170, 80), .8 * a); c.drawCircle(x, y, 26 * k, fill((255, 236, 180), a)); c.drawCircle(x, y, 26 * k, line((255, 140, 60), 4, a))
def kund(c, x, y, k, T, big=1.):
    """The big fire pit of the penance."""
    fire(c, x, y, k * big, T); glow(c, x, y - 200 * k * big, 360 * k * big, (255, 120, 40), .4)
def orbit(c, cx, cy, n, T, R=220):
    """n light-balls (the heads already offered) circling over the fire."""
    for i in range(n):
        a = T * .9 + i * 2 * pi / max(n, 1); orb(c, cx + cos(a) * R, cy + sin(a) * R * .35, .8 + .15 * sin(T * 3 + i))
def straws(c, T, n=26, seed=5, a=1.):
    """Dry straws blown away by the wind: 'men are straws to me'."""
    r = random.Random(seed)
    for i in range(n):
        x0, y0, v = r.uniform(-200, W), r.uniform(700, 1400), r.uniform(300, 600); x = (x0 + T * v) % (W + 400) - 200; y = y0 + 40 * sin(T * 2 + i)
        ang = T * 3 + i; dx, dy = cos(ang) * 40, sin(ang) * 40; c.drawLine(x - dx, y - dy, x + dx, y + dy, line((230, 200, 110), 6, a))
def kinds(c, cx, cy, T, a=1.):
    """Ring of beings who can no longer slay him: small silhouettes (god, naga, yaksha, danava) behind a gold shield ring."""
    for i in range(6):
        g = i * pi / 3 + T * .4; x, y = cx + cos(g) * 400, cy + sin(g) * 260
        c.save(); c.translate(x, y); col_ = (60, 40, 90)
        if i % 3 == 0: c.drawCircle(0, -40, 24, fill(col_, a)); c.drawPath(poly([(-30, 40), (-20, -14), (20, -14), (30, 40)]), fill(col_, a)); c.drawPath(poly([(-16, -60), (0, -90), (16, -60)]), fill((250, 200, 70), a))
        elif i % 3 == 1: c.drawPath(smooth([(-50, 30), (-30, 0), (0, 20), (30, -10), (40, -50), (20, -60)], False), line(col_, 18, a)); c.drawCircle(22, -62, 18, fill(col_, a))
        else: c.drawCircle(0, -40, 26, fill(col_, a)); c.drawPath(poly([(-40, 40), (-30, -14), (30, -14), (40, 40)]), fill(col_, a)); c.drawPath(poly([(-26, -60), (-34, -86), (-10, -64)]), fill(col_, a)); c.drawPath(poly([(26, -60), (34, -86), (10, -64)]), fill(col_, a))
        c.restore()
    c.drawCircle(cx, cy, 300, line((255, 210, 90), 10, .7 * a)); glow(c, cx, cy, 330, (255, 210, 90), .2 * a)
def zz(c, x, y, T, a=1.):
    """Sleep marks drifting up (beside the head, never on the face)."""
    for i in range(3):
        u = (T * .5 + i / 3) % 1; px, py, k = x + 60 * u + 20 * sin(T * 2 + i), y - 220 * u, 20 + 26 * u
        c.drawPath(poly([(px - k, py - k), (px + k, py - k), (px - k, py + k), (px + k, py + k)], False), line((230, 230, 255), 7, a * (1 - u)))
def ribbon(c, x0, y0, x1, y1, T, a=1.):
    """Sarasvati's stream of speech: a flowing ribbon of light with notes."""
    pts = [(x0 + (x1 - x0) * k / 12 + 40 * sin(T * 3 + k), y0 + (y1 - y0) * k / 12 + 30 * cos(T * 2.5 + k)) for k in range(13)]
    p = smooth(pts, False); c.drawPath(p, line((200, 220, 255), 30, .35 * a)); c.drawPath(p, line((255, 255, 255), 8, .9 * a))
    for k in range(0, 13, 3): glow(c, pts[k][0], pts[k][1], 40, (255, 255, 255), .6 * a)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    hits = [.2, 1.5]; sx, sy = punchcam(t, [(h, 1.0) for h in hits]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .14 * u, 540, 1020 - 40 * u); bg(c, "yagya", p_yagya, 0, 20 * u)
    kund(c, 450, 1320, 1.25, T, 1. + .2 * ss((t - 1.5) / .4))
    orbit(c, 470, 820, 9, T, 250)
    stand(c, "ravan1", "hero", 760, T, .86, -1, GY + 10, weapon=False, mood="angry", a1u=118 + 6 * sin(T * 3), a1f=104, a2u=104 + 6 * sin(T * 3 + 1), a2f=92, f1y=0)
    for i, h in enumerate(hits): c.drawPaint(fill((255, 200, 140), .35 * max(0., 1 - abs(t - h) / .12)))
    embers(c, T, 50, (255, 160, 70)); vig(c)
def s_kumbh(c, t, D, tk, T):
    h = D * .63
    if t < h:
        u = ss(t / h); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "grishm", p_grishm, 30 * u)
        for i, (x, y) in enumerate(((170, 1440), (910, 1440), (300, 1260), (780, 1260))): fire(c, x, y, .85, T + i)   # four fires + the sun = five
        stand(c, "kumbhkaran", "stand", 540, T, .82, 1, GY + 20, weapon=False, a1u=20, a1f=40, a2u=20, a2f=40)
        for i in range(6): y = 1300 - ((T * 140 + i * 70) % 400); c.drawLine(380 + i * 60, y, 390 + i * 60, y - 40, line((255, 250, 220), 4, .4))
        embers(c, T, 30, (255, 200, 80))
    else:
        u = ss((t - h) / h); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "hima", p_hima, -30 * u)
        stand(c, "kumbhkaran", "stand", 540, T, .82, 1, GY + 20, weapon=False, a1u=20, a1f=40, a2u=20, a2f=40)
        c.drawRect(skia.Rect.MakeLTRB(-240, 1180 + 6 * sin(T * 2), W + 240, H + 240), fill((80, 130, 190), .85))
        for i in range(8): x = (i * 160 + T * 50) % 1300 - 100; c.drawLine(x, 1200 + (i % 3) * 30, x + 80, 1200 + (i % 3) * 30, line((230, 245, 255), 4, .7))
        r = random.Random(4)
        for i in range(40): x, v = r.uniform(0, W), r.uniform(80, 160); c.drawCircle(x + 20 * sin(T + i), (r.uniform(0, H) + T * v) % H, r.uniform(3, 7), fill((255, 255, 255), .8))
    c.drawPaint(fill((255, 255, 255), .7 * max(0., 1 - abs(t - h) / .12))); vig(c)
def s_vibh(c, t, D, tk, T):
    h = D * .45; u = ss(t / D); cam(c, 1.04 + .08 * u, 540, 1020); bg(c, "surya", p_surya, -30 * u)
    aura(c, 480, 1050, T, 360, (255, 230, 160))
    k = ss((t - h) / .6)
    stand(c, "vibhishan", "namaste", 480, T, .9, 1, GY + 10, weapon=False, head=8 - 30 * k, f2x=-20, f2y=110,
          a1u=42 + 128 * k, a1f=140 + 40 * k, a2u=38 + 122 * k, a2f=138 + 36 * k)
    if t > h * .6: petals(c, T, int(40 * ss((t - h * .6) / 1.)), 37)
    sparkle(c, T, 8, 41, 300, 800, 500, 900); vig(c)
def s_ravan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 540, 1020); bg(c, "yagya", p_yagya, 20 * u)
    day = .5 + .5 * sin(T * 7); c.drawPaint(fill((255, 200, 120), .18 * day))                         # days and nights rush by
    n = 10 - min(8, int(8 * t / (D * .9)))                                                             # 10 -> 2 heads
    kund(c, 520, 1300, .85, T)
    orbit(c, 520, 820, 10 - n, T, 240)
    ph = (8 * t / (D * .9)) % 1                                                                        # the newest head flies as light to the fire
    if n < 10 and ph < .6:
        q = ph / .6; x0, y0 = 800 + 170, GY - 700 * .86; x1, y1 = 520, 1120
        orb(c, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 160 * sin(pi * q), 1.0, 1 - .4 * q)
    stand(c, f"ravan{n}", "namaste", 800, T, .86, -1, GY + 10, weapon=False, mood="n", head=6)
    embers(c, T, 40, (255, 160, 70)); vig(c)
def s_brahma(c, t, D, tk, T):
    v = ss(t / 1.0); u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "swarna", p_swarna, -20 * u)
    c.drawPaint(fill((255, 250, 230), .8 * max(0., 1 - t / .35)))
    yb = 1000 - 140 * (1 - v) + 10 * sin(T * 1.5)
    for i, (who, x, y) in enumerate(((DEVS[0], 150, 560), (DEVS[1], 930, 520))): floater(c, who, x, y, T, .42, 1 if x < 540 else -1)
    aura(c, 700, yb - 300, T, 420, (255, 240, 190))
    stand(c, "brahma", "talk", 700, T, .78, -1, yb, talk=tk.get("B", 0), weapon=True, a1u=62 + 10 * sin(T * 2), a1f=130, shadow=False); lotus_seat(c, 700, yb + 10, .8, T)
    stand(c, "ravan1", "kneel", 280, T, .82, 1, GY + 10, weapon=False, head=-10, a1u=42, a1f=140, a2u=38, a2f=138)
    fire(c, 470, 1420, .35, T); petals(c, T, 24, 43); vig(c)
def s_amar(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.1 + .06 * u, 540, 1020); bg(c, "swarna", p_swarna, 40, -10)
    h = D * .45
    stand(c, "ravan1", "talk" if t < h else "stand", 300, T, .86, 1, GY + 10, talk=0, weapon=False, head=-8, a1u=100, a1f=120)
    aura(c, 760, 760, T, 380, (255, 240, 190))
    k = ss((t - h) / .4)
    stand(c, "brahma", "stand", 760, T, .8, -1, 1060, weapon=True, a1u=40 + 30 * k, a1f=80 + 60 * k, shadow=False); lotus_seat(c, 760, 1070, .8, T)
    if t > h: rings(c, 760, 700, t - h, (255, 250, 220), 3, 500, 300, 6)
    sparkle(c, T, 10, 47, 500, 1000, 400, 900); vig(c)
def s_maang(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, 1.1)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 960); bg(c, "swarna", p_swarna, -40 * u, -20)
    c.drawPaint(fill((80, 20, 30), .35 * ss(t / 1.)))
    kinds(c, 540, 860, T, ss(t / .8) * (1 - .4 * ss((t - D * .55) / .5)))
    stand(c, "ravan1", "talk" if t < D * .55 else "roar", 540, T, .9, 1, GY + 10, talk=tk.get("RV", 0), weapon=False, mood="angry")
    if t > D * .55: straws(c, T, 30, 5, ss((t - D * .55) / .4)); wind(c, T, 14, 3, .4, 1)
    embers(c, T, 30, (255, 140, 60)); vig(c)
def s_var(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .08 * u, 540, 1000); bg(c, "swarna", p_swarna, 20 * u, -20)
    aura(c, 540, 900, T, 420 + 60 * sin(T * 3), (255, 220, 150))
    g = t / (D * .5); n = 1 + min(9, int(9 * g)); fl = (9 * g) % 1
    if n < 10: c.drawPaint(fill((255, 250, 220), .25 * max(0., 1 - fl / .3)))
    stand(c, "brahma", "stand", 900, T, .56, -1, 920, weapon=True, a1u=66, a1f=140, shadow=False); lotus_seat(c, 900, 930, .56, T)
    r = t - D * .62
    if r < 0:
        stand(c, f"ravan{n}", "hero", 500, T, .9, 1, GY + 10, weapon=False, mood="n")
    else:                                                                                              # the power to take any form
        k = int(r / .45) % 3; w = [("ravan", .9), ("kumbhkaran", .66), ("ravan", .55)][k]
        shadow_of(c, lambda: stand(c, w[0], "hero", 500, T, w[1], 1, GY + 10, weapon=False, shadow=False), a=.9, rim=(255, 200, 90))
        sparkle(c, T, 16, 53, 250, 750, 600, 1300)
    if t > D * .5: rings(c, 500, 900, t - D * .5, (255, 220, 140), 3, 600, 400, 8)
    vig(c)
def s_vibh2(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 540, 1020); bg(c, "surya", p_surya, 40, -10)
    aura(c, 760, 800, T, 380, (255, 240, 190))
    stand(c, "brahma", "stand", 780, T, .8, -1, 1080, weapon=True, a1u=50, a1f=100, shadow=False); lotus_seat(c, 780, 1090, .8, T)
    stand(c, "vibhishan", "namaste", 300, T, .9, 1, GY + 10, talk=tk.get("VB", 0), weapon=False, head=6)
    sparkle(c, T, 8, 59, 150, 500, 700, 1000); vig(c)
def s_amarta(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 480, 1000); bg(c, "surya", p_surya, -20 * u, -10)
    k = ss((t - .3) / .6)
    stand(c, "brahma", "stand", 800, T, .8, -1, 1080, weapon=True, a1u=40 + 28 * k, a1f=80 + 60 * k, shadow=False); lotus_seat(c, 800, 1090, .8, T)
    aura(c, 360, 1000, T, 300 + 160 * k, (255, 236, 170))
    stand(c, "vibhishan", "namaste", 360, T, .9, 1, GY + 10, weapon=False, head=14)
    if t > .4: rings(c, 360, 1000, t - .4, (255, 240, 180), 3, 500, 260, 7)
    petals(c, T, int(50 * k), 61); vig(c)
def s_devta(c, t, D, tk, T):
    qx, qy = quake(t, 8 * abs(sin(t * 2))); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "bhay", p_bhay, 30 * u)
    c.save(); c.translate(0, 60 * (1 - ss(t / 1.))); shadow_of(c, lambda: stand(c, "kumbhkaran", "roar", 540, T, .95, 1, GY + 20, weapon=False, shadow=False), a=.95, rim=(255, 90, 60)); c.restore()
    for i, (who, x, y) in enumerate(((DEVS[0], 170, 900), (DEVS[1], 910, 860), (DEVS[2], 760, 640))):
        floater(c, who, x + 10 * sin(T * 9 + i), y, T, .46, 1 if x < 540 else -1, n="stagger", mood="sad")
    floater(c, "brahma", 330, 660, T, .46, 1, n="stand", a1u=40, a1f=80)
    vig(c)
def s_saras(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "vani", p_vani, -20 * u)
    v = ss(t / 1.2); ys = 700 - 200 * (1 - v)
    glow(c, 300, ys - 260, 360, (255, 255, 255), .8)
    stand(c, "saraswati", "namaste", 300, T, .66, 1, ys, weapon=True, shadow=False, a2u=60, a2f=120); lotus_seat(c, 300, ys + 10, .62, T)
    a = ss((t - D * .35) / .8)
    if a > 0: ribbon(c, 380, ys - 300, 660, 1200, T, a)
    aura(c, 760, 1050, T, 300 + 80 * a, (220, 230, 255))
    stand(c, "kumbhkaran", "stand", 760, T, .62, -1, GY + 10, weapon=False, head=-10)
    if a > .5: rings(c, 760, 1050, t - D * .35, (230, 240, 255), 3, 400, 260, 6)
    sparkle(c, T, 14, 67, 100, 1000, 300, 1100); vig(c)
def s_neend(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .08 * u, 520, 1020); bg(c, "swarna", p_swarna, 60, -10)
    aura(c, 860, 760, T, 300, (255, 240, 190))
    stand(c, "brahma", "stand", 880, T, .6, -1, 1020, weapon=True, a1u=50, a1f=100, shadow=False); lotus_seat(c, 880, 1030, .6, T)
    for i in range(10): a = T * 1.2 + i * 2 * pi / 10; c.drawCircle(420 + cos(a) * 280, 1000 + sin(a) * 200, 8, fill((240, 245, 255), .8))
    stand(c, "kumbhkaran", "talk", 420, T, .78, 1, GY + 10, talk=tk.get("KB", 0), weapon=False, a1u=60 + 20 * sin(T * 2), a1f=110)
    if t > D * .5: zz(c, 640, 640, T, ss((t - D * .5) / .5))
    vig(c)
def s_pachta(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.1 + .06 * u, 540, 1020); bg(c, "raat", p_raat, -30 * u)
    q = ss(t / 1.5); x, y = 760 + 200 * q, 640 - 500 * q                                            # Sarasvati's light leaves, far above him
    glow(c, x, y, 140, (230, 240, 255), .8 * (1 - q * .6)); c.drawCircle(x, y, 20, fill((255, 255, 255), 1 - q * .6))
    stand(c, "kumbhkaran", "stagger" if t < D * .4 else "talk", 480, T, .8, 1, GY + 10, talk=tk.get("KB", 0), weapon=False, mood="sad", head=14, a1u=130, a1f=170)
    c.drawPaint(fill((10, 10, 30), .25 * u)); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 960); bg(c, "lanka12", p_lanka12, 0, 20 - 40 * u)
    px = 1300 - 480 * ss(t / 2.2); pushpak(c, px, 300, .26, T); sparkle(c, T, 10, 71, px - 150, px + 150, 150, 360)
    g = ss(t / 1.2); c.save(); c.translate(0, 120 * (1 - g))
    shadow_of(c, lambda: stand(c, "ravan", "point", 260, T, .8, 1, GY + 40, weapon=False, shadow=False, a1u=120, a1f=140), a=.95, rim=(255, 160, 80)); c.restore()
    embers(c, T, 30, (255, 190, 90)); vig(c); c.drawPaint(fill((6, 4, 20), .4 * ss((t - 3.2) / .5)))

N, BR, RV, VB, KB = (S, "+2%", "+0Hz"), (M, "-12%", "-12Hz"), (M, "+2%", "-22Hz"), (M, "-2%", "+8Hz"), (M, "-12%", "-30Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "नौ सिर अग्नि को चढ़ चुके थे, और रावण दसवाँ भी देने को तैयार था!", "*Nau sir* agni ko chadh chuke the, aur Ravan *dasvaan* bhi dene ko taiyaar tha!", pad=.3),
 L("kumbh", "N", N, "गोकर्ण में कुम्भकर्ण गर्मी में पाँच अग्नियों के बीच, और सर्दी में पानी में खड़ा रहा।", "Gokarna mein *Kumbhakarna* garmi mein *paanch agni* ke beech, aur sardi mein paani mein khada raha.", pad=.3),
 L("vibh", "N", N, "विभीषण पाँच हज़ार साल एक पैर पर खड़े रहे, फिर सूरज की ओर हाथ उठाए, तो फूल बरसे।", "*Vibhishan* paanch hazaar saal *ek pair* par khade rahe, phir suraj ki or haath uthaaye, to phool barse.", pad=.3),
 L("ravan", "N", N, "रावण दस हज़ार साल भूखा रहा, और हर हज़ार साल पर एक सिर अग्नि को अर्पण करता गया।", "Ravan *das hazaar* saal bhookha raha, aur har hazaar saal par ek *sir* agni ko arpan karta gaya.", pad=.3),
 L("brahma", "B", BR, "दशग्रीव, मैं तुमसे प्रसन्न हूँ! बोलो, आज कौन सा वर दूँ?", "Dashagreev, main tumse *prasann* hoon! Bolo, aaj kaun sa *var* doon?", pad=.3),
 L("amar", "N", N, "रावण ने अमरता माँगी, पर ब्रह्मा जी बोले: अमरता संभव नहीं, कुछ और माँगो!", "Ravan ne *amarta* maangi, par Brahma ji bole: amarta *sambhav nahi*, kuch aur maango!", pad=.3),
 L("maang", "RV", RV, "तो देव, दानव, यक्ष, नाग, राक्षस, कोई मुझे न मार सके! मनुष्य तो मेरे लिए तिनके हैं!", "To dev, danav, yaksh, naag, rakshas, koi mujhe *na maar* sake! *Manushya* to mere liye tinke hain!", pad=.3),
 L("var", "N", N, "ब्रह्मा जी ने वर दिया, नौ सिर लौटा दिए, और मनचाहा रूप लेने की शक्ति भी!", "Brahma ji ne var diya, *nau sir* lauta diye, aur *manchaha roop* lene ki shakti bhi!", pad=.3),
 L("vibh2", "VB", VB, "भगवन, बड़े से बड़े संकट में भी मेरा मन धर्म पर ही टिका रहे।", "Bhagwan, bade se bade *sankat* mein bhi mera man *dharm* par hi tika rahe.", pad=.3),
 L("amarta", "N", N, "ब्रह्मा जी प्रसन्न हुए, और विभीषण को अमरता का वरदान भी दे दिया!", "Brahma ji prasann hue, aur Vibhishan ko *amarta* ka vardaan bhi de diya!", pad=.3),
 L("devta", "N", N, "पर कुम्भकर्ण की बारी पर देवता डर गए: वर पाकर तो यह तीनों लोक खा जाएगा!", "Par *Kumbhakarna* ki baari par devta dar gaye: var paakar to yeh *teeno lok* kha jaayega!", pad=.3),
 L("saras", "N", N, "तब ब्रह्मा जी के कहने पर देवी सरस्वती, कुम्भकर्ण की वाणी में समा गईं।", "Tab Brahma ji ke kehne par devi *Saraswati*, Kumbhakarna ki *vaani* mein sama gayin.", pad=.3),
 L("neend", "KB", KB, "मुझे अनगिनत वर्षों तक सोने का वर दीजिए!", "Mujhe *anginat* varshon tak *sone* ka var dijiye!", pad=.3),
 L("pachta", "KB", KB, "यह मेरे मुँह से कैसे निकल गया? देवताओं ने मुझे भरमा दिया!", "Yeh mere munh se *kaise* nikal gaya? Devtaon ne mujhe *bharma* diya!", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण ने कुबेर से लंका कैसे ली?", "Agle bhaag mein: Ravan ne *Kuber* se *Lanka* kaise li?", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, kumbh=1, vibh=0, ravan=2, brahma=2, amar=1, maang=3, var=2, vibh2=0, amarta=1, devta=3, saras=1, neend=1, pachta=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .3), (82, .2), (110, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .23 * q + f))
    sc = [220, 247, 262, 330, 349, 440, 494]; r = random.Random(31)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 380 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            for h in (.2, 1.5): au.add(f, s + h, boom(1.2), .7)
            for i in range(int(D / .5)): wh(s + i * .5, .1, .5)
        if n == "kumbh": au.add(f, s + D * .63, au.sweep(800, 300, .8, 2), .2)
        if n == "vibh": au.add(f, s + D * .45, au.bell(880, 1.5), .15)
        if n == "ravan":
            for i in range(8): au.add(f, s + (i + .1) * D * .9 / 8, au.sweep(300, 900, .5, 2), .12)
        if n == "brahma": au.add(f, s + .05, au.sweep(300, 1200, 1.6, 3), .3); au.add(f, s + .3, au.bell(660, 2.5), .3)
        if n == "amar": au.add(f, s + D * .45, au.bell(440, 1.5), .2)
        if n == "maang": au.add(f, s + D * .55, boom(1.3), .8)
        if n == "var":
            for i in range(9): au.add(f, s + i * D * .5 / 9, au.bell(660 + 40 * i, .5), .1)
            au.add(f, s + D * .62, au.sweep(400, 1400, 1.0, 3), .2)
        if n == "amarta":
            for i in range(3): au.add(f, s + .4 + i * .4, au.bell(1320, 1.0), .14)
        if n == "devta": au.add(f, s + .1, boom(1.4), .7)
        if n == "saras":
            for i in range(5): au.add(f, s + D * .35 + i * .3, au.bell(990 + 110 * i, .8), .1)
        if n == "neend": au.add(f, s + D * .5, au.sweep(500, 200, 1.2, 2), .15)
        if n == "end": au.add(f, s + .2, boom(1.4), .6); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag012", LINES, SH, ("RAMAYAN  |  BHAAG 12", "TAPASYA AUR VARDAAN"), mus, fx)
