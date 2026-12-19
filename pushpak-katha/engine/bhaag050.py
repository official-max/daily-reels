"""Ramayan bhaag 50 (Uttar kaand, sarg 37b): Agastya tells Ram what Narada told him. On the golden Meru, in Brahma's
assembly hall, tears fell from Brahma's eyes during yoga; he brushed them to the earth and from them a monkey was born,
Riksharajas, who lived on fruits and brought Brahma fruit and flowers every evening. Thirsty one day, he came to a lake
on the northern peak, saw his reflection and, angry ("What enemy of mine dwells in these waters?"), plunged in; he rose
as a beautiful woman. Indra and Surya came that way; of Indra was born Bali, of Surya Sugriva. At sunrise Riksharajas
regained his monkey form; Brahma had him crowned king of the golden Kishkindha. Thus Riksharajas was both father and
mother to Bali and Sugriva. (Next, sarg 37c: Ravan and Sanatkumar.)
Script: scripts/050.md. Riksharajas: new design in cast/ramayan.json. Brahma, Indra, Surya, Ravan from the cast (unchanged);
young Vali and Sugriv are child versions of their designs (as Bal Hanuman). Family-safe: only "born of their ansh". 60 fps.
    python engine/bhaag050.py preview   -> out/preview_bhaag050.jpg
    python engine/bhaag050.py           -> out/sample_bhaag050.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import throne, sit_ground, petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag046 import leaves, winds, sunball
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Brahma", "Indra", "Surya", "Ravan", "Riksharajas"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["raja"] = fa.make(dict(BY["Riksharajas"], name="Riksharajas (raja)", crown="low"))   # crowned at Kishkindha
def child(name, key):
    p = fa.make(dict(BY[name], name="Bal " + name, crown="none", build="thin", size=1.0)); p["hs"] = 1.5; p["bulk"] = .84; p["weapon"] = None
    rig.CAST[key] = p
child("Vali", "bvali"); child("Sugriv", "bsugriv")
rig.CAST["stree"] = fa.make({"name": "Riksharajas (stree)", "kind": "human", "sex": "f", "age": "young", "skin": [240, 206, 170], "hair": "long",
                             "hair_rgb": [24, 16, 20], "crown": "none", "tilak": "bindi", "eyes": "kind", "top": "blouse", "lower": "saree",
                             "cloth": [130, 40, 96], "edge": [240, 220, 160], "jewel": [60, 170, 130], "weapon": "none"})

# ---------------- places, painted once (all new)
def p_meru(c):
    """The golden Meru: shining golden peaks under a warm sky (hook)."""
    r = random.Random(5001); wgrad(c, [(0, (90, 50, 110)), (.45, (240, 150, 90)), (.8, (255, 214, 140)), (1, (240, 190, 120))], -320, H + 320)
    for i in range(12):
        a = -pi / 2 + (i - 5.5) * .22; c.drawPath(poly([(540, 1000), (540 + cos(a - .05) * 2400, 1000 + sin(a - .05) * 2400), (540 + cos(a + .05) * 2400, 1000 + sin(a + .05) * 2400)]), fill((255, 240, 200), .14))
    mountains(c, r, 1150, 420, (236, 176, 70), False); mountains(c, r, 1300, 240, (200, 140, 60), False)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((210, 150, 70)))
    for i in range(12): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(40, 110), r.uniform(14, 30)), (190, 130, 60), 3)
def p_sabha(c):
    """Brahma's assembly hall on Meru: white-gold pillars, a pink sky through the arches, clouds on the floor."""
    r = random.Random(5002); wgrad(c, [(0, (250, 200, 190)), (.6, (255, 236, 210)), (1, (240, 214, 180))], -320, H + 320)
    cloudbank(c, r, 8, 700, 1000, (255, 255, 255), .6, .8, 1.4)
    for x in (-120, 200, 880, 1200):
        c.drawRect(R(x - 46, 160, x + 46, 1420), fill((252, 246, 232))); c.drawRect(R(x - 46, 160, x - 20, 1420), fill((230, 214, 190)))
        for y in (200, 1360): c.drawRect(R(x - 66, y - 24, x + 66, y + 24), fill((240, 196, 80)))
    c.drawPath(smooth([(-320, 120), (540, 20), (1400, 120), (1400, -320), (-320, -320)]), fill((240, 196, 80)))
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((250, 240, 226)))
    cloudbank(c, r, 10, 1440, 1560, (255, 255, 255), .8, .9, 1.6)
def p_phalvan(c):
    """A forest full of fruit and blossom on the mountain."""
    r = random.Random(5003); wgrad(c, [(0, (130, 190, 230)), (.6, (210, 236, 210)), (1, (130, 170, 110))], -320, H + 320)
    mountains(c, r, 1000, 260, (150, 180, 160), False)
    for i in range(7):
        x = -260 + i * 260 + r.uniform(-60, 60); c.drawLine(x, 1420, x, 600, line((110, 76, 50), 44))
        for q in range(6): c.drawCircle(x + r.uniform(-170, 170), r.uniform(380, 640), r.uniform(110, 160), fill(mix((70, 140, 70), (100, 170, 80), r.random())))
        for q in range(9): c.drawCircle(x + r.uniform(-180, 180), r.uniform(360, 700), r.uniform(14, 22), fill(r.choice([(250, 140, 40), (230, 50, 60), (255, 200, 60), (250, 170, 200)])))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((110, 160, 80)))
    for i in range(16): c.drawCircle(r.uniform(-300, 1380), r.uniform(1440, 2200), r.uniform(8, 14), fill(r.choice([(255, 250, 250), (250, 200, 220), (255, 220, 90)])))
WB = 1180      # far bank of the lake (water below it)
def p_sarovar(c):
    """A lake on the northern peak of Meru: snowy-gold peaks, trees, blue water in front."""
    r = random.Random(5004); wgrad(c, [(0, (90, 150, 220)), (.6, (190, 220, 245)), (1, (220, 236, 240))], -320, H + 320)
    mountains(c, r, 900, 380, (200, 196, 210), (250, 250, 255))
    for x in (-160, 60, 1000, 1240):
        c.drawLine(x, WB, x, 640, line((100, 74, 56), 40))
        for q in range(5): c.drawCircle(x + (q - 2) * 70, 600 - (2 - abs(q - 2)) * 40, 110, fill((60, 140, 90)))
    c.drawRect(R(-320, WB - 120, W + 320, WB + 10), fill((110, 170, 90)))
    wgrad(c, [(0, (70, 140, 200)), (1, (30, 80, 150))], WB, H + 320)
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(WB + 400, 2200), r.uniform(50, 90), r.uniform(14, 22)), (60, 140, 80), 3)
def p_bhor(c):
    """Sunrise on a quiet hill: pink-gold sky, the sun just up, soft grass."""
    r = random.Random(5005); wgrad(c, [(0, (60, 70, 140)), (.45, (230, 140, 140)), (.75, (255, 200, 140)), (1, (240, 220, 170))], -320, H + 320)
    cloudbank(c, r, 8, 300, 700, (255, 210, 200), .5, .8, 1.4)
    mountains(c, r, 1180, 260, (150, 120, 150), False)
    shape(c, smooth([(-320, 1440), (300, 1380), (700, 1400), (1400, 1430), (1400, H + 320), (-320, H + 320)]), (130, 160, 100), 6)
    for i in range(14): c.drawCircle(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(6, 12), fill((255, 230, 140)))
def p_kishk(c):
    """The golden city of Kishkindha made by Vishvakarma: a hall cut in golden rock, gems, a throne platform."""
    r = random.Random(5006); wgrad(c, [(0, (110, 70, 50)), (.5, (220, 160, 80)), (1, (170, 110, 60))], -320, H + 320)
    for x in (-200, 1280): shape(c, poly([(x - 340, H + 320), (x - 200, 200), (x + 60, 100), (x + 340, H + 320)]), (190, 130, 60), 6)
    c.drawPath(smooth([(80, 1260), (120, 420), (540, 200), (960, 420), (1000, 1260)]), fill((250, 200, 110), .55))
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(-200, 1200), r.uniform(5, 11), fill(r.choice([(80, 200, 160), (230, 60, 80), (120, 160, 250), (255, 240, 180)]), .9))
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((200, 150, 80)))
    for i in range(6): c.drawLine(-320, 1290 + i * 70, W + 320, 1290 + i * 70, line((170, 120, 60), 4))
def p_tapovan(c):
    """A hermitage at dusk: a hut with a door full of light, tall trees (teaser of bhaag 51)."""
    r = random.Random(5007); wgrad(c, [(0, (40, 40, 90)), (.6, (190, 120, 110)), (1, (110, 80, 70))], -320, H + 320)
    for x in (-150, 80): c.drawLine(x, 1420, x, 500, line((70, 50, 44), 46)); [c.drawCircle(x + (q - 2) * 80, 470 - (2 - abs(q - 2)) * 50, 140, fill((50, 80, 60))) for q in range(5)]
    shape(c, poly([(620, 1000), (880, 760), (1140, 1000)]), (170, 130, 80), 6); c.drawRect(R(660, 1000, 1100, 1420), fill((150, 110, 76)))
    c.drawRect(R(270 - 320, 1400, W + 320, H + 320), fill((120, 96, 76)))

# ---------------- things
G = GY + 40
def kid(c, who, n, x, T, s, d, y, **k):
    k.setdefault("weapon", False); return stand(c, who, n, x, T, s, d, y, **k)
def lotus_seat(c, x, y, k=1.):
    """Brahma's lotus seat, top at y."""
    for i in range(9):
        q = (i - 4) / 4; shape(c, smooth([(x + q * 200 * k - 50 * k, y + 120 * k), (x + q * 230 * k, y - 10 * k + abs(q) * 40 * k), (x + q * 200 * k + 50 * k, y + 120 * k)]), mix((250, 170, 200), (240, 120, 160), abs(q)), 4)
    shape(c, oval(x, y + 140 * k, 240 * k, 46 * k), (90, 160, 90), 5)
def drops(c, x, y0, y1, t, n=4, a=1.):
    """Tear drops falling from a hand to the ground."""
    for i in range(n):
        q = (t * 1.1 + i / n) % 1; yy = y0 + (y1 - y0) * q * q
        c.drawPath(smooth([(x + i * 6, yy - 26), (x + i * 6 - 12, yy), (x + i * 6, yy + 12), (x + i * 6 + 12, yy)]), fill((200, 236, 255), a * (1 - q * .3)))
def fruits(c, x, y, n):
    r = random.Random(5008)
    for i in range(n): c.drawCircle(x + r.uniform(-90, 90), y - abs(r.gauss(0, 1)) * 30 - i * 3, r.uniform(18, 26), fill(r.choice([(250, 140, 40), (230, 50, 60), (255, 200, 60), (250, 170, 200)])))
def ripples(c, x, y, t, n=3, a=.6, w=260):
    for i in range(n):
        q = (t * .7 + i / n) % 1; c.drawOval(R(x - w * q - 30, y - 22 * q - 6, x + w * q + 30, y + 22 * q + 6), line((230, 246, 255), 5, a * (1 - q)))
def splash(c, x, y, t, a=1.):
    r = random.Random(5009)
    for i in range(22):
        ang = r.uniform(-2.8, -.35); v = r.uniform(300, 600); q = t
        c.drawCircle(x + cos(ang) * v * q, y + sin(ang) * v * q + 900 * q * q, 12 * (1 - min(1, q)) + 3, fill((220, 240, 255), a * max(0, 1 - q)))
def mirror(c, draw, y, a=.45):
    """A reflection of draw() in the water line y."""
    c.saveLayer(None, skia.Paint(Alphaf=a)); c.translate(0, 2 * y); c.scale(1, -1); draw(); c.restore()
def birds(c, T, n=5):
    r = random.Random(5010)
    for i in range(n):
        x = (r.uniform(0, 1500) + T * 90) % 1500 - 200; y = r.uniform(250, 600) + 20 * sin(T * 2 + i); w = 26 + 10 * sin(T * 9 + i)
        c.drawPath(smooth([(x - 30, y - w * .5), (x, y), (x + 30, y - w * .5)], False), line((60, 50, 60), 5))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Riksharajas big on the golden Meru facing us; the two little vanars Vali and Sugriv at his sides look up to him."""
    u = ss(t / D); z = 1.04 + .1 * u; cam(c, z, 540, hy(z, G - 760, 660)); bg(c, "meru", p_meru, 0, -40 * u)
    glow(c, 540, G - 420, 460 + 30 * sin(T * 2), (255, 230, 160), .45)
    front(c, "riksharajas", 540, G, 1.12, T, sit=0, arms=("rest", "abhay", .5 + .4 * sin(T * 1.6)), mood="n")
    kid(c, "bvali", "stand", 190, T, .74, 1, G + 40, mood="happy", head=-22 + 6 * sin(T * 2.2), a1u=40 + 30 * sin(T * 3), a1f=90)
    kid(c, "bsugriv", "stand", 890, T, .7, -1, G + 40, mood="n", head=-20 + 6 * sin(T * 1.9 + 1), a1u=30, a1f=70 + 20 * sin(T * 2.6))
    leaves(c, T, 8, 5001)
    vig(c)
def s_brahma(c, t, D, tk, T):
    """Brahma in yoga on his lotus seat; drops fall from his hand to the earth; from their light a vanar rises."""
    cut = D * .5; SEAT = 1150
    if t < cut:
        u = ss(t / cut); z = 1.25 + .1 * u; cam(c, z, 540, hy(z, SEAT - 520, 620)); bg(c, "sabha", p_sabha, 0, -30 * u)
        lotus_seat(c, 540, SEAT)
        front(c, "brahma", 540, SEAT + 150 * 1.05, 1.05, T, sit=1, arms=("namaste", "abhay", ss((t - .8) / .5)), mood="sad", shadow=False)
        drops(c, 640, SEAT - 240, SEAT + 330, t, 4, ss((t - .9) / .3))
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 720, 600)); bg(c, "sabha", p_sabha, -40, -30 * u)
        rise = ss((t2 - .4) / 1.0)
        lotus_seat(c, 800, SEAT - 20, .85)
        front(c, "brahma", 800, SEAT - 20 + 150 * .9, .9, T, sit=1, arms="abhay", mood="happy", shadow=False)
        glow(c, 390, G - 160, 200 + 160 * rise, (255, 236, 170), .6 * (1 - .4 * rise))
        if rise < .5: stand(c, "riksharajas", "kneel", 390, T, 1.08, 1, G + 30, mood="n", head=24 - 20 * rise, a1u=30, a1f=80, lean=20)
        else: stand(c, "riksharajas", "namaste", 390, T, 1.08, 1, G + 30, mood="happy", head=6 + 4 * sin(T * 2))
    vig(c)
def s_seva(c, t, D, tk, T):
    """Riksharajas walks through the fruit forest; then kneels at Brahma's feet with a heap of fruit and flowers."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.15 + .05 * u; cam(c, z, 560, hy(z, G - 760, 560)); bg(c, "phalvan", p_phalvan, -60 * u)
        leaves(c, T, 10, 5002)
        walk(c, "riksharajas", 280, 760, t, .1, cut, 1.1, 1, G + 30, mood="happy", head=-10 + 4 * sin(T * 1.3))
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.15 + .06 * u; cam(c, z, 560, hy(z, G - 720, 600)); bg(c, "sabha", p_sabha, -200, -30 * u)
        front(c, "brahma", 820, G + 20, 1.05, T, sit=0, arms=("rest", "abhay", ss((t2 - .5) / .5)), mood="happy", shadow=False)
        fruits(c, 610, G + 30, min(14, int(t2 * 10)))
        bow = .5 + .5 * sin(T * 2.2)
        stand(c, "riksharajas", "kneel", 390, T, 1.1, 1, G + 40, mood="happy", head=18 + 10 * bow, a1u=42, a1f=140, a2u=38, a2f=138, lean=12 + 8 * bow)
    vig(c)
def _rk_bend(c, T, x, y, s, look=0., mood="n"):
    stand(c, "riksharajas", "kneel", x, T, s, 1, y, mood=mood, head=26 + look, a1u=30, a1f=70, lean=26, shadow=False)
def s_sarovar(c, t, D, tk, T):
    """At the bird-filled lake he walks to the bank, kneels and bends over: his reflection looks back from the water."""
    u = ss(t / D); z = 1.15 + .06 * u; cam(c, z, 560, hy(z, WB - 700, 620)); bg(c, "sarovar", p_sarovar, -40 * u)
    birds(c, T)
    k = ss((t - 1.6) / .5)
    if k <= 0: walk(c, "riksharajas", 260, 470, t, .1, 1.5, 1.1, 1, WB, mood="n", head=4)
    else:
        _rk_bend(c, T, 470, WB, 1.1, 4 * sin(T * 1.4))
        mirror(c, lambda: _rk_bend(c, T, 470, WB, 1.1, 4 * sin(T * 1.4)), WB + 6, .4 * k)
        ripples(c, 600, WB + 380, t, 3, .5 * k)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """Close-up: angry, he shouts at the 'enemy' in the water; the reflection shouts back; the water shakes."""
    u = ss(t / D); z = 1.5 + .08 * u; sx, sy = punchcam(t, [(.3, .4), (1.8, .4)], 8); c.translate(sx, sy)
    cam(c, z, 500, hy(z, WB - 700, 640)); bg(c, "sarovar", p_sarovar, -260 - 30 * u)
    draw = lambda: stand(c, "riksharajas", "talk", 430, T, 1.1, 1, WB, talk=tk.get("RK", 0), mood="angry", head=4 + 3 * sin(T * 3), a1u=60, a1f=118, lean=8, shadow=False)
    draw()
    c.save(); c.translate(10 * sin(T * 14), 0); mirror(c, draw, WB + 6, .35); c.restore()
    ripples(c, 520, WB + 300, t * 2, 3, .6)
    vig(c)
def s_chhalang(c, t, D, tk, T):
    """He leaps into the lake, splash! Then from the water a beautiful woman rises in golden light."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.1 + .05 * u; cam(c, z, 560, hy(z, WB - 720, 620)); bg(c, "sarovar", p_sarovar, -120 - 30 * u)
        q = ss(t / (cut * .8)); x = 330 + 420 * q; y = WB - 420 * sin(pi * q) + 260 * q
        if q < 1: stand(c, "riksharajas", "leap" if q > .1 else "crouch", x, T, 1.05, 1, y, j=40, rot=40 * q, mood="angry", head=-10, shadow=False)
        sp = t - cut * .8
        if sp > 0: splash(c, 760, WB + 260, sp); ripples(c, 760, WB + 280, sp * 2, 3, .7)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.2 + .06 * u; cam(c, z, 560, hy(z, WB - 640, 620)); bg(c, "sarovar", p_sarovar, -300 - 30 * u)
        up = ss(t2 / 1.2)
        glow(c, 560, WB - 280, 300 + 60 * up, (255, 226, 160), .55 * up)
        E = WB + 280
        c.save(); c.clipRect(R(-400, -400, 1500, E + 8)); front(c, "stree", 560, E + 520 * (1 - up), 1.0, T, sit=0, arms=("rest", "namaste", ss((t2 - 1.0) / .5)), mood="happy", shadow=False); c.restore()
        ripples(c, 560, E, t2, 3, .6)
    vig(c)
def s_janm(c, t, D, tk, T):
    """Indra appears (abhay); in golden light the child Vali stands beside him. Then Surya, and beside him the child Sugriv."""
    k = t / D; i = 0 if k < .5 else 1; tl = t - i * D * .5; h = D * .5
    u = ss(tl / h); z = 1.2 + .06 * u; cam(c, z, 560, hy(z, G - 760, 600)); bg(c, "bhor" if i else "meru", p_bhor if i else p_meru, -100 * i - 30 * u)
    who, kd = (("indra", "bvali"), ("surya", "bsugriv"))[i]
    if i: sunball(c, 900, 380, 90, T, .8)
    app = ss((tl - .6) / .6)
    front(c, who, 340, G + 20, 1.12, T, sit=0, arms=("rest", "abhay", ss(tl / .5)), mood="happy", shadow=False)
    if not i: glow(c, 830, G - 150, 160 + 120 * app, (255, 226, 150), .6 * app)
    if app > 0:
        c.saveLayer(None, skia.Paint(Alphaf=app))
        kid(c, kd, "stand" if app < 1 else "hero", 830, T, .85, -1, G + 40, mood="happy", head=-14 + 5 * sin(T * 2.4), a1u=40 + 50 * app, a1f=90 + 40 * app)
        c.restore()
    vig(c)
def s_raja(c, t, D, tk, T):
    """At sunrise the woman turns back into Riksharajas; then in golden Kishkindha he sits crowned on the throne, his sons beside."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.2 + .06 * u; cam(c, z, 540, hy(z, G - 740, 620)); bg(c, "bhor", p_bhor, -30 * u)
        sunball(c, 860, 520 - 60 * u, 100, T, .9)
        m = ss((t - .5) / .9)
        glow(c, 540, G - 380, 360, (255, 220, 160), .5 * sin(pi * m))
        if m < 1: c.saveLayer(None, skia.Paint(Alphaf=1 - m)); front(c, "stree", 540, G, 1.0, T, sit=0, arms="namaste", mood="happy", shadow=False); c.restore()
        if m > 0: c.saveLayer(None, skia.Paint(Alphaf=m)); front(c, "riksharajas", 540, G, 1.1, T, sit=0, arms=("rest", "abhay", m), mood="happy"); c.restore()
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.18 + .08 * u; cam(c, z, 540, 1000 + 30 * u); bg(c, "kishk", p_kishk, 0, -20 * u)
        throne(c, 540); front(c, "raja", 540, sit_ground(.96), .96, T, sit=1, arms=("knees", "abhay", ss((t2 - .4) / .5)), mood="happy", shadow=False)
        kid(c, "bvali", "namaste", 140, T, .7, 1, 1330, mood="happy", head=10 + 4 * sin(T * 2))
        kid(c, "bsugriv", "namaste", 940, T, .68, -1, 1330, mood="happy", head=8 + 4 * sin(T * 2.3))
        petals(c, T, 26, 5011)
    vig(c)
def s_maa(c, t, D, tk, T):
    """Payoff: on the dawn hill Riksharajas, close and warm; the two sons beside him look up and nod."""
    u = ss(t / D); z = 1.3 + .08 * u; cam(c, z, 540, hy(z, G - 760, 640)); bg(c, "bhor", p_bhor, -200 - 30 * u)
    glow(c, 540, G - 420, 420, (255, 214, 160), .4)
    front(c, "riksharajas", 540, G, 1.05, T, sit=0, arms=("rest", "abhay", .6 + .3 * sin(T * 1.3)), mood="happy")
    kid(c, "bvali", "stand", 230, T, .74, 1, G + 40, mood="happy", head=-18 + 8 * sin(T * 2.6), a1u=30 + 20 * sin(T * 2), a1f=80)
    kid(c, "bsugriv", "stand", 850, T, .72, -1, G + 40, mood="happy", head=-16 + 8 * sin(T * 2.2 + 1), a1u=30, a1f=80)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: at a hermitage at dusk Ravan, hands joined, kneels before the hut door full of light."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 800, 600)); bg(c, "tapovan", p_tapovan, -30 * u)
    glow(c, 880, 1180, 300 + 20 * sin(T * 2), (255, 236, 180), .6); c.drawRect(R(830, 1220, 930, 1420), fill((255, 246, 210)))
    k = ss((t - .8) / .6)
    if k < .5: stand(c, "ravan", "stand", 470, T, 1.0, 1, G + 20, weapon=False, mood="n", head=-4 + 3 * sin(T * 1.2), a1u=30, a1f=60)
    else: stand(c, "ravan", "namaste", 470, T, 1.0, 1, G + 20, weapon=False, mood="n", head=10 + 3 * sin(T * 1.5))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "वाली और सुग्रीव की माँ भी वही, और पिता भी वही... एक वानर! कैसे?", "Vali aur Sugriv ki *maa* bhi wahi, aur *pita* bhi wahi... ek vanar! *Kaise*?", pad=.12),
 L("brahma", "N", (S, "-6%", "+0Hz"), "मेरु पर्वत पर ब्रह्मा जी के आँसू गिरे, और उन आँसुओं से एक वानर जन्मा!", "Meru parvat par Brahma ji ke *aansu* gire, aur un aansuon se ek *vanar* janma!", pad=.12),
 L("seva", "N", (S, "+8%", "+2Hz"), "यह थे ऋक्षरजस, जो रोज़ ब्रह्मा जी के चरणों में फल-फूल चढ़ाते।", "Yeh the *Riksharajas*, jo roz Brahma ji ke charnon mein *phal-phool* chadhaate.", pad=.12),
 L("sarovar", "N", (S, "+6%", "+0Hz"), "एक दिन प्यास से वह एक सरोवर पर पहुँचे, और पानी में अपनी ही परछाई देखी।", "Ek din pyaas se woh ek *sarovar* par pahunche, aur paani mein apni hi *parchhai* dekhi.", pad=.12),
 L("krodh", "RK", (M, "+8%", "-10Hz"), "इस पानी में मेरा कौन दुश्मन छिपा है? मैं उसे मिटा दूँगा!", "Is paani mein mera kaun *dushman* chhupa hai? Main use *mita* dunga!", pad=.12),
 L("chhalang", "N", (S, "+12%", "+4Hz"), "वह सरोवर में कूद पड़े... और बाहर निकले, तो एक सुंदर स्त्री बन चुके थे!", "Woh sarovar mein kood pade... aur bahar nikle, to ek sundar *stree* ban chuke the!", pad=.12, pre=.3),
 L("janm", "N", (S, "-2%", "+0Hz"), "तभी वहाँ इंद्र और सूर्य देव आए। इंद्र के अंश से वाली जन्मे, और सूर्य के अंश से सुग्रीव!", "Tabhi wahan *Indra* aur *Surya* dev aaye. Indra ke ansh se *Vali* janme, aur Surya ke ansh se *Sugriv*!", pad=.12),
 L("raja", "N", (S, "+8%", "+2Hz"), "सुबह होते ही वह फिर वानर बन गए, और ब्रह्मा जी ने उन्हें किष्किंधा का राजा बनाया।", "Subah hote hi woh phir *vanar* ban gaye, aur Brahma ji ne unhe *Kishkindha* ka raja banaya.", pad=.12),
 L("maa", "N", (S, "-10%", "-2Hz"), "इसीलिए ऋक्षरजस ही वाली और सुग्रीव की माँ भी थे, और पिता भी!", "Isiliye Riksharajas hi Vali aur Sugriv ki *maa* bhi the, aur *pita* bhi!", pad=.2, pre=.4),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: रावण ने ऋषि सनत्कुमार से पूछा, सबसे बलवान कौन?", "Agle bhaag mein: Ravan ne rishi *Sanatkumar* se poochha, sabse *balwaan* kaun?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, brahma=1, seva=1, sarovar=1, krodh=3, chhalang=3, janm=2, raja=2, maa=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(50)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 400 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .1, boom(.8), .5); au.add(f, s + .4, au.bell(660, 2.4), .2)
        if n == "brahma": au.add(f, s + .9, au.bell(880, 2.0), .15); au.add(f, s + D * .5 + .4, au.bell(523, 2.4), .2)
        if n == "seva": au.add(f, s + D * .45 + .3, au.bell(660, 1.6), .12)
        if n == "krodh": au.add(f, s + .3, boom(.6), .45); au.add(f, s + 1.8, boom(.5), .35)
        if n == "chhalang": wh(s + .1, .3, .8); au.add(f, s + D * .42 * .8, au.band(au.noise(.8), 200, 4000) * np.exp(-au.tarr(.8) * 5), .5); au.add(f, s + D * .42 + .2, au.bell(988, 2.6), .2)
        if n == "janm": au.add(f, s + .6, au.bell(587, 2.2), .2); au.add(f, s + D * .5 + .6, au.bell(659, 2.2), .2)
        if n == "raja": au.add(f, s + .6, au.bell(784, 2.0), .15); au.add(f, s + D * .42 + .2, boom(.6), .35)
        if n == "maa": au.add(f, s + .3, au.bell(523, 3.0), .15)
        if n == "end": au.add(f, s + .3, boom(.5), .3)
if __name__ == "__main__": run("bhaag050", LINES, SH, ("RAMAYAN  |  BHAAG 50", "VALI-SUGRIV KA JANM"), mus, fx)
