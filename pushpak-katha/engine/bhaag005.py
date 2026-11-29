"""Ramayan bhaag 5 (Uttar kaand, sarg 5): Malyavan, Sumali and Mali. Sukesh weds Devavati, three sons, penance on Meru,
Brahma's boons, the gods harassed, Vishvakarma shows them Lanka, the weddings with Narmada's daughters, their children.
Script: scripts/005.md. Characters from cast/ramayan.json via the factory. 60 fps.
    python engine/bhaag005.py preview   -> out/preview_bhaag005.jpg
    python engine/bhaag005.py           -> out/sample_bhaag005.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, sky, stars, ground, clouds, thump, boom, GY, tree, seated
import factory as fa
from bhaag001 import petals, shadow_of, pillar, arch, lamp, bolt
from bhaag003 import lotus_seat, sparkle, city
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: main people from the design file (Brahma, Sukesh, Malyavan, Sumali, Mali, Vishvakarma); the rest one-time
CASTF = fa.load()
GRAMANI = dict(name="Gramani", kind="human", age="adult", build="normal", skin=[250, 214, 170], hair="long", hair_rgb=[60, 40, 30], beard="short", crown="tall", tilak="dot", eyes="kind", top="uttariya", lower="dhoti", cloth=[120, 200, 230], edge=[255, 150, 200], jewel=[255, 120, 160], weapon="none", size=.96)
DEVAVATI = dict(name="Devavati", kind="human", sex="f", age="young", skin=[250, 214, 176], hair="braid", hair_rgb=[40, 24, 20], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[250, 190, 50], edge=[200, 40, 90], jewel=[255, 240, 200], weapon="lotus", size=.88)
WIVES = [dict(name=f"Vadhu{k}", kind="human", sex="f", age="young", skin=sk, hair="long", hair_rgb=[30, 20, 24], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=cl, edge=eg, jewel=[250, 200, 70], weapon="none", size=.86)
         for k, sk, cl, eg in ((1, [236, 190, 150], [220, 60, 120], [250, 200, 70]), (2, [214, 160, 120], [240, 120, 40], [120, 30, 80]), (3, [244, 204, 170], [90, 60, 190], [250, 220, 120]))]
DEV = [fa.auto("sainik", k, CASTF, f"Dev {k}") for k in (2, 6, 9)]
RISHI = [fa.auto("rishi", k, CASTF, f"Rishi {k}") for k in (4, 7)]
RAK = [fa.auto("rakshas", k, CASTF, f"Rakshas {k}") for k in (11, 13, 17)]
for sp in CASTF + [GRAMANI, DEVAVATI] + WIVES + DEV + RISHI + RAK: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
BRO = ("malyavan", "sumali", "mali")

# ---------------- places, painted once
def wgrad(c, stops, y0, y1):
    c.save(); c.translate(-240, 0); c.scale((W + 480) / W, 1); vgrad(c, stops, y0, y1); c.restore()
def cloudbank(c, r, n, y0, y1, rgb, a=.85, k0=.8, k1=1.5):
    for i in range(n): x, y, k = r.uniform(-200, W + 200), r.uniform(y0, y1), r.uniform(k0, k1); [c.drawCircle(x + q * 70 * k, y - abs(q) * 16 * k, 84 * k, fill(rgb, a)) for q in range(-2, 3)]
def p_raatshikhar(c):
    """Hook: a black rock spur under a burning red night sky."""
    r = random.Random(501); wgrad(c, [(0, (14, 4, 20)), (.4, (70, 12, 30)), (.7, (200, 60, 30)), (1, (30, 8, 16))], -240, H + 240); stars(c, r, 60, 500)
    glow(c, 540, 1000, 700, (255, 90, 40), .5)
    mountains(c, r, 1150, 260, (50, 14, 30), None)
    shape(c, poly([(-240, 1360), (-60, 1240), (200, 1200), (540, 1180), (880, 1200), (1140, 1240), (1320, 1360), (1320, H + 240), (-240, H + 240)]), (30, 10, 20), 6)
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1260, 1900); c.drawLine(x, y, x + r.uniform(40, 120), y + r.uniform(-10, 10), line((80, 30, 40), 4, .6))
def p_gandharv(c):
    """The Gandharva's palace in the clouds: pink-blue sky, white pillars, garlands."""
    r = random.Random(511); wgrad(c, [(0, (120, 170, 240)), (.55, (250, 200, 230)), (1, (255, 240, 220))], -240, H + 240)
    glow(c, 540, 700, 700, (255, 250, 240), .7); cloudbank(c, r, 10, 300, 900, (255, 255, 255), .8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1330, W + 240, H + 240), fill((246, 226, 236)))
    for i in range(12): c.drawLine(-240, 1360 + i * 50, W + 240, 1360 + i * 50, line((220, 190, 210), 3, .6))
    for x in (-80, 160, 920, 1160): pillar(c, x, 200, 1340, 46, (250, 246, 240), (240, 190, 90))
    arch(c, 540, 560, 500, 420, (240, 190, 90))
    for i in range(14): a = i / 13; x = -60 + 1200 * a; y = 230 + 120 * sin(pi * a); c.drawCircle(x, y, 18, fill((255, 120, 160) if i % 2 else (255, 220, 90)))
    cloudbank(c, r, 8, 1500, 1900, (255, 255, 255), .7, 1.2, 1.8)
def p_agnishala(c):
    """Dark hall with three fire altars: the three sacred fires."""
    r = random.Random(521); wgrad(c, [(0, (20, 10, 24)), (.6, (60, 24, 30)), (1, (30, 14, 18))], -240, H + 240)
    for x in (60, 1020): pillar(c, x, 100, 1340, 50, (70, 40, 46), (170, 110, 50))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1330, W + 240, H + 240), fill((50, 30, 30)))
    for i in range(10): c.drawLine(-240, 1350 + i * 60, W + 240, 1350 + i * 60, line((80, 50, 44), 3, .6))
def p_meru5(c):
    """Meru at dusk: a tall golden-violet peak, mist below, a flat ledge for the penance."""
    r = random.Random(531); wgrad(c, [(0, (40, 30, 90)), (.5, (180, 90, 140)), (.75, (250, 170, 110)), (1, (120, 70, 90))], -240, H + 240); stars(c, r, 50, 450)
    shape(c, poly([(-240, 1300), (100, 900), (300, 600), (460, 330), (540, 180), (620, 330), (780, 600), (980, 900), (1320, 1300)]), (200, 140, 80), 7)
    c.drawPath(poly([(540, 180), (620, 330), (780, 600), (980, 900), (1320, 1300), (640, 1300)]), fill((90, 40, 80), .35))
    c.drawPath(poly([(460, 330), (540, 180), (620, 330), (580, 320), (540, 360), (500, 320)]), fill((255, 240, 220)))
    cloudbank(c, r, 8, 1050, 1250, (240, 200, 220), .7)
    shape(c, smooth([(-240, 1350), (200, 1310), (540, 1300), (880, 1310), (1320, 1350), (1320, H + 240), (-240, H + 240)]), (110, 80, 90), 6)
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1360, 1900); c.drawLine(x, y, x + r.uniform(30, 90), y + r.uniform(-6, 6), line((90, 64, 76), 4, .6))
def p_devlok(c):
    """Heaven: gold sky, cloud floor, far white palaces."""
    r = random.Random(541); wgrad(c, [(0, (255, 190, 90)), (.5, (255, 230, 170)), (1, (255, 246, 220))], -240, H + 240); glow(c, 540, 500, 600, (255, 255, 240), .8)
    for x, h in ((140, 380), (300, 520), (540, 640), (780, 480), (960, 360)):
        c.drawRect(skia.Rect.MakeLTRB(x - 50, 1100 - h, x + 50, 1100), fill((255, 250, 240))); c.drawPath(smooth([(x - 60, 1104 - h), (x, 1000 - h), (x + 60, 1104 - h)]), fill((250, 210, 110)))
    cloudbank(c, r, 16, 1050, 1300, (255, 255, 255), .95, 1.0, 1.6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((255, 250, 244)))
    cloudbank(c, r, 10, 1500, 1900, (240, 236, 250), .9, 1.2, 1.8)
def p_shilpshala(c):
    """Vishvakarma's workshop: stone yard, half-built pillars, plans on the wall, sunlight."""
    r = random.Random(551); wgrad(c, [(0, (150, 110, 80)), (1, (230, 190, 140))], -240, H + 240)
    for i in range(6): c.drawRect(skia.Rect.MakeLTRB(-240, 200 + i * 180, W + 240, 206 + i * 180), fill((130, 94, 70), .5))
    c.drawRect(skia.Rect.MakeLTRB(300, 250, 780, 700), fill((240, 226, 190))); c.drawRect(skia.Rect.MakeLTRB(300, 250, 780, 700), line((120, 80, 50), 8))
    for i in range(5): c.drawLine(330 + i * 100, 640, 330 + i * 100, 420 - 40 * (i % 3), line((60, 90, 160), 6))
    c.drawPath(smooth([(320, 420), (540, 300), (760, 420)], False), line((60, 90, 160), 6))
    glow(c, 200, 300, 500, (255, 240, 200), .5)
    for x, h in ((80, 700), (1000, 500)): pillar(c, x, 1340 - h, 1340, 44, (210, 190, 160), (200, 150, 80))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1330, W + 240, H + 240), fill((170, 140, 110)))
    for _ in range(16): x, y = r.uniform(-200, W + 200), r.uniform(1380, 1900); c.drawRect(skia.Rect.MakeXYWH(x, y, r.uniform(60, 140), r.uniform(30, 60)), fill((190, 166, 136)))
def p_lanka5(c):
    """Golden Lanka on Trikut, seen across the southern sea in evening light."""
    r = random.Random(561); wgrad(c, [(0, (60, 40, 120)), (.45, (240, 120, 90)), (.62, (255, 200, 120)), (1, (40, 90, 140))], -240, H + 240); stars(c, r, 40, 300)
    glow(c, 540, 760, 700, (255, 220, 140), .6)
    shape(c, poly([(-240, 1180), (100, 980), (250, 800), (340, 880), (440, 760), (540, 650), (650, 760), (740, 860), (840, 790), (980, 980), (1320, 1180)]), (110, 80, 90), 6)
    city(c, r, 540, 470, 300); glow(c, 540, 600, 400, (255, 210, 90), .35)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1170, W + 240, H + 240), fill((30, 80, 130)))
    for y in range(1190, 1420, 18): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(200, 500), y, line((255, 200, 140), 4, .4))
    c.drawPath(smooth([(-240, 1380), (200, 1340), (600, 1350), (1000, 1330), (1320, 1360), (1320, H + 240), (-240, H + 240)]), fill((200, 160, 110)))
def p_lankadwar(c):
    """Close at Lanka's gold gate: wall, moat, the gate arch."""
    r = random.Random(571); wgrad(c, [(0, (250, 150, 80)), (1, (255, 220, 150))], -240, H + 240)
    c.drawRect(skia.Rect.MakeLTRB(-240, 500, W + 240, 1300), fill((236, 176, 50)))
    for i in range(30): c.drawRect(skia.Rect.MakeXYWH(-240 + i * 56, 460, 34, 44), fill((236, 176, 50)))
    for i in range(14): c.drawLine(-240 + i * 120, 520, -240 + i * 120, 1300, line((200, 140, 40), 4))
    c.drawPath(smooth([(330, 1300), (330, 820), (440, 640), (540, 600), (640, 640), (750, 820), (750, 1300)]), fill((70, 30, 30)))
    c.drawPath(smooth([(330, 1300), (330, 820), (440, 640), (540, 600), (640, 640), (750, 820), (750, 1300)], False), line((255, 220, 90), 22))
    for x in (250, 830): c.drawPath(smooth([(x - 60, 470), (x, 300), (x + 60, 470)]), fill((255, 210, 80))); c.drawCircle(x, 290, 14, fill((40, 180, 120)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, 1360), fill((40, 100, 140)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((190, 150, 100)))
def p_vivahraat(c):
    """Night wedding pavilion under the stars (Uttara Phalguni), lamps and marigolds."""
    r = random.Random(581); wgrad(c, [(0, (10, 14, 50)), (.7, (50, 30, 90)), (1, (90, 40, 60))], -240, H + 240); stars(c, r, 160, 900)
    for i, (x, y) in enumerate(((760, 240), (820, 300))): glow(c, x, y, 60, (255, 250, 220), .9); c.drawCircle(x, y, 8, fill((255, 255, 240)))
    for x in (40, 1040): pillar(c, x, 360, 1340, 34, (200, 50, 60), (250, 200, 70))
    c.drawPath(smooth([(-40, 380), (540, 260), (1120, 380)], False), line((250, 140, 40), 30))
    for i in range(22): a = i / 21; c.drawCircle(-40 + 1160 * a, 390 - 120 * sin(pi * a) + 30, 14, fill((255, 150, 30) if i % 2 else (255, 220, 60)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1330, W + 240, H + 240), fill((110, 40, 50)))
    c.drawOval(skia.Rect.MakeLTRB(200, 1360, 880, 1520), fill((200, 60, 60), .5))
def p_yagyavan(c):
    """Forest hermitage at dusk with a yagya altar."""
    r = random.Random(591); sky(c, (60, 60, 120), (250, 160, 110), 1200); glow(c, 540, 900, 500, (255, 170, 90), .5)
    mountains(c, r, 1100, 220, (80, 70, 110), None)
    for x in (-40, 140, 960, 1120): tree(c, x, 1330, 640, r, (40, 90, 60))
    ground(c, (90, 80, 50), (170, 150, 90), r, grass=(70, 110, 50))
def p_kailashraat(c):
    """End: a far snowy peak glowing in the night, a long path up."""
    r = random.Random(601); wgrad(c, [(0, (6, 10, 40)), (.6, (30, 40, 90)), (1, (10, 14, 30))], -240, H + 240); stars(c, r, 200, 1000)
    glow(c, 540, 600, 500, (180, 210, 255), .6)
    shape(c, poly([(-240, 1250), (200, 900), (420, 600), (540, 470), (660, 600), (880, 900), (1320, 1250)]), (70, 90, 140), 6)
    c.drawPath(poly([(420, 600), (540, 470), (660, 600), (600, 590), (540, 640), (480, 590)]), fill((240, 246, 255)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1240, W + 240, H + 240), fill((24, 30, 50)))
    c.drawPath(smooth([(360, H + 240), (500, 1500), (540, 1250), (580, 1500), (720, H + 240)]), fill((60, 70, 100), .7))

# ---------------- things
def fire(c, x, y, k, T, rgb=(255, 140, 40)):
    """A sacred fire on a small altar."""
    c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, -80, 260, rgb, .7)
    for i in range(5):
        h = 150 + 40 * sin(T * 9 + i * 1.7); dx = (i - 2) * 22
        c.drawPath(smooth([(dx - 40, 0), (dx - 20, -h * .5), (dx + 6 * sin(T * 7 + i), -h), (dx + 24, -h * .5), (dx + 40, 0)]), fill(mix(rgb, (255, 240, 160), i / 5), .9))
    shape(c, poly([(-90, 0), (90, 0), (70, 50), (-70, 50)]), (130, 80, 60), 5); c.restore()
def quake(t, amp=14): return amp * sin(t * 47), amp * .6 * sin(t * 61 + 1)
def silhouette(c, who, x, s, T, d=1, y=GY + 30, rim=(255, 120, 60), pose_n="stand", weapon=False):
    shadow_of(c, lambda: stand(c, who, pose_n, x, T, s, d, y, weapon=weapon, shadow=False), a=.95, rim=rim)
def flee(c, who, x, T, s, d, y, k=1.):
    """A small figure in the sky, running away (no harm shown)."""
    f = lambda q: (lambda u: dict(POSE["run"], x=x - d * q * 300, f1x=90 * sin(u * 10), f2x=-90 * sin(u * 10), f1y=max(0., 40 * cos(u * 10)), f2y=max(0., -40 * cos(u * 10)), a1u=-10 + 50 * sin(u * 10), a2u=40 - 50 * sin(u * 10)))(T - q)
    body(c, rig.CAST[who], f(0), y, s, d, T, 0, "sad", past=f, weapon=False, shadow=False)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(1.25, 1.3)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.08 - .08 * u, 540, 1040 - 30 * u); bg(c, "raat", p_raatshikhar, 30 * sin(T * .6))
    b = ss((t - 1.25) / .4)
    for i in range(2): bolt(c, T, int(t * 7) + i * 5, 200 + 680 * i, -100, 800, .8 * max(0., sin(t * 8 + i * 2)))
    for i, x in enumerate((340, 650, 900)): flee(c, DEV[i]["name"].lower().replace(" ", ""), x + 300 * u * (1 + i * .3), T + i, .34, 1, 560 + i * 130)
    if b > 0: aura(c, 540, 1060, T, 700 * b, (255, 110, 60))
    for who, x, s in (("malyavan", 180, .64), ("sumali", 520, .76), ("mali", 910, .64)):
        d = 1 if x < 540 else -1; ps = "hero" if who == "sumali" else "guard"
        if b < 1: c.saveLayerAlpha(None, int(255 * (1 - b))); silhouette(c, who, x, s, T, d, GY + 40, pose_n=ps, weapon=True); c.restore()
        if b > 0: c.saveLayerAlpha(None, int(255 * b)); stand(c, who, ps, x, T, s, d, GY + 40, weapon=True); c.restore()
    c.drawPaint(fill((255, 230, 200), .8 * max(0., 1 - abs(t - 1.25) / .15))); embers(c, T, 50, (255, 120, 60)); vig(c)
def s_vivah(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 - .08 * u, 520 + 40 * u, 1040); bg(c, "gandharv", p_gandharv, 40 - 80 * u)
    stand(c, "gramani", "talk", 170, T, .8, 1, GY + 20, weapon=False, a1u=60 + 15 * sin(T * 2), a1f=130, head=6)
    stand(c, "devavati", "namaste", 530, T, .78, 1, GY + 30, weapon=False, head=16)
    stand(c, "sukesh", "namaste" if t > D * .4 else "stand", 890, T, .82, -1, GY + 30, weapon=False, head=8)
    sparkle(c, T, 10, 51, 350, 700, 800, 1100); petals(c, T, 40, 53); vig(c)
def s_putra(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1020); bg(c, "agni", p_agnishala, 30 - 60 * u)
    for i, (who, x) in enumerate(zip(BRO, (190, 540, 890))):
        k = ss((t - .3 - i * D * .22) / .5); fire(c, x, 900, .6 + .3 * k, T + i)
        if k > 0:
            c.save(); c.translate(0, 160 * (1 - k)); c.saveLayerAlpha(None, int(255 * k)); stand(c, who, "hero", x, T + i, .66, 1 if x <= 540 else -1, GY + 40, weapon=True); c.restore(); c.restore()
            c.drawPaint(fill((255, 220, 160), .4 * max(0., 1 - (t - .3 - i * D * .22) / .25)))
    embers(c, T, 40, (255, 170, 70)); vig(c)
def s_tap(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .22 * u, 540, 1100 - 60 * u); bg(c, "meru", p_meru5, 0, 40 * u); c.drawPaint(fill((10, 6, 30), .35 * u))
    aura(c, 540, 1100, T, 300 + 380 * u, (255, 150, 90))
    for i, (who, x) in enumerate(zip(BRO, (250, 540, 830))): seated(c, who, x, 1440, .66, 1 if x <= 540 else -1, T + i * .7, 0, "n")
    sparkle(c, T, 14, 57, 150, 930, 500, 1000); embers(c, T, 26, (255, 200, 120)); vig(c)
def s_kaanp(c, t, D, tk, T):
    h = D * .5; v = ss((t - h) / (D * .4))
    if t < h: qx, qy = quake(t, 16 * (1 - t / h * .3)); c.translate(qx, qy)
    cam(c, 1.0, 540, 1000); bg(c, "meru", p_meru5, 0, 40)
    if t < h:
        for i in range(3): bolt(c, T, int(t * 9) + i * 3, 160 + 380 * i, -100, 700, .7 * max(0., sin(t * 10 + i)))
    for i in range(18):
        a = i * pi / 9 + T * .2; c.drawPath(poly([(540, 560), (540 + cos(a) * 1600, 560 + sin(a) * 1600), (540 + cos(a + .07) * 1600, 560 + sin(a + .07) * 1600)]), fill((255, 250, 220), .22 * v))
    if v > 0: yb = 200 + 560 * v; stand(c, "brahma", "stand", 540, T, .62, 1, yb, weapon=True, a1u=100, a1f=150, shadow=False); lotus_seat(c, 540, yb + 10, .7, T)
    for i, (who, x) in enumerate(zip(BRO, (230, 540, 850))): seated(c, who, x, 1460, .56, 1 if x <= 540 else -1, T + i * .7, 0, "n")
    embers(c, T, 30, (255, 230, 170)); vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 560, 1020); bg(c, "meru", p_meru5, -40, 40); aura(c, 800, 900, T, 520, (255, 236, 180))
    stand(c, "brahma", "talk", 800, T, .84, -1, 1180, talk=tk.get("B", 0), weapon=True, a1u=110 + 20 * sin(T * 2), a1f=150, shadow=False); lotus_seat(c, 800, 1190, .8, T)
    for i, (who, x) in enumerate(zip(BRO, (150, 320, 490))): stand(c, who, "namaste", x + 5 * sin(T * 20 + i), T + i, .54, 1, GY + 40, weapon=False, head=18)
    petals(c, T, 20, 61); vig(c)
def s_maang(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .08 * u, 520, 1060); bg(c, "meru", p_meru5, 60, 40); aura(c, 520, 1000, T, 380, (200, 160, 255))
    stand(c, "sumali", "namaste", 170, T, .66, 1, GY + 30, weapon=False, head=10); stand(c, "mali", "namaste", 880, T, .62, -1, GY + 30, weapon=False, head=10)
    stand(c, "malyavan", "talk", 520, T, .8, 1, GY + 30, talk=tk.get("Y", 0), weapon=False, a1u=80 + 30 * sin(T * 2.4), a1f=110)
    k = (t / D); sparkle(c, T, 4 + int(14 * k), 63, 250, 650, 500, 900); vig(c)
def s_trast(c, t, D, tk, T):
    u = ss(t / D); sx, sy = punchcam(t, [(.3, 1.)]); c.translate(sx, sy); cam(c, 1.0, 540 + 160 * u, 1000); bg(c, "devlok", p_devlok, -60 * u)
    for i, n in enumerate(("dev2", "dev6", "rishi4", "dev9")): flee(c, n, 680 + i * 170 + 520 * u, T + i * .3, .54, 1, GY + 10 - (i % 2) * 40)
    for i, who in enumerate(BRO): x = -120 + i * 230 + 520 * u; stand(c, who, "guard", x, T + i, .6, 1, GY + 50, weapon=True)
    clouds(c, T, 300, 5, 67, (255, 255, 255), .6, 1300, 1800); embers(c, T, 20, (255, 140, 60)); vig(c)
def s_bhavan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.1 - .06 * u, 560, 1040); bg(c, "shilp", p_shilpshala, 40 - 60 * u)
    stand(c, "vishvakarma", "stand", 830, T, .8, -1, GY + 20, weapon=True, head=8)
    stand(c, "sumali", "point", 380, T, .86, 1, GY + 30, talk=tk.get("U", 0), weapon=False, a1u=80 + 10 * sin(T * 3))
    stand(c, "malyavan", "stand", 190, T, .7, 1, GY + 20, weapon=False); dust(c, 600, GY, T, 6, 400); vig(c)
def s_vishva(c, t, D, tk, T):
    h = D * .42
    if t < h:
        u = ss(t / h); cam(c, 1.2 + .1 * u, 700, 1000); bg(c, "shilp", p_shilpshala, -40)
        stand(c, "vishvakarma", "talk", 720, T, .86, -1, GY + 20, talk=tk.get("V", 0), weapon=True, a1u=100 + 20 * sin(T * 2), a1f=140)
        stand(c, "mali", "stand", 350, T, .7, 1, GY + 30, weapon=False, head=-6); sparkle(c, T, 10, 71, 300, 900, 300, 700)
    else:
        q = t - h; u = ss(q / (D - h)); cam(c, 1.0 + .08 * u, 540, 820 + 160 * u); bg(c, "lanka", p_lanka5, 0, -60 + 60 * u)
        sparkle(c, T, 20, 73, 200, 880, 300, 800); c.drawPaint(fill((255, 240, 200), 1 - ss(q / .35)))
    vig(c)
def s_basna(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1030); bg(c, "dwar", p_lankadwar, 40 - 80 * u)
    for i, n in enumerate(("rakshas11", "rakshas13", "rakshas17", "rakshas11", "rakshas13")):
        x = -500 + i * 230 + 900 * ((t / D) % 1 * .0 + u); f = lambda q: (lambda s: dict(live(pose("stand", x=x - q * 160, lean=8, f1x=60 * sin(s * 6), f2x=-60 * sin(s * 6), f1y=max(0., 24 * cos(s * 6)), f2y=max(0., -24 * cos(s * 6))), s)))(T + i - q)
        if -200 < x < 1300: body(c, rig.CAST[n], f(0), GY + 20, .6, 1, T + i, 0, "n", past=f, weapon=True)
    for i, who in enumerate(BRO): stand(c, who, "hero", 250 + i * 290, T + i, .7, 1, GY + 50, weapon=True)
    petals(c, T, 26, 77); sparkle(c, T, 10, 79, 100, 980, 400, 900); vig(c)
def s_vivah3(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 540 - 30 * u, 1040); bg(c, "vivah", p_vivahraat, 30 - 60 * u)
    for i, (who, wife) in enumerate(zip(BRO, ("vadhu1", "vadhu2", "vadhu3"))):
        stand(c, who, "namaste", 150 + i * 140, T + i, .5, 1, GY + 40 - i * 10, weapon=False, head=10); stand(c, wife, "namaste", 650 + i * 140, T + i, .48, -1, GY + 20 + i * 10, weapon=False, head=14)
    fire(c, 540, 1420, .5, T); petals(c, T, 40, 81); vig(c)
def s_santaan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.05 + .08 * u, 540, 1040); bg(c, "vivah", p_vivahraat, -40, 0); c.drawPaint(fill((10, 6, 30), .3))
    stand(c, "sumali", "hero", 540, T, .82, 1, GY + 20, weapon=True)
    for i, x in enumerate((140, 300, 780, 940)):
        k = ss((t - .3 - i * .4) / .5)
        if k > 0: c.save(); c.translate(0, 120 * (1 - k)); c.saveLayerAlpha(None, int(255 * k)); silhouette(c, ("rakshas11", "rakshas13", "rakshas17", "rakshas13")[i], x, .48, T + i, 1 if x < 540 else -1, GY + 60, rim=(255, 200, 120)); c.restore(); c.restore()
    k = ss((t - D * .72) / .5)
    if k > 0: aura(c, 540, 700, T, 300 * k, (255, 120, 200))
    embers(c, T, 26, (255, 200, 150)); vig(c)
def s_yagya(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1040); bg(c, "yagya", p_yagyavan, 30 - 60 * u)
    g = ss((t - .4) / 1.2); c.drawPaint(fill((40, 0, 30), .4 * g))
    for i, who in enumerate(BRO):
        c.save(); c.translate(0, -200 * (1 - g)); c.saveLayerAlpha(None, int(220 * g)); silhouette(c, who, 230 + i * 310, 1.25, T + i, 1, 900, rim=(255, 70, 50), pose_n="roar", weapon=True); c.restore(); c.restore()
    fire(c, 540, 1440, .6 + .2 * (1 - g), T, (255, 140, 40) if g < .6 else (200, 90, 60))
    stand(c, "rishi4", "stand", 230, T, .7, 1, GY + 40, weapon=True, lean=-10 * g, head=-14); stand(c, "rishi7", "stand", 860, T, .7, -1, GY + 40, weapon=True, lean=-10 * g, head=-14)
    embers(c, T, 30, (255, 120, 60)); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .12 * u, 540, 1000); bg(c, "kailash", p_kailashraat, 0, 40 - 80 * u); aura(c, 540, 560, T, 360, (180, 210, 255))
    for i, n in enumerate(("dev2", "rishi4", "dev6")):
        x = 300 + i * 240 + 20 * sin(T + i); y = 1420 - 120 * u - i * 10
        f = lambda q: (lambda s: dict(live(pose("stand", x=x, lean=6, head=-20, f1x=40 * sin(s * 4), f2x=-40 * sin(s * 4)), s)))(T + i - q)
        body(c, rig.CAST[n], f(0), y, .5, 1, T, 0, "n", past=f, weapon=False)
    sparkle(c, T, 16, 83, 300, 800, 400, 700); vig(c)
    c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N, AG, BR = (S, "+2%", "+0Hz"), (M, "-8%", "-14Hz"), (M, "-12%", "-12Hz")
MY, SU, VK = (M, "-6%", "-22Hz"), (M, "-4%", "-28Hz"), (M, "-2%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "तीन राक्षस भाई... जिनके डर से देवता भी भागने लगे! ये कौन थे?", "Teen rakshas bhai... jinke *darr* se devta bhi bhaagne lage! Ye *kaun* the?", pad=.4),
 L("vivah", "A", AG, "राम, गंधर्व ग्रामणी ने अपनी बेटी देववती का विवाह सुकेश से किया।", "Ram, gandharv Gramani ne apni beti *Devavati* ka vivah *Sukesh* se kiya.", pad=.3),
 L("putra", "N", N, "उनके तीन पुत्र हुए, तीन अग्नियों जैसे तेजस्वी: माल्यवान, सुमाली और माली!", "Unke teen putra hue, teen *agniyon* jaise tejasvi: *Malyavan, Sumali* aur *Mali!*", pad=.3),
 L("tap", "N", N, "पिता की शक्ति तप से आई थी, यह जानकर तीनों मेरु पर्वत पर घोर तप करने लगे।", "Pita ki shakti *tap* se aayi thi, yeh jaankar teeno *Meru parvat* par ghor tap karne lage.", pad=.3),
 L("kaanp", "N", N, "तप से तीनों लोक काँप उठे, और ब्रह्मा जी प्रकट हुए!", "Tap se *teeno lok* kaanp uthe, aur *Brahma ji* prakat hue!", pad=.3),
 L("brahma", "B", BR, "मैं वर देने वाला हूँ! बोलो, क्या चाहते हो?", "Main *var* dene wala hoon! Bolo, kya *chaahte* ho?", pad=.3),
 L("maang", "Y", MY, "हमें अजेय बना दीजिए, लंबी आयु दीजिए, और हम तीनों सदा एक रहें!", "Humein *ajey* bana dijiye, lambi aayu dijiye, aur hum teeno *sada ek* rahein!", pad=.3),
 L("trast", "N", N, "वर मिलते ही घमंड आ गया। तीनों देवताओं, ऋषियों और चारणों को सताने लगे।", "Var milte hi *ghamand* aa gaya. Teeno devtaon, rishiyon aur charanon ko *sataane* lage.", pad=.3),
 L("bhavan", "U", SU, "विश्वकर्मा! हमारे लिए महादेव के धाम जैसा भवन बनाओ!", "*Vishvakarma!* Hamare liye Mahadev ke *dhaam* jaisa bhavan banao!", pad=.3),
 L("vishva", "V", VK, "दक्षिण सागर तट पर, त्रिकूट पर्वत पर, इंद्र के लिए मैंने सोने की नगरी बनाई है: लंका!", "Dakshin sagar tat par, *Trikut* parvat par, Indra ke liye maine sone ki nagri banayi hai: *Lanka!*", pad=.4),
 L("basna", "N", N, "हज़ारों राक्षसों के साथ, तीनों भाई सोने की लंका में बस गए।", "Hazaaron rakshason ke saath, teeno bhai *sone ki Lanka* mein *bas* gaye.", pad=.3),
 L("vivah3", "N", N, "गंधर्वी नर्मदा ने अपनी तीन बेटियों का विवाह इन तीनों भाइयों से किया।", "Gandharvi *Narmada* ne apni teen betiyon ka *vivah* in teeno bhaiyon se kiya.", pad=.3),
 L("santaan", "N", N, "और सुमाली की संतानों में थे प्रहस्त, धूम्राक्ष... और कैकसी! यह नाम याद रखना।", "Aur Sumali ki santaanon mein the *Prahast,* Dhumraksh... aur *Kaikasi!* Yeh naam yaad rakhna.", pad=.4),
 L("yagya", "N", N, "बल के नशे में, ये सैकड़ों राक्षस ऋषियों के यज्ञ बिगाड़ने लगे।", "Bal ke *nashe* mein, ye saikdon rakshas rishiyon ke *yagya* bigaadne lage.", pad=.5),
 L("end", "N", N, "अगले भाग में: दुखी देवता पहुँचे शिव जी और विष्णु जी की शरण में!", "Agle bhaag mein: dukhi devta pahunche *Shiv ji* aur *Vishnu ji* ki sharan mein!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, vivah=0, putra=2, tap=1, kaanp=3, brahma=1, maang=1, trast=2, bhavan=1, vishva=2, basna=2, vivah3=0, santaan=1, yagya=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((87, .3), (130, .2), (174, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .35 * q + f))
    sc = [349, 392, 415, 523, 587, 698]; r = random.Random(15)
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
        if n == "hook": au.add(f, s + .05, boom(1.4), .7); au.add(f, s + 1.25, boom(1.6), .9); au.add(f, s + 1.3, au.bell(660, 2.5), .4)
        if n in ("vivah", "vivah3"): au.add(f, s + .1, au.bell(880, 2.5), .35); au.add(f, s + .6, au.bell(1100, 2.5), .25)
        if n == "putra":
            for i in range(3): au.add(f, s + .3 + i * D * .22, boom(.9), .5)
        if n == "tap": au.add(f, s + .2, au.sweep(150, 500, 2.5, 3), .2)
        if n == "kaanp": au.add(f, s + .05, boom(2.0), .9); au.add(f, s + D * .5, au.bell(990, 3), .45)
        if n == "brahma": au.add(f, s + .1, au.bell(660, 2.5), .3)
        if n == "trast": au.add(f, s + .3, boom(1.0), .6); wh(s + .4, .4, 1.0)
        if n == "vishva": au.add(f, s + D * .42, au.sweep(300, 1200, 1.8, 3), .3); au.add(f, s + D * .44, au.bell(880, 3), .45)
        if n == "basna": au.add(f, s + .2, boom(1.0), .5)
        if n == "santaan": au.add(f, s + D * .72, au.bell(523, 3), .45)
        if n == "yagya": au.add(f, s + .4, boom(1.4), .7)
        if n == "end": au.add(f, s + .2, au.bell(440, 3), .4)
if __name__ == "__main__": run("bhaag005", LINES, SH, ("RAMAYAN  |  BHAAG 5", "MALYAVAN, SUMALI, MALI"), mus, fx)
