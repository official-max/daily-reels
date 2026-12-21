"""Ramayan bhaag 58 (Baal kaand, sarg 7): the administration of Ayodhya. King Dasaratha had eight famed counsellors
(Dhrishti, Jayanta, Vijaya, Siddhartha, Arthasadhaka, Ashoka, Mantrapala, Sumantra), tireless and honest; the sages
Vasishtha and Vamadeva advised him. The ministers were truthful, free from avarice, informed by their agents of the
needs of the people; they filled the treasury without burdening the learned and the warriors, punished according to
what one could bear, never punished even an enemy without fault, and even passed judgment on their own sons if they
broke the law. The king never let unrighteousness cause dissension, was known as an ocean of truth, had none equal
to him, and shone like the sun illumining the world.
Script: scripts/058.md. Dashrath from the cast (unchanged); Vasishtha and Vamadev are new cast designs. The ministers,
the minister's son, the spy and the merchant are nameless (one-off specs / factory). 60 fps.
    python engine/bhaag058.py preview   -> out/preview_bhaag058.jpg
    python engine/bhaag058.py           -> out/sample_bhaag058.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from math import exp
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from front import front
from bhaag001 import petals, p_sabha, seated, arch, lamp, pillar
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag056 import tower, birds, hand, GOLDC
from bhaag057 import thali, kund
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["dashrath"] = fa.make(BY["Dashrath"])
rig.CAST["vasishtha"] = fa.make(BY["Vasishtha"])
rig.CAST["vamadev"] = fa.make(BY["Vamadev"])
def person(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", skin="wheat", hair="short", beard="moustache", crown="turban",
              tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[60, 140, 200], edge=[250, 200, 70], jewel=[220, 60, 80],
              weapon="none", pose="stand", size=1.0); sp.update(k); rig.CAST[key] = fa.make(sp)
    if sp["weapon"] == "none": rig.CAST[key]["weapon"] = None
person("mantri1", age="old", beard="long", hair_rgb=[214, 210, 204], top="robe", lower="long", cloth=[110, 36, 70], edge=GOLDC, crown="turban", eyes="wise", skin="wheat")
person("mantri2", beard="moustache", top="robe", lower="long", cloth=[40, 90, 140], edge=GOLDC, crown="turban", skin="brown")
person("mantri3", age="old", beard="short", hair_rgb=[180, 176, 170], top="robe", lower="long", cloth=[30, 110, 90], edge=GOLDC, crown="turban", skin="fair")
person("mantri4", beard="short", top="robe", lower="long", cloth=[200, 110, 30], edge=(250, 240, 220), crown="turban", skin="wheat")
person("putra", age="young", beard="none", crown="none", hair="short", cloth=[70, 150, 170], edge=(240, 230, 210), skin="wheat", tilak="none")
person("gupchar", beard="stubble", crown="none", hair="long", cloth=[54, 50, 70], edge=(120, 110, 130), skin="brown", tilak="none", eyes="calm")
person("vyapari", beard="curled", cloth=[230, 170, 40], edge=(200, 50, 50), crown="turban", skin="wheat", build="normal")

# ---------------- places, painted once
def tarazu_emblem(c, x, y, k=1.):
    """A gold scale of justice carved on the back wall (still)."""
    c.drawLine(x, y, x, y + 300 * k, line((200, 150, 50), 14 * k)); c.drawLine(x - 170 * k, y + 40 * k, x + 170 * k, y + 40 * k, line((200, 150, 50), 12 * k))
    for d in (-1, 1):
        c.drawLine(x + d * 170 * k, y + 40 * k, x + d * 120 * k, y + 170 * k, line((200, 150, 50), 4 * k)); c.drawLine(x + d * 170 * k, y + 40 * k, x + d * 220 * k, y + 170 * k, line((200, 150, 50), 4 * k))
        c.drawPath(smooth([(x + d * 110 * k, y + 170 * k), (x + d * 170 * k, y + 210 * k), (x + d * 230 * k, y + 170 * k)]), fill((220, 170, 60)))
    shape(c, oval(x, y - 10 * k, 30 * k), (240, 190, 70), 4); c.drawRect(R(x - 80 * k, y + 300 * k, x + 80 * k, y + 330 * k), fill((200, 150, 50)))
def p_nyay(c):
    """The hall of justice: dark stone walls, tall pillars, a gold scale carved high on the back wall, a raised dais."""
    r = random.Random(5811); wgrad(c, [(0, (40, 34, 60)), (.5, (90, 70, 90)), (1, (60, 46, 50))], -320, H + 320)
    for i in range(14):
        for j in range(8): x = -320 + j * 240 + (120 if i % 2 else 0); y = 100 + i * 80; c.drawRect(R(x, y, x + 236, y + 76), line((70, 56, 80), 3))
    glow(c, 540, 520, 520, (255, 210, 140), .25); tarazu_emblem(c, 540, 300, 1.1)
    for x in (-120, 200, 880, 1200): pillar(c, x, 120, 1300, 58, (150, 130, 140), (200, 160, 70))
    shape(c, poly([(-320, 1300), (-320, 1230), (W + 320, 1230), (W + 320, 1300)]), (130, 104, 110), 5)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((90, 70, 76)))
    for i in range(10): c.drawLine(-320, 1340 + i * 90, W + 320, 1340 + i * 90, line((70, 54, 60), 3))
    c.drawPath(poly([(340, 1300), (740, 1300), (980, H + 320), (100, H + 320)]), fill((140, 40, 50)))
def p_yagyashala(c):
    """The palace yagya-shala in the morning: saffron banners between carved pillars, a bright sky behind, a clean floor."""
    r = random.Random(5812); wgrad(c, [(0, (150, 200, 250)), (.45, (255, 236, 200)), (1, (230, 200, 150))], -320, H + 320)
    for x, h, w in ((-100, 520, 110), (300, 640, 130), (780, 640, 130), (1180, 520, 110)): tower(c, x, 1150, h, w, (250, 230, 200), gems=False)
    for x in (-160, 180, 900, 1240): pillar(c, x, 260, 1220, 50, (236, 210, 170), (230, 150, 50))
    for x in (20, 1060):
        c.drawLine(x, 280, x, 700, line((150, 100, 40), 6)); c.drawPath(poly([(x - 60, 300), (x + 60, 300), (x + 60, 640), (x, 600), (x - 60, 640)]), fill((255, 150, 30)))
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((226, 196, 150)))
    for i in range(8): c.drawLine(-320, 1260 + i * 100, W + 320, 1260 + i * 100, line((200, 166, 120), 3))
    for i in range(12): c.drawCircle(r.uniform(-200, 1280), r.uniform(1300, 1500), r.uniform(6, 12), fill((255, 160, 40), .8))
def p_kaksh(c, eve=False):
    """The council room: shelves with scroll rolls, a big window to the city, a carved low desk. eve: lamplit evening."""
    sky = [(0, (240, 140, 90)), (1, (90, 60, 120))] if eve else [(0, (140, 200, 250)), (1, (250, 236, 210))]
    wgrad(c, [(0, (70, 40, 40) if eve else (180, 120, 80)), (1, (120, 70, 50) if eve else (230, 190, 140))], -320, H + 320)
    c.save(); c.clipRect(R(320, 300, 760, 940)); wgrad(c, sky, 300, 940)
    for x, h in ((380, 200), (520, 300), (680, 220)): tower(c, x, 940, h, 50, (130, 100, 120) if eve else (250, 230, 200), gems=False)
    c.restore(); c.drawRect(R(320, 300, 760, 940), line((120, 70, 40), 26))
    for x0 in (-300, 820):
        c.drawRect(R(x0, 260, x0 + 560, 1200), fill((110, 64, 40))); c.drawRect(R(x0, 260, x0 + 560, 1200), line(INK, 6))
        for j in range(5):
            y = 320 + j * 180; c.drawRect(R(x0, y + 140, x0 + 560, y + 160), fill((80, 46, 30)))
            for i in range(8): shape(c, oval(x0 + 40 + i * 66, y + 110, 28, 28), (240, 220, 170) if (i + j) % 3 else (230, 190, 120), 3)
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((150, 90, 60) if eve else (200, 150, 100)))
    for i in range(8): c.drawLine(-320, 1240 + i * 100, W + 320, 1240 + i * 100, line((120, 70, 50) if eve else (170, 120, 80), 3))
    if eve:
        for x in (300, 780): lamp(c, x, 1180)
def p_kaksh_eve(c): p_kaksh(c, True)
def p_shaam(c):
    """A lane of Ayodhya at dusk: orange sky, houses with lit windows, the first lamps at the doors."""
    r = random.Random(5813); wgrad(c, [(0, (60, 50, 120)), (.45, (240, 130, 80)), (.7, (250, 190, 120)), (1, (110, 80, 80))], -320, H + 320)
    stars(c, r, 30, 400)
    for x, w, h, wall in ((-220, 200, 760, (150, 100, 110)), (200, 170, 640, (170, 116, 110)), (880, 170, 640, (160, 104, 116)), (1300, 200, 760, (140, 96, 104))):
        shape(c, poly([(x - w, 1300), (x - w, 1300 - h), (x + w, 1300 - h), (x + w, 1300)]), wall, 5)
        for wx in (-.5, .5):
            for wy in (.78, .45): q = R(x + wx * w - 36, 1300 - h * wy - 50, x + wx * w + 36, 1300 - h * wy + 30); glow(c, q.centerX(), q.centerY(), 90, (255, 190, 90), .35); c.drawRect(q, fill((255, 210, 110)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((140, 106, 90)))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1400, 2200), r.uniform(5, 10), fill((120, 90, 76), .7))
    for x in (-40, 420, 660, 1120): lamp(c, x, 1300)
def p_bhor(c):
    """Sunrise over Ayodhya from a palace terrace: a golden sky, domes and towers below, a marble balustrade."""
    r = random.Random(5814); wgrad(c, [(0, (90, 120, 200)), (.35, (250, 170, 110)), (.6, (255, 220, 150)), (1, (210, 170, 140))], -320, H + 320)
    for x, h, w in ((-200, 380, 70), (-20, 480, 90), (180, 330, 60), (900, 330, 60), (1100, 480, 90), (1300, 380, 70)):
        tower(c, x, 1180, h, w, (240, 200, 170), (250, 190, 70), gems=False)
    birds_ = [(r.uniform(100, 980), r.uniform(300, 600)) for _ in range(5)]
    for x, y in birds_: c.drawPath(smooth([(x - 22, y), (x - 8, y - 12), (x, y), (x + 8, y - 12), (x + 22, y)], False), line((60, 40, 60), 4))
    shape(c, poly([(-320, 1280), (-320, 1190), (W + 320, 1190), (W + 320, 1280)]), (250, 236, 226), 5)
    for i in range(30): x = -320 + i * 60; c.drawRect(R(x + 10, 1280, x + 40, 1400), fill((236, 220, 206)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((220, 196, 180)))
    for i in range(8): c.drawLine(-320, 1440 + i * 90, W + 320, 1440 + i * 90, line((200, 176, 160), 3))

# ---------------- things
G = GY + 40
def torch(c, x, y, T, k=1.):
    """A wall torch: a bracket and a flickering flame."""
    c.drawLine(x, y + 120 * k, x, y, line((90, 60, 40), 14 * k)); shape(c, poly([(x - 24 * k, y), (x + 24 * k, y), (x + 14 * k, y + 30 * k), (x - 14 * k, y + 30 * k)]), (150, 110, 60), 3)
    for i in range(4):
        h = (80 + 20 * sin(T * 11 + i * 2.1)) * k * (1 - i * .18)
        c.drawPath(smooth([(x - 22 * k + i * 4 * k, y), (x + 6 * sin(T * 8 + i) * k, y - h), (x + 22 * k - i * 4 * k, y)]), fill(mix((255, 90, 30), (255, 230, 120), i / 3), .9))
def tarazu(c, x, y, T, a, k=1., left=(250, 200, 60)):
    """A brass scale on a stand: beam tilted by a (degrees, + = left pan down); gold coins on the left pan, a weight on the right."""
    c.drawRect(R(x - 70 * k, y + 360 * k, x + 70 * k, y + 390 * k), fill((180, 130, 50))); c.drawLine(x, y + 360 * k, x, y, line((200, 150, 50), 14 * k))
    shape(c, oval(x, y - 16 * k, 22 * k), (240, 190, 70), 3)
    ra = math.radians(a); L = 200 * k
    for d in (-1, 1):
        ex, ey = x + d * L * cos(ra), y - d * L * sin(ra)
        c.drawLine(x, y, ex, ey, line((210, 160, 60), 10 * k))
        py = ey + 160 * k
        c.drawLine(ex, ey, ex - 60 * k, py, line((160, 120, 50), 3 * k)); c.drawLine(ex, ey, ex + 60 * k, py, line((160, 120, 50), 3 * k))
        shape(c, smooth([(ex - 80 * k, py), (ex, py + 40 * k), (ex + 80 * k, py)]), (230, 176, 60), 3)
        if d < 0:
            for i in range(5): shape(c, oval(ex - 36 * k + i * 18 * k, py - 8 * k - (i % 2) * 12 * k, 14 * k, 7 * k), left, 2)
        else: shape(c, poly([(ex - 26 * k, py), (ex - 18 * k, py - 40 * k), (ex + 18 * k, py - 40 * k), (ex + 26 * k, py)]), (120, 110, 120), 3)
def sun(c, x, y, r, a=1.): glow(c, x, y, r * 3.4, (255, 200, 110), .5 * a); c.drawCircle(x, y, r, fill((255, 236, 170), a))
def dim(c, a): c.drawRect(R(-2000, -2000, 4000, 4000), fill((20, 10, 40), a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hall of justice: a stern old minister, big, faces a young man (his son) who lowers his head; torches flicker."""
    u = ss(t / D); z = 1.5 + .12 * u; s = 1.08
    cam(c, z, 580 - 20 * u, hy(z, G - 690 * s, 620)); bg(c, "nyay", p_nyay, 20 - 40 * u)
    torch(c, 60, 640, T); torch(c, 1020, 640, T)
    g = ss((t - .4) / .6); b = ss((t - 1.2) / .6)
    stand(c, "putra", "stand", 360 - 20 * b, T, .98, 1, G + 10, weapon=False, mood="sad", head=8 + 16 * b, lean=-4 * b, a1u=10, a1f=20)
    stand(c, "mantri1", "talk", 760, T, s, -1, G, weapon=False, mood="angry", a1u=10 + 22 * g, a1f=20 + 40 * g, head=-4 * g)
    vig(c)
def s_mantri(c, t, D, tk, T):
    """Ayodhya court: Dashrath on the throne facing us; his ministers on both sides bow to him one after another."""
    u = ss(t / D); z = 1.06 - .04 * u; cam(c, z, 540, 920 - 20 * u); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees" if t < D * .5 else "abhay", mood="happy")
    for i, (who, x, d) in enumerate((("mantri2", 110, 1), ("mantri3", 290, 1), ("mantri4", 790, -1), ("mantri1", 970, -1))):
        g = ss((t - .3 - .45 * i) / .5); stand(c, who, "namaste" if g > .5 else "stand", x, T + i, .74, d, 1480 + (40 if i in (0, 3) else 0), weapon=False, mood="happy", head=18 * g, lean=8 * g)
    petals(c, T, 20, 5821); vig(c)
def s_rishi(c, t, D, tk, T):
    """The yagya-shala: Vasishtha and Vamadev, big, facing us; Vasishtha raises his hand in blessing, the fire leaps."""
    u = ss(t / D); z = 1.24 + .1 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 720, 560)); bg(c, "yagya", p_yagyashala, 20 - 40 * u)
    front(c, "vasishtha", 330, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .6)), mood="happy", shadow=True)
    front(c, "vamadev", 760, y0 + 10, .94, T + 1, sit=0, arms=("rest", "namaste", ss((t - 1.2) / .6)), mood="happy", shadow=True)
    kund(c, 545, y0 + 120, T, .62, max(0., 1 - abs(t - 2.2) / .6))
    vig(c)
def s_lobh(c, t, D, tk, T):
    """The council room: a merchant walks up and holds out a plate of gold coins; the minister raises his palm and turns
    his head away."""
    u = ss(t / D); z = 1.32 + .06 * u; s = 1.0; cam(c, z, 560, hy(z, G - 690 * s, 560)); bg(c, "kaksh", p_kaksh, 30 - 40 * u)
    t1 = D * .38; HOLD = dict(a1u=70, a1f=80)
    g = ss((t - t1 - .1) / .4)
    stand(c, "mantri2", "stand", 880, T, s, -1, G + 10, weapon=False, mood="angry" if g > .5 else "n", a1u=20 + 55 * g, a1f=30 + 70 * g, head=-20 * g, lean=-7 * g)
    walk(c, "vyapari", -160, 220, t, 0, t1, s * .96, 1, G, A=34, mood="happy", head=4, **HOLD)
    if t < t1: x = -160 + (220 + 160) * ss(t / t1) + 150; y = G - 470 + 4 * sin(T * 8)
    else: x, y = hand("vyapari", "stand", 220, G, s * .96, 1, T, **HOLD); x += 20; y -= 6
    thali(c, x, y, 1.0)
    for i in range(6): c.drawCircle(x - 40 + i * 16, y - 20 - (i % 2) * 8, 11, fill((255, 210, 60)))
    vig(c)
def s_gupchar(c, t, D, tk, T):
    """A lane at dusk: a spy in a dark cloth hurries to a minister and whispers what the people need; the minister nods."""
    u = ss(t / D); z = 1.3 + .08 * u; s = 1.0; cam(c, z, 540, hy(z, G - 690 * s, 560)); bg(c, "shaam", p_shaam, -30 + 40 * u)
    t1 = D * .4; g = ss((t - t1) / .4); n = ss((t - t1 - .8) / .4)
    stand(c, "mantri3", "talk", 340, T, s, 1, G + 10, weapon=False, mood="n", head=6 + 10 * n * abs(sin(T * 4)), a1u=8, a1f=26 + 14 * n)
    walk(c, "gupchar", 1300, 800, t, 0, t1, s * .97, -1, G + 20, A=44, mood="n", head=14 * g, lean=6 * g, a1u=10 + 30 * g, a1f=20 + 50 * g)
    vig(c)
def s_nyaay(c, t, D, tk, T):
    """Evening in the council room: a brass scale swings and comes to rest, level; the old minister watches and nods."""
    u = ss(t / D); z = 1.26 + .06 * u; s = 1.0; cam(c, z, 540, hy(z, G - 690 * s, 560)); bg(c, "kaksh_eve", p_kaksh_eve, -20 + 30 * u)
    a = 16 * exp(-t * .9) * cos(t * 4.2)
    tarazu(c, 470, G - 560, T, a, 1.0)
    k = ss((t - D * .55) / .5)
    stand(c, "mantri1", "talk", 900, T, s, -1, G + 10, weapon=False, mood="happy" if k > .5 else "n", head=4 + 10 * k, a1u=30, a1f=90)
    vig(c)
def s_beta(c, t, D, tk, T):
    """Hall of justice (payoff): the minister points at his own son and gives judgment; the son kneels, head bowed; a
    """
    u = ss(t / D); z = 1.36 + .14 * u; s = 1.08; cam(c, z, 580 + 20 * u, hy(z, G - 690 * s, 600)); bg(c, "nyay", p_nyay, -20 + 30 * u)
    torch(c, 60, 640, T); torch(c, 1020, 640, T)
    p = ss((t - .3) / .5); kn = ss((t - 1.4) / .5)
    stand(c, "putra", "kneel" if kn > .5 else "stand", 350, T, .98, 1, G + 20, weapon=False, mood="sad", head=26, lean=-6)
    stand(c, "mantri1", "point" if p > .5 else "talk", 840, T, s, -1, G, weapon=False, mood="angry", head=-4)
    vig(c)
def s_satya(c, t, D, tk, T):
    """Ayodhya court, close: Dashrath on the throne, facing us, gives his word with a raised hand; petals fall."""
    u = ss(t / D); z = 1.62 - .1 * u; cam(c, z, 540, 860 + 30 * u); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="talk" if t < D * .35 else "abhay", mood="happy")
    petals(c, T, 26, 5822); vig(c)
def s_surya(c, t, D, tk, T):
    """Sunrise on the palace terrace: Dashrath stands facing us; the sun rises beside him over the city."""
    u = ss(t / D); z = 1.24 + .08 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 720, 560)); bg(c, "bhor", p_bhor, -20 * u)
    sun(c, 860, 900 - 260 * ss(t / (D * .8)), 110)
    birds(c, T, 4, 520, 5823)
    front(c, "dashrath", 450, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - D * .35) / .6)), mood="happy", shadow=True)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (Baal kaand 8, the wish for a son): the empty evening court, Dashrath alone on the throne, sad."""
    u = ss(t / D); z = 1.2 + .2 * u; cam(c, z, 540, 860 + 20 * u); bg(c, "sabha", p_sabha)
    dim(c, .45)
    for x in (230, 850): lamp(c, x, 1260)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees", mood="sad")
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+18%", "+6Hz"), "सोचो, अगर आपका बेटा क़ानून तोड़े, तो क्या आप उसे सज़ा देंगे?", "Socho, agar aapka *beta* kanoon tode, to kya aap use *saza* denge?", pad=.12),
 L("mantri", "N", (S, "+8%", "+0Hz"), "अयोध्या के राजा दशरथ के आठ मंत्री थे, जो दिन-रात राज-काज में लगे रहते।", "Ayodhya ke Raja *Dashrath* ke *aath mantri* the, jo din-raat raaj-kaaj mein lage rehte.", pad=.12),
 L("rishi", "N", (S, "-4%", "-2Hz"), "और उनके सलाहकार थे, महान ऋषि वसिष्ठ और वामदेव।", "Aur unke salaahkaar the, mahaan rishi *Vasishtha* aur *Vamadev*.", pad=.12),
 L("lobh", "N", (S, "+2%", "-2Hz"), "मंत्री सच्चे थे, लोभ से दूर, और अपने वचन के पक्के।", "Mantri sachche the, *lobh* se door, aur apne *vachan* ke pakke.", pad=.12),
 L("gupchar", "N", (S, "+10%", "+2Hz"), "गुप्तचरों से वे जानते, कि प्रजा को क्या चाहिए, और उसे पूरा करते।", "*Guptcharon* se ve jaante, ki praja ko kya chahiye, aur use poora karte.", pad=.12),
 L("nyaay", "N", (S, "-2%", "+0Hz"), "कर लेते, पर विद्वानों और योद्धाओं पर बोझ नहीं; और सज़ा उतनी ही, जितनी कोई सह सके।", "*Kar* lete, par vidwaanon aur yoddhaon par bojh nahi; aur saza utni hi, jitni koi *seh* sake.", pad=.12),
 L("beta", "N", (S, "-4%", "-6Hz"), "और अगर उनका अपना बेटा भी क़ानून तोड़ता, तो वे उसे भी सज़ा देने से न चूकते!", "Aur agar unka *apna beta* bhi kanoon todta, to ve use bhi *saza* dene se na chookte!", pad=.15, pre=.5),
 L("satya", "N", (S, "-6%", "-2Hz"), "इसीलिए दशरथ के राज में अधर्म टिक न सका, और वे कहलाए सत्य के सागर।", "Isiliye Dashrath ke raaj mein *adharm* tik na saka, aur ve kehlaaye *satya ka saagar*.", pad=.12),
 L("surya", "N", (S, "-4%", "+0Hz"), "धरती पर उनके बराबर कोई राजा न था; वे सूरज की तरह चमकते थे।", "Dharti par unke *barabar* koi raja na tha; ve *suraj* ki tarah chamakte the.", pad=.2),
 L("end", "N", (S, "+10%", "+2Hz"), "अगले भाग में: इतने महान राजा का एक गहरा दुख, उनका कोई पुत्र नहीं था!", "Agle bhaag mein: itne mahaan raja ka ek gehra *dukh*, unka koi *putra* nahi tha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, mantri=1, rishi=0, lobh=1, gupchar=2, nyaay=0, beta=3, satya=1, surya=0, end=0)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(58)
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
        if n == "hook": au.add(f, s + .3, boom(.6), .3)
        if n == "mantri": au.add(f, s + .4, au.bell(784, 2.4), .22)
        if n == "rishi": au.add(f, s + .5, au.bell(523, 3.0), .25)
        if n == "lobh": au.add(f, s + D * .38, au.bell(1319, .8), .12)
        if n == "nyaay": au.add(f, s + .2, au.bell(988, 1.6), .12)
        if n == "beta": au.add(f, s + .3, boom(.8), .4); au.add(f, s + 1.4, thump(), .5)
        if n == "satya": au.add(f, s + .4, au.bell(659, 2.6), .22)
        if n == "surya":
            for k in range(3): au.add(f, s + .4 + k * 1.1, au.bell((784, 988, 1175)[k], 1.8), .1)
        if n == "end": au.add(f, s + .3, au.bell(330, 3.0), .2)
if __name__ == "__main__": run("bhaag058", LINES, SH, ("RAMAYAN  |  BHAAG 58", "DASHRATH KE MANTRI"), mus, fx)
