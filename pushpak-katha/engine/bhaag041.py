"""Ramayan bhaag 41 (Uttar kaand, sarg 31): Ravan comes to Mahishmati, where the fire-god dwells, to fight king Arjun
of the Haihayas, and asks the counsellors: "where is Arjun? I am Ravan, come to measure my strength with him". Arjun
has gone to the Narmada with his wives. Ravan goes past the Vindhya range and reaches the Narmada, steps down from
the Pushpak and sits on the sandy bank: "It is the Ganga herself!"; the sun, seeing him there, has grown cool as the
moon. His ministers (Prahasta, Shuka, Sarana, Mahodara, Dhumraksha) dive into the river and in a moment heap up a
mountain of flowers; Ravan bathes, recites prayers and advances with joined palms. Wherever he went, a golden
Shiva-linga was borne before him: he places it on a sandy altar, worships it with flowers, perfumes and sandal-paste,
and with uplifted arms dances and sings before it.
Script: scripts/041.md. Ravan, Prahasta, Mahodar from cast/ramayan.json; Mahishmati's counsellors and the bearers are
one-time people. 60 fps.
    python engine/bhaag041.py preview   -> out/preview_bhaag041.jpg
    python engine/bhaag041.py           -> out/sample_bhaag041.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from bhaag001 import petals
from bhaag003 import pushpak
from bhaag004 import ripples
from bhaag005 import fire
from bhaag006 import wgrad, cloudbank
from bhaag015 import splash
from bhaag023 import flash, deck
from bhaag024 import fade
from bhaag034 import hy, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged) + one-time people
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Prahasta", "Mahodar"): rig.CAST[n.lower()] = fa.make(BY[n])
for i in range(2):
    sp = fa.auto("sainik", 4101 + i, CASTF, f"mantri41_{i}"); sp.update(weapon="none", crown="turban", top="uttariya", age="old" if i else "adult")
    rig.CAST[f"mantri41_{i}"] = fa.make(sp)
for i in range(2):
    sp = fa.auto("rakshas", 4111 + i, CASTF, f"vahak41_{i}"); sp.update(weapon="none"); rig.CAST[f"vahak41_{i}"] = fa.make(sp)

# ---------------- places, painted once (all new)
def p_raah(c):
    """Hook: a golden evening path along sand dunes, palms, warm light from the right."""
    r = random.Random(4101); wgrad(c, [(0, (60, 30, 70)), (.4, (200, 100, 90)), (.68, (255, 196, 120)), (1, (120, 70, 50))], -320, H + 320)
    for i in range(7):
        x = -260 + i * 260 + r.uniform(-40, 40); h = r.uniform(420, 640); bx = x + r.uniform(-30, 30)
        c.drawPath(smooth([(x, 1400), (x + 14, 1400 - h * .5), (bx, 1400 - h)], False), line((70, 40, 40), 18))
        for a in range(6): q = a / 6 * 2 * pi; c.drawPath(smooth([(bx, 1400 - h), (bx + cos(q) * 90, 1400 - h - 30 + sin(q) * 30), (bx + cos(q) * 160, 1400 - h + 40)], False), line((80, 60, 40), 14))
    c.drawPath(smooth([(-320, 1260), (100, 1200), (500, 1250), (900, 1190), (1400, 1240), (1400, H + 320), (-320, H + 320)]), fill((210, 160, 110)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((236, 196, 140)))
    for y in (1470, 1590, 1740): c.drawLine(-320, y, W + 320, y, line((214, 170, 116), 4, .6))
def p_mahish(c):
    """Mahishmati: a city of white and gold palaces, rivalling the gods' city; a blue morning sky."""
    r = random.Random(4102); wgrad(c, [(0, (70, 130, 210)), (.5, (170, 210, 240)), (.75, (250, 230, 190)), (1, (200, 170, 130))], -320, H + 320)
    cloudbank(c, r, 10, 200, 520, (255, 255, 255), .6, 1.0, 1.8)
    for x, h, w in ((-120, 520, 90), (80, 680, 110), (300, 440, 80), (760, 460, 90), (980, 640, 110), (1180, 500, 90)):
        shape(c, poly([(x - w, 1330), (x - w, 1330 - h), (x + w, 1330 - h), (x + w, 1330)]), (246, 240, 226), 5)
        shape(c, smooth([(x - w - 10, 1334 - h), (x - w * .5, 1250 - h), (x, 1180 - h), (x + w * .5, 1250 - h), (x + w + 10, 1334 - h)]), (250, 200, 70), 5)
        c.drawCircle(x, 1170 - h, 12, fill((255, 240, 180)))
        for k in range(int(h / 130)): shape(c, smooth([(x - 26, 1300 - h + 120 + k * 130), (x - 26, 1260 - h + 120 + k * 130), (x, 1240 - h + 120 + k * 130), (x + 26, 1260 - h + 120 + k * 130), (x + 26, 1300 - h + 120 + k * 130)]), (90, 140, 200), 3)
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((226, 210, 180)))
    for y in (1420, 1540, 1700): c.drawLine(-320, y, W + 320, y, line((200, 180, 150), 4, .6))
    for x in range(-300, W + 320, 140): c.drawLine(x, 1330, x - 260, H + 320, line((210, 192, 160), 3, .5))
def p_aangan(c):
    """Mahishmati's court-yard: cream pillars, blue-green curtains, a lamp-lit wall."""
    r = random.Random(4103); wgrad(c, [(0, (40, 70, 90)), (.5, (110, 160, 160)), (1, (60, 90, 90))], -320, H + 320)
    for x in range(-260, W + 320, 280):
        c.drawPath(smooth([(x, 300), (x + 70, 520), (x + 140, 300)], False), line((40, 120, 110), 60, .8))
        shape(c, poly([(x - 40, 1400), (x - 40, 280), (x + 40, 280), (x + 40, 1400)]), (240, 230, 206), 5)
        shape(c, poly([(x - 60, 300), (x - 60, 260), (x + 60, 260), (x + 60, 300)]), (230, 180, 70), 4)
    glow(c, 540, 800, 600, (255, 230, 180), .35)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((200, 186, 160)))
    for i in range(-4, 14): c.drawRect(R(i * 160 - 40, 1400, i * 160 + 40, H + 320), fill((180, 164, 140), .5))
def p_vindhya(c):
    """The Vindhya range from the sky: many peaks touching the clouds, white waterfalls."""
    r = random.Random(4104); wgrad(c, [(0, (90, 150, 220)), (.55, (200, 220, 240)), (1, (150, 180, 170))], -320, H + 320)
    mountains(c, r, 1350, 600, (110, 130, 150), (230, 236, 240), 11)
    for x in (60, 420, 880): c.drawLine(x, 1150, x + 10, 1700, line((240, 250, 255), 26, .8))
    mountains(c, r, 1650, 520, (60, 100, 80), (150, 190, 150), 9)
    cloudbank(c, r, 14, 1500, 1800, (255, 255, 255), .7, 1.0, 1.8)
def kinara(c, r, sky, sun, water):
    """The Narmada: hills far away, a shining river, a white sandy bank in front."""
    wgrad(c, sky, -320, H + 320)
    if sun: glow(c, sun[0], sun[1], 320, (255, 236, 170), .6); c.drawCircle(sun[0], sun[1], 90, fill((255, 246, 210)))
    c.drawPath(poly([(-320, 1060), (-60, 930), (240, 1010), (520, 900), (820, 1000), (1100, 920), (1400, 1020), (1400, 1100), (-320, 1100)]), fill((120, 110, 140)))
    c.drawRect(R(-320, 1090, W + 320, 1360), fill(water))
    for i in range(16): y = 1110 + i * 15; x = r.uniform(-300, 1200); c.drawLine(x, y, x + r.uniform(120, 300), y, line((255, 250, 230), 3, .5))
    c.drawPath(smooth([(-320, 1360), (300, 1330), (800, 1350), (1400, 1330), (1400, H + 320), (-320, H + 320)]), fill((244, 232, 206)))
    for y in (1440, 1580, 1740): c.drawLine(-320, y, W + 320, y, line((222, 206, 176), 4, .6))
def p_kinara(c):
    r = random.Random(4105); kinara(c, r, [(0, (80, 120, 200)), (.45, (240, 190, 140)), (.62, (255, 214, 150)), (1, (150, 120, 100))], (260, 640), (70, 140, 180))
def p_dhaara(c):
    """In the river: blue water filling the bottom, a sandy island on the right."""
    r = random.Random(4106); wgrad(c, [(0, (90, 140, 210)), (.5, (220, 210, 190)), (1, (140, 120, 110))], -320, H + 320)
    c.drawPath(poly([(-320, 1040), (-40, 920), (260, 1000), (600, 880), (900, 980), (1400, 900), (1400, 1100), (-320, 1100)]), fill((100, 120, 120)))
    for i in range(10): x = -260 + i * 180; c.drawLine(x, 1100, x, 960, line((60, 80, 60), 10)); c.drawCircle(x, 940, 60, fill((70, 120, 80)))
    c.drawRect(R(-320, 1090, W + 320, H + 320), fill((60, 130, 170)))
    for i in range(30): y = 1110 + i * 26; x = r.uniform(-300, 1200); c.drawLine(x, y, x + r.uniform(120, 320), y, line((200, 230, 240), 4, .5))
    c.drawPath(smooth([(560, 1450), (700, 1380), (1000, 1360), (1400, 1380), (1400, H + 320), (480, H + 320)]), fill((240, 226, 196)))
def p_vedi(c):
    """Dusk on the Narmada: violet-gold sky, the river behind, white sand like the autumn moon."""
    r = random.Random(4107); kinara(c, r, [(0, (50, 30, 90)), (.4, (200, 100, 130)), (.6, (255, 180, 120)), (1, (90, 60, 80))], (820, 820), (110, 100, 160))
    stars(c, r, 30, 500)
def p_baadh(c):
    """Teaser: a stormy green-grey river, waves running the wrong way."""
    r = random.Random(4108); wgrad(c, [(0, (40, 50, 70)), (.5, (110, 120, 120)), (1, (40, 60, 70))], -320, H + 320)
    cloudbank(c, r, 12, 200, 600, (70, 80, 100), .7, 1.0, 2.0)
    c.drawPath(poly([(-320, 1000), (0, 900), (300, 980), (700, 880), (1000, 960), (1400, 900), (1400, 1060), (-320, 1060)]), fill((60, 70, 80)))
    c.drawRect(R(-320, 1050, W + 320, H + 320), fill((50, 100, 120)))
    c.drawPath(smooth([(-320, 1160), (300, 1140), (800, 1150), (1400, 1130), (1400, 1330), (-320, 1330)]), fill((214, 200, 170)))

# ---------------- things
G = GY + 40; GB = 1300   # GB: the far bank of the teaser
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", False); return stand(c, who, n, x, T, s, d, y, **k)
def shivling(c, x, y, k, T):
    """The golden Shiva-linga with a crescent moon, on its golden base (base line at y)."""
    c.save(); c.translate(x, y); c.scale(k, k); GO, DK = (250, 196, 60), (200, 140, 40)
    shape(c, poly([(-150, 0), (150, 0), (130, -50), (-130, -50)]), DK, 5)
    shape(c, oval(0, -70, 150, 38), GO, 5); shape(c, poly([(130, -82), (230, -76), (230, -56), (130, -58)]), GO, 4)
    shape(c, smooth([(-62, -78), (-62, -250), (-30, -300), (0, -308), (30, -300), (62, -250), (62, -78)]), (255, 214, 90), 5)
    c.drawPath(smooth([(-34, -270), (-20, -296), (6, -300)], False), line((255, 250, 220), 9, .8))
    for i in range(3): c.drawLine(-46, -200 + i * 16, 46, -200 + i * 16, line((255, 252, 240), 7))
    p = skia.Path(); p.addCircle(-22, -258, 22); q = skia.Path(); q.addCircle(-12, -264, 19)
    c.drawPath(skia.Op(p, q, skia.PathOp.kDifference_PathOp), fill((255, 255, 240)))
    for i in range(9): a = -1 + i / 4; c.drawCircle(a * 58, -130 + abs(a) * 10, 12, fill((240, 80, 60) if i % 2 else (255, 230, 80)))
    c.restore()
def heap(c, x, y, k, seed=4120):
    """A heap of flowers on the sand (k = 0..1 grows it)."""
    if k <= 0: return
    r = random.Random(seed); n = int(70 * k); hgt = 260 * k; k = min(k, 1.3)
    for i in range(n):
        u = r.uniform(-1, 1); yy = y - r.uniform(0, 1) * hgt * (1 - u * u)
        c.drawCircle(x + u * 220 * (.4 + .6 * k), yy, r.uniform(13, 20), fill(r.choice([(250, 120, 40), (250, 220, 70), (240, 70, 90), (255, 255, 240), (255, 150, 180)])))
def altar(c, x, y, w=210):
    shape(c, poly([(x - w, y), (x + w, y), (x + w - 30, y - 50), (x - w + 30, y - 50)]), (236, 220, 190), 5)
def water_over(c, T, y, x0=-320, x1=W + 320, rgb=(60, 130, 170)):
    """The river surface in front of people standing in it (drawn after them)."""
    c.drawRect(R(x0, y, x1, H + 320), fill(rgb, .92))
    for i in range(7): xx = x0 + ((T * 90 + i * 260) % (x1 - x0)); c.drawLine(xx, y + 30 + i * 40, xx + 200, y + 30 + i * 40, line((210, 236, 246), 5, .55))
    c.drawLine(x0, y, x1, y, line((230, 246, 255), 6, .8))
def in_water(c, draw, wy):
    c.save(); c.clipRect(R(-2000, -2000, 4000, wy)); draw(); c.restore()
def drops(c, T, x, y, w, n=14, a=1.):
    r = random.Random(4130)
    for i in range(n):
        ph = r.uniform(0, 1); q = (T * .9 + ph) % 1; xx = x + r.uniform(-w, w)
        c.drawCircle(xx, y + 400 * q * q, r.uniform(5, 9), fill((210, 236, 255), a * (1 - q)))
def floaters(c, T, y0, y1, v, n=30, seed=4140):
    """Flowers carried by the current (v > 0 to the right)."""
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(y0, y1); x = (r.uniform(0, 1800) + T * v * r.uniform(.8, 1.3)) % 1800 - 360; yy = y + 10 * sin(T * 3 + i)
        c.drawCircle(x, yy, r.uniform(12, 18), fill(r.choice([(250, 120, 40), (250, 220, 70), (240, 70, 90), (255, 255, 240)])))
def current(c, T, y0, y1, v, n=26, seed=4150, a=.7):
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(y0, y1); L = r.uniform(120, 300); x = (r.uniform(0, 1800) + T * v) % 1800 - 360
        c.drawPath(smooth([(x, y), (x + L * .5, y - 14), (x + L, y)], False), line((220, 240, 245), 6, a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    u = ss(t / D); z = 1.32 + .1 * u; cam(c, z, 560 + 30 * u, hy(z, G - 1000, 640)); bg(c, "raah", p_raah, -40 * u)
    gl = .45 + .12 * sin(T * 3)
    glow(c, 1020, G - 480, 620, (255, 214, 110), gl + .35)
    walk(c, "ravan", 420, 540, t, .0, 1.6, 1.1, 1, G, n="namaste", mood="happy", head=-8 + 2 * sin(T * 1.3))
    sparks(c, T, 16, 960, G - 60, .9); petals(c, T, 14, 4101); vig(c)
def s_mahish(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .06 * u; cam(c, z, 540, hy(z, G - 1000, 420)); bg(c, "mahish", p_mahish, 30 * u)
    fire(c, 900, G - 10, 1.0, T)
    walk(c, "prahasta", 150, 340, t, .2, 2.4, .92, 1, G - 10, mood="angry")
    walk(c, "ravan", 330, 580, t, .0, 2.4, 1.0, 1, G, mood="angry", head=-4)
    sparks(c, T, 8, 900, G - 220, .5); vig(c)
def s_lalkar(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, .7)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 560, hy(z, G - 980, 470)); bg(c, "aangan", p_aangan, -30 * u)
    back = ss((t - .5) / 1.0)
    walk(c, "mantri41_1", 870, 960, t, .5, 1.5, .86, -1, G, mood="sad", head=10 + 3 * sin(T * 1.6))
    walk(c, "mantri41_0", 760, 830, t, .4, 1.4, .9, -1, G, n="namaste", mood="sad", head=14 * back + 2 * sin(T * 1.4))
    P_(c, "ravan", "talk", 370, T, 1.08, 1, G, talk=tk.get("RV", 0), mood="angry", a1u=55, a1f=115, head=-6 + 3 * sin(T * 1.2))
    vig(c)
def s_udaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 1050); bg(c, "vindhya", p_vindhya, -120 * u, 40 * u)
    clouds_ = random.Random(4160)
    deck(c, 400 + 360 * u, 1350, .8, T, "hero", 0, 1, s=1.3, who="ravan", mood="happy", head=-6 + 3 * sin(T * 1.4))
    for i in range(6):
        x = (clouds_.uniform(0, 1700) - T * 260) % 1700 - 300; y = clouds_.uniform(1500, 1850)
        [c.drawCircle(x + q * 70, y - abs(q) * 14, 80, fill((255, 255, 255), .8)) for q in range(-2, 3)]
    vig(c)
def s_ganga(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .1 * u; cam(c, z, 600, hy(z, G - 980, 470)); bg(c, "kinara", p_kinara, -30 * u)
    lk = ss((t - D * .45) / .5)
    P_(c, "ravan", "talk", 640, T, 1.08, -1, G, talk=tk.get("RV", 0), mood="happy", a1u=60, a1f=110 + 10 * sin(T * 1.6), head=-6 - 14 * lk + 3 * sin(T * 1.1))
    petals(c, T, 10, 4102); vig(c)
def s_phool(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.9, .8)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540, hy(z, G - 1000, 620)); bg(c, "dhaara", p_dhaara, -30 * u)
    wy = G - 360
    # Prahasta dives from the island into the river (leap arc), splash; Mahodar already in the water lifts flowers
    in_water(c, lambda: P_(c, "mahodar", "hero", 290, T, .95, 1, G, mood="happy", a1u=150 + 10 * sin(T * 3), a1f=170, a2u=140, a2f=160), wy)
    j = ss(t / .9)
    if t < .9:
        x = 820 - 380 * j; y = G - 40 - 300 * sin(pi * j)
        P_(c, "prahasta", "leap", x, T, .9, -1, y, mood="happy", shadow=False)
    else:
        in_water(c, lambda: P_(c, "prahasta", "stand", 440, T, .9, -1, G + 60, mood="happy", a1u=40 + 20 * sin(T * 3), a1f=100), wy + 30)
    water_over(c, T, wy, -320, 560)
    c.drawPath(smooth([(560, wy + 90), (700, wy + 20), (1000, wy), (1400, wy + 20), (1400, H + 320), (480, H + 320)]), fill((240, 226, 196)))
    splash(c, 440, wy + 20, max(0., t - .9), 1. if t > .9 else 0.)
    heap(c, 900, wy + 110, ss((t - 1.4) / (D - 1.6)) * 1.3)
    vig(c)
def s_snaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; cam(c, z, 540, hy(z, G - 1000, 520)); bg(c, "dhaara", p_dhaara, 30 * u)
    wy = G - 330; nm = ss((t - D * .4) / .5)
    in_water(c, lambda: P_(c, "ravan", "namaste" if nm > .5 else "hero", 540, T, 1.08, 1, G + 30 - 30 * u, mood="happy" if nm > .5 else "n", head=10 * nm + 2 * sin(T * 1.2), a1u=150 if nm <= .5 else 42, a1f=170 if nm <= .5 else 140), wy)
    water_over(c, T, wy); ripples(c, 540, wy + 10, T, (230, 246, 255), 3)
    drops(c, T, 540, wy - 500, 160, 16, 1 - nm * .6); vig(c)
def s_ling(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 520, hy(z, G - 1180, 380)); bg(c, "vedi", p_vedi, -30 * u)
    walk(c, "ravan", 1120, 860, t, .3, 2.6, 1.0, -1, G + 20, n="namaste", mood="happy", head=8)
    xx = 380 + 260 * (1 - ss(t / 2.2)); sh = G - 472 * .82
    glow(c, xx, sh - 260, 300, (255, 220, 120), .5 + .1 * sin(T * 3))
    for i, dx in enumerate((-230, 230)): walk(c, f"vahak41_{i}", 380 + dx + 260, 380 + dx, t, 0, 2.2, .82, -1, G, mood="n")
    yb = sh + 3 * sin(T * 6)
    shape(c, poly([(xx - 320, yb - 10), (xx + 320, yb - 10), (xx + 320, yb + 14), (xx - 320, yb + 14)]), (200, 140, 40), 4)
    shape(c, poly([(xx - 190, yb - 10), (xx + 190, yb - 10), (xx + 170, yb - 50), (xx - 170, yb - 50)]), (190, 40, 50), 4)
    shivling(c, xx, yb - 50, .9, T)
    petals(c, T, 12, 4103); vig(c)
def s_naach(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 560, hy(z, G - 1000, 270)); bg(c, "vedi", p_vedi, 30 * u)
    altar(c, 290, G - 20, 230); heap(c, 290, G - 60, 1.1, 4121); shivling(c, 290, G - 70, 1.05, T)
    up = ss((t - D * .35) / .5); sw = sin(T * 4.2)
    if up < .05: P_(c, "ravan", "namaste", 760, T, 1.05, -1, G, mood="happy", head=12)
    else:
        P_(c, "ravan", "stand", 760 + 18 * sw * up, T, 1.05, -1, G, mood="happy", talk=.35 * up * (1 + sin(T * 7)), lean=4 + 8 * sw * up, head=-10 * up + 6 * sw * up,
           a1u=42 + 128 * up + 12 * sw, a1f=140 + 35 * up, a2u=38 + 132 * up - 12 * sw, a2f=138 + 37 * up, f1x=48 + 20 * sw * up, f1y=max(0., 22 * sw) * up)
    petals(c, T, 24, 4104); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .9), (1.8, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.15 + .06 * u; cam(c, z, 540, hy(z, GB - 1000, 270)); bg(c, "baadh", p_baadh, -30 * u)
    v = 700 * ss(t / .8) + 80; gone = ss((t - .4) / 2.0)
    altar(c, 250, GB - 10, 180); heap(c, 250, GB - 50, 1 - .8 * gone, 4122); shivling(c, 250, GB - 60, .7, T)
    lk = ss((t - .6) / .4)
    P_(c, "ravan", "guard" if lk > .5 else "namaste", 760, T, 1.0, -1, GB, mood="angry" if lk > .5 else "happy", head=-4 * lk + 2 * sin(T * 2))
    c.drawRect(R(-320, GB + 20, W + 320, H + 320), fill((50, 100, 120)))
    for k in range(5):
        y = GB + 70 + k * 100; c.drawPath(smooth([(-400 + ((T * v * (1 + k * .1)) % 400) + q * 400, y + (30 if q % 2 else -16)) for q in range(7)], False), line((180, 220, 230), 16, .6))
    current(c, T, GB + 40, 1900, v); floaters(c, T, GB + 40, 1900, v * .9, int(14 + 26 * gone))
    vig(c)

N, RV = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "क्या आप जानते हैं, रावण के आगे-आगे सोने की कौन-सी चीज़ चलती थी?", "Kya aap jaante hain, Ravan ke aage-aage *sone* ki kaun-si cheez *chalti* thi?", pad=.15),
 L("mahish", "N", (S, "+8%", "+0Hz"), "रावण, राजा अर्जुन से लड़ने उनकी नगरी माहिष्मती पहुँचा।", "Ravan, raja *Arjun* se ladne unki nagri *Mahishmati* pahuncha.", pad=.15),
 L("lalkar", "RV", (M, "+8%", "-24Hz"), "कहाँ है अर्जुन? उसे बताओ, रावण उसकी ताकत नापने आया है!", "Kahaan hai *Arjun?* Use batao, *Ravan* uski taakat naapne aaya hai!", pad=.2),
 L("udaan", "N", (S, "+4%", "+0Hz"), "पर राजा तो नर्मदा गए थे। रावण पुष्पक पर विंध्य पर्वत पार कर गया।", "Par raja to *Narmada* gaye the. Ravan *Pushpak* par Vindhya parvat paar kar gaya.", pad=.2),
 L("ganga", "RV", (M, "-6%", "-20Hz"), "अरे, ये तो साक्षात गंगा है! सूरज भी मुझसे डरकर चाँद जैसा ठंडा हो गया!", "Arre, ye to saakshaat *Ganga* hai! Suraj bhi mujhse darkar *chaand* jaisa thanda ho gaya!", pad=.2),
 L("phool", "N", (S, "+10%", "+2Hz"), "उसके मंत्री नदी में कूद पड़े, और पल भर में फूलों का पहाड़ लगा दिया!", "Uske mantri nadi mein *kood* pade, aur pal bhar mein *phoolon ka pahaad* laga diya!", pad=.2),
 L("snaan", "N", (S, "-4%", "+0Hz"), "फिर रावण ने नदी में स्नान किया, और हाथ जोड़कर आगे बढ़ा।", "Phir Ravan ne nadi mein *snaan* kiya, aur *haath jodkar* aage badha.", pad=.15),
 L("ling", "N", (S, "-10%", "-2Hz"), "उसके आगे-आगे चलता था, एक सोने का शिवलिंग! रावण जहाँ जाता, उसे साथ ले जाता।", "Uske aage-aage chalta tha, ek *sone ka Shivling!* Ravan jahan jaata, use saath le jaata.", pad=.25, pre=.5),
 L("naach", "N", (S, "+4%", "+2Hz"), "रेत की वेदी पर उसने फूल और चंदन चढ़ाए, और हाथ उठाकर नाचने-गाने लगा!", "Ret ki vedi par usne *phool aur chandan* chadhaaye, aur haath uthaakar *naachne-gaane* laga!", pad=.25),
 L("end", "N", (S, "+8%", "+0Hz"), "अगले भाग में: अचानक नर्मदा उल्टी बहने लगी, और रावण के फूल बह गए!", "Agle bhaag mein: achanak *Narmada* ulti behne lagi, aur Ravan ke *phool* beh gaye!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, mahish=2, lalkar=3, udaan=1, ganga=0, phool=2, snaan=0, ling=1, naach=2, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .2), (110, .14), (146.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(41)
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
    chime = lambda t, g=.25: (au.add(f, t, au.bell(784, 2.0), g), au.add(f, t + .15, au.bell(1046, 1.8), g * .7))
    water = lambda t, g=.3, d=.8: au.add(f, t, au.band(au.noise(d), 300, 3000) * np.exp(-au.tarr(d) * 4), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, au.bell(660, 2.5), .3); chime(s + 1.4, .18)
        if n == "mahish": au.add(f, s + .3, boom(.8), .35)
        if n == "lalkar": au.add(f, s + .3, boom(1.0), .5)
        if n == "udaan": wh(s + .2, .3, 1.2)
        if n == "phool": wh(s + .1, .25, .7); water(s + .9, .5)
        if n == "snaan": water(s + .2, .25, 1.2)
        if n == "ling": au.add(f, s + .5, au.bell(523, 3.0), .35); chime(s + 1.2, .2)
        if n == "naach": [au.add(f, s + .4 + k * .5, au.bell(988, .6), .12) for k in range(int(D / .5) - 1)]
        if n == "end": water(s + .3, .6, 1.6); au.add(f, s + .5, boom(1.0), .4)
if __name__ == "__main__": run("bhaag041", LINES, SH, ("RAMAYAN  |  BHAAG 41", "RAVAN KI SHIV-POOJA"), mus, fx)
