"""Ramayan bhaag 10 (Uttar kaand, sarg 8): with his army destroyed, Malyavan halts like the ocean at the shore and
challenges Narayana (slaying those who flee is no warrior's way); Hari answers with his vow to the gods; Malyavan's
bell-ringing spear flashes on Hari's breast like lightning in a cloud; Hari hurls it back like a meteor on the Anjana
mountain; Malyavan's mail breaks, he rises like a rock, strikes with a spiked iron club and his fist and steps back a
bow's length ("Excellent!" in the sky); he attacks Garud and the wings blow him off like withered leaves; Sumali and
Malyavan flee to Lanka in shame; the rakshasas leave Lanka for Patala under Sumali; Agastya tells Ram: you are that
Narayana; Sumali wanders below in fear while Kuber lives in Lanka.
Script: scripts/010.md. No new named character (Malyavan only gets weapons: spear, then iron club). 60 fps.
    python engine/bhaag010.py preview   -> out/preview_bhaag010.jpg
    python engine/bhaag010.py           -> out/sample_bhaag010.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, speed
import factory as fa
from bhaag001 import petals, shadow_of, bolt, p_sabha, seated, lamp
from bhaag002 import rings
from bhaag003 import sparkle, city
from bhaag005 import quake
from bhaag006 import chakra, wgrad, cloudbank, flee, walker
from bhaag007 import garud, hari
from bhaag008 import volley
from bhaag009 import wind, tumble
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- weapons: Malyavan's bell spear (shakti) and spiked iron club (parigh)
def shakti(c, a, b):
    u, n = fa._ax(a, b); P = lambda q, w: (a[0] + u[0] * q + n[0] * w, a[1] + u[1] * q + n[1] * w)
    c.drawLine(*P(-170, 0), *P(250, 0), line(INK, 14)); c.drawLine(*P(-170, 0), *P(250, 0), line((170, 120, 70), 8))
    shape(c, poly([P(240, 0), P(270, -20), P(350, 0), P(270, 20)]), (220, 226, 236), 4)
    shape(c, oval(*P(215, 22), 14), (250, 200, 60), 4)
def parigh(c, a, b):
    u, n = fa._ax(a, b); P = lambda q, w: (a[0] + u[0] * q + n[0] * w, a[1] + u[1] * q + n[1] * w)
    c.drawLine(*P(-60, 0), *P(120, 0), line(INK, 16)); c.drawLine(*P(-60, 0), *P(120, 0), line((110, 80, 60), 9))
    for q in range(130, 300, 34):
        for w in (-1, 1): c.drawPath(poly([P(q - 9, w * 18), P(q, w * 44), P(q + 9, w * 18)]), fill((60, 60, 70)))
    c.drawLine(*P(110, 0), *P(300, 0), line(INK, 46)); c.drawLine(*P(110, 0), *P(300, 0), line((120, 124, 136), 34))
fa.WEAPONS["shakti"] = shakti; fa.WEAPONS["parigh"] = parigh

# ---------------- cast: Malyavan, Sumali, Vishnu, Agastya, Ram, Kuber, Ravan from the design file; army one-time
CASTF = fa.load()
RAK = [fa.auto("rakshas", k, CASTF, f"Bhat {k}") for k in (81, 83, 87, 89, 91, 93)]
for sp in CASTF + RAK: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
_my = next(s for s in CASTF if s["name"] == "Malyavan")
rig.CAST["myshakti"] = fa.make(dict(_my, weapon="shakti")); rig.CAST["myparigh"] = fa.make(dict(_my, weapon="parigh"))
ARMY = tuple(s["name"].lower().replace(" ", "") for s in RAK)

# ---------------- places, painted once
def p_kinara(c):
    """A battle shore at red dusk: the sea on the right, waves breaking on dark sand."""
    r = random.Random(1001); wgrad(c, [(0, (40, 14, 40)), (.5, (200, 70, 50)), (.66, (250, 170, 90)), (1, (30, 20, 30))], -240, H + 240)
    cloudbank(c, r, 10, 120, 600, (90, 30, 50), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1000, W + 240, H + 240), fill((40, 50, 90)))
    for i in range(10): y = 1020 + i * 26; c.drawLine(-240, y, W + 240, y + 6, line((240, 150, 120), 4, .3))
    shape(c, smooth([(-240, 1240), (300, 1200), (700, 1220), (W + 240, 1180), (W + 240, H + 240), (-240, H + 240)]), (90, 60, 56), 6)
    for i in range(6): x = r.uniform(-100, W); c.drawPath(smooth([(x, 1230), (x + 80, 1206), (x + 160, 1226)], False), line((250, 240, 230), 6, .6))
def p_parvat(c):
    """A huge violet mountain (Malyavan's namesake) under a smoky orange sky."""
    r = random.Random(1011); wgrad(c, [(0, (60, 30, 60)), (.5, (230, 120, 70)), (1, (50, 30, 40))], -240, H + 240)
    shape(c, smooth([(-240, 1300), (0, 900), (250, 420), (420, 260), (560, 380), (800, 700), (1100, 1100), (W + 240, 1300), (W + 240, H + 240), (-240, H + 240)]), (90, 60, 110), 6)
    c.drawPath(poly([(380, 300), (420, 260), (470, 320), (430, 340)]), fill((230, 220, 240)))
    cloudbank(c, r, 8, 900, 1100, (200, 120, 110), .5)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1330, W + 240, H + 240), fill((70, 46, 60)))
def p_kamal(c):
    """Lotus-pink sky with soft gold clouds, for Hari's answer."""
    r = random.Random(1021); wgrad(c, [(0, (120, 60, 150)), (.5, (250, 150, 170)), (1, (250, 210, 160))], -240, H + 240)
    glow(c, 700, 600, 800, (255, 240, 200), .6)
    for y in (300, 900, 1500): cloudbank(c, r, 10, y, y + 200, (255, 220, 200), .7, 1.0, 1.6)
def p_ghanmegh(c):
    """Thick dark blue clouds lit from inside."""
    r = random.Random(1031); wgrad(c, [(0, (10, 14, 40)), (.6, (40, 50, 90)), (1, (14, 18, 34))], -240, H + 240)
    cloudbank(c, r, 18, 0, 1100, (34, 40, 76), .9); glow(c, 760, 900, 500, (140, 160, 255), .25)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((24, 26, 44)))
def p_anjan(c):
    """The black Anjana-like mountain against a deep red night."""
    r = random.Random(1041); wgrad(c, [(0, (40, 6, 20)), (.6, (150, 40, 40)), (1, (20, 10, 20))], -240, H + 240); stars(c, r, 40, 500)
    shape(c, smooth([(-240, 1300), (-60, 700), (120, 520), (300, 640), (520, 1000), (700, 1300)]), (20, 16, 28), 6)
    shape(c, smooth([(500, 1340), (800, 900), (1000, 820), (W + 240, 1100), (W + 240, 1340)]), (40, 26, 40), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1320, W + 240, H + 240), fill((36, 20, 30)))
def p_dhool(c):
    """A bronze dust-storm plain."""
    r = random.Random(1051); wgrad(c, [(0, (90, 60, 40)), (.55, (220, 160, 90)), (1, (110, 70, 40))], -240, H + 240)
    cloudbank(c, r, 12, 400, 1100, (230, 190, 130), .4)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((140, 96, 60)))
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1380, 1900); c.drawLine(x, y, x + 60, y + 4, line((110, 70, 40), 4, .6))
def p_patte(c):
    """An autumn plain: brown-orange sky, bare trees, dry ground."""
    r = random.Random(1061); wgrad(c, [(0, (70, 40, 30)), (.55, (230, 140, 60)), (1, (90, 50, 30))], -240, H + 240)
    for x in (80, 960, 1150):
        c.drawLine(x, 1380, x, 900, line((60, 36, 30), 18))
        for k in range(4): c.drawLine(x, 1100 - k * 50, x + (40 + k * 20) * (1 if k % 2 else -1), 1000 - k * 60, line((60, 36, 30), 8))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((120, 70, 40)))
def p_laut(c):
    """Moonlit sea; golden Lanka small and far on the left."""
    r = random.Random(1071); wgrad(c, [(0, (8, 14, 40)), (.6, (40, 60, 110)), (1, (10, 20, 40))], -240, H + 240); stars(c, r, 70, 700)
    glow(c, 860, 300, 200, (240, 240, 255), .6); c.drawCircle(860, 300, 60, fill((240, 240, 230)))
    city(c, r, 150, 900, 150); glow(c, 150, 960, 220, (255, 190, 100), .3)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1060, W + 240, H + 240), fill((20, 40, 80)))
    for i in range(12): y = 1080 + i * 22; c.drawLine(-240, y, W + 240, y + 4, line((180, 200, 240), 3, .3))
    shape(c, poly([(-240, 1320), (W + 240, 1300), (W + 240, H + 240), (-240, H + 240)]), (60, 60, 80), 6)
def p_patal(c):
    """The way down: a dark land split by a glowing violet chasm, Lanka's glow far above."""
    r = random.Random(1081); wgrad(c, [(0, (40, 20, 50)), (.5, (80, 40, 90)), (1, (10, 6, 20))], -240, H + 240)
    city(c, r, 900, 300, 130); glow(c, 900, 380, 260, (255, 190, 100), .25)
    c.drawRect(skia.Rect.MakeLTRB(-240, 900, W + 240, H + 240), fill((40, 26, 46)))
    shape(c, smooth([(330, 1500), (420, 1250), (500, 1150), (580, 1150), (660, 1250), (750, 1500)]), (20, 6, 30), 6)
    glow(c, 540, 1350, 300, (190, 90, 255), .7)
    for i in range(6): y = 1200 + i * 50; c.drawLine(470 - i * 20, y, 610 + i * 20, y, line((150, 90, 200), 6, .6))
def p_do(c):
    """Two worlds: golden Lanka in daylight above, dark Patala below a band of rock."""
    r = random.Random(1091); wgrad(c, [(0, (100, 160, 230)), (.45, (250, 220, 170)), (.5, (80, 50, 40)), (1, (14, 8, 24))], -240, H + 240)
    city(c, r, 540, 360, 360); glow(c, 540, 600, 500, (255, 220, 120), .4)
    c.drawRect(skia.Rect.MakeLTRB(-240, 880, W + 240, 960), fill((200, 150, 80)))
    shape(c, smooth([(-240, 960), (200, 1010), (500, 980), (800, 1020), (W + 240, 990), (W + 240, 1090), (-240, 1090)]), (70, 46, 36), 6)
    for i in range(14): x = r.uniform(-100, W + 100); c.drawPath(poly([(x - 30, 1090), (x, 1090 + r.uniform(40, 110)), (x + 30, 1090)]), fill((50, 32, 30)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1420, W + 240, H + 240), fill((24, 14, 30)))
def p_janm(c):
    """End: deep night over Lanka with a rising red glow."""
    r = random.Random(1099); wgrad(c, [(0, (6, 4, 20)), (.6, (40, 10, 40)), (.82, (180, 50, 40)), (1, (14, 8, 20))], -240, H + 240); stars(c, r, 80, 800)
    city(c, r, 540, 940, 380)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((20, 10, 20)))

# ---------------- things
def spear(c, x, y, ang, k=1., fire=0.):
    """A flying shakti, tip forward along angle ang (degrees)."""
    if fire > 0:
        c.save(); c.translate(x, y); c.rotate(ang)
        for i in range(8): c.drawCircle(-60 - i * 40, 0, (40 - i * 4) * k, fill((255, 160 - i * 12, 60), .5 * fire * (1 - i / 8)))
        c.restore(); glow(c, x, y, 200 * k, (255, 170, 80), .6 * fire)
    a = (x - cos(ang * pi / 180) * 100, y - sin(ang * pi / 180) * 100); b = (x, y)
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); shakti(c, (x - cos(ang * pi / 180) * 300, y - sin(ang * pi / 180) * 300), b); c.restore()
def bellrings(c, x, y, t, n=3):
    for i in range(n):
        w = (t * 2 + i / n) % 1.; c.drawCircle(x, y, 30 + 140 * w, line((255, 230, 150), 5, .7 * (1 - w)))
def leaves(c, T, n=30, seed=3, d=-1, a=1.):
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(300, 1500) + 60 * sin(T * 3 + i); x = (r.uniform(0, 1400) + d * T * r.uniform(500, 900)) % 1500 - 200
        c.save(); c.translate(x, y); c.rotate(T * r.uniform(200, 500) + i * 40)
        c.drawPath(smooth([(-22, 0), (0, -12), (22, 0), (0, 12)]), fill(r.choice([(190, 110, 40), (150, 80, 30), (220, 160, 60)]), a)); c.restore()
def shards(c, x, y, t, n=10, seed=4):
    r = random.Random(seed)
    for i in range(n):
        a, v = r.uniform(-pi, 0), r.uniform(300, 700); q = max(0., t)
        px, py = x + cos(a) * v * q, y + sin(a) * v * q + 900 * q * q
        c.save(); c.translate(px, py); c.rotate(q * 600 + i * 30); c.drawPath(poly([(-14, -10), (16, -6), (6, 14)]), fill((150, 156, 170), max(0., 1 - q))); c.restore()
def vrider(T, n="hero", talk=0., ch=1., **k):
    """Rider for garud(): Vishnu on Garud's back, talking, the chakra beside his raised hand."""
    def draw(c, x, y, s):
        stand(c, "vishnu", n, x, T, s, 1, y, weapon=True, shadow=False, talk=talk, **k)
        if ch > 0: chakra(c, x - 250 * s, y - 640 * s + 10 * sin(T * 2), .9 * s * ch, T, min(1., ch))
    return draw

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    stop = .8; sx, sy = punchcam(t, [(stop, 1.1)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.1 - .08 * u, 520, 1000); bg(c, "kinara", p_kinara, 40 - 80 * u)
    gx, gy = 840, 640 + 16 * sin(T * 2); aura(c, gx, gy - 60, T, 380, (255, 220, 120)); garud(c, gx, gy, .5, T, -1, hari(T))
    for i in range(3): flee(c, ARMY[i], 720 + i * 130 - 520 * t, T + i * .3, .38, -1, 1262 + (i % 2) * 20)
    if t < 1.2: volley(c, T, t + .3, 10, 11, (gx - 160, gx - 80, gy - 100, gy - 40), (-200, 500, 1000, 1240), (1.6, 2.2), gold=True)
    w = ss((t - stop + .3) / .5); c.drawPath(smooth([(560, 1240), (700, 1240 - 260 * w), (900, 1180 - 300 * w), (W + 200, 1200 - 200 * w), (W + 200, 1260)]), fill((200, 220, 250), .5 * w * (1 - ss((t - stop - .4) / .8))))
    if t > stop: burst(c, 760, 1100, t - stop, 260, (230, 240, 255))
    x = 460 - 140 * ss(t / stop)
    if t < stop: flee(c, "malyavan", x, T, .8, -1, GY + 20)
    else: stand(c, "malyavan", "roar" if (t - stop) % 1.6 < .9 else "point", x, T, .8, 1, GY + 20, mood="angry", weapon=False, head=5 * sin(T * 16))
    c.drawPaint(fill((255, 240, 220), .35 * max(0., 1 - abs(t - stop) / .12))); vig(c)
def s_reet(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 + .1 * u, 420, 1000); bg(c, "kinara", p_kinara, -60 + 60 * u, 20)
    for i in range(2): flee(c, ARMY[i + 3], 900 - i * 160 - 120 * t, T + i * .4, .3, -1, 1250 + i * 16)
    aura(c, 330, 1000, T, 320 + 20 * sin(T * 3), (200, 60, 90))
    stand(c, "malyavan", "point" if (t % 2.4) < 1.6 else "talk", 330, T, .92, 1, GY + 20, mood="angry", talk=tk.get("MY", 0), weapon=False, head=4 * sin(T * 17))
    embers(c, T, 20, (255, 120, 80)); vig(c)
def s_lalkaar(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1020); bg(c, "parvat", p_parvat, 40 * u, -30 * u)
    gx, gy = 900 - 60 * u, 520 + 14 * sin(T * 2); garud(c, gx, gy, .36, T, -1, hari(T))
    aura(c, 380, 900, T, 380 + 120 * ss((t - D * .5) / .5), (140, 70, 200))
    stand(c, "myshakti", "hero" if t < D * .5 else "roar", 380, T, .9, 1, GY + 10, mood="angry", talk=tk.get("MY", 0), weapon=True)
    dust(c, 380, GY + 20, T, 10, 500, (160, 110, 110), 3); vig(c)
def s_vachan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 560, 1000); bg(c, "kamal", p_kamal, -40 + 60 * u, 20 * sin(T * .5))
    gx, gy = 640, 1230 + 16 * sin(T * 1.6); aura(c, gx - 100, gy - 260, T, 520, (255, 230, 170))
    garud(c, gx, gy, 1.45, T, -1, vrider(T, "talk", tk.get("V", 0), 1.), flap=3.)
    petals(c, T, 26, 41); sparkle(c, T, 8, 21, 100, 1000, 300, 1100); vig(c)
def s_vpatal(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.05 + .18 * u, 520, 940); bg(c, "kamal", p_kamal, 60 - 60 * u, -20)
    gx, gy = 660, 1230 + 16 * sin(T * 1.6); cx, cy = gx - 1.45 * 70 - 250 * .49, gy - 1.45 * 40 - 640 * .49
    rings(c, cx, cy, t, (255, 240, 170), 3, 700, 500, 10); aura(c, gx - 100, gy - 260, T, 560, (255, 200, 140))
    garud(c, gx, gy, 1.45, T, -1, vrider(T, "point" if t > D * .55 else "talk", tk.get("V", 0), 1. + .5 * ss((t - D * .5) / .5)), flap=3.)
    vig(c)
def s_shakti(c, t, D, tk, T):
    th, hit = .6, 1.3; u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "ghanmegh", p_ghanmegh, 30 * u)
    gx, gy = 820, 1000 + 14 * sin(T * 2); garud(c, gx, gy, .82, T, -1, hari(T, ch=.0))
    vx, vy = gx - 70 * .82, gy - 40 * .82 - 330 * .28
    stand(c, "myshakti" if t < th else "malyavan", "wind" if t < th * .8 else "punch", 240 + 40 * ss(t / th), T, .7, 1, GY + 20, mood="angry", weapon=t < th)
    if th <= t < hit:
        q = (t - th) / (hit - th); x0, y0 = 420, 1000; x, y = x0 + (vx - 40 - x0) * q, y0 + (vy - y0) * q - 120 * sin(pi * q)
        spear(c, x, y, -20 + 40 * q, .9); bellrings(c, x - 60, y, t, 3)
    elif t >= hit:
        f = max(0., 1 - (t - hit) / 1.2)
        if f > 0: spear(c, vx - 50, vy + 10, 10, .8)
        glow(c, vx - 110, vy + 20, 260, (190, 210, 255), .8 * f + .2)
        bolt(c, T, int(t * 8), vx - 120, vy - 600, vy - 40, .9 * f)
        bellrings(c, vx - 110, vy + 20, t, 2)
    c.drawPaint(fill((220, 230, 255), .45 * max(0., 1 - abs(t - hit) / .12))); vig(c)
def s_lauta(c, t, D, tk, T):
    th, hit = .5, 1.4; sx, sy = punchcam(t, [(hit, 1.2)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.02 + .05 * u, 560, 1000); bg(c, "anjan", p_anjan, 40 - 40 * u)
    gx, gy = 860, 900 + 14 * sin(T * 2); aura(c, gx, gy - 60, T, 380, (255, 200, 120))
    garud(c, gx, gy, .7, T, -1, hari(T, "point" if t > th else "hero", ch=0.))
    mx = 390; my = GY + 20; tx, ty = mx + 60, my - 330 * .78
    stand(c, "malyavan", "hit" if t > hit else "guard", mx - 40 * ss((t - hit) / .4), T, .78, 1, my, mood="angry", weapon=False)
    if t > hit: sparkle(c, T, 14, 77, mx - 200, mx + 200, my - 600, my - 100)
    if th <= t < hit:
        q = ss((t - th) / (hit - th)); x0, y0 = gx - 120, gy - 140; x, y = x0 + (tx - x0) * q, y0 + (ty - y0) * q
        spear(c, x, y, 180 + 20, 1., fire=1.)
    elif t < th: spear(c, gx - 120, gy - 140 - 40 * ss(t / th), 200, .8)
    if t > hit: burst(c, tx + 40, ty, t - hit, 300, (255, 200, 120)); rings(c, tx + 40, ty, t - hit, (255, 180, 100), 3, 800, 900, 14)
    c.drawPaint(fill((255, 220, 180), .5 * max(0., 1 - abs(t - hit) / .12))); vig(c)
def s_kavach(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.08 - .04 * u, 480, 1000); bg(c, "anjan", p_anjan, -60, 30 * u)
    down, rise = D * .25, D * .6; mx, my = 420, GY + 20
    n = "stagger" if t < down else "down" if t < rise else "hero"
    if t > rise: aura(c, mx, my - 300, T, 380 * ss((t - rise) / .5), (170, 150, 140))
    stand(c, "malyavan", n, mx, T, .86, 1, my, mood="sad" if t < rise else "angry", weapon=False)
    shards(c, mx + 40, my - 330 * .86, t - .1, 12, 9)
    dark = ss((t - down * .7) / .4) * (1 - ss((t - rise + .3) / .5)); c.drawPaint(fill((0, 0, 0), .55 * dark))
    if t > rise: dust(c, mx, my + 10, T, 10, 400, (120, 90, 90), 6)
    vig(c)
def s_parigh(c, t, D, tk, T):
    h1, h2, back = D * .28, D * .5, D * .62; qx, qy = quake(t, 10 if h1 < t < h1 + .5 or h2 < t < h2 + .4 else 0); c.translate(qx, qy)
    u = ss(t / D); cam(c, 1.02 + .04 * u, 560, 1000); bg(c, "dhool", p_dhool, -40 * u)
    gx, gy = 800, 1180 + 12 * sin(T * 2); garud(c, gx, gy, .9, T, -1, hari(T, ch=0.))
    hx, hy = gx - 70 * .9 - 40, gy - 40 * .9 - 110
    x = 300 + 100 * ss(t / h1) - 260 * ss((t - back) / .5)
    n = "wind" if t < h1 * .7 else "strike" if t < h2 * .85 else "punch" if t < back else "guard"
    stand(c, "myparigh", n, x, T, .74, 1, GY + 20, mood="angry", weapon=True)
    for h in (h1, h2):
        if t > h: burst(c, hx, hy, t - h, 220, (255, 240, 200))
    s = ss((t - back - .2) / .5)
    if s > 0: rings(c, 540, 260, t - back, (255, 250, 220), 3, 600, 500, 10); sparkle(c, T, 12, 88, 200, 900, 100, 500)
    dust(c, x, GY + 30, T, 12, 600, (200, 150, 100), 9); vig(c)
def s_pankh(c, t, D, tk, T):
    qx, qy = quake(t, 6); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "patte", p_patte, 40 * u)
    gx, gy = 800, 820 + 16 * sin(T * 3); aura(c, gx, gy - 60, T, 420, (255, 220, 120)); garud(c, gx, gy, .72, T, -1, hari(T, ch=0.), flap=10.)
    blow = D * .32; g = ss((t - blow) / .5)
    wind(c, T, 26, 19, .55 * g, -1); leaves(c, T, int(10 + 30 * g), 5, -1)
    if t < blow: q = ss(t / blow); stand(c, "malyavan", "leap", 280 + 160 * q, T, .6, 1, GY - 120 * sin(pi * q * .7), mood="angry", weapon=False, shadow=False)
    else: k = ss((t - blow) / 1.6); tumble(c, "malyavan", 440 - 600 * k, GY - 240 - 200 * sin(pi * min(1., k)), .6, T, -420 * k, 1)
    dust(c, 600, GY + 30, T, 12, 900, (180, 130, 80), 21); vig(c)
def s_lanka(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 560 - 60 * u, 1000); bg(c, "laut", p_laut, 60 * u)
    walker(c, "sumali", 520 - 220 * u, T, .56, -1, GY + 10, "sad", 5.)
    for i in range(3): walker(c, ARMY[i], 720 + i * 120 - 220 * u, T + i * .3, .38, -1, 1330 - (i % 2) * 14, "sad", 5.)
    walker(c, "malyavan", 1020 - 260 * u, T + .5, .6, -1, GY + 30, "sad", 3.5)
    r = random.Random(77)
    for i in range(8): x = (r.uniform(0, 1200) - T * 30) % 1300 - 100; c.drawLine(x, 1100 + i * 20, x + 80, 1102 + i * 20, line((200, 220, 240), 3, .4))
    vig(c)
def s_patal(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1100); bg(c, "patal", p_patal, 0, -40 * u)
    for i, who in enumerate(("sumali",) + ARMY[:5]):
        q = ss((t * 1.2 - i * .75) / 2.2)
        if q >= 1: continue
        x = 900 - 360 * q; y = 1400 - 160 * q; s = .6 * (1 - .55 * q) * (1.15 if who == "sumali" else 1)
        fade = 1 - ss((q - .75) / .25)
        c.saveLayerAlpha(None, int(255 * fade)); walker(c, who, x, T + i * .3, s, -1, y, "sad", 5.); c.restore()
    glow(c, 540, 1350, 260 + 30 * sin(T * 3), (200, 120, 255), .35); sparkle(c, T, 8, 31, 400, 680, 1150, 1450); vig(c)
def s_agastya(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .08 * u, 470, 1060); bg(c, "sabha", p_sabha)
    chakra(c, 540, 330, 1.3 * ss((t - .4) / .8) + .01, T * .5, .5 * ss((t - .4) / .8))
    aura(c, 540, 860, T, 280 + 40 * ss((t - D * .5) / .6), (255, 230, 160))
    seated(c, "ram", T, x=540, s=.94, arms="namaste")
    stand(c, "agastya", "talk" if t < D * .6 else "point", 170, T, .8, 1, GY + 20, talk=tk.get("A", 0), weapon=False)
    petals(c, T, 30, 17); vig(c)
def s_kuber(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0, 540, 960 - 40 * u); bg(c, "do", p_do, 30 * sin(T * .3))
    stand(c, "kuber", "namaste" if t > D * .5 else "stand", 540 + 20 * sin(T * .7), T, .42, 1, 870, weapon=False)
    sparkle(c, T, 10, 51, 300, 800, 500, 880)
    x = 540 + 280 * sin(t * .9); d = 1 if cos(t * .9) > 0 else -1
    walker(c, "sumali", x, T, .5, d, GY - 50, "sad", 4.)
    glow(c, 540, 1250, 400, (120, 60, 160), .25); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "janm", p_janm, 0, 30 - 60 * u)
    for i in range(2): bolt(c, T, int(t * 5) + i * 7, 200 + 680 * i, -100, 600, .6 * max(0., sin(t * 6 + i * 2)))
    g = ss(t / 1.2); c.save(); c.translate(0, 160 * (1 - g))
    shadow_of(c, lambda: stand(c, "ravan", "hero", 540, T, 1.1, 1, GY + 60, weapon=False, shadow=False), a=.95, rim=(255, 80, 60)); c.restore()
    embers(c, T, 40, (255, 140, 60)); vig(c); c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N, MY, VI, AG = (S, "+2%", "+0Hz"), (M, "-6%", "-22Hz"), (M, "-4%", "+0Hz"), (M, "-8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "सारी सेना मिट गई, पर माल्यवान भागा नहीं... वह रुका, और नारायण को ललकारा!", "Saari sena mit gayi, par *Malyavan* bhaaga nahi... woh ruka, aur *Narayan* ko lalkaara!", pad=.3),
 L("reet", "MY", MY, "नारायण! डर कर पीठ दिखाने वालों को मारना, यह योद्धाओं की रीत नहीं!", "Narayan! Darr kar *peeth* dikhaane walon ko maarna, yeh yoddhaon ki *reet* nahi!", pad=.3),
 L("lalkaar", "MY", MY, "लड़ना है, तो मैं यहाँ खड़ा हूँ! दिखाइए अपना पराक्रम!", "Ladna hai, to main *yahan khada* hoon! Dikhaiye apna *parakram!*", pad=.3),
 L("vachan", "V", VI, "मैंने देवताओं को वचन दिया है: तुम्हें मारकर, तुम्हारा भय मिटाऊँगा!", "Maine devtaon ko *vachan* diya hai: tumhe maar kar, tumhara *bhay* mitaaunga!", pad=.2),
 L("vpatal", "V", VI, "देवताओं का हित मुझे प्राणों से प्यारा है। अब सबसे नीचे के लोक में जाओ!", "Devtaon ka hit mujhe *praanon* se pyaara hai. Ab sabse *neeche ke lok* mein jaao!", pad=.3),
 L("shakti", "N", N, "क्रोध में माल्यवान ने घंटी जैसी बजती शक्ति फेंकी, जो हरि की छाती पर बिजली जैसी चमकी!", "Krodh mein Malyavan ne ghanti jaisi bajti *shakti* phenki, jo Hari ki chhaati par *bijli* jaisi chamki!", pad=.3),
 L("lauta", "N", N, "हरि ने वही शक्ति उल्का की तरह लौटाई, जो माल्यवान की हीरों जड़ी छाती पर गिरी!", "Hari ne wahi shakti *ulka* ki tarah lautaai, jo Malyavan ki *heeron* jadi chhaati par giri!", pad=.3),
 L("kavach", "N", N, "कवच टूटा, आँखों के आगे अँधेरा छाया, पर वह फिर चट्टान सा खड़ा हुआ!", "*Kavach* toota, aankhon ke aage andhera chhaaya, par woh phir *chattaan* sa khada hua!", pad=.3),
 L("parigh", "N", N, "उसने काँटों वाला परिघ मारा, फिर मुक्का, और पीछे हट गया। आकाश गूँजा: साधु, साधु!", "Usne kaanton wala *parigh* maara, phir mukka, aur peeche hat gaya. Aakash goonja: *Sadhu, sadhu!*", pad=.3),
 L("pankh", "N", N, "फिर उसने गरुड़ पर हमला किया, और पंखों की आँधी ने उसे सूखे पत्तों की तरह उड़ा दिया!", "Phir usne *Garud* par hamla kiya, aur pankhon ki aandhi ne use *sookhe patton* ki tarah uda diya!", pad=.3),
 L("lanka", "N", N, "यह देख सुमाली सेना लेकर लंका भागा, और माल्यवान भी लज्जा से लंका लौटा।", "Yeh dekh *Sumali* sena lekar Lanka bhaaga, aur Malyavan bhi *lajja* se Lanka lauta.", pad=.3),
 L("patal", "N", N, "बार-बार हार कर, राक्षस पत्नियों सहित लंका छोड़, सुमाली के साथ पाताल जा बसे।", "Baar-baar haar kar, rakshas patniyon sahit *Lanka chhod*, Sumali ke saath *Patal* ja base.", pad=.3),
 L("agastya", "A", AG, "राम, उन राक्षसों को हराने वाले चतुर्भुज नारायण, तुम ही हो!", "Ram, un rakshason ko haraane wale chaturbhuj *Narayan*, *tum hi ho!*", pad=.4),
 L("kuber", "N", N, "सुमाली विष्णु के भय से पाताल में भटकता रहा, और लंका में अब धन के देवता कुबेर रहने लगे।", "Sumali Vishnu ke *bhay* se Patal mein bhatakta raha, aur Lanka mein ab dhan ke devta *Kuber* rehne lage.", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण का जन्म!", "Agle bhaag mein: *Ravan* ka *janm!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, reet=2, lalkaar=2, vachan=1, vpatal=2, shakti=3, lauta=3, kavach=2, parigh=3, pankh=3, lanka=0, patal=1, agastya=1, kuber=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .3), (82, .2), (110, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .33 * q + f))
    sc = [220, 247, 262, 330, 349, 440, 494]; r = random.Random(23)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 360 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            for i in range(3): wh(s + .05 + i * .25, .2, .25)
            au.add(f, s + .8, boom(1.2), .7)
        if n == "lalkaar": au.add(f, s + D * .5, boom(1.0), .4)
        if n == "vachan":
            for i in range(3): au.add(f, s + .3 + i * D / 4, au.bell(1320, .6), .12)
        if n == "vpatal": au.add(f, s + D * .5, au.sweep(300, 1000, 1.0, 3), .25)
        if n == "shakti":
            wh(s + .6, .3, .7)
            for i in range(4): au.add(f, s + .7 + i * .25, au.bell(1760, .5), .2)
            au.add(f, s + 1.3, boom(1.0), .6)
        if n == "lauta": wh(s + .5, .4, .9); au.add(f, s + 1.4, boom(1.6), .9)
        if n == "kavach": au.add(f, s + .1, boom(.8), .5); au.add(f, s + D * .6, boom(1.0), .5)
        if n == "parigh":
            au.add(f, s + D * .28, boom(1.2), .8); au.add(f, s + D * .5, boom(.9), .6)
            for i in range(3): au.add(f, s + D * .65 + i * .3, au.bell(990, .8), .18)
        if n == "pankh":
            for i in range(int(D / .3)): wh(s + i * .3, .3, .35)
        if n == "lanka":
            for i in range(int(D / .8)): wh(s + i * .8, .08, .6)
        if n == "patal": au.add(f, s + .3, au.sweep(400, 120, 2.0, 2), .3)
        if n == "agastya":
            for i in range(3): au.add(f, s + .3 + i * D / 4, au.bell(880, .9), .15)
        if n == "end": au.add(f, s + .2, boom(1.4), .6); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag010", LINES, SH, ("RAMAYAN  |  BHAAG 10", "MALYAVAN SE YUDDH"), mus, fx)
