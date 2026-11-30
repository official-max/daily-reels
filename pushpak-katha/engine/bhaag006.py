"""Ramayan bhaag 6 (Uttar kaand, sarg 6, first half): the gods, driven out of heaven by Sukesh's three sons, go to
Mahadev; he will not slay them and sends the gods to Vishnu; Vishnu promises to destroy the rakshasas; the gods go home.
Script: scripts/006.md. Characters from cast/ramayan.json via the factory (new: Vishnu). 60 fps.
    python engine/bhaag006.py preview   -> out/preview_bhaag006.jpg
    python engine/bhaag006.py           -> out/sample_bhaag006.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, sky, stars, ground, clouds, thump, boom, GY, tree, seated
import factory as fa
from bhaag001 import petals, shadow_of, pillar, arch, lamp, bolt
from bhaag003 import lotus_seat, sparkle, city, orb
from bhaag004 import cloud_seat
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Shiva, Vishnu, Malyavan, Sumali, Mali from the design file; gods and rishis one-time
CASTF = fa.load()
DEV = [fa.auto("sainik", k, CASTF, f"Dev {k}") for k in (2, 6, 9, 12)]
RISHI = [fa.auto("rishi", k, CASTF, f"Rishi {k}") for k in (4, 7)]
for sp in CASTF + DEV + RISHI: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
BRO = ("malyavan", "sumali", "mali")
GODS = ("dev2", "dev6", "rishi4", "dev9", "rishi7", "dev12")

# ---------------- places, painted once
def wgrad(c, stops, y0, y1):
    c.save(); c.translate(-240, 0); c.scale((W + 480) / W, 1); vgrad(c, stops, y0, y1); c.restore()
def cloudbank(c, r, n, y0, y1, rgb, a=.85, k0=.8, k1=1.5):
    for i in range(n): x, y, k = r.uniform(-200, W + 200), r.uniform(y0, y1), r.uniform(k0, k1); [c.drawCircle(x + q * 70 * k, y - abs(q) * 16 * k, 84 * k, fill(rgb, a)) for q in range(-2, 3)]
def p_kabza(c):
    """Heaven taken over: gold palaces under a smoky red sky, dark clouds."""
    r = random.Random(601); wgrad(c, [(0, (40, 10, 30)), (.45, (150, 40, 40)), (.75, (240, 130, 60)), (1, (90, 30, 40))], -240, H + 240)
    glow(c, 540, 900, 700, (255, 120, 50), .45)
    for x, h in ((120, 420), (300, 560), (540, 700), (780, 520), (960, 400)):
        c.drawRect(skia.Rect.MakeLTRB(x - 54, 1120 - h, x + 54, 1120), fill((210, 150, 90))); c.drawPath(smooth([(x - 64, 1124 - h), (x, 1010 - h), (x + 64, 1124 - h)]), fill((200, 130, 50)))
        for k in range(3): c.drawRect(skia.Rect.MakeXYWH(x - 14, 1150 - h + k * 120, 28, 50), fill((80, 20, 30)))
    cloudbank(c, r, 10, 200, 600, (60, 20, 40), .6)
    cloudbank(c, r, 14, 1080, 1320, (190, 110, 100), .9, 1.0, 1.6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1310, W + 240, H + 240), fill((150, 90, 90)))
    cloudbank(c, r, 10, 1500, 1900, (120, 70, 80), .9, 1.2, 1.8)
def p_shivdhaam(c):
    """Mahadev's abode: snow peaks in clear morning light, a flat rock ledge."""
    r = random.Random(611); wgrad(c, [(0, (70, 120, 200)), (.55, (170, 210, 240)), (1, (236, 244, 255))], -240, H + 240); glow(c, 760, 420, 460, (255, 255, 240), .7)
    mountains(c, r, 1000, 420, (140, 160, 200), (250, 252, 255))
    shape(c, poly([(-240, 1150), (120, 760), (300, 560), (420, 700), (560, 1150)]), (170, 186, 220), 6); c.drawPath(poly([(200, 680), (300, 560), (400, 680), (330, 660), (300, 700), (260, 660)]), fill((255, 255, 255)))
    cloudbank(c, r, 7, 1000, 1180, (255, 255, 255), .75)
    shape(c, smooth([(-240, 1330), (300, 1300), (700, 1290), (1320, 1310), (1320, H + 240), (-240, H + 240)]), (200, 210, 230), 6)
    for _ in range(26): x, y = r.uniform(-200, W + 200), r.uniform(1360, 1900); c.drawLine(x, y, x + r.uniform(40, 110), y + r.uniform(-6, 6), line((170, 180, 210), 4, .6))
def p_maarg(c):
    """The sky road between the two abodes: dawn colours, rows of clouds."""
    r = random.Random(621); wgrad(c, [(0, (60, 70, 160)), (.5, (240, 160, 190)), (1, (255, 220, 170))], -240, H + 240); stars(c, r, 30, 400)
    glow(c, 900, 700, 420, (255, 240, 200), .6)
    for row in range(4): cloudbank(c, r, 8, 500 + row * 380, 640 + row * 380, mix((255, 210, 230), (255, 255, 255), row / 3), .8, .9, 1.6)
def p_vishnudhaam(c):
    """Vishnu's abode: deep blue and gold, lotus pillars, a glowing floor like still water."""
    r = random.Random(631); wgrad(c, [(0, (10, 20, 70)), (.5, (30, 70, 160)), (1, (120, 170, 230))], -240, H + 240); stars(c, r, 90, 800)
    glow(c, 640, 760, 700, (255, 230, 150), .55)
    for x in (-60, 140, 940, 1140): pillar(c, x, 220, 1320, 40, (230, 236, 250), (250, 200, 70))
    arch(c, 540, 1300, 460, 1000, (250, 200, 70))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1310, W + 240, H + 240), fill((60, 110, 190)))
    for i in range(14): y = 1330 + i * 44; c.drawLine(-240, y, W + 240, y, line((150, 200, 255), 3, .35 + .03 * i))
    for i in range(7): x = 60 + i * 160; c.drawPath(smooth([(x - 30, 1340), (x, 1300), (x + 30, 1340)]), fill((250, 160, 200)))
def p_lankaraat(c):
    """Lanka on Trikut at night, gold walls lit by rakshas fires, the dark sea."""
    r = random.Random(641); wgrad(c, [(0, (10, 8, 30)), (.5, (60, 20, 50)), (.7, (150, 60, 50)), (1, (20, 30, 60))], -240, H + 240); stars(c, r, 80, 500)
    shape(c, poly([(-240, 1180), (100, 980), (250, 800), (340, 880), (440, 760), (540, 650), (650, 760), (740, 860), (840, 790), (980, 980), (1320, 1180)]), (60, 40, 60), 6)
    city(c, r, 540, 470, 300); glow(c, 540, 600, 420, (255, 140, 60), .4)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1170, W + 240, H + 240), fill((14, 30, 60)))
    for y in range(1190, 1500, 18): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(200, 500), y, line((255, 140, 80), 4, .35))
def p_aandhi(c):
    """End: a storm sky over the sea, lightning far away."""
    r = random.Random(651); wgrad(c, [(0, (16, 14, 40)), (.5, (60, 50, 100)), (.8, (200, 120, 80)), (1, (30, 20, 40))], -240, H + 240)
    cloudbank(c, r, 12, 100, 700, (40, 36, 70), .8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((20, 26, 50)))
    for y in range(1320, 1900, 26): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(200, 500), y, line((120, 120, 180), 4, .3))

# ---------------- things
def chakra(c, x, y, k, T, a=1.):
    """Vishnu's discus, spinning beside his raised hand (never on the body)."""
    c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, 0, 160, (255, 220, 120), .6 * a); c.rotate(T * 240)
    c.drawCircle(0, 0, 62, fill((250, 200, 60), a)); c.drawCircle(0, 0, 62, line((255, 250, 220), 5, a))
    for i in range(12): q = i * pi / 6; c.drawLine(0, 0, 54 * cos(q), 54 * sin(q), line((200, 120, 30), 5, a))
    for i in range(16): q = i * pi / 8; c.drawPath(poly([(66 * cos(q - .12), 66 * sin(q - .12)), (88 * cos(q), 88 * sin(q)), (66 * cos(q + .12), 66 * sin(q + .12))]), fill((255, 170, 40), a))
    c.drawCircle(0, 0, 14, fill((255, 250, 220), a)); c.restore()
def garud(c, x, y, k, T):
    """Teaser only: a great golden bird crossing the storm, seen as a glowing shape."""
    c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, 0, 420, (255, 210, 110), .6); f = 60 * sin(T * 6)
    for d in (-1, 1): shape(c, smooth([(0, -10), (d * 120, -60 - f * .5), (d * 300, -140 - f), (d * 420, -90 - f), (d * 300, -40 - f * .3), (d * 160, 20), (0, 30)]), (250, 186, 50), 6)
    shape(c, smooth([(-90, 10), (0, -30), (150, -20), (210, -40), (250, -10), (200, 20), (60, 50), (-120, 60), (-200, 110), (-150, 30)]), (255, 210, 80), 6)
    c.drawPath(poly([(250, -16), (300, -4), (250, 6)]), fill((230, 120, 30))); c.restore()
def vishnu(c, x, T, s, d, y, n="stand", talk=0., ch=1., **k):
    stand(c, "vishnu", n, x, T, s, d, y, talk=talk, weapon=True, **k)
    if ch > 0: chakra(c, x - d * 250 * s, y - 640 * s + 14 * sin(T * 2), .9 * s * (.4 + .6 * min(1., ch)), T, min(1., ch))
def flee(c, who, x, T, s, d, y):
    f = lambda q: (lambda u: dict(POSE["run"], x=x - d * q * 300, f1x=90 * sin(u * 10), f2x=-90 * sin(u * 10), f1y=max(0., 40 * cos(u * 10)), f2y=max(0., -40 * cos(u * 10)), a1u=-10 + 50 * sin(u * 10), a2u=40 - 50 * sin(u * 10)))(T - q)
    body(c, rig.CAST[who], f(0), y, s, d, T, 0, "sad", past=f, weapon=False, shadow=False)
def walker(c, who, x, T, s, d, y, mood="n", w=6.):
    f = lambda q: (lambda u: dict(live(pose("stand", x=x - d * q * 160, lean=8, f1x=60 * sin(u * w), f2x=-60 * sin(u * w), f1y=max(0., 24 * cos(u * w)), f2y=max(0., -24 * cos(u * w))), u)))(T - q)
    body(c, rig.CAST[who], f(0), y, s, d, T, 0, mood, past=f, weapon=False)
def floater(c, who, x, y, T, s, d, n="namaste", mood="n", **k):
    """A god riding a small cloud through the sky."""
    yy = y + 14 * sin(T * 1.7 + x * .01); stand(c, who, n, x, T, s, d, yy, weapon=False, mood=mood, shadow=False, **k); cloud_seat(c, x, yy + 10, .7 * s / .5, T)
def shiva(c, x, T, s, d, y, n="stand", talk=0., **k):
    stand(c, "shiva", n, x, T, s, d, y, talk=talk, weapon=True, shadow=False, **k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.9, 1.2)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.1 - .08 * u, 540, 1030); bg(c, "kabza", p_kabza, 40 * sin(T * .5))
    for i in range(2): bolt(c, T, int(t * 7) + i * 5, 220 + 640 * i, -100, 760, .8 * max(0., sin(t * 8 + i * 2)))
    for i, n in enumerate(("dev2", "dev6", "rishi4")): flee(c, n, 560 + i * 160 + 360 * u * (1 + i * .3), T + i * .4, .32, 1, 760 + i * 120)
    aura(c, 540, 1080, T, 520 + 60 * sin(T * 3), (255, 90, 50))
    for who, x, s, ps in (("malyavan", 170, .6, "hero"), ("sumali", 540, .74, "roar"), ("mali", 900, .6, "hero")):
        stand(c, who, ps, x, T + x * .01, s, 1 if x <= 540 else -1, GY + 40, weapon=True, **(dict(a1u=125 + 8 * sin(T * 3), a1f=175) if who == "sumali" else {}))
    c.drawPaint(fill((255, 220, 190), .7 * max(0., 1 - abs(t - .9) / .15))); embers(c, T, 50, (255, 120, 60)); vig(c)
def s_sharan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 560, 1030); bg(c, "shiv", p_shivdhaam, 30 - 60 * u)
    aura(c, 880, 960, T, 460, (220, 236, 255)); shiva(c, 880, T, .78, -1, GY + 20, a1u=30, a1f=60, head=8)
    for i, n in enumerate(("dev2", "rishi4", "dev6")): walker(c, n, 470 - i * 215 - 300 * (1 - u), T + i * .5, .56, 1, GY + 30 + i * 6, "sad")
    sparkle(c, T, 10, 91, 600, 1000, 500, 900); vig(c)
def s_vinti(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1040); bg(c, "shiv", p_shivdhaam, -40)
    aura(c, 910, 960, T, 420, (220, 236, 255)); shiva(c, 910, T, .72, -1, GY + 20, a1u=30, a1f=60, head=10)
    stand(c, "dev2", "talk", 450, T, .66, 1, GY + 30, talk=tk.get("D", 0), weapon=False, mood="sad", a1u=70 + 25 * sin(T * 2.6), a1f=120)
    stand(c, "rishi4", "namaste", 240, T, .54, 1, GY + 20, weapon=False, head=14); stand(c, "dev6", "namaste", 80, T, .58, 1, GY + 10, weapon=False, head=14)
    vig(c)
def s_ghosh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1030); bg(c, "kabza", p_kabza, -40 + 80 * u)
    for i, (rgb, kind) in enumerate((((255, 220, 80), "x"), ((230, 236, 255), "jal"), ((255, 200, 80), "vajra"), ((120, 170, 255), "jal"), ((200, 160, 255), "danda"))):
        k = ss((t - .3 - i * D * .16) / .4)
        if k > 0: orb(c, 160 + i * 190, 720 - 90 * sin(pi * i / 4), rgb, kind, T, .8 * k)
    for i, (who, x, s) in enumerate((("malyavan", 220, .66), ("sumali", 540, .76), ("mali", 860, .66))):
        stand(c, who, "hero" if i != 1 else "point", x, T + i, s, 1 if x <= 540 else -1, GY + 40, weapon=i != 1, a1u=(70 + 20 * sin(T * 3)) if i == 1 else 52)
    embers(c, T, 30, (255, 150, 70)); vig(c)
def s_roop(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .16 * u, 700, 1000 - 40 * u); bg(c, "shiv", p_shivdhaam, 60)
    aura(c, 820, 960, T, 420 + 120 * u, (220, 236, 255)); shiva(c, 820, T, .8, -1, GY + 20, a1u=30, a1f=60, head=6)
    for i, n in enumerate(("dev2", "rishi4", "dev6")): stand(c, n, "kneel", 500 - i * 190, T + i, .56, 1, GY + 30, weapon=False, head=20 + 4 * sin(T * 3 + i))
    petals(c, T, 20, 93); vig(c)
def s_shiv(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .05 * u, 620, 1010); bg(c, "shiv", p_shivdhaam, -60)
    g = ss((t - D * .55) / .8); aura(c, 760, 940, T, 480, (220, 236, 255))
    if g > 0: glow(c, 140, 560, 260 * g, (120, 170, 255), .8 * g); sparkle(c, T, int(12 * g), 95, 40, 260, 440, 680)
    shiva(c, 760, T, .82, -1, GY + 20, n="talk", talk=tk.get("H", 0), a1u=60 + (70 * g) + 10 * sin(T * 2), a1f=110 + 40 * g, head=4)
    stand(c, "dev2", "namaste", 380, T, .58, 1, GY + 30, weapon=False, head=-6 * g); stand(c, "rishi4", "namaste", 170, T, .54, 1, GY + 20, weapon=True, head=-6 * g)
    vig(c)
def s_yatra(c, t, D, tk, T):
    h = D * .62
    if t < h:
        u = ss(t / h); cam(c, 1.0, 540, 1000); bg(c, "maarg", p_maarg, 100 - 200 * u)
        for i, n in enumerate(("dev2", "rishi4", "dev6", "dev9")): floater(c, n, 140 + i * 240 + 80 * u, 900 + (i % 2) * 260, T + i, .46, 1, "stand", head=-6)
        clouds(c, T, 400, 5, 97, (255, 255, 255), .5, 1300, 1800); petals(c, T, 26, 99)
    else:
        q = t - h; u = ss(q / (D - h)); cam(c, 1.1 - .06 * u, 560, 1020); bg(c, "vishnu", p_vishnudhaam, 0, 30 - 30 * u)
        aura(c, 640, 960, T, 520, (255, 230, 150)); vishnu(c, 560, T, .82, -1, GY + 20, ch=ss(q / .6))
        sparkle(c, T, 14, 101, 300, 1000, 400, 900); c.drawPaint(fill((255, 250, 230), 1 - ss(q / .35)))
    vig(c)
def s_lanka(c, t, D, tk, T):
    h = D * .45
    if t < h:
        u = ss(t / h); cam(c, 1.06 + .05 * u, 460, 1040); bg(c, "vishnu", p_vishnudhaam, -50)
        aura(c, 800, 960, T, 420, (255, 230, 150)); vishnu(c, 800, T, .72, -1, GY + 20)
        stand(c, "dev2", "talk", 400, T, .72, 1, GY + 30, talk=tk.get("D", 0), weapon=False, mood="sad", a1u=70 + 25 * sin(T * 2.6), a1f=120)
        stand(c, "dev9", "namaste", 170, T, .6, 1, GY + 20, weapon=False, head=14)
    else:
        q = t - h; u = ss(q / (D - h)); cam(c, 1.0 + .1 * u, 540, 860 + 120 * u); bg(c, "lanka", p_lankaraat, 0, -40 + 40 * u)
        for i, who in enumerate(BRO): shadow_of(c, lambda who=who, i=i: stand(c, who, "guard", 260 + i * 280, T + i, .5, 1 if i < 1 else -1, 1180, weapon=True, shadow=False), a=.95, rim=(255, 110, 50))
        embers(c, T, 40, (255, 120, 60)); c.drawPaint(fill((255, 200, 160), .8 * (1 - ss(q / .3))))
    vig(c)
def s_kohra(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .06 * u, 560, 1020); bg(c, "vishnu", p_vishnudhaam, 40)
    g = ss((t - .4) / (D * .7)); glow(c, 540, 380, 200 + 240 * g, (255, 230, 140), .5 + .4 * g); c.drawCircle(540, 380, 70 + 30 * g, fill((255, 236, 160)))
    vishnu(c, 780, T, .72, -1, GY + 20)
    for i, n in enumerate(("dev2", "rishi4", "dev6")): stand(c, n, "namaste", 470 - i * 200, T + i, .54, 1, GY + 30 - i * 4, weapon=False, head=12)
    r = random.Random(7)
    for i in range(14):
        x = r.uniform(-200, 1280); y = r.uniform(500, 1500); dx = (1 if x > 540 else -1) * 900 * g
        for qq in range(-1, 2): c.drawCircle(x + dx + qq * 90, y, 120, fill((200, 210, 240), .55 * (1 - g)))
    vig(c)
def s_vachan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 + .08 * u, 600, 980); bg(c, "vishnu", p_vishnudhaam, -30)
    aura(c, 620, 940, T, 480 + 40 * sin(T * 2), (255, 230, 150)); vishnu(c, 620, T, .86, -1, GY + 20, n="talk", talk=tk.get("V", 0), a1u=60 + 20 * sin(T * 2.2), a1f=110)
    sparkle(c, T, 10, 103, 200, 900, 300, 800); petals(c, T, 16, 105); vig(c)
def s_naash(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .5, .9)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .1 * u, 560, 1000); bg(c, "vishnu", p_vishnudhaam, 50 - 100 * u)
    g = ss((t - D * .45) / .5); aura(c, 680, 940, T, 500 + 220 * g, mix((255, 230, 150), (255, 200, 90), g))
    vishnu(c, 660, T, .8, -1, GY + 20, n="hero" if g > .5 else "talk", talk=tk.get("V", 0), ch=1. + .3 * g, a1u=52 + 30 * (1 - g))
    for i, n in enumerate(("dev2", "rishi4")): stand(c, n, "namaste", 330 - i * 190, T + i, .54, 1, GY + 30, weapon=False, head=14 - 20 * g, mood="n")
    c.drawPaint(fill((255, 250, 220), .6 * max(0., 1 - abs(t - D * .5) / .2))); embers(c, T, 30, (255, 220, 140)); vig(c)
def s_laut(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "maarg", p_maarg, -100 + 200 * u)
    for i, n in enumerate(("dev2", "rishi4", "dev6", "dev9", "rishi7")): floater(c, n, 1000 - i * 230 - 200 * u, 820 + (i % 2) * 280, T + i, .44, -1, "namaste" if i % 2 else "stand", head=-12, a1u=150 if not i % 2 else 42, a1f=170 if not i % 2 else 140)
    petals(c, T, 40, 107); sparkle(c, T, 16, 109, 100, 980, 300, 1300); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "aandhi", p_aandhi, 0, 30 - 60 * u)
    for i in range(2): bolt(c, T, int(t * 5) + i * 7, 160 + 760 * i, -100, 600, .7 * max(0., sin(t * 6 + i * 2)))
    for i, who in enumerate(BRO): shadow_of(c, lambda who=who, i=i: stand(c, who, "talk" if i == 0 else "guard", 190 + i * 350, T + i, .56, 1 if i == 0 else -1, GY + 40, weapon=True, shadow=False), a=.95, rim=(255, 110, 50))
    g = (t - .3) / max(1., D - 4.); x = -400 + 1900 * g; y = 620 - 200 * g
    if 0 < g < 1: garud(c, x, y, 1.1, T)
    vig(c); c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N, SV, VI, DV = (S, "+2%", "+0Hz"), (M, "-6%", "-10Hz"), (M, "-4%", "+0Hz"), (M, "+4%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "स्वर्ग पर राक्षसों का कब्ज़ा! देवता अपने ही घर से भगा दिए गए... अब कौन बचाएगा?", "Swarg par rakshason ka *kabza!* Devta apne hi ghar se bhaga diye gaye... ab *kaun* bachayega?", pad=.4),
 L("sharan", "N", N, "डरे हुए देवता और ऋषि पहुँचे देवों के देव, महेश्वर की शरण में।", "Dare hue devta aur rishi pahunche devon ke dev, *Maheshwar* ki *sharan* mein.", pad=.3),
 L("vinti", "D", DV, "भगवन! वर के घमंड में सुकेश के बेटे हमें सता रहे हैं। अपने घर में भी शरण नहीं!", "Bhagavan! Var ke ghamand mein *Sukesh* ke bete humein sata rahe hain. Apne ghar mein bhi *sharan* nahi!", pad=.3),
 L("ghosh", "D", DV, "वो कहते हैं: मैं इंद्र हूँ, मैं यम हूँ, मैं वरुण, मैं चंद्र, मैं ही सूर्य हूँ!", "Wo kehte hain: main *Indra* hoon, main Yam hoon, main Varun, main Chandra, main hi *Surya* hoon!", pad=.3),
 L("roop", "D", DV, "प्रभु, भयंकर रूप धरकर इन काँटों को मिटा दीजिए!", "Prabhu, *bhayankar roop* dharkar in *kaanton* ko mita dijiye!", pad=.3),
 L("shiv", "H", SV, "मैं इन राक्षसों का वध नहीं करूँगा। जाओ, विष्णु की शरण लो, वही इनका नाश करेंगे!", "Main in rakshason ka *vadh* nahi karunga. Jao, *Vishnu* ki sharan lo, wahi inka naash karenge!", pad=.3),
 L("yatra", "N", N, "महादेव को प्रणाम कर, देवता पहुँचे शंख-चक्रधारी विष्णु जी के पास।", "Mahadev ko pranaam kar, devta pahunche *shankh-chakradhari* Vishnu ji ke paas.", pad=.3),
 L("lanka", "D", DV, "प्रभु! वो तीनों त्रिकूट पर्वत की लंका को अपना किला बनाकर बैठे हैं!", "Prabhu! Wo teeno *Trikut* parvat ki *Lanka* ko apna kila banakar baithe hain!", pad=.3),
 L("kohra", "D", DV, "जैसे सूरज कोहरा मिटाता है, वैसे ही हमारा भय मिटाइए!", "Jaise *suraj* kohra mitata hai, waise hi hamara *bhay* mitaiye!", pad=.3),
 L("vachan", "V", VI, "मैं सुकेश को जानता हूँ, और उसके बेटों को भी, जिनमें सबसे बड़ा माल्यवान है।", "Main *Sukesh* ko jaanta hoon, aur uske beton ko bhi, jinmein sabse bada *Malyavan* hai.", pad=.3),
 L("naash", "V", VI, "ये सारी मर्यादा लाँघ चुके हैं। मैं इनका नाश करूँगा। देवताओ, डरो मत!", "Ye saari *maryada* laangh chuke hain. Main inka *naash* karunga. Devtao, daro mat!", pad=.3),
 L("laut", "N", N, "जनार्दन की जय-जयकार करते हुए, सब देवता अपने-अपने धाम लौट गए।", "*Janardan* ki jay-jaykaar karte hue, sab devta apne-apne *dhaam* laut gaye.", pad=.5),
 L("end", "N", N, "अगले भाग में: खबर पहुँची माल्यवान तक... और गरुड़ पर निकले विष्णु जी!", "Agle bhaag mein: khabar pahunchi *Malyavan* tak... aur *Garud* par nikle Vishnu ji!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, sharan=1, vinti=1, ghosh=2, roop=2, shiv=1, yatra=1, lanka=2, kohra=1, vachan=1, naash=3, laut=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((98, .3), (147, .2), (196, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .35 * q + f))
    sc = [392, 440, 494, 587, 659, 784]; r = random.Random(16)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .16 if h == 3 else .2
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
        if n == "hook": au.add(f, s + .05, boom(1.4), .7); au.add(f, s + .9, boom(1.6), .9)
        if n in ("sharan", "shiv"): au.add(f, s + .1, au.bell(660, 2.5), .3)
        if n == "ghosh":
            for i in range(5): au.add(f, s + .3 + i * D * .16, au.bell(880 + i * 110, 1.2), .2)
        if n == "yatra": au.add(f, s + D * .62, au.sweep(300, 1200, 1.8, 3), .3); au.add(f, s + D * .64, au.bell(880, 3), .45)
        if n == "lanka": au.add(f, s + D * .45, boom(1.2), .6)
        if n == "kohra": au.add(f, s + .4, au.sweep(200, 700, 2.5, 3), .2)
        if n == "naash": au.add(f, s + D * .5, boom(1.6), .9); au.add(f, s + D * .52, au.bell(990, 3), .45)
        if n == "laut": au.add(f, s + .1, au.bell(880, 2.5), .35); au.add(f, s + .6, au.bell(1100, 2.5), .25)
        if n == "end": au.add(f, s + .2, boom(1.2), .5); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag006", LINES, SH, ("RAMAYAN  |  BHAAG 6", "DEVTAON KI PUKAAR"), mus, fx)
