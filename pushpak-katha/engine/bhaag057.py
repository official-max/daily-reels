"""Ramayan bhaag 57 (Baal kaand, sarg 6): the city of Ayodhya. King Dasaratha, who never broke his word, ruled it as
Indra rules Amaravati. Its people: none poor, no thieves, of truthful speech; none let his neighbour go hungry; every
house kept the sacred fire and honoured the uninvited guest; all reached a ripe age, homes full of children and
grandchildren. Warriors like lions guarding their caves, elephants like hills: so the city truly deserved the name
'Ayodhya', "the city none can challenge in warfare". Dasaratha among them shone like the moon among the stars.
(The caste order, the six systems, oils and perfumes, the names of horse and elephant breeds are left out.)
Script: scripts/057.md. Dashrath from the cast (unchanged); citizens, neighbour, householder, guest, children,
warrior, ministers are nameless (factory / one-off specs). 60 fps.
    python engine/bhaag057.py preview   -> out/preview_bhaag057.jpg
    python engine/bhaag057.py           -> out/sample_bhaag057.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, live, stars, moon
import factory as fa
from front import front
from bhaag021 import haathi
from bhaag001 import petals, p_sabha, seated, arch, lamp
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag056 import p_khai, tower, dome, mango, flag, birds, ripples, hand, GOLDC
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["dashrath"] = fa.make(BY["Dashrath"])
YO = fa.auto("sainik", 5701, CASTF, "Ayodhya yoddha"); YO.update(weapon="khadga", build="strong", cloth=(200, 60, 50), crown="helmet", eyes="fierce")
rig.CAST["yoddha"] = fa.make(YO)
AT = fa.auto("rishi", 5702, CASTF, "Atithi rishi"); AT.update(weapon="danda")
rig.CAST["atithi"] = fa.make(AT)
def person(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", skin="wheat", hair="short", beard="moustache", crown="turban",
              tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[60, 140, 200], edge=[250, 200, 70], jewel=[220, 60, 80],
              weapon="none", pose="stand", size=1.0); sp.update(k); rig.CAST[key] = fa.make(sp)
    if sp["weapon"] == "none": rig.CAST[key]["weapon"] = None
person("nagar1", cloth=[230, 120, 40], skin="brown")
person("nagar2", beard="short", cloth=[70, 150, 110], edge=[240, 230, 210])
person("stri", sex="f", age="young", hair="braid", beard="none", crown="none", tilak="dot", top="blouse", lower="saree", cloth=[200, 50, 110], skin="wheat", jewel=[250, 200, 60])
person("padosi", age="old", beard="long", hair_rgb=[226, 222, 212], crown="none", hair="short", cloth=[240, 236, 220], skin="brown", eyes="wise")
person("grihasth", beard="short", hair="long", crown="none", tilak="tripund", cloth=[250, 200, 60], edge=[200, 60, 40], skin="wheat")
person("daada", age="old", beard="long", hair_rgb=[236, 232, 224], crown="turban", cloth=[250, 246, 236], edge=[230, 120, 40], skin="wheat", eyes="kind")
person("pota1", age="young", beard="none", crown="none", hair="short", tilak="dot", cloth=[60, 120, 220], size=.62, skin="fair")
person("pota2", age="young", sex="f", beard="none", crown="none", hair="braid", tilak="dot", top="blouse", lower="saree", cloth=[250, 160, 40], size=.58, skin="wheat")
person("mantri1", age="old", beard="short", hair_rgb=[200, 196, 190], top="robe", lower="long", cloth=[120, 40, 80], edge=GOLDC, crown="turban")
person("mantri2", beard="moustache", top="robe", lower="long", cloth=[40, 90, 140], edge=GOLDC, crown="turban", skin="brown")

# ---------------- places, painted once
def house(c, x, base, w, h, wall, door=(120, 70, 40), roof=(200, 70, 50)):
    shape(c, poly([(x - w, base), (x - w, base - h), (x + w, base - h), (x + w, base)]), wall, 5)
    shape(c, poly([(x - w - 24, base - h), (x - w + 10, base - h - 70), (x + w - 10, base - h - 70), (x + w + 24, base - h)]), roof, 5)
    arch(c, x, base, w * .42, h * .5, (200, 130, 60))
    c.drawRect(R(x - w * .36, base - h * .46, x + w * .36, base), fill((60, 36, 30)))            # an open doorway
    for d in (-1, 1): c.drawRect(R(x + d * w * .62 - 26, base - h * .82, x + d * w * .62 + 26, base - h * .64), fill((80, 50, 40)))
    for i in range(7): c.drawCircle(x - w * .5 + i * w / 6, base - h * .52, 9, fill((255, 150, 30) if i % 2 else (60, 160, 80)))   # toran
def rangoli(c, x, y, k=1.):
    for i, rgb in enumerate(((230, 50, 80), (255, 200, 40), (60, 160, 220), (255, 255, 240))):
        c.drawOval(R(x - (110 - i * 26) * k, y - (34 - i * 8) * k, x + (110 - i * 26) * k, y + (34 - i * 8) * k), fill(rgb))
def p_gali(c):
    """A morning lane of Ayodhya: painted houses with open doorways and torans, rangoli on the swept ground."""
    r = random.Random(5711); wgrad(c, [(0, (120, 180, 240)), (.5, (250, 236, 210)), (1, (230, 206, 170))], -320, H + 320)
    tower(c, 540, 880, 520, 110, (250, 232, 196), gems=False)
    for x, w, h, wall in ((-200, 170, 720, (250, 214, 170)), (120, 150, 640, (240, 236, 220)), (960, 150, 640, (246, 200, 160)), (1280, 170, 720, (236, 226, 200))):
        house(c, x, 1330, w, h, wall)
    house(c, 540, 1180, 120, 380, (250, 226, 190), roof=(180, 90, 60))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((228, 204, 160)))
    c.drawRect(R(-320, 1180, W + 320, 1330), fill((236, 214, 176)))
    for x in (120, 960): rangoli(c, x, 1420)
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(1450, 2200), r.uniform(5, 10), fill((200, 176, 130), .7))
def p_aangan(c):
    """The courtyard of a household: carved wooden pillars, a tulsi altar, a veranda behind, a swept floor."""
    r = random.Random(5712); wgrad(c, [(0, (140, 190, 240)), (.35, (250, 236, 210)), (1, (220, 190, 150))], -320, H + 320)
    shape(c, poly([(-320, 1200), (-320, 400), (W + 320, 400), (W + 320, 1200)]), (244, 222, 186), 6)
    shape(c, poly([(-320, 430), (-320, 300), (W + 320, 300), (W + 320, 430)]), (190, 80, 50), 6)
    for x in (-160, 200, 540, 880, 1240):
        c.drawRect(R(x - 34, 430, x + 34, 1200), fill((150, 90, 50))); c.drawRect(R(x - 34, 430, x + 34, 1200), line(INK, 5))
        for y in (470, 1150): c.drawRect(R(x - 50, y - 20, x + 50, y + 20), fill((200, 140, 60)))
    for x in (20, 370, 710, 1060): arch(c, x, 1100, 120, 420, (200, 120, 60)); c.drawRect(R(x - 90, 760, x + 90, 1100), fill((90, 56, 40), .55))
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((214, 180, 130)))
    for i in range(9): c.drawLine(-320, 1240 + i * 100, W + 320, 1240 + i * 100, line((196, 160, 110), 3))
    # tulsi altar at the right
    shape(c, poly([(1010, 1230), (1010, 1080), (1150, 1080), (1150, 1230)]), (230, 200, 160), 5)
    for i in range(9): c.drawCircle(1080 + r.uniform(-50, 50), 1050 - r.uniform(0, 90), r.uniform(20, 30), fill((60, 140, 60)))
def p_chowk(c):
    """The square just inside the main gate: the inner face of the wall with its gold gate tower, banners, a stone yard."""
    r = random.Random(5713); wgrad(c, [(0, (80, 140, 220)), (.5, (250, 226, 190)), (1, (210, 180, 140))], -320, H + 320)
    shape(c, poly([(-320, 1200), (-320, 640), (W + 320, 640), (W + 320, 1200)]), (232, 214, 182), 6)
    for i in range(30): x = -320 + i * 62; c.drawRect(R(x, 600, x + 34, 642), fill((232, 214, 182))); c.drawRect(R(x, 600, x + 34, 642), line(INK, 4))
    tower(c, 140, 1200, 900, 140, (246, 228, 196)); tower(c, 940, 1200, 900, 140, (246, 228, 196))
    for x in (330, 540, 750):
        c.drawLine(x, 660, x, 980, line((150, 100, 40), 6)); c.drawPath(poly([(x - 60, 680), (x + 60, 680), (x + 60, 940), (x, 900), (x - 60, 940)]), fill((200, 50, 50) if x != 540 else (255, 160, 30)))
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((206, 190, 160)))
    for i in range(10):
        for j in range(12): x = -320 + j * 160 + (80 if i % 2 else 0); y = 1200 + i * 100; c.drawRect(R(x, y, x + 156, y + 96), line((180, 160, 130), 3))
def p_raat(c):
    """Night over Ayodhya from a palace terrace: stars, gold domes far below lit by lamps, a marble balustrade."""
    r = random.Random(5714); wgrad(c, [(0, (8, 12, 46)), (.55, (30, 40, 100)), (.7, (70, 60, 110)), (1, (30, 26, 50))], -320, H + 320)
    stars(c, r, 160, 1000)
    for x, h, w in ((-200, 360, 70), (-20, 460, 90), (180, 320, 60), (900, 320, 60), (1100, 460, 90), (1300, 360, 70)):
        tower(c, x, 1180, h, w, (110, 96, 130), (200, 160, 70), gems=False)
    for i in range(60): x = r.uniform(-300, 1380); y = r.uniform(1000, 1170); glow(c, x, y, 22, (255, 200, 110), .7); c.drawCircle(x, y, 5, fill((255, 230, 150)))
    shape(c, poly([(-320, 1280), (-320, 1190), (W + 320, 1190), (W + 320, 1280)]), (220, 214, 230), 5)
    for i in range(30): x = -320 + i * 60; c.drawRect(R(x + 10, 1280, x + 40, 1400), fill((200, 194, 214)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((180, 176, 200)))
    for i in range(8): c.drawLine(-320, 1440 + i * 90, W + 320, 1440 + i * 90, line((160, 156, 184), 3))

# ---------------- things
G = GY + 40
def thali(c, x, y, k=1.):
    """A brass plate with food: rice, a bowl, rotis, a sweet."""
    shape(c, oval(x, y, 70 * k, 18 * k), (230, 170, 50), 4)
    c.drawOval(R(x - 50 * k, y - 26 * k, x - 4 * k, y + 2 * k), fill((255, 252, 240)))
    shape(c, oval(x + 28 * k, y - 10 * k, 24 * k, 14 * k), (200, 120, 40), 3)
    c.drawCircle(x + 6 * k, y - 16 * k, 10 * k, fill((250, 180, 40)))
    for i in range(3):
        c.drawPath(smooth([(x - 30 * k + i * 26 * k, y - 34 * k), (x - 20 * k + i * 26 * k, y - 70 * k), (x - 34 * k + i * 26 * k, y - 100 * k)], False), line((255, 255, 255), 5 * k, .35))
def kalash(c, x, y, k=1.):
    shape(c, smooth([(x - 40 * k, y - 80 * k), (x - 70 * k, y - 30 * k), (x - 50 * k, y), (x + 50 * k, y), (x + 70 * k, y - 30 * k), (x + 40 * k, y - 80 * k)]), (250, 196, 50), 4)
    shape(c, poly([(x - 30 * k, y - 80 * k), (x - 30 * k, y - 100 * k), (x + 30 * k, y - 100 * k), (x + 30 * k, y - 80 * k)]), (230, 170, 40), 3)
    for d in (-1, 0, 1): c.drawPath(smooth([(x + d * 14 * k, y - 100 * k), (x + d * 50 * k, y - 140 * k), (x + d * 10 * k, y - 120 * k)]), fill((60, 150, 60)))
    c.drawCircle(x, y - 130 * k, 22 * k, fill((200, 120, 50)))
def kund(c, x, y, T, k=1., flare=0.):
    """A square fire altar (havan kund) with a lively flame; flare 0..1 makes it leap after an offering."""
    for i in range(3): w = (150 - i * 26) * k; shape(c, poly([(x - w, y - i * 22 * k), (x - w, y - (i + 1) * 22 * k), (x + w, y - (i + 1) * 22 * k), (x + w, y - i * 22 * k)]), mix((200, 110, 70), (230, 160, 110), i * .3), 4)
    top = y - 66 * k; glow(c, x, top - 80 * k, (180 + 80 * flare) * k, (255, 170, 70), .45 + .25 * flare)
    for i in range(7):
        q = i - 3; h = (150 + 60 * sin(T * 9 + i * 1.7) + 140 * flare) * k * (1 - abs(q) * .16)
        c.drawPath(smooth([(x + q * 22 * k - 26 * k, top), (x + q * 22 * k + 8 * sin(T * 7 + i), top - h), (x + q * 22 * k + 26 * k, top)]), fill(mix((255, 80, 30), (255, 220, 90), (i % 2) * .8), .92))
def kids(c, T, t, x0, x1, y):
    """Two grandchildren running back and forth across the yard (turning at the ends)."""
    for who, ph, sp in (("pota1", 0., .62), ("pota2", 1.6, .58)):
        per = 2.6; q = ((t + ph) % per) / per; go = q < .5; u = ss((q % .5) / .5)
        xa, xb = (x0, x1) if go else (x1, x0); x = xa + (xb - xa) * u
        stand(c, who, "run", x, T * 1.4 + ph, 1.0, 1 if go == (x1 > x0) else -1, y + (20 if who == "pota2" else 0), weapon=False, mood="happy", h=262 - 14 * abs(sin(T * 12 + ph)), a1u=-20 + 40 * sin(T * 12 + ph), a2u=40 - 40 * sin(T * 12 + ph), f1x=120 * sin(T * 12 + ph), f2x=-120 * sin(T * 12 + ph))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Before the gold gate tower of Ayodhya: King Dashrath, big and facing us, raises his hand in blessing; flags fly."""
    u = ss(t / D); z = 1.32 + .1 * u; y0 = 1760
    cam(c, z, 540, hy(z, y0 - 720, 640)); bg(c, "khai", p_khai, 30 - 40 * u, 240)
    flag(c, 540, 540, T, 1.0); birds(c, T, 4, 420, 5715)
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .5) / .6)), mood="happy", shadow=True)
    petals(c, T, 18, 5716); vig(c)
def s_raja(c, t, D, tk, T):
    """Ayodhya court, close: Dashrath on the throne, facing us, hand raised as he gives his word; petals fall."""
    u = ss(t / D); z = 1.62 - .1 * u; cam(c, z, 540, 860 + 30 * u); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees" if t < D * .25 else "abhay", mood="happy")
    petals(c, T, 26, 5717); vig(c)
def s_praja(c, t, D, tk, T):
    """A morning lane: doors open, a gold kalash at a doorstep; two citizens walk up to each other and fold their hands."""
    u = ss(t / D); z = 1.12 + .08 * u; s = 1.0; cam(c, z, 540, hy(z, G - 690 * s, 480)); bg(c, "gali", p_gali, 30 - 50 * u)
    kalash(c, 120, 1330, 1.0); kalash(c, 960, 1330, .9)
    tm = D * .55; g = ss((t - tm) / .4)
    walk(c, "nagar1", -120, 300, t, 0, tm, s, 1, G, A=40, mood="happy", head=10 * g)
    walk(c, "nagar2", 1200, 790, t, .1, tm, s, -1, G + 10, A=40, mood="happy", head=10 * g)
    vig(c)
def s_padosi(c, t, D, tk, T):
    """Close in the lane: a woman walks to her old neighbour's door with a plate of food; he bows and folds his hands."""
    u = ss(t / D); z = 1.32 + .06 * u; s = 1.0; cam(c, z, 560, hy(z, G - 690 * s, 560)); bg(c, "gali", p_gali, -40 + 30 * u, 0)
    t1 = D * .45; HOLD = dict(a1u=70, a1f=80)
    g = ss((t - t1 - .2) / .5)
    stand(c, "padosi", "namaste" if g > .5 else "stand", 820, T, s, -1, G + 10, weapon=False, mood="happy", head=6 + 12 * g, lean=4 * g)
    walk(c, "stri", 80, 470, t, 0, t1, s * .96, 1, G, A=34, mood="happy", head=4, **HOLD)
    h = hand("stri", "stand", 470, G, s * .96, 1, T, **HOLD) if t > t1 else None
    if h is None:
        # during the walk the plate rides on the swinging hand; keep it near chest height
        x = 80 + (470 - 80) * ss(t / t1) + 150; thali(c, x, G - 470 + 4 * sin(T * 8), 1.0)
    else: thali(c, h[0] + 20, h[1] - 6, 1.0)
    vig(c)
def s_yagya(c, t, D, tk, T):
    """The household courtyard: the householder kneels at the fire altar and offers ghee, the flames leap; then a guest
    sage walks in and the householder rises with folded hands."""
    e = D * .45
    if t < e:
        u = ss(t / e); z = 1.4 + .08 * u; cam(c, z, 560, hy(z, G - 690, 620)); bg(c, "aangan", p_aangan, -20 * u)
        pour = (t % 1.3) / 1.3; flare = max(0., 1 - abs(pour - .45) / .25)
        stand(c, "grihasth", "kneel", 330, T, 1.05, 1, G, weapon=False, mood="happy", a1u=60 + 30 * sin(pour * pi), a1f=70 + 20 * sin(pour * pi), head=10)
        kund(c, 760, G + 10, T, 1.0, flare)
    else:
        q = t - e; u = ss(q / (D - e)); z = 1.12 + .04 * u; cam(c, z, 540, hy(z, G - 720, 500)); bg(c, "aangan", p_aangan, 20)
        kund(c, 540, G + 40, T, .8)
        g = ss((q - .9) / .4)
        stand(c, "grihasth", "namaste" if g > .5 else "stand", 250, T, 1.0, 1, G + 20, weapon=False, mood="happy", head=14 * g)
        walk(c, "atithi", 1260, 900, q, 0, 1.0, 1.0, -1, G + 20, A=36, mood="happy", weapon=True)
    vig(c)
def s_parivar(c, t, D, tk, T):
    """The courtyard: the grandfather stands smiling; two small grandchildren run around him; he turns his head to
    follow them and laughs."""
    u = ss(t / D); z = 1.16 + .06 * u; cam(c, z, 540, hy(z, G - 690, 520)); bg(c, "aangan", p_aangan, -40 + 40 * u)
    stand(c, "daada", "talk", 830, T, 1.05, -1, G - 20, weapon=False, mood="happy", head=8 * sin(T * 2.4), a1u=40, a1f=100 + 10 * sin(T * 3))
    kids(c, T, t, 40, 470, G + 40)
    petals(c, T, 10, 5718); vig(c)
def s_yoddha(c, t, D, tk, T):
    """The square inside the gate: a warrior raises his sword and roars like a lion; a hill-like elephant walks behind."""
    u = ss(t / D); z = 1.22 + .1 * u; cam(c, z, 540, hy(z, G - 720, 520)); bg(c, "chowk", p_chowk, 30 - 50 * u)
    haathi(c, 1280 - 1000 * u, 1300, 1.1, T, -1)
    k = ss((t - D * .3) / .4)
    stand(c, "yoddha", "guard" if k < .5 else "roar", 440, T, 1.12, 1, G + 30, weapon=True, mood="angry", head=-8 * k)
    vig(c)
def s_naam(c, t, D, tk, T):
    """Outside: the camera rises from the moat up the towering wall to the gold gate tower, which catches the light."""
    u = ss(t / (D * .7)); z = 1.05 - .05 * ss(t / D); cam(c, z, 540, 1150 - 420 * u); bg(c, "khai", p_khai, 0, -40 * u)
    ripples(c, T, 1180, 1320, .5, 5719); flag(c, 540, 260, T, .9); birds(c, T, 5, 300, 5720)
    k = ss((t - D * .55) / .5); glow(c, 540, 330, 260 + 60 * k, (255, 220, 120), .15 + .4 * k)
    vig(c)
def s_chandra(c, t, D, tk, T):
    """Night on the palace terrace: Dashrath facing us, the moon high beside him, stars twinkling, lamps below."""
    u = ss(t / D); z = 1.24 + .08 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 720, 560)); bg(c, "raat", p_raat, -20 * u)
    moon(c, 880, 560, 100)
    r = random.Random(5721)
    for i in range(14): x, y = r.uniform(-100, 1180), r.uniform(150, 800); a = .5 + .5 * sin(T * 3 + i * 1.7); c.drawCircle(x, y, 5, fill((255, 250, 220), a))
    for x in (130, 950): lamp(c, x, 1120)
    front(c, "dashrath", 470, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - D * .4) / .6)), mood="happy", shadow=True)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (Baal kaand 7, the ministers): Dashrath on the throne, ministers on both sides bow to him."""
    u = ss(t / D); z = 1.06 + .08 * u; cam(c, z, 540, 900); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="talk", mood="happy", talk=.3 * abs(sin(T * 5)))
    for i, (who, x, d) in enumerate((("mantri1", 150, 1), ("mantri2", 930, -1))):
        g = ss((t - .5 - .4 * i) / .5); stand(c, who, "namaste" if g > .5 else "stand", x, T + i, .78, d, 1460, weapon=False, mood="happy", head=18 * g, lean=8 * g)
    petals(c, T, 24, 5722); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "क्या आप जानते हैं, अयोध्या नाम में कौन सी चुनौती छिपी है?", "Kya aap jaante hain, *Ayodhya* naam mein kaun si *chunauti* chhupi hai?", pad=.12),
 L("raja", "N", (S, "-2%", "-2Hz"), "यहाँ राज करते थे राजा दशरथ, जिन्होंने कभी अपना वचन नहीं तोड़ा।", "Yahan raaj karte the Raja *Dashrath*, jinhone kabhi apna *vachan* nahi toda.", pad=.12),
 L("praja", "N", (S, "+4%", "+2Hz"), "उनकी प्रजा में न कोई गरीब था, न कोई चोर, न कोई झूठा।", "Unki praja mein na koi *garib* tha, na koi *chor*, na koi jhootha.", pad=.12),
 L("padosi", "N", (S, "-6%", "+0Hz"), "कोई अपने पड़ोसी को भूखा नहीं रहने देता था!", "Koi apne *padosi* ko *bhookha* nahi rehne deta tha!", pad=.12),
 L("yagya", "N", (S, "-4%", "-2Hz"), "हर घर में यज्ञ की अग्नि जलती, और अतिथि का देवता जैसा सत्कार होता।", "Har ghar mein *yagya* ki agni jalti, aur *atithi* ka devta jaisa satkaar hota.", pad=.12),
 L("parivar", "N", (S, "+2%", "+4Hz"), "लोग लंबी उम्र जीते, और घर बच्चों और पोतों से भरे रहते।", "Log lambi *umar* jeete, aur ghar bachchon aur *poton* se bhare rehte.", pad=.12),
 L("yoddha", "N", (S, "+12%", "-4Hz"), "और नगरी की रक्षा करते, शेर जैसे योद्धा, और पहाड़ जैसे हाथी!", "Aur nagri ki raksha karte *sher* jaise yoddha, aur *pahaad* jaise haathi!", pad=.12),
 L("naam", "N", (S, "-6%", "-4Hz"), "इसीलिए नाम पड़ा अयोध्या: वह नगरी, जिसे युद्ध में कोई ललकार ही न सके!", "Isiliye naam pada *Ayodhya*: woh nagri, jise *yuddh* mein koi lalkaar hi na sake!", pad=.15, pre=.5),
 L("chandra", "N", (S, "-10%", "+0Hz"), "और उनके बीच दशरथ ऐसे चमकते, जैसे तारों के बीच चंद्रमा।", "Aur unke beech Dashrath aise chamakte, jaise taaron ke beech *chandrama*.", pad=.2),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: दशरथ के आठ मंत्री, जो अपने बेटे को भी सज़ा देने से न चूकते!", "Agle bhaag mein: Dashrath ke *aath mantri*, jo apne *bete* ko bhi saza dene se na chookte!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, raja=1, praja=0, padosi=0, yagya=1, parivar=0, yoddha=3, naam=2, chandra=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .18), (110, .12), (146.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(57)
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
        if n == "hook": au.add(f, s + .5, au.bell(660, 2.6), .25)
        if n == "raja": au.add(f, s + D * .25, au.bell(784, 2.4), .25)
        if n == "padosi": au.add(f, s + D * .5, au.bell(988, 1.8), .14)
        if n == "yagya":
            for k in range(3): au.add(f, s + .55 + k * 1.3, au.band(au.noise(.5), 200, 1800) * np.hanning(int(.5 * SR)), .2)
            au.add(f, s + D * .45 + .9, au.bell(587, 2.2), .2)
        if n == "yoddha": au.add(f, s + D * .3, boom(.7), .4)
        if n == "naam": au.add(f, s + .2, boom(.8), .3); au.add(f, s + D * .55, au.bell(523, 3.0), .3)
        if n == "chandra":
            for k in range(4): au.add(f, s + .4 + k * .9, au.bell((880, 1175, 988, 1319)[k], 1.6), .1)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag057", LINES, SH, ("RAMAYAN  |  BHAAG 57", "AYODHYA KA ARTH"), mus, fx)
