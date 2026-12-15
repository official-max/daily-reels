"""Ramayan bhaag 34 (Uttar kaand, sarg 25): Ravan and Madhu become allies. Ravan enters the Nikumbhila grove and finds
his son Meghnad in a black antelope skin at a sacrifice. Ushanas (Shukra) tells him: seven sacrifices, then the
Maheshvara sacrifice; gifts: a celestial chariot going where it wills, the illusion of darkness, two inexhaustible
quivers, an unbreakable bow. Ravan: "Not well done, Indra our foe was worshipped; what is done is done." At the palace
Vibhishan rebukes him for the captive women and tells him Madhu has carried off Kumbhinasi (granddaughter of Malyavan)
while Meghnad was at the sacrifice, Vibhishan in the water and Kumbhakarna asleep: "the fruit of your conduct."
Ravan orders his chariot and army: having slain Madhu he will go to the region of the gods. Meghnad leads, Ravan in the
centre, Kumbhakarna at the rear; Vibhishan stays in Lanka. In Madhupura Madhu is asleep; Kumbhinasi falls at Ravan's
feet: "Do not slay my lord; to become a widow is the greatest misfortune." Ravan: "Do not tremble. I shall not slay
Madhu, out of affection for you; he shall come with me to conquer the gods." Madhu honours him, becomes his ally; after
one night Ravan marches on and camps on Kailash.
Script: scripts/034.md. Ravan, Meghnad, Vibhishan, Kumbhkaran from cast/ramayan.json; Shukra, Madhu, Kumbhinasi are new
designs in the cast file. 60 fps.
    python engine/bhaag034.py preview   -> out/preview_bhaag034.jpg
    python engine/bhaag034.py           -> out/sample_bhaag034.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, moon, stars
import factory as fa
from bhaag001 import petals, pillar, arch, lamp
from bhaag005 import fire
from bhaag006 import wgrad
from bhaag007 import rath
from bhaag008 import ghoda
import bhaag033                       # registers the captive women of bhaag 33 (they are still in the palace)
from bhaag033 import WOMEN, SOL, clouds as cloudrow
from bhaag023 import flash
from bhaag024 import fade, fy
from bhaag031 import bl, dust
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Meghnad", "Vibhishan", "Kumbhkaran", "Shukra", "Madhu", "Kumbhinasi"): rig.CAST[n.lower()] = fa.make(BY[n])
# Meghnad at the sacrifice: same face and colours, without the helmet, wrapped in the black antelope skin
rig.CAST["meghtap"] = fa.make(dict(BY["Meghnad"], name="Meghtap", crown="none", top="robe", cloth=[40, 34, 34], edge=[200, 190, 170], weapon="danda"))

# ---------------- places, painted once (all new: Lanka's inner palace by night, the Nikumbhila grove, the sky of the
# boons, Ravan's hall, the march over the sea, Madhupura, the camp on Kailash)
def p_antahpur(c):
    """Lanka's inner palace at night: moon, domes with lit windows, a pale terrace."""
    r = random.Random(3401); wgrad(c, [(0, (14, 14, 50)), (.55, (70, 40, 100)), (1, (40, 20, 50))], -320, H + 320); stars(c, r, 80, 800)
    moon(c, 820, 470, 100)
    for x, h in ((-60, 640), (200, 480), (430, 720), (700, 520), (960, 680), (1180, 560)):
        c.drawRect(R(x - 110, 1330 - h, x + 110, 1330), fill((46, 24, 60)))
        c.drawPath(smooth([(x - 120, 1330 - h), (x, 1330 - h - 170), (x + 120, 1330 - h)]), fill((60, 30, 76)))
        for k in range(4): c.drawRect(R(x - 22, 1330 - h + 50 + k * 120, x + 22, 1330 - h + 100 + k * 120), fill((255, 190, 90), .75))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((120, 110, 140)))
    for i in range(12): c.drawLine(-320 + i * 160, 1320, -700 + i * 240, H + 320, line((90, 80, 110), 4, .6))
    for x in (-40, 1120): pillar(c, x, 300, 1330, 48, (90, 50, 80), (230, 170, 60))
def p_nikumbhila(c):
    """The Nikumbhila grove: dark trees, rows of sacrificial posts and altars glowing in the night."""
    r = random.Random(3402); wgrad(c, [(0, (16, 30, 30)), (.6, (60, 50, 40)), (1, (40, 26, 20))], -320, H + 320)
    for i in range(18):
        x = -300 + i * 100 + r.uniform(-30, 30); h = r.uniform(800, 1100)
        c.drawLine(x, 1300, x, 1300 - h, line((30, 26, 24), 26))
        for q in range(4): c.drawCircle(x + r.uniform(-90, 90), 1300 - h + r.uniform(-60, 220), r.uniform(110, 170), fill((22 + i % 3 * 8, 46 + i % 2 * 12, 36)))
    glow(c, 540, 1200, 900, (255, 150, 60), .35)
    for row, (y, k) in enumerate(((1180, .55), (1250, .8))):
        for i in range(9):
            x = -200 + i * 190 + row * 95
            c.drawLine(x, y, x, y - 360 * k, line((120, 80, 50), 16 * k)); c.drawRect(R(x - 22 * k, y - 360 * k, x + 22 * k, y - 330 * k), fill((220, 170, 70)))
            shape(c, poly([(x + 50 * k, y), (x + 50 * k, y - 50 * k), (x + 150 * k, y - 50 * k), (x + 150 * k, y)]), (150, 120, 100), 3); glow(c, x + 100 * k, y - 60 * k, 70 * k, (255, 170, 70), .7)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((80, 54, 36)))
    for i in range(30): c.drawOval(R(*(lambda x, y: (x, y, x + 60, y + 12))(r.uniform(-300, W + 300), r.uniform(1320, H + 300))), fill((110, 76, 50), .6))
def p_maaya(c):
    """The boons: a deep violet sky of storm clouds and stars."""
    r = random.Random(3403); wgrad(c, [(0, (20, 10, 50)), (.5, (80, 40, 120)), (1, (30, 16, 50))], -320, H + 320); stars(c, r, 120, 1400)
    cloudrow(c, r, 12, 1450, H + 200, (70, 50, 110), .85, 1, 1.6)
    cloudrow(c, r, 6, 200, 700, (110, 80, 150), .35)
def p_mahal(c):
    """Ravan's hall at night: maroon walls, gold arches, dark gold pillars, lamps, a polished floor."""
    r = random.Random(3404); wgrad(c, [(0, (60, 10, 24)), (.6, (150, 40, 50)), (1, (80, 20, 30))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1150, 110, 560, (230, 170, 60))
    for x in (-40, 280, 800, 1120): pillar(c, x, 340, 1330, 46, (110, 40, 50), (240, 180, 60))
    for x in (140, 940): lamp(c, x, 560)
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((60, 20, 30)))
    for i in range(14):
        for j in range(8):
            if (i + j) % 2: c.drawRect(R(-320 + i * 140, 1320 + j * 110, -180 + i * 140, 1430 + j * 110), fill((90, 30, 40)))
def p_aakash(c):
    """The march: a stormy orange dawn high over the sea."""
    r = random.Random(3405); wgrad(c, [(0, (50, 50, 110)), (.45, (230, 120, 80)), (.6, (255, 200, 120)), (1, (40, 80, 120))], -320, H + 320)
    c.drawRect(R(-320, 1500, W + 320, H + 320), fill((40, 80, 120)))
    for i in range(40): x = r.uniform(-300, W + 300); y = r.uniform(1520, H + 300); c.drawLine(x, y, x + r.uniform(60, 200), y, line((200, 220, 240), 4, .5))
    cloudrow(c, r, 7, 200, 800, (255, 230, 210), .45)
    cloudrow(c, r, 12, 1380, 1560, (255, 236, 220), .85, 1, 1.5)
def p_madhupur(c):
    """Madhupura: a honey-gold city in the afternoon, round domes, a garden of flowering trees."""
    r = random.Random(3406); wgrad(c, [(0, (110, 160, 220)), (.6, (250, 220, 160)), (1, (230, 190, 120))], -320, H + 320)
    for x, h in ((-80, 520), (180, 680), (460, 560), (740, 720), (1020, 540), (1240, 620)):
        c.drawRect(R(x - 120, 1300 - h, x + 120, 1300), fill((226, 170, 80)))
        c.drawPath(smooth([(x - 130, 1300 - h), (x - 90, 1300 - h - 120), (x, 1300 - h - 170), (x + 90, 1300 - h - 120), (x + 130, 1300 - h)]), fill((240, 150, 50)))
        c.drawCircle(x, 1300 - h - 180, 14, fill((255, 230, 120)))
        for k in range(3): c.drawPath(smooth([(x - 30, 1300 - h + 160 + k * 150), (x, 1300 - h + 110 + k * 150), (x + 30, 1300 - h + 160 + k * 150)]), fill((150, 90, 40)))
    for x in (-180, 120, 980, 1260):
        c.drawLine(x, 1310, x, 1000, line((110, 70, 40), 24))
        for q in range(5): c.drawCircle(x + r.uniform(-110, 110), 1000 + r.uniform(-120, 40), r.uniform(80, 120), fill((80, 150, 70)))
        for q in range(14): c.drawCircle(x + r.uniform(-150, 150), 1000 + r.uniform(-180, 60), 9, fill((255, 120, 150)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((200, 160, 110)))
    for i in range(10): c.drawLine(-320, 1340 + i * 60, W + 320, 1340 + i * 60, line((170, 130, 90), 4, .5))
def p_kailash(c):
    """Kailash by moonlight: the white peak, blue slopes, the tents of the camp."""
    r = random.Random(3407); wgrad(c, [(0, (10, 16, 50)), (.55, (50, 70, 130)), (1, (20, 30, 60))], -320, H + 320); stars(c, r, 160, 900)
    moon(c, 250, 420, 110)
    shape(c, poly([(-320, 1150), (180, 800), (420, 560), (580, 400), (740, 560), (960, 800), (1400, 1150)]), (110, 130, 180), 6)
    c.drawPath(poly([(420, 560), (580, 400), (740, 560), (660, 600), (580, 540), (500, 620)]), fill((240, 246, 255)))
    c.drawRect(R(-320, 1140, W + 320, H + 320), fill((40, 50, 90)))
    for i in range(9):
        x = -200 + i * 170 + r.uniform(-30, 30); y = 1190 + (i % 3) * 30
        shape(c, poly([(x - 70, y), (x, y - 110), (x + 70, y)]), (170, 60, 60) if i % 2 else (200, 160, 80), 4); glow(c, x + 90, y - 10, 60, (255, 160, 60), .6)

# ---------------- things
def walker(c, who, x, T, s, d, y, sp=7., n="stand", **k):
    """Walking in profile: legs swing, the body bobs."""
    ph = T * sp; k.setdefault("weapon", False); k.update(f1x=50 + 46 * sin(ph), f2x=-50 - 46 * sin(ph))
    stand(c, who, n, x, T, s, d, y - 6 * abs(sin(ph)), **k)
def quiver(c, x, y, k, a=0.):
    """A quiver full of arrows (the inexhaustible quivers)."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k)
    for i in range(5): c.drawLine(-20 + i * 10, -60, -24 + i * 12, -130, line((150, 110, 60), 5)); c.drawPath(poly([(-30 + i * 12, -130), (-18 + i * 12, -130), (-24 + i * 12, -150)]), fill((240, 80, 60)))
    shape(c, poly([(-36, -60), (36, -60), (28, 90), (-28, 90)]), (150, 60, 40), 5); c.drawLine(-36, -40, 36, -40, line((255, 200, 70), 8)); c.drawLine(-30, 60, 30, 60, line((255, 200, 70), 8)); c.restore()
def andhera(c, T, u, x, y):
    """The illusion of darkness: black smoke spreading over the sky (around, never on the faces)."""
    r = random.Random(3410)
    for i in range(26):
        a = r.uniform(0, 2 * pi); d = r.uniform(250, 650) * u; rr = r.uniform(110, 200) * (.4 + .6 * u)
        c.drawCircle(x + cos(a + T * .3) * d * 1.3, y + sin(a + T * .3) * d * .8, rr, fill((10, 6, 20), .5 * u))
def D_(c, who, n, x, T, s, d, y, **k):
    k.setdefault("weapon", False); stand(c, who, n, x, T, s, d, y, **k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
G = GY + 40                                       # ground line of the people
def B(a, b, u, **o): return {**bl(a, b, u), **o}  # blended pose with overrides
def hy(z, top, at=380): return top + (960 - at) / z   # camera centre that puts the top of the tallest head at screen y `at`
def sparks(c, T, n, x, y, a=1.):
    r = random.Random(3411)
    for i in range(n):
        sp, ph = r.uniform(120, 220), r.uniform(0, 9); h = (T * sp + ph * 100) % 600
        c.drawCircle(x + r.uniform(-90, 90) + 20 * sin(T * 3 + i), y - h, r.uniform(4, 8), fill((255, 200, 90), .8 * a * (1 - h / 600)))
def s_hook(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; x = 470 + 200 * u; cam(c, z, x - 95, hy(z, G - 830, 360)); bg(c, "antahpur", p_antahpur, -60 * u)
    k = ss((t - 1.2) / .5)
    walker(c, "kumbhinasi", x - 350, T, 1.0, 1, G, 7, mood="sad", **B("point", "point", 0, a1u=95 - 20 * k, a1f=100, head=12 - 30 * k))
    walker(c, "madhu", x + 40, T, 1.12, 1, G, 7, weapon=True, mood="angry", a2u=-85, a2f=-75, head=-4)
    vig(c)
def s_nikum(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .05 * u; cam(c, z, 530, fy(z, G)); bg(c, "nikumbhila", p_nikumbhila, -50 * u)
    fire(c, 640, G - 10, .75, T)
    stand(c, "meghtap", "kneel", 880, T, 1.0, -1, G, weapon=False, mood="n", a1u=70 + 10 * sin(T * 2), a1f=110, a2u=60, a2f=100, head=6)
    if t < 2.4: walker(c, "ravan", 130 + 160 * ss(t / 2.4), T, .85, 1, G, 6, mood="n")
    else: D_(c, "ravan", "stand", 290, T, .85, 1, G, mood="n", head=6 + 4 * sin(T))
    sparks(c, T, 14, 640, G - 160)
    vig(c)
def s_prashn(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .04 * u; cam(c, z, 540, fy(z, G)); bg(c, "nikumbhila", p_nikumbhila, -20 - 20 * u)
    k = ss((t - .3) / .9)
    D_(c, "meghtap", "stand", 900, T, .95, -1, G, mood="n", **B("kneel", "namaste", k))
    D_(c, "ravan", "talk", 300, T, .9, 1, G, mood="n", talk=tk.get("RV", 0), a1u=60 + 15 * sin(T * 2), a1f=100)
    sparks(c, T, 10, 640, G - 100, .7)
    vig(c)
def s_shukra(c, t, D, tk, T):
    u = ss(t / D); z = 1.6 + .08 * u; cam(c, z, 580, hy(z, G - 730)); bg(c, "nikumbhila", p_nikumbhila, 30 * u)
    fire(c, 330, G - 10, .8, T)
    D_(c, "shukra", "talk", 640, T, 1.05, -1, G, mood="n", talk=tk.get("SK", 0), a1u=70 + 25 * ss((t - 1) / .5) * (1 + sin(T * 2)) / 2, a1f=120, head=-4 + 3 * sin(T * 1.3))
    sparks(c, T, 10, 330, G - 150)
    vig(c)
def s_vardaan(c, t, D, tk, T):
    u = ss(t / D); x = 360 + 200 * ss(t / (D * .5)); y = 1500 - 120 * u + 14 * sin(T * 2); z = 1.3
    cam(c, z, x + 60, hy(z, y - 140 - 745, 400)); bg(c, "maaya", p_maaya, -60 * u, 30 * u)
    m = ss((t - D * .3) / 1.4)
    andhera(c, T, m, x, y - 500)
    glow(c, x, y - 450, 520, (190, 150, 255), .45 * ss(t / .8))
    rath(c, x, y, 1.5, T, 1, rgb=(40, 34, 80), flag=(170, 150, 220),
         rider=lambda c: stand(c, "meghnad", "hero", x - 40, T, 1.0, 1, y - 140, weapon=True, shadow=False, mood="angry", a1u=60, a1f=100))
    q = ss((t - D * .55) / .6)
    if q > 0: quiver(c, x - 190, y - 150, 1.1 * q, -.2); quiver(c, x - 120, y - 140, 1.1 * q, .15)
    vig(c)
def s_vibhi(c, t, D, tk, T):
    u = ss(t / D); z = 1.15 + .05 * u; cam(c, z, 600, fy(z, G)); bg(c, "mahal", p_mahal, -30 * u)
    for i, w in enumerate(WOMEN[:2]): D_(c, w, "namaste", 880 + i * 130, T + i, .62, -1, G - 50, mood="sad", head=16)
    k = ss((t - D * .5) / .4)
    D_(c, "vibhishan", "talk", 400, T, 1.05, 1, G, mood="sad" if k < .5 else "angry", talk=tk.get("VB", 0), **B("talk", "point", k, head=-4))
    vig(c)
def s_kaun(c, t, D, tk, T):
    e = .25; sx, sy = punchcam(t, [(e, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 520, hy(z, G - 735)); bg(c, "mahal", p_mahal, 20 * u)
    k = ss((t - D * .45) / .4)
    D_(c, "ravan", "stand", 450, T, .95, 1, G, mood="angry" if k > .5 else "n", talk=tk.get("RV", 0), **B("stagger", "talk", k, head=-6 + 6 * sin(T * 1.6)))
    vig(c)
def s_karm(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 630, fy(z, G)); bg(c, "mahal", p_mahal, -20 * u)
    k = ss((t - D * .6) / .5)
    D_(c, "ravan", "stand", 900, T, .85, -1, G, mood="sad" if k > .4 else "n", head=4 + 18 * k)
    D_(c, "vibhishan", "point", 250, T, 1.0, 1, G, mood="angry", talk=tk.get("VB", 0), **B("talk", "point", ss((t - .5) / .5)))
    vig(c)
def s_aadesh(c, t, D, tk, T):
    e = .5; sx, sy = punchcam(t, [(e, .8)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.38 + .06 * u; cam(c, z, 560, hy(z, G - 720)); bg(c, "mahal", p_mahal, -30 * u)
    c.drawPaint(fill((120, 0, 20), .25 * ss(t / .5)))
    k = ss((t - .2) / .4)
    D_(c, "ravan", "stand", 500, T, .95, 1, G, weapon=True, mood="angry", talk=tk.get("RV", 0), **B("guard", "roar", k * (.6 + .4 * sin(T * 3) ** 2)))
    flash(c, t, e, .35, (255, 200, 160)); vig(c)
def s_kooch(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 540, fy(z, G) - 30); bg(c, "aakash", p_aakash, -120 * u)
    for i in range(6):                                                   # riders far behind
        x = (i * 230 + 300 * u + 100) % 1500 - 200; ghoda(c, x, 1180 + (i % 2) * 20, .42, T + i, 1, rgb=(60 + i % 3 * 20, 40, 40))
        stand(c, SOL[i % 3], "guard", x + 10, T + i, .36, 1, 1180 + (i % 2) * 20 - 110, weapon=True, shadow=False)
    mx = 900 + 40 * u
    rath(c, mx, 820, .5, T, 1, rgb=(40, 34, 80), flag=(170, 150, 220), rider=lambda c: stand(c, "meghnad", "guard", mx - 15, T, .38, 1, 820 - 55, weapon=True, shadow=False))
    walker(c, "kumbhkaran", 150 + 30 * u, T, .85, 1, G - 20, 4, weapon=True, mood="n", shadow=False)
    xr = 660 + 40 * u
    rath(c, xr, G + 20, 1.2, T, 1, rider=lambda c: stand(c, "ravan", "hero", xr - 40, T, .9, 1, G + 20 - 110, weapon=True, shadow=False, mood="angry"))
    cloudrow(c, random.Random(3413), 6, 1520, 1800, (255, 236, 220), .9, .8, 1.3)
    vig(c)
def s_madhupur(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 580, fy(z, G)); bg(c, "madhupur", p_madhupur, -40 * u)
    a = ss(t / 2.2)
    if a < 1: walker(c, "ravan", 1180 - 380 * a, T, .9, -1, G, 6, mood="angry")
    else: D_(c, "ravan", "stand", 800, T, .9, -1, G, mood="n", head=10)
    k = ss((t - 2.0) / .8); g = ss((t - 2.8) / .8)
    D_(c, "kumbhinasi", "stand", 260 + 120 * k, T, 1.0, 1, G, mood="sad", **(B("kneel", "crouch", g, head=20 + 10 * g) if k >= 1 else B("stand", "kneel", k, head=10 + 10 * k)))
    if t > 2.8: dust(c, 480, G + 10, t - 2.8, seed=3414)
    vig(c)
def s_vinti(c, t, D, tk, T):
    u = ss(t / D); z = 1.65 + .08 * u; cam(c, z, 540, hy(z, G - 712, 400)); bg(c, "madhupur", p_madhupur, 20 * u)
    D_(c, "kumbhinasi", "namaste", 500, T, 1.08, 1, G, mood="sad", talk=tk.get("KN", 0), head=8 + 6 * sin(T * 1.5))
    petals(c, T, 8, 3415); vig(c)
def s_vachan(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 590, fy(z, G)); bg(c, "madhupur", p_madhupur, -20 * u)
    k = ss((t - .6) / 1.2)
    D_(c, "kumbhinasi", "stand", 250, T, 1.0, 1, G + 30 * (1 - k), mood="sad" if k < .6 else "happy", **B("kneel", "namaste", k))
    D_(c, "ravan", "talk", 830, T, .9, -1, G, mood="n", talk=tk.get("RV", 0), **B("talk", "point", .3 + .3 * sin(T * 1.7) ** 2))
    vig(c)
def s_sandhi(c, t, D, tk, T):
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.05 + .04 * u; cam(c, z, 560, fy(z, G)); bg(c, "madhupur", p_madhupur, -30 * u)
        a = ss(t / 1.4)
        stand(c, "madhu", "namaste" if a >= 1 else "stand", 1180 - 270 * a, T, 1.05, -1, G, weapon=a < 1, mood="happy", f1x=50 + 40 * sin(T * 7) * (1 - a), f2x=-50 - 40 * sin(T * 7) * (1 - a))
        D_(c, "ravan", "hero", 300, T, .9, 1, G, mood="happy", head=-4)
    else:
        u = ss((t - cut) / (D - cut)); z = 1.05 + .05 * u; cam(c, z, 560, fy(z, G)); bg(c, "kailash", p_kailash, -40 * u)
        walker(c, "madhu", 830 + 60 * u, T + .4, .85, 1, G, 5, weapon=True, mood="n")
        walker(c, "ravan", 330 + 60 * u, T, .85, 1, G, 5, weapon=True, mood="n")
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.22 + .08 * u; cam(c, z, 600, hy(z, G - 850, 420 + 30 * u)); bg(c, "kailash", p_kailash, -40 * u, 20 * u)
    D_(c, "ravan", "stand", 640, T, 1.1, -1, G, mood="n", head=-18 + 6 * sin(T * .8), a1u=40, a1f=60)
    petals(c, T, 10, 3416); vig(c)

N, RV, VB, SK, KN = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-2%", "+8Hz"), (M, "-10%", "-16Hz"), (S, "+2%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण दूसरों की बेटियाँ उठा रहा था... और कोई उसकी अपनी बहन उठा ले गया!", "Ravan doosron ki betiyan utha raha tha... aur koi uski apni *behen* utha le gaya!", pad=.2),
 L("nikum", "N", N, "लंका लौटकर रावण निकुंभिला वन पहुँचा, जहाँ उसका पुत्र मेघनाद यज्ञ कर रहा था।", "Lanka lautkar Ravan *Nikumbhila* van pahuncha, jahan uska putra *Meghnad* yagya kar raha tha.", pad=.2),
 L("prashn", "RV", RV, "बेटा, तुम यहाँ क्या कर रहे हो? सच बताओ!", "Beta, tum yahan *kya* kar rahe ho? Sach batao!", pad=.2),
 L("shukra", "SK", SK, "राजन, तुम्हारे पुत्र ने सात यज्ञ किए, और उसे दिव्य वरदान मिले हैं।", "Rajan, tumhare putra ne *saat yagya* kiye, aur use divya *vardaan* mile hain.", pad=.2),
 L("vardaan", "N", N, "इच्छा से उड़ने वाला रथ, अंधेरे की माया, अक्षय तरकश और अटूट धनुष!", "Ichchha se udne waala *rath,* andhere ki *maaya,* akshay tarkash aur atoot dhanush!", pad=.2),
 L("vibhi", "VB", VB, "भैया, पराई कन्याएँ उठा लाना कुल का नाश करेगा! और मधु हमारी बहन कुंभीनसी को ले गया!", "Bhaiya, paraayi kanyaen utha laana kul ka *naash* karega! Aur *Madhu* hamari behen Kumbhinasi ko le gaya!", pad=.2),
 L("kaun", "RV", RV, "मुझे पता ही नहीं! कौन है ये मधु?", "Mujhe pata hi nahi! *Kaun* hai ye *Madhu?*", pad=.2),
 L("karm", "VB", VB, "हम यज्ञ, स्नान और नींद में थे, तब मधु उसे ले गया। ये आपके ही कर्मों का फल है!", "Hum yagya, snaan aur neend mein the, tab Madhu use le gaya. Ye aapke hi *karmon* ka *phal* hai!", pad=.2),
 L("aadesh", "RV", RV, "मेरा रथ तैयार करो! आज मधु को मारकर, मैं देवलोक जीतने चलूँगा!", "Mera *rath* taiyaar karo! Aaj Madhu ko maarkar, main *devlok* jeetne chalunga!", pad=.2),
 L("kooch", "N", N, "आगे मेघनाद, बीच में रावण, पीछे कुंभकर्ण। विभीषण लंका में ही रहे।", "Aage Meghnad, beech mein *Ravan,* peeche Kumbhkaran. *Vibhishan* Lanka mein hi rahe.", pad=.2),
 L("madhupur", "N", N, "मधुपुर में मधु नहीं मिला। डरी हुई कुंभीनसी रावण के पैरों में गिर पड़ी।", "Madhupur mein Madhu nahi mila. Dari hui *Kumbhinasi* Ravan ke *pairon* mein gir padi.", pad=.2),
 L("vinti", "KN", KN, "भैया, मेरे पति को मत मारिए! विधवा होना सबसे बड़ा दुख है।", "Bhaiya, mere *pati* ko mat maariye! *Vidhva* hona sabse bada dukh hai.", pad=.2),
 L("vachan", "RV", RV, "डरो मत बहन! तुम्हारे स्नेह के कारण मैं मधु को नहीं मारूँगा।", "Daro mat behen! Tumhare *sneh* ke kaaran main Madhu ko nahi *maarunga.*", pad=.2),
 L("sandhi", "N", N, "मधु ने रावण का सत्कार किया, उसका साथी बना, और सेना कैलाश पहुँची।", "Madhu ne Ravan ka satkaar kiya, uska *saathi* bana, aur sena *Kailash* pahunchi.", pad=.3),
 L("end", "N", N, "अगले भाग में: कैलाश की चाँदनी रात, और नलकूबर के श्राप की कहानी!", "Agle bhaag mein: Kailash ki *chaandni* raat, aur *Nalkuber* ke shrap ki kahani!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, nikum=1, prashn=0, shukra=1, vardaan=3, vibhi=1, kaun=2, karm=1, aadesh=3, kooch=3, madhupur=1, vinti=0, vachan=1, sandhi=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 277, 330, 349, 392, 415, 494]; r = random.Random(34)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 400 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    chime = lambda t, g=.25: (au.add(f, t, au.bell(784, 2.0), g), au.add(f, t + .15, au.bell(1046, 1.8), g * .7))
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, boom(1.0), .4)
        if n == "nikum": au.add(f, s + .3, au.bell(330, 2.5), .3)
        if n == "vardaan": wh(s + .3, .3, 1.2); au.add(f, s + D * .3, boom(1.2), .35)
        if n == "kaun": au.add(f, s + .25, boom(.8), .4)
        if n == "aadesh": au.add(f, s + .5, boom(1.2), .55)
        if n == "kooch": [au.add(f, s + .3 + i * .5, thump(), .6) for i in range(8)]
        if n == "madhupur": au.add(f, s + 2.8, thump(), .7)
        if n == "vachan": chime(s + .6, .2)
        if n == "end": chime(s + .3, .22)
if __name__ == "__main__": run("bhaag034", LINES, SH, ("RAMAYAN  |  BHAAG 34", "RAVAN AUR MADHU"), mus, fx)
