"""Ramayan bhaag 56 (Baal kaand, sarg 5): King Dasaratha's kingdom and capital. On the banks of the Sarayu lay Koshala,
and in it Ayodhya, founded by Manu; Dasaratha dwelt there in splendour as Indra in heaven. Highways sprinkled with
water and strewn with flowers; gilded palaces set with gems, domes like mountain peaks, houses resounding with music;
elephants, horses, merchants from many lands trading in peace. Strong fortifications and a deep moat that no enemy
by any expedient could penetrate; archers able to pierce a target by sound alone, who do not slay a fleeing foe.
(Sagara's sons, camels and mules, the tigers and lions slain, the sages and Veda scholars are left out.)
Script: scripts/056.md. Dashrath from the cast (unchanged); archer, enemy soldier, citizens, singer, merchants are
nameless (factory / one-off specs). 60 fps.
    python engine/bhaag056.py preview   -> out/preview_bhaag056.jpg
    python engine/bhaag056.py           -> out/sample_bhaag056.mp4
"""
import lab, rig
from math import atan2
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, live
import factory as fa
from front import front
import bhaag021                      # registers the veena (fa.WEAPONS["veena"])
from bhaag021 import haathi
from bhaag008 import ghoda
from bhaag001 import petals, p_sabha, seated, arch, gate_arc
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["dashrath"] = fa.make(BY["Dashrath"])
DH = fa.auto("sainik", 5601, CASTF, "Ayodhya dhanurdhar"); DH.update(weapon="bow", cloth=(230, 170, 50), crown="helmet", eyes="calm")
SH_ = fa.auto("sainik", 5602, CASTF, "Dushman sainik"); SH_.update(weapon="khadga", cloth=(70, 60, 80), crown="helmet")
rig.CAST["dhanu"] = fa.make(DH); rig.CAST["shatru"] = fa.make(SH_)
def person(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", skin="wheat", hair="short", beard="moustache", crown="turban",
              tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[60, 140, 200], edge=[250, 200, 70], jewel=[220, 60, 80],
              weapon="none", pose="stand", size=1.0); sp.update(k); rig.CAST[key] = fa.make(sp)
    if sp["weapon"] == "none": rig.CAST[key]["weapon"] = None
person("nagrik", cloth=[60, 140, 200])
person("nari", sex="f", age="young", hair="braid", beard="none", crown="none", tilak="dot", top="blouse", lower="saree", cloth=[230, 80, 120], skin="fair")
person("gayak", hair="long", beard="short", crown="none", cloth=[250, 236, 210], edge=[230, 120, 40], weapon="veena", skin="brown")
person("vyapari", beard="short", top="robe", lower="long", cloth=[200, 110, 40], jewel=[60, 180, 120])
person("vyapari2", age="old", beard="long", hair_rgb=[220, 216, 206], top="robe", lower="long", cloth=[90, 70, 160], skin="brown")
person("praja", age="old", beard="long", hair_rgb=[230, 226, 216], cloth=[240, 200, 60], skin="brown")

# ---------------- places, painted once
GOLDC = (250, 196, 60)
def dome(c, x, y, w, rgb=GOLDC):
    shape(c, smooth([(x - w, y), (x - w * .9, y - w * .7), (x, y - w * 1.5), (x + w * .9, y - w * .7), (x + w, y)]), rgb, 5)
    c.drawLine(x, y - w * 1.5, x, y - w * 1.5 - 60, line((150, 100, 40), 5))
def tower(c, x, base, h, w, wall, gold=GOLDC, gems=True):
    shape(c, poly([(x - w, base), (x - w, base - h), (x + w, base - h), (x + w, base)]), wall, 5)
    dome(c, x, base - h, w * 1.1, gold)
    if gems:
        for k in range(int(h // 130)): shape(c, smooth([(x, base - h + 50 + k * 130), (x + 16, base - h + 76 + k * 130), (x, base - h + 102 + k * 130), (x - 16, base - h + 76 + k * 130)]), (40, 170, 200) if k % 2 else (220, 50, 80), 3)
def mango(c, r, x, y, k=1., rgb=(60, 130, 60)):
    c.drawLine(x, y, x, y - 120 * k, line((90, 60, 40), 18 * k))
    for i in range(6): c.drawCircle(x + r.uniform(-90, 90) * k, y - 150 * k + r.uniform(-70, 40) * k, r.uniform(60, 90) * k, fill(mix(rgb, (30, 80, 40), r.random() * .4)))
def p_burj(c):
    """On Ayodhya's wall at dusk: a crenellated walkway, a gold-domed tower, the plain and groves far below."""
    r = random.Random(5601); wgrad(c, [(0, (60, 40, 110)), (.45, (230, 110, 80)), (.62, (255, 190, 120)), (1, (120, 70, 60))], -320, H + 320)
    glow(c, 300, 1000, 420, (255, 220, 150), .6)
    for i in range(16): mango(c, r, -300 + i * 110, 1180 + r.uniform(-10, 20), .55, (70, 90, 60))
    tower(c, 940, 1260, 760, 120, (246, 228, 196))
    shape(c, poly([(-320, 1400), (-320, 1150), (W + 320, 1150), (W + 320, 1400)]), (236, 214, 176), 6)
    for i in range(24): x = -320 + i * 80; c.drawRect(R(x, 1090, x + 46, 1152), fill((236, 214, 176))); c.drawRect(R(x, 1090, x + 46, 1152), line(INK, 4))
    c.drawLine(-320, 1220, W + 320, 1220, line((220, 170, 60), 10))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((200, 170, 130)))
    for i in range(8): c.drawLine(-320 + i * 220, 1400, -420 + i * 260, H + 320, line((170, 140, 100), 4, .6))
def p_saryu(c):
    """The Sarayu in morning light; across it golden Ayodhya with its girdle of mango groves; a stone ghat below."""
    r = random.Random(5602); wgrad(c, [(0, (90, 150, 230)), (.4, (220, 230, 245)), (.55, (255, 226, 180)), (1, (90, 140, 190))], -320, H + 320)
    glow(c, 760, 760, 380, (255, 240, 200), .8)
    for x, h, w in ((40, 420, 70), (230, 560, 90), (540, 700, 120), (820, 540, 90), (1030, 440, 70), (390, 380, 60), (690, 400, 60)):
        tower(c, x, 1000, h, w, (250, 236, 210), gems=False)
    shape(c, poly([(-320, 1010), (-320, 880), (W + 320, 880), (W + 320, 1010)]), (246, 228, 200), 5)
    for i in range(22): mango(c, r, -300 + i * 80, 1060, .6)
    c.drawRect(R(-320, 1060, W + 320, 1560), fill((70, 140, 190)))
    c.drawRect(R(-320, 1060, W + 320, 1100), fill((120, 180, 210)))
    for k in range(4): c.drawRect(R(-320, 1560 + k * 70, W + 320, 1630 + k * 70), fill(mix((226, 200, 160), (170, 130, 100), k * .2))); c.drawLine(-320, 1560 + k * 70, W + 320, 1560 + k * 70, line(INK, 4, .6))
def p_marg(c):
    """The royal highway: tall houses with high arched porticos and flags on both sides, a gold palace at the end, the
    road strewn with flowers."""
    r = random.Random(5603); wgrad(c, [(0, (80, 150, 230)), (.5, (240, 226, 200)), (1, (230, 200, 160))], -320, H + 320)
    tower(c, 540, 1060, 620, 130, (250, 230, 190)); tower(c, 330, 1060, 420, 80, (246, 224, 186)); tower(c, 750, 1060, 420, 80, (246, 224, 186))
    for d in (-1, 1):
        for i in range(3):
            x = 540 + d * (380 + i * 260); h = 640 + i * 90; w = 120 + i * 20
            shape(c, poly([(x - w, 1330), (x - w, 1330 - h), (x + w, 1330 - h), (x + w, 1330)]), mix((250, 226, 190), (230, 160, 120), i * .3), 6)
            arch(c, x, 1330, w * .6, h * .55, (200, 120, 60))
            shape(c, poly([(x - w - 20, 1330 - h), (x - w + 10, 1330 - h - 60), (x + w - 10, 1330 - h - 60), (x + w + 20, 1330 - h)]), (200, 70, 50), 5)
            c.drawLine(x, 1330 - h - 60, x, 1330 - h - 200, line((120, 80, 40), 6)); c.drawPath(poly([(x, 1330 - h - 200), (x - d * 100, 1330 - h - 175), (x, 1330 - h - 150)]), fill((255, 140, 30)))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((224, 196, 150)))
    c.drawPath(poly([(400, 1330), (680, 1330), (1100, H + 320), (-20, H + 320)]), fill((236, 214, 176)))
    for i in range(160):
        y = r.uniform(1340, 2200); c.drawCircle(r.uniform(-300, 1380), y, r.uniform(7, 15) * y / 1500, fill(r.choice([(255, 150, 30), (255, 210, 50), (230, 50, 80), (255, 255, 240)]), .9))
def p_mahal(c):
    """Close on a gilded palace: walls set with gems, domes like mountain peaks, a marble terrace."""
    r = random.Random(5604); wgrad(c, [(0, (110, 160, 240)), (.55, (255, 236, 200)), (1, (240, 220, 190))], -320, H + 320)
    cloudbank(c, r, 5, 100, 400, (255, 255, 255), .7, .8, 1.3)
    for x, h, w in ((90, 760, 110), (990, 760, 110), (540, 980, 170), (300, 600, 90), (780, 600, 90)): tower(c, x, 1300, h, w, (255, 214, 120) if w > 150 else (250, 232, 196))
    shape(c, poly([(-320, 1320), (-320, 1160), (W + 320, 1160), (W + 320, 1320)]), (255, 226, 150), 5)
    for i in range(22): x = -300 + i * 80; shape(c, smooth([(x, 1200), (x + 20, 1230), (x, 1260), (x - 20, 1230)]), r.choice([(40, 170, 200), (220, 50, 80), (60, 180, 90)]), 3)
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((246, 240, 230)))
    for i in range(8): c.drawLine(-320, 1360 + i * 90, W + 320, 1360 + i * 90, line((220, 210, 200), 3))
def p_haat(c):
    """A busy market street of Ayodhya: striped awnings, heaps of cloth, pots and fruit, houses behind."""
    r = random.Random(5605); wgrad(c, [(0, (90, 160, 230)), (.5, (250, 230, 200)), (1, (220, 190, 150))], -320, H + 320)
    for x in range(-280, 1400, 230): h = r.uniform(420, 620); shape(c, poly([(x - 100, 1040), (x - 100, 1040 - h), (x + 100, 1040 - h), (x + 100, 1040)]), mix((250, 226, 190), (230, 170, 130), r.random()), 5); dome(c, x, 1040 - h, 70, (240, 190, 70))
    c.drawRect(R(-320, 1040, W + 320, 1360), fill((236, 214, 176)))
    for i, x in enumerate(range(-300, 1400, 260)):
        cl = ((220, 60, 60), (60, 120, 200), (250, 180, 40), (60, 150, 90))[i % 4]
        for k in range(5): c.drawPath(poly([(x + k * 44, 1060), (x + k * 44 + 22, 1060), (x + k * 44 + 30, 1130), (x + k * 44 + 8, 1130)]), fill(cl if k % 2 else (255, 250, 240)))
        c.drawLine(x, 1060, x + 220, 1060, line(INK, 4))
        shape(c, poly([(x, 1360), (x, 1250), (x + 220, 1250), (x + 220, 1360)]), (160, 100, 60), 5)
        for k in range(4): c.drawCircle(x + 30 + k * 52, 1232, 26, fill(r.choice([(255, 140, 30), (220, 40, 60), (250, 220, 70), (120, 180, 60)])))
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((214, 186, 140)))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1400, 2200), r.uniform(6, 12), fill((190, 160, 120), .8))
def p_khai(c):
    """Ayodhya from outside at evening: a towering white wall with battlements and a gold gate tower, a deep moat."""
    r = random.Random(5606); wgrad(c, [(0, (40, 50, 120)), (.4, (200, 120, 110)), (.6, (250, 200, 150)), (1, (90, 110, 80))], -320, H + 320)
    for x, h in ((80, 560), (1000, 560)): tower(c, x, 1120, h, 110, (240, 224, 196))
    shape(c, poly([(-320, 1130), (-320, 560), (W + 320, 560), (W + 320, 1130)]), (236, 220, 190), 6)
    for i in range(30): x = -320 + i * 62; c.drawRect(R(x, 520, x + 34, 562), fill((236, 220, 190))); c.drawRect(R(x, 520, x + 34, 562), line(INK, 4))
    for y in (700, 860, 1010): c.drawLine(-320, y, W + 320, y, line((210, 190, 160), 4))
    tower(c, 540, 1130, 800, 150, (246, 230, 200))
    shape(c, poly(gate_arc(100, 830, 540, 960, 1130)), (110, 60, 40), 5); c.drawLine(540, 832, 540, 1130, line((70, 40, 30), 6))
    c.drawLine(-320, 640, W + 320, 640, line((230, 180, 60), 12))
    c.drawRect(R(-320, 1130, W + 320, 1340), fill((30, 70, 110)))
    c.drawRect(R(-320, 1130, W + 320, 1170), fill((20, 40, 70)))
    shape(c, poly([(-320, 1340), (-320, 1320), (W + 320, 1320), (W + 320, 1340)]), (120, 100, 70), 3)
    c.drawRect(R(-320, 1340, W + 320, H + 320), fill((110, 140, 80)))
    for i in range(50): x, y = r.uniform(-300, W + 300), r.uniform(1360, 2100); c.drawLine(x, y, x + 10, y - 26, line((70, 110, 50), 4))
def p_van(c):
    """The groves outside the city by night: deep blue, a moon, mango trees, thick bushes."""
    r = random.Random(5607); wgrad(c, [(0, (8, 12, 40)), (.6, (30, 40, 80)), (1, (20, 30, 40))], -320, H + 320)
    for i in range(70): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 900), r.uniform(2, 4), fill((255, 255, 240), r.uniform(.4, .9)))
    glow(c, 820, 420, 260, (220, 230, 255), .6); c.drawCircle(820, 420, 80, fill((240, 240, 230)))
    for i in range(9): mango(c, r, -260 + i * 200, 1260 + r.uniform(-40, 40), 1.1, (30, 60, 50))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((24, 40, 34)))
    for i in range(40): x, y = r.uniform(-300, W + 300), r.uniform(1320, 2100); c.drawLine(x, y, x + 12, y - 30, line((50, 80, 60), 4))

# ---------------- things
G = GY + 40
def hand(who, n, x, y, s, d, T, arm="a1", **k):
    """World place of the hand of a person drawn with stand(c, who, n, x, T, s, d, y, **k)."""
    v = live(pose(n, x=x, **k), T); J = solve(v, rig.CAST[who]["bulk"]); return world(J[arm][2], v, y, s, d)
def bowk(pull, up=0.): return dict(a1u=88 + 26 * up, a1f=90 + 26 * up, a2u=110 - 30 * pull + 18 * up, a2f=180 - 30 * pull)
def bowman(c, who, x, y, s, T, pull, d=1, mood="n", up=0., **k):
    """Shooting: bow arm forward, string hand drawn back by pull 0..1."""
    k.setdefault("head", -6 * up); stand(c, who, "guard", x, T, s, d, y, weapon=True, mood=mood, **bowk(pull, up), **k)
def baan(c, x0, y0, x1, y1, u, a=1.):
    """One arrow flying from (x0,y0) toward (x1,y1); u = 0..1 progress."""
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; q = atan2(y1 - y0, x1 - x0); dx, dy = cos(q), sin(q)
    c.drawLine(x - dx * 200, y - dy * 200, x, y, line((255, 230, 160), 12, .25 * a))
    c.drawLine(x - dx * 110, y - dy * 110, x, y, line((60, 30, 20), 6, a))
    c.drawPath(poly([(x + dx * 26, y + dy * 26), (x - dy * 12, y + dx * 12), (x + dy * 12, y - dx * 12)]), fill((230, 236, 255), a))
    for sgn in (-1, 1): c.drawLine(x - dx * 110, y - dy * 110, x - dx * 140 + sgn * dy * 16, y - dy * 140 - sgn * dx * 16, line((230, 60, 60), 5, a))
def flag(c, x, y, T, k=1., rgb=(255, 140, 30)):
    c.drawLine(x, y, x, y - 260 * k, line((120, 80, 40), 8 * k)); w = 150 * k
    c.drawPath(smooth([(x, y - 260 * k), (x + w * .5, y - 250 * k + 14 * sin(T * 6)), (x + w, y - 236 * k + 18 * sin(T * 6 + 1)), (x + w * .5, y - 205 * k + 14 * sin(T * 6 + 2)), (x, y - 190 * k)]), fill(rgb))
def birds(c, T, n=5, y=500, seed=5608):
    r = random.Random(seed)
    for i in range(n):
        x = (r.uniform(-200, 1200) + T * r.uniform(60, 120)) % 1500 - 200; yy = y + r.uniform(-120, 120) + 10 * sin(T + i); f = 16 * sin(T * 9 + i)
        c.drawPath(smooth([(x - 26, yy - f), (x, yy), (x + 26, yy - f)], False), line((40, 30, 50), 5))
def ripples(c, T, y0, y1, a=.7, seed=5609):
    r = random.Random(seed)
    for i in range(36):
        y = r.uniform(y0, y1); x = (r.uniform(-300, 1400) + T * 30 * (1 if i % 2 else -1)) % 1700 - 300; w = r.uniform(30, 90) * (y / 1300)
        c.drawLine(x - w, y, x + w, y, line((220, 240, 255), 5, a * (.5 + .5 * sin(T * 2 + i))))
def naav(c, x, y, T, k=1.):
    c.save(); c.translate(x, y + 6 * sin(T * 2)); c.rotate(2 * sin(T * 1.6)); c.scale(k, k)
    shape(c, smooth([(-200, -30), (-150, 30), (150, 30), (200, -30)]), (140, 80, 40), 5)
    c.drawLine(-60, -30, 120, -200, line((90, 60, 40), 7)); c.restore()
def glint(c, x, y, T, ph=0., r=40):
    a = max(0., sin(T * 2.2 + ph)) ** 6
    if a > .02:
        c.drawLine(x - r, y, x + r, y, line((255, 255, 240), 5, a)); c.drawLine(x, y - r, x, y + r, line((255, 255, 240), 5, a)); glow(c, x, y, r * 1.4, (255, 250, 210), .5 * a)
def lota(c, x, y, T, pour=1., d=-1):
    shape(c, smooth([(x - 26, y - 30), (x + 26, y - 30), (x + 34, y + 10), (x, y + 34), (x - 34, y + 10)]), (220, 160, 50), 4)
    for i in range(8):
        q = (T * 2.5 + i / 8) % 1; c.drawCircle(x + d * (30 + 60 * q + 20 * sin(i * 2.1)), y + 20 + 180 * q * q, 7 * (1 - q * .5), fill((170, 220, 255), .9 * (1 - q) * pour))
def bush(c, x, y, T, shake=0.):
    for i in range(7): a = i / 6; c.drawCircle(x - 160 + 320 * a + shake * 10 * sin(T * 40 + i), y - 60 * sin(pi * a) - 20 + shake * 6 * cos(T * 37 + i), 90, fill(mix((26, 60, 44), (40, 90, 60), (i % 3) / 3)))
def target(c, x, y, k=1.):
    c.drawLine(x, y + 60, x, y + 200, line((90, 60, 40), 10))
    for i, rgb in enumerate(((240, 220, 180), (220, 60, 60), (240, 220, 180), (220, 60, 60))): c.drawCircle(x, y, 80 - i * 20, fill(rgb))
    c.drawCircle(x, y, 80, line(INK, 5))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Dusk on Ayodhya's wall: a big archer draws his bow, looses an arrow over the plain, nocks again; flags fly."""
    u = ss(t / D); z = 1.04 + .07 * u; s = 1.05
    cam(c, z, 520, hy(z, G - 690 * s, 650)); bg(c, "burj", p_burj, 20 - 40 * u)
    flag(c, 940, 410, T, 1.1)
    e = 1.7; pull = ss(t / e) if t < e else ss((t - e - .5) / 1.2)
    if e - .1 < t < e + .4: pull = 0
    bowman(c, "dhanu", 600, G, s, T, pull, -1, mood="angry" if pull > .3 else "n", head=-2 + 2 * sin(T * 1.5))
    h = hand("dhanu", "guard", 600, G, s, -1, T, **bowk(0))
    if t > e: baan(c, h[0], h[1], -500, h[1] - 220, ss((t - e) / .7) if t < e + .7 else 1.2)
    vig(c)
def s_saryu(c, t, D, tk, T):
    """The Sarayu: golden Ayodhya across the water, a boat gliding, birds in the morning sky."""
    u = ss(t / D); z = 1.12 - .08 * u; cam(c, z, 480 + 120 * u, 1000); bg(c, "saryu", p_saryu, 30 - 60 * u)
    ripples(c, T, 1110, 1540); bx = 1100 - 420 * u
    stand(c, "nagrik", "namaste", bx - 60, T, .5, -1, 1290 + 6 * sin(T * 2), weapon=False, head=8, shadow=False); naav(c, bx, 1300, T, 1.1)
    birds(c, T, 6, 520); glint(c, 540, 300, T, 0, 50)
    vig(c)
def s_raja(c, t, D, tk, T):
    """Ayodhya court: King Dashrath on the throne, facing us, raises his hand in blessing; petals fall."""
    u = ss(t / D); z = 1.5 - .12 * u; cam(c, z, 540, 900 + 20 * u); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees" if t < D * .3 else "abhay", mood="happy")
    petals(c, T, 26, 5610); vig(c)
def s_marg(c, t, D, tk, T):
    """The royal highway: a citizen walks, sprinkling water from a pot; a woman follows strewing flowers."""
    u = ss(t / D); z = 1.12 + .06 * u; s = 1.0; cam(c, z, 540, hy(z, G - 690 * s, 470)); bg(c, "marg", p_marg, -30 * u)
    walk(c, "nari", 1240, 820, t, 0, D * .85, .9, -1, G - 20, A=34, mood="happy", head=6, a1u=60, a1f=80)
    t1 = D * .5; POUR = dict(a1u=62, a1f=96)
    walk(c, "nagrik", 820, 420, t, .1, t1, s, -1, G + 10, A=40, mood="happy", head=8 - 10 * ss((t - t1) / .4), **POUR)
    if t > t1: h = hand("nagrik", "stand", 420, G + 10, s, -1, T, **POUR); lota(c, h[0], h[1] + 10, T, ss((t - t1) / .3))
    petals(c, T, 28, 5611); vig(c)
def s_mahal(c, t, D, tk, T):
    """Close: a singer plays the veena on the palace terrace, swaying; the gold domes catch the light."""
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 560, hy(z, G - 720, 470)); bg(c, "mahal", p_mahal, 20 - 40 * u)
    for i, (x, y) in enumerate(((540, 330), (90, 470), (990, 470), (300, 640), (780, 640))): glint(c, x, y, T, i * 1.3, 46)
    stand(c, "gayak", "stand", 560, T, 1.05, 1, G, weapon=True, mood="happy", talk=.3 + .3 * abs(sin(T * 7)), head=8 * sin(T * 2.6), lean=4 * sin(T * 2.6), a1u=70 + 6 * sin(T * 8), a1f=110, a2u=30, a2f=80)
    petals(c, T, 14, 5612); vig(c)
def s_haat(c, t, D, tk, T):
    """The market: an elephant walks behind, a horse trots past, two merchants bargain in front."""
    u = ss(t / D); z = 1.05 + .05 * u; cam(c, z, 540, hy(z, G - 690, 500)); bg(c, "haat", p_haat, 30 - 60 * u)
    haathi(c, -200 + 700 * u, 1360, .9, T, 1)
    ghoda(c, 1300 - 900 * ss(t / D), 1420, .7, T * .7, -1, (230, 220, 210))
    k = int(t / 1.3) % 2
    stand(c, "vyapari", "talk" if k == 0 else "stand", 300, T, 1.0, 1, G + 20, weapon=False, mood="happy", talk=(.5 + .5 * sin(T * 11)) * (k == 0), a1u=50, a1f=110 if k == 0 else 60, head=4 * sin(T * 2))
    stand(c, "vyapari2", "talk" if k == 1 else "stand", 790, T, 1.0, -1, G + 20, weapon=False, mood="happy", talk=(.5 + .5 * sin(T * 10)) * (k == 1), a1u=50, a1f=110 if k == 1 else 60, head=6 * sin(T * 1.7))
    vig(c)
def s_khai(c, t, D, tk, T):
    """Outside the wall: the camera comes down the towering wall to the deep moat; an enemy soldier walks up to the edge,
    looks up at the wall and steps back in fear."""
    u = ss(t / (D * .5)); z = 1.0 + .1 * ss(t / D); cam(c, z, 540, 760 + 300 * u); bg(c, "khai", p_khai, 0, 20 * u)
    ripples(c, T, 1180, 1320, .5, 5613); flag(c, 540, 260, T, .9)
    k = ss((t - D * .55) / .6)
    if t < D * .55: walk(c, "shatru", -100, 380, t, D * .15, D * .5, .95, 1, G + 30, A=40, mood="angry", weapon=True)
    else: walk(c, "shatru", 380, 230, t, D * .65, D * .9, .95, 1, G + 30, A=30, mood="sad", weapon=True, head=-24 + 10 * k, lean=-8)
    vig(c)
def s_shabd(c, t, D, tk, T):
    """Night grove: a bush rustles far off; the archer, close, turns his head to the sound, draws and looses without
    looking; the arrow strikes a hidden target in the bush."""
    e1, e2 = D * .3, D * .55
    sh = 1. if (.2 < t < e2 + .1) else 0.
    if t < e2:
        u = ss(t / e2); z = 1.45 + .08 * u; cam(c, z, 520, hy(z, G - 720, 520)); bg(c, "van", p_van, -20 * u)
        look = ss((t - e1 * .5) / .4)
        pull = ss((t - e1) / (e2 - e1))
        bowman(c, "dhanu", 420, G, 1.05, T, pull, 1, mood="n", head=-14 * look + 4 * sin(T * 3))
        bush(c, 900, G - 20, T, sh)
    else:
        q = t - e2; u = ss(q / (D - e2)); z = 1.0; cam(c, z, 540, hy(z, G - 690 * .8, 600)); bg(c, "van", p_van, 20 * u)
        target(c, 940, G - 300)
        bowman(c, "dhanu", 200, G, .8, T, 0, 1, mood="happy")
        h = hand("dhanu", "guard", 200, G, .8, 1, T, **bowk(0))
        a = ss(q / .45); baan(c, h[0], h[1], 930, G - 300, a)
        bush(c, 940, G - 120, T, 1. if q < .45 else 0.)
        if q > .45: rig.burst(c, 940, G - 300, q - .45, 150, (255, 230, 160))
    vig(c)
def s_dharm(c, t, D, tk, T):
    """By the moat: the enemy runs away; the archer aims, then lowers his bow and nods. He does not strike a fleeing foe."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 580, hy(z, G - 690 * 1.05, 470)); bg(c, "khai", p_khai, 40 - 50 * u, 300)
    walk(c, "shatru", 420, -400, t, .1, D * .7, .8, -1, G - 10, A=60, mood="sad", weapon=True)
    k = ss((t - D * .35) / .6)
    stand(c, "dhanu", "guard", 840, T, 1.05, -1, G + 20, weapon=True, mood="n", a1u=88 - 70 * k, a1f=90 - 50 * k, a2u=110 - 90 * k, a2f=180 - 140 * k, head=14 * ss((t - D * .6) / .3) * (1 + .3 * sin(T * 6)))
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (Baal kaand 6, the people of Ayodhya): King Dashrath on the flower-strewn highway blesses his people."""
    u = ss(t / D); z = 1.1 + .1 * u; cam(c, z, 540, hy(z, GY - 40 - 700, 470)); bg(c, "marg", p_marg, 20 - 30 * u)
    front(c, "dashrath", 540, GY - 40, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .6)), mood="happy", shadow=True)
    for i, (who, x, d) in enumerate((("praja", 150, 1), ("nari", 930, -1))):
        g = ss((t - .6 - .3 * i) / .5); stand(c, who, "namaste" if g > .5 else "stand", x, T + i, .85, d, G, weapon=False, mood="happy", head=16 * g)
    petals(c, T, 30, 5614); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+4Hz"), "सोचो, एक ऐसी नगरी, जिसमें कोई दुश्मन कभी घुस ही न सके... क्यों?", "Socho, ek aisi *nagri*, jismein koi *dushman* kabhi ghus hi na sake... kyon?", pad=.12),
 L("saryu", "N", (S, "+4%", "+2Hz"), "सरयू के किनारे था कोसल देश, और उसकी राजधानी, अयोध्या!", "Saryu ke kinare tha *Koshal* desh, aur uski rajdhani, *Ayodhya*!", pad=.12),
 L("raja", "N", (S, "-3%", "-2Hz"), "मनु की बसाई इस नगरी में, राजा दशरथ ऐसे राज करते, जैसे स्वर्ग में इंद्र।", "Manu ki basaayi is nagri mein, Raja *Dashrath* aise raaj karte, jaise swarg mein *Indra*.", pad=.12),
 L("marg", "N", (S, "+2%", "+2Hz"), "मीलों लंबी सड़कें, जिन पर पानी छिड़का जाता, और फूल बिछाए जाते।", "Meelon lambi *sadkein*, jin par paani chhidka jaata, aur *phool* bichhaaye jaate.", pad=.12),
 L("mahal", "N", (S, "-4%", "+4Hz"), "सोने के महल, रत्नों से जड़ी दीवारें, और हर घर में संगीत!", "*Sone* ke mahal, ratnon se jadi deewarein, aur har ghar mein *sangeet*!", pad=.12),
 L("haat", "N", (S, "+6%", "+0Hz"), "हाथी, घोड़े, और दूर देशों के व्यापारी, सब शांति से व्यापार करते।", "*Haathi*, ghode, aur door deshon ke *vyapari*, sab shanti se vyapaar karte.", pad=.12),
 L("khai", "N", (S, "+0%", "-4Hz"), "पर इसका राज़ था: मज़बूत किला, और गहरी खाई, जिसे कोई दुश्मन किसी उपाय से पार न कर सके!", "Par iska raaz tha: mazboot *kila*, aur gehri *khaai*, jise koi dushman kisi upaay se paar na kar sake!", pad=.12, pre=.5),
 L("shabd", "N", (S, "+10%", "+2Hz"), "और यहाँ के धनुर्धर, बिना देखे, सिर्फ़ आवाज़ सुनकर निशाना भेद देते थे!", "Aur yahan ke *dhanurdhar*, bina dekhe, sirf *aawaaz* sunkar nishana bhed dete the!", pad=.12),
 L("dharm", "N", (S, "-8%", "-2Hz"), "पर भागते हुए दुश्मन पर, वे कभी वार नहीं करते थे।", "Par *bhaagte* hue dushman par, woh kabhi *vaar* nahi karte the.", pad=.2, pre=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: अयोध्या के लोग कैसे थे, और दशरथ का राज कैसा था!", "Agle bhaag mein: Ayodhya ke *log* kaise the, aur Dashrath ka *raaj* kaisa tha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, saryu=0, raja=1, marg=0, mahal=1, haat=1, khai=2, shabd=3, dharm=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .18), (110, .12), (146.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(56)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .7 if k % 8 == 0 else .5)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .25)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": wh(s + 1.7, .4, .5)
        if n == "saryu": au.add(f, s + .3, au.bell(880, 2.4), .14)
        if n == "raja": au.add(f, s + .2, au.bell(660, 2.6), .3)
        if n == "mahal":
            for k in range(5): au.add(f, s + .3 + k * .7, au.bell((587, 740, 880)[k % 3], 1.4), .12)
        if n == "khai": au.add(f, s + .3, boom(.8), .35)
        if n == "shabd":
            au.add(f, s + .3, au.band(au.noise(1.0), 1500, 6000) * np.hanning(int(SR)), .25)
            wh(s + D * .55, .45, .45); au.add(f, s + D * .55 + .45, boom(.4), .5)
        if n == "dharm": au.add(f, s + D * .6, au.bell(523, 2.4), .2)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag056", LINES, SH, ("RAMAYAN  |  BHAAG 56", "DASHRATH KI AYODHYA"), mus, fx)
