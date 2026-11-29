"""Ramayan bhaag 4 (Uttar kaand, sarg 4): how the rakshas began. Brahma's waters, "Rakshami", Heti and Praheti,
Vidyutkesh, the child left on Mandarachal, Shiva and Parvati's boons, and Sukesh.
Script: scripts/004.md. Characters from cast/ramayan.json via the factory. 60 fps.
    python engine/bhaag004.py preview   -> out/preview_bhaag004.jpg
    python engine/bhaag004.py           -> out/sample_bhaag004.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, sky, stars, ground, clouds, thump, boom, GY, tree, seated
import factory as fa
from bhaag001 import petals, shadow_of, p_sabha, bolt
from bhaag003 import lotus_seat, sparkle
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: main people (Ram, Agastya, Brahma, Shiva, Parvati, Sukesh) from the design file; the rest are one-time
CASTF = fa.load()
PRAHETI = dict(name="Praheti", kind="rakshas", age="adult", build="thin", skin="ash", hair="jata", hair_rgb=[40, 30, 30], beard="long", crown="none", tilak="tripund", eyes="calm", top="bark", lower="bark", cloth=[150, 110, 70], edge=[200, 170, 110], weapon="danda", size=.96)
HETI = dict(name="Heti", kind="rakshas", age="adult", build="huge", skin="green", hair="wild", hair_rgb=[30, 24, 20], beard="curled", crown="rakshas", tilak="none", eyes="fierce", top="kavach", lower="dhoti", cloth=[90, 30, 40], edge=[230, 170, 50], jewel=[200, 30, 30], weapon="gada", tusks=True, size=1.08)
BHAYA = dict(name="Bhaya", kind="rakshas", sex="f", age="young", skin="dark", hair="wild", hair_rgb=[30, 14, 26], crown="none", tilak="bindi", eyes="fierce", top="blouse", lower="saree", cloth=[70, 20, 60], edge=[220, 60, 60], jewel=[255, 120, 40], weapon="none", size=.9)
VIDYUT = dict(name="Vidyut", kind="rakshas", age="young", build="strong", skin=[96, 100, 150], hair="wild", hair_rgb=[255, 236, 150], beard="moustache", crown="none", tilak="none", eyes="fierce", top="bare", lower="dhoti", cloth=[40, 60, 140], edge=[200, 220, 255], jewel=[120, 200, 255], weapon="none", size=1.0)
SALA = dict(name="Sala", kind="rakshas", sex="f", age="young", skin="maroon", hair="braid", hair_rgb=[30, 14, 26], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[240, 120, 60], edge=[120, 40, 120], jewel=[250, 200, 70], weapon="none", size=.88)
YAK = [dict(name=f"Yaksh{k}", kind="human", age="young", build="strong", skin=sk, hair="long", hair_rgb=[30, 20, 20], beard=bd, crown="turban", tilak="dot", eyes="calm", top="uttariya", lower="dhoti", cloth=cl, edge=[255, 220, 120], jewel=[40, 180, 120], weapon="none", size=.95)
       for k, sk, bd, cl in ((1, "wheat", "moustache", [250, 200, 60]), (2, "fair", "none", [60, 170, 120]), (3, "brown", "stubble", [240, 150, 40]))]
RAK = [fa.auto("rakshas", k, CASTF, f"Rakshas {k}") for k in (3, 5, 8)]
for sp in CASTF + [PRAHETI, HETI, BHAYA, VIDYUT, SALA] + YAK + RAK: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)

# ---------------- places, painted once
def wgrad(c, stops, y0, y1):
    """vgrad over the full painting width (so the camera can pan without black edges)."""
    c.save(); c.translate(-240, 0); c.scale((W + 480) / W, 1); vgrad(c, stops, y0, y1); c.restore()
def p_toofan(c):
    """The first waters at night: storm sky, red glow under the clouds, high waves."""
    r = random.Random(141); wgrad(c, [(0, (8, 6, 26)), (.45, (40, 16, 46)), (.62, (120, 30, 40)), (1, (10, 20, 40))], -240, H + 240)
    for i in range(9): x, y = r.uniform(-200, W + 200), r.uniform(100, 700); [c.drawCircle(x + q * 90, y - abs(q) * 18, 100, fill((30, 20, 50), .8)) for q in range(-2, 3)]
    glow(c, 540, 1150, 700, (200, 50, 50), .45)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1180, W + 240, H + 240), fill((14, 30, 56)))
    for y in range(1200, 1950, 30):
        x = r.uniform(-200, 900); c.drawPath(smooth([(x, y), (x + 80, y - 18), (x + 160, y), (x + 240, y - 14), (x + 320, y)], False), line((90, 130, 190), 4, .45))
def p_aadijal(c):
    """Endless water at the dawn of creation, a gold sky."""
    r = random.Random(151); wgrad(c, [(0, (30, 30, 90)), (.38, (200, 110, 140)), (.6, (255, 210, 150)), (1, (40, 90, 150))], -240, H + 240); stars(c, r, 80, 500)
    glow(c, 540, 1080, 800, (255, 240, 200), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1120, W + 240, H + 240), fill((50, 110, 170)))
    wgrad(c, [(0, (230, 200, 170)), (.12, (80, 140, 190)), (1, (20, 50, 100))], 1120, H + 240)
    for y in range(1140, 1950, 22): x = r.uniform(-200, 1000); c.drawLine(x, y, x + r.uniform(120, 360), y, line((255, 240, 220), 3, .4 * (1 - (y - 1120) / 900)))
def p_sandhya(c):
    """Twilight rocks where Heti's family lives: purple dusk, a red sun, stone pillars."""
    r = random.Random(161); sky(c, (60, 30, 90), (250, 130, 90), 1200); glow(c, 760, 900, 300, (255, 120, 60), .8); c.drawCircle(760, 900, 110, fill((255, 150, 80)))
    mountains(c, r, 1150, 340, (90, 50, 90), None); mountains(c, r, 1250, 200, (60, 34, 64), None)
    for x, h in ((90, 520), (990, 460)): shape(c, poly([(x - 70, 1360), (x - 54, 1360 - h), (x + 50, 1360 - h - 20), (x + 70, 1360)]), (90, 60, 80), 6)
    ground(c, (80, 50, 60), (150, 90, 90), r, grass=(60, 40, 50))
def p_mandar(c):
    """Mandarachal: a tall green mountain, clouds, a flat rock ledge in front."""
    r = random.Random(171); sky(c, (90, 150, 220), (230, 240, 250), 1300); glow(c, 300, 500, 400, (255, 250, 230), .6)
    shape(c, poly([(-240, 1300), (60, 760), (260, 520), (420, 300), (540, 220), (680, 330), (820, 560), (1000, 800), (1320, 1300)]), (90, 150, 110), 7)
    c.drawPath(poly([(540, 220), (680, 330), (820, 560), (1000, 800), (1320, 1300), (700, 1300)]), fill((40, 90, 70), .35))
    for _ in range(40): x, y = r.uniform(80, 1000), r.uniform(600, 1250); c.drawCircle(x, y, r.uniform(20, 40), fill((60, 130, 80)))
    for i in range(5): x, y = r.uniform(-100, W + 100), r.uniform(400, 900); [c.drawCircle(x + q * 70, y - abs(q) * 12, 66, fill((255, 255, 255), .7)) for q in range(-2, 3)]
    shape(c, smooth([(-240, 1360), (100, 1300), (500, 1310), (900, 1290), (1320, 1330), (1320, H + 240), (-240, H + 240)]), (140, 130, 120), 6)
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1360, 1900); c.drawLine(x, y, x + r.uniform(30, 80), y + r.uniform(-6, 6), line((110, 100, 96), 4, .6))
def p_gagan(c):
    """High sky above the clouds, the earth far below."""
    r = random.Random(181); wgrad(c, [(0, (20, 60, 150)), (.6, (120, 180, 240)), (1, (230, 240, 255))], -240, H + 240); glow(c, 200, 300, 380, (255, 250, 220), .8)
    for i in range(18): x, y, k = r.uniform(-200, W + 200), r.uniform(1100, 1900), r.uniform(.8, 1.5); [c.drawCircle(x + q * 70 * k, y - abs(q) * 16 * k, 84 * k, fill((255, 255, 255), .85)) for q in range(-2, 3)]

# ---------------- things
def ripples(c, x, y, T, rgb=(255, 250, 230), n=4, sp=1.):
    for k in range(n):
        u = ((T * .5 * sp + k / n) % 1); c.drawOval(skia.Rect.MakeLTRB(x - 60 - 400 * u, y - 14 - 70 * u, x + 60 + 400 * u, y + 14 + 70 * u), line(rgb, 5, .6 * (1 - u)))
def lit(c, draw, rgb=(220, 236, 255), rim=(255, 255, 255), a=.95):
    """A person made of light (the first beings, before they had a form)."""
    shadow_of(c, draw, rgb=rgb, a=a, rim=rim)
def reveal(c, draw, u, rgb, rim):
    """Draw the real person, covered by a light-shape that fades as u goes 0 -> 1."""
    draw()
    if u < 1: c.saveLayerAlpha(None, int(255 * (1 - u))); lit(c, draw, rgb, rim, 1.); c.restore()
def wave_front(c, T, y=1500, a=1.):
    for k in range(3):
        yy = y + k * 60; c.drawPath(smooth([(-240, yy)] + [(-240 + i * 120, yy - 20 * sin(T * 2 + i + k)) for i in range(14)] + [(W + 240, H + 240), (-240, H + 240)]), fill(mix((40, 80, 130), (14, 30, 60), k / 2), .9))
def baby(c, x, y, k, T, cry=0.):
    """The child on the rock, wrapped in cloth, light around (never on the face)."""
    c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, -10, 260, (255, 246, 210), .8)
    sk = rig.CAST["sukesh"]["skin"]; shape(c, oval(0, 0, 110, 60), (240, 226, 200), 5); shape(c, oval(-66, -22, 46), sk, 5)
    c.drawPath(smooth([(-84, -30), (-76, -26 - 4 * cry), (-68, -30)], False), line(INK, 3)); c.drawPath(smooth([(-60, -30), (-52, -26 - 4 * cry), (-44, -30)], False), line(INK, 3))
    shape(c, oval(-30, -6, 18), sk, 4)                               # the little fist at the mouth
    c.drawPath(smooth([(-20, -46), (60, -36), (100, 16)], False), line((90, 60, 140), 8)); c.restore()
def cry_rings(c, x, y, T, a=1.):
    for k in range(3):
        u = (T * .9 + k / 3) % 1; c.drawArc(skia.Rect.MakeLTRB(x - 80 - 260 * u, y - 80 - 260 * u, x + 80 + 260 * u, y + 80 + 260 * u), 200, 140, False, line((255, 255, 255), 6, .55 * (1 - u) * a))
def cloud_seat(c, x, y, k, T):
    c.save(); c.translate(x, y); c.scale(k, k)
    for i in range(7): a = i - 3; c.drawCircle(a * 70 + 10 * sin(T * 1.5 + i), 30 - (3 - abs(a)) * 12, 80 - abs(a) * 6, fill((255, 255, 255), .92))
    c.restore()
def vimaan(c, x, y, k, T, rider=None, tilt=0.):
    """Sukesh's sky-car (Shiva's gift): round silver-blue hull, a dome, crescent wings. Not the Pushpak."""
    c.save(); c.translate(x, y + 8 * sin(T * 2.2)); c.rotate(tilt + 2 * sin(T * 1.4)); c.scale(k, k); glow(c, 0, -200, 520, (180, 220, 255), .55)
    for d in (-1, 1): shape(c, smooth([(d * 200, -60), (d * 330, -180), (d * 420, -150), (d * 360, -60), (d * 240, 0)]), (200, 214, 236), 5); [c.drawLine(d * (240 + i * 40), -40 - i * 20, d * (300 + i * 40), -120 - i * 10, line((120, 150, 200), 3)) for i in range(3)]
    shape(c, smooth([(-210, -330), (-160, -440), (0, -490), (160, -440), (210, -330)]), (110, 160, 220), 5); c.drawPath(smooth([(-200, -340), (0, -380), (200, -340)], False), line((230, 240, 255), 6))
    c.drawCircle(0, -506, 18, fill((255, 210, 80))); c.drawCircle(0, -506, 18, line(INK, 4))
    shape(c, poly([(-220, -330), (220, -330), (220, 0), (-220, 0)]), (40, 60, 110), 5)
    if rider: rider(c)
    for px in (-226, 226): shape(c, poly([(px - 14, 0), (px - 14, -340), (px + 14, -340), (px + 14, 0)]), (210, 220, 240), 4)
    shape(c, smooth([(-280, -90), (280, -90), (250, 50), (120, 100), (0, 110), (-120, 100), (-250, 50)]), (180, 196, 226), 6)
    for q in range(-4, 5): c.drawCircle(q * 56, -30, 11, fill((255, 190, 60) if q % 2 else (90, 200, 255)))
    c.restore()
def sukesh_in(T, s=.56): return lambda c: seated(c, "sukesh", 0, -10, s, 1, T, 0, "n")

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .52, 1.2)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1000); bg(c, "toofan", p_toofan, 20 * sin(T * .7))
    h = D * .52; b = ss((t - h) / .45)
    if t > .2: bolt(c, T, int(t * 8), 300 + 400 * ((int(t * 8) * 37) % 10) / 10, -100, 900, .7 * max(0., sin(t * 9)) * (1 - b))
    for i, (who, x, s) in enumerate((("rakshas5", 200, .9), ("rakshas3", 880, .95), ("rakshas8", 540, 1.25))):
        rise = .55 + .45 * ss((t - i * .15) / (h * .9)); dd = 1 if x < 540 else -1
        c.save(); c.translate(0, 600 * (1 - rise))
        if b < 1: c.saveLayerAlpha(None, int(255 * (1 - b))); shadow_of(c, lambda: stand(c, who, "roar" if i == 2 else "guard", x, T, s, dd, GY + 80, weapon=True), a=.95, rim=(255, 80, 60)); c.restore()
        if b > 0: c.saveLayerAlpha(None, int(255 * b)); lit(c, lambda: stand(c, who, "hero", x, T, s, dd, GY + 80, weapon=False), (255, 220, 140), (255, 250, 220)); c.restore()
        c.restore()
    if b > 0: glow(c, 540, 1100, 600, (255, 210, 120), .4 * b); ripples(c, 540, 1520, T, (255, 230, 170))
    wave_front(c, T, 1560); embers(c, T, 40, (255, 120, 80) if b < .5 else (255, 230, 150)); vig(c)
def s_ram(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.16 - .1 * u, 560, 1060 + 30 * u); bg(c, "sabha", p_sabha, 30 - 40 * u)
    stand(c, "agastya", "stand", 300, T, .8, 1, GY + 10, weapon=True, head=6 * sin(T * 1.3))
    stand(c, "ram", "talk", 790, T, .94, -1, GY + 30, talk=tk.get("R", 0), weapon=False, a1u=60 + 25 * sin(T * 2.2), a1f=110 + 15 * sin(T * 3), head=-6); petals(c, T, 24, 4); vig(c)
def s_jal(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.25 - .2 * u, 540, 1000 + 40 * u); bg(c, "aadijal", p_aadijal)
    ripples(c, 540, 1180, T); v = ss(t / 1.6); yb = 1500 - 360 * v
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-600, -600, W + 600, 1190)); stand(c, "brahma", "stand", 540, T, .72, 1, yb - 20, weapon=False, a1u=70 + 10 * sin(T * 2), a1f=110, shadow=False); lotus_seat(c, 540, yb, .8, T); c.restore()
    for i, x in enumerate((140, 300, 780, 940)):
        k = ss((t - D * .45 - i * .25) / .8)
        if k > 0: c.save(); c.translate(0, 300 * (1 - k)); c.saveLayerAlpha(None, int(255 * k)); lit(c, lambda: stand(c, ("rakshas3", "yaksh1", "rakshas5", "yaksh2")[i], "stand", x, T + i, .55, 1 if x < 540 else -1, 1290, weapon=False)); c.restore(); c.restore()
    sparkle(c, T, 16, 3, 100, 980, 300, 900); vig(c)
def s_bhookh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.05 + .06 * u, 580 - 40 * u, 1000); bg(c, "aadijal", p_aadijal, -20)
    stand(c, "brahma", "stand", 860, T, .78, -1, 1160, weapon=False, a1u=60, a1f=100, shadow=False); lotus_seat(c, 860, 1180, .8, T)
    for i, (who, x) in enumerate((("rakshas3", 120), ("yaksh1", 300), ("rakshas8", 470), ("yaksh3", 620))):
        lean = 20 + 8 * sin(T * 1.5 + i); ps = "namaste" if t > D * .55 else "stand"
        lit(c, lambda: stand(c, who, ps, x, T + i, .7, 1, GY + 40, weapon=False, lean=lean, head=20), (210, 226, 255))
    ripples(c, 860, 1220, T, n=3); petals(c, T, 10, 8); vig(c)
def s_aagya(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.4 + .08 * u, 560, 940); bg(c, "aadijal", p_aadijal, 40); aura(c, 560, 900, T, 520, (255, 236, 180))
    stand(c, "brahma", "talk", 560, T, .9, -1, 1200, talk=tk.get("B", 0), weapon=False, a1u=80 + 20 * sin(T * 2), a1f=120, shadow=False); lotus_seat(c, 560, 1220, .9, T)
    embers(c, T, 30, (255, 240, 200)); vig(c)
def s_rakshami(c, t, D, tk, T):
    u = ss(t / D); h = ss((t - D * .48) / .5); cam(c, 1.2, 440 + 200 * h, 1020); bg(c, "aadijal", p_aadijal, 40 - 80 * h)
    glow(c, 300, 1050, 380, (255, 90, 70), .45 * (1 - h * .5)); glow(c, 780, 1050, 380, (255, 220, 110), .25 + .35 * h)
    for i, (who, x) in enumerate((("rakshas3", 180), ("rakshas5", 320), ("rakshas8", 460))):
        lit(c, lambda: stand(c, who, "hero" if t < D * .48 else "guard", x, T + i, .66, 1, GY + 40, weapon=False), (255, 200, 190), (255, 100, 80))
    for i, (who, x) in enumerate((("yaksh1", 640), ("yaksh2", 780), ("yaksh3", 920))):
        lit(c, lambda: stand(c, who, "namaste", x, T + i, .66, -1, GY + 40, weapon=False), (255, 240, 200), (255, 210, 90))
    ripples(c, 540, 1320, T, n=3); vig(c)
def s_naam(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.9, 1.0)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "aadijal", p_aadijal)
    k = ss((t - .9) / 1.4); glow(c, 540, 700, 300 + 300 * k, (255, 250, 230), .5 + .3 * k)
    stand(c, "brahma", "talk", 540, T, .74, 1, 1000, talk=tk.get("B", 0), weapon=False, a1u=90 + 30 * k, a1f=120, shadow=False); lotus_seat(c, 540, 1020, .74, T)
    if k > 0: aura(c, 250, 1220, T, 420 * k, (255, 80, 60)); aura(c, 830, 1220, T, 420 * k, (255, 220, 100))
    for i, (who, x) in enumerate((("rakshas3", 110), ("rakshas5", 250), ("rakshas8", 390))): reveal(c, lambda: stand(c, who, "guard", x, T + i, .6, 1, GY + 50, weapon=True), ss((t - 1.0 - i * .2) / .5), (255, 220, 210), (255, 120, 90))
    for i, (who, x) in enumerate((("yaksh1", 690), ("yaksh2", 830), ("yaksh3", 970))): reveal(c, lambda: stand(c, who, "namaste", x, T + i, .6, -1, GY + 50, weapon=False), ss((t - 1.8 - i * .2) / .5), (255, 246, 210), (255, 220, 100))
    embers(c, T, 30, (255, 220, 160)); vig(c)
def s_heti(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.05 + .08 * u, 540, 1040); bg(c, "sandhya", p_sandhya, -30 + 40 * u)
    stand(c, "heti", "guard" if t < D * .5 else "hero", 340, T, .86, 1, GY + 20, weapon=True)
    w = ss((t - D * .45) / (D * .55)); x = 700 + 330 * w; a = 1 - ss((t - D * .8) / (D * .2))
    if a > 0:
        c.saveLayerAlpha(None, int(255 * a))
        if w > 0.01: f = lambda q: (lambda s: dict(live(pose("stand", x=x - q * 160, lean=8, f1x=60 * sin(s * 5), f2x=-60 * sin(s * 5), f1y=max(0., 24 * cos(s * 5)), f2y=max(0., -24 * cos(s * 5))), s)))(T - q); body(c, rig.CAST["praheti"], f(0), GY + 20, .84, 1, T, 0, "n", past=f, weapon=True)
        else: stand(c, "praheti", "namaste", x, T, .84, -1, GY + 20, weapon=True)
        c.restore()
    petals(c, T, 10, 19); vig(c)
def s_bhaya(c, t, D, tk, T):
    h = D * .5; u = ss(t / D); cam(c, 1.08 - .04 * u, 540, 1040); bg(c, "sandhya", p_sandhya, 60)
    if t < h:
        stand(c, "heti", "namaste", 300, T, .84, 1, GY + 20, weapon=False, head=8); stand(c, "bhaya", "namaste", 790, T, .86, -1, GY + 30, weapon=False, head=10); petals(c, T, 30, 23)
    else:
        q = t - h; sx, sy = punchcam(q, [(.05, .9)]); c.translate(sx, sy)
        for i in range(3): bolt(c, T, int(T * 10) + i, 380 + i * 160, -200, 900, .8 * max(0., sin(T * 7 + i)))
        aura(c, 540, 1060, T, 520, (140, 190, 255))
        stand(c, "heti", "stand", 170, T, .74, 1, GY + 30, weapon=False, head=-8); stand(c, "bhaya", "stand", 920, T, .74, -1, GY + 40, weapon=False, head=-8)
        k = ss(q / .6); c.save(); c.translate(0, 80 * (1 - k)); stand(c, "vidyut", "hero", 540, T, .92, 1, GY + 30, weapon=False); c.restore()
        c.drawPaint(fill((230, 240, 255), 1 - ss(q / .3))); embers(c, T, 30, (190, 220, 255))
    vig(c)
def s_mandar(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .12 * u, 540, 1080); bg(c, "mandar", p_mandar, 30 - 60 * u)
    h = D * .45
    if t < h: stand(c, "vidyut", "stand", 200, T, .78, 1, GY + 30, weapon=False, head=6); stand(c, "sala", "namaste", 470, T, .8, -1, GY + 40, weapon=False); glow(c, 340, 900, 300, (255, 200, 120), .3); petals(c, T, 20, 29)
    else:
        q = t - h; baby(c, 380, 1390, .9, T, .5 + .5 * sin(T * 6))
        w = ss(q / (D - h)); x = 600 + 600 * w
        f = lambda z: (lambda s: dict(live(pose("stand", x=x - z * 200, lean=10, f1x=70 * sin(s * 6), f2x=-70 * sin(s * 6), f1y=max(0., 26 * cos(s * 6)), f2y=max(0., -26 * cos(s * 6))), s)))(T - z)
        c.saveLayerAlpha(None, int(255 * (1 - .5 * w))); body(c, rig.CAST["sala"], f(0), GY + 40, .8, 1, T, 0, "n", past=f, weapon=False); c.restore()
        c.drawPaint(fill((255, 250, 240), 1 - ss(q / .3)))
    vig(c)
def s_shiv(c, t, D, tk, T):
    h = D * .45
    if t < h:
        u = ss(t / h); cam(c, 1.45 + .15 * u, 420, 1320); bg(c, "mandar", p_mandar); clouds(c, T, 80, 4, 11, (230, 230, 240), .35, 800, 1200)
        baby(c, 420, 1360, 1.0, T, .5 + .5 * sin(T * 7)); cry_rings(c, 420, 1300, T)
    else:
        q = t - h; u = ss(q / (D - h)); cam(c, 1.0, 540, 1000); bg(c, "gagan", p_gagan, 60 - 120 * u); clouds(c, T, 200, 5, 13, (255, 255, 255), .5, 300, 1000)
        x = 300 + 220 * u; aura(c, x + 140, 1000, T, 560, (255, 236, 190))
        stand(c, "shiva", "stand", x, T, .78, 1, 1220, weapon=True, a1u=30, a1f=60, head=24, shadow=False)
        stand(c, "parvati", "namaste", x + 260, T, .74, 1, 1230, weapon=False, head=22, shadow=False); cloud_seat(c, x + 130, 1250, 1.3, T)
        cry_rings(c, 900, 1700, T, .7)
        c.drawPaint(fill((255, 255, 255), 1 - ss(q / .3)))
    vig(c)
def s_var(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.05 + .05 * u, 540, 1040); bg(c, "mandar", p_mandar, -30); g = ss((t - D * .3) / .6)
    v = ss((t - D * .45) / (D * .3)); vimaan(c, 330, -400 + 1000 * v, .42, T, tilt=-8 * (1 - v))
    stand(c, "shiva", "stand", 700, T, .76, -1, 1060, weapon=True, a1u=100 + 15 * sin(T * 2), a1f=140, shadow=False)
    stand(c, "parvati", "namaste", 880, T, .7, -1, 1070, weapon=False, head=12, shadow=False); cloud_seat(c, 790, 1090, 1.1, T)
    if g < 1: c.saveLayerAlpha(None, int(255 * (1 - g))); baby(c, 330, 1390, .9, T); c.restore()
    if g > 0:
        aura(c, 330, 1060, T, 300 + 200 * g, (255, 240, 200)); c.save(); c.translate(330, GY + 30); c.scale(.4 + .6 * g, .4 + .6 * g); c.translate(-330, -(GY + 30))
        c.saveLayerAlpha(None, int(255 * g)); stand(c, "sukesh", "namaste", 330, T, .86, 1, GY + 30, weapon=False, head=-14); c.restore(); c.restore()
    c.drawPaint(fill((255, 255, 240), .7 * max(0., 1 - abs(t - D * .3) / .25))); embers(c, T, 40, (255, 240, 190)); vig(c)
def s_parvati(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 560, 1020); bg(c, "mandar", p_mandar, 60); aura(c, 640, 960, T, 500, (255, 220, 240))
    stand(c, "shiva", "stand", 870, T, .76, -1, 1240, weapon=True, a1u=30, a1f=50, head=6, shadow=False)
    stand(c, "parvati", "talk", 640, T, .74, -1, 1250, talk=tk.get("P", 0), weapon=False, a1u=100 + 15 * sin(T * 2), a1f=130, shadow=False); cloud_seat(c, 760, 1270, 1.25, T)
    stand(c, "sukesh", "namaste", 230, T, .84, 1, GY + 30, weapon=False, head=12); petals(c, T, 36, 37); vig(c)
def s_sukesh(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.2, .8)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.1 - .1 * u, 540, 1000); bg(c, "gagan", p_gagan, 120 - 240 * u)
    clouds(c, T, 500, 6, 17, (255, 255, 255), .5, 300, 1100); x = 200 + 680 * u
    for i in range(10): c.drawLine(x - 300 - i * 30, 900 + i * 30, x - 600 - i * 30, 900 + i * 30, line((255, 255, 255), 5, .35))
    vimaan(c, x, 1050 + 60 * sin(u * pi), .78, T, sukesh_in(T), tilt=6); clouds(c, T, 900, 4, 19, (255, 255, 255), .6, 1300, 1800); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .12 * u, 540, 1040); bg(c, "toofan", p_toofan, -40)
    aura(c, 540, 900, T, 420, (120, 160, 255)); shadow_of(c, lambda: stand(c, "sukesh", "hero", 540, T, 1.15, 1, 1180, weapon=True, shadow=False), a=.92, rim=(140, 180, 255))
    for i, (who, x, s) in enumerate((("rakshas5", 200, .85), ("rakshas3", 880, .85), ("rakshas8", 540, 1.0))):
        rise = ss((t - .3 - i * .35) / 1.4); c.save(); c.translate(0, 700 * (1 - rise)); shadow_of(c, lambda: stand(c, who, "guard", x, T, s, 1 if x < 540 else -1, GY + 120, weapon=True), a=.95, rim=(255, 120, 80)); c.restore()
    wave_front(c, T, 1600); embers(c, T, 30, (200, 150, 255)); vig(c)
    c.drawPaint(fill((10, 4, 20), .45 * ss((t - 3.2) / .5)))

N, AG, RA, BR, PA = (S, "+2%", "+0Hz"), (M, "-8%", "-14Hz"), (M, "+0%", "+4Hz"), (M, "-12%", "-12Hz"), (S, "+0%", "+14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "राक्षस का असली अर्थ... रक्षा करने वाला! तो फिर राक्षस बने कैसे?", "Rakshas ka asli arth... *raksha* karne wala! Toh phir rakshas *bane kaise?*", pad=.5),
 L("ram", "R", RA, "मुनिवर, रावण से पहले लंका में कौन से राक्षस थे?", "Munivar, Ravan se *pehle* Lanka mein kaun se *rakshas* the?", pad=.3),
 L("jal", "A", AG, "राम, ब्रह्मा जी ने पहले जल बनाया, फिर उसकी रक्षा के लिए प्राणी।", "Ram, Brahma ji ne pehle *jal* banaya, phir uski raksha ke liye *praani.*", pad=.3),
 L("bhookh", "N", N, "भूखे-प्यासे प्राणियों ने पूछा, हम क्या करें?", "Bhookhe-pyaase praaniyon ne poochha, hum *kya karein?*", pad=.3),
 L("aagya", "B", BR, "हे मनु के पुत्रो, जल की रक्षा करो!", "Hey Manu ke putro, *jal* ki *raksha* karo!", pad=.3),
 L("rakshami", "N", N, "कुछ बोले, रक्षामि, हम रक्षा करेंगे! और कुछ बोले, यक्षामि!", "Kuchh bole, *Rakshami,* hum raksha karenge! Aur kuchh bole, *Yakshami!*", pad=.3),
 L("naam", "B", BR, "रक्षामि कहने वाले राक्षस होंगे, और यक्षामि कहने वाले यक्ष!", "Rakshami kehne wale *Rakshas* honge, aur Yakshami kehne wale *Yaksh!*", pad=.4),
 L("heti", "N", N, "इन राक्षसों में थे दो भाई, हेति और प्रहेति। प्रहेति तप करने चले गए।", "In rakshason mein the do bhai, *Heti* aur *Praheti.* Praheti *tap* karne chale gaye.", pad=.3),
 L("bhaya", "N", N, "हेति ने काल की बहन भया से विवाह किया, और पुत्र हुआ, विद्युत्केश!", "Heti ne *Kaal* ki behen Bhaya se vivah kiya, aur putra hua, *Vidyutkesh!*", pad=.3),
 L("mandar", "N", N, "विद्युत्केश की पत्नी ने मंदराचल पर पुत्र को जन्म दिया... और उसे वहीं छोड़ गई!", "Vidyutkesh ki patni ne *Mandarachal* par putra ko janm diya... aur use wahin *chhod* gayi!", pad=.3),
 L("shiv", "N", N, "बालक रोता रहा... तभी आकाश से जाते शिव और पार्वती ने उसका रोना सुना।", "Baalak *rota* raha... tabhi aakash se jaate *Shiv aur Parvati* ne uska rona suna.", pad=.3),
 L("var", "N", N, "पार्वती जी की करुणा देख, महादेव ने उसे माँ जितना बड़ा और अमर कर दिया, और एक विमान दिया!", "Parvati ji ki *karuna* dekh, Mahadev ne use maa jitna bada aur *amar* kar diya, aur ek *vimaan* diya!", pad=.4),
 L("parvati", "P", PA, "आज से राक्षसों की संतान, जन्म लेते ही माँ जितनी बड़ी हो जाएगी!", "Aaj se rakshason ki *santaan,* janm lete hi *maa jitni* badi ho jayegi!", pad=.4),
 L("sukesh", "N", N, "यही बालक था सुकेश! वरदान के घमंड में, वह अपने विमान में सब ओर घूमने लगा।", "Yahi baalak tha *Sukesh!* Vardaan ke *ghamand* mein, woh apne vimaan mein sab or ghoomne laga.", pad=.6),
 L("end", "N", N, "अगले भाग में: सुकेश के तीन बेटे, माल्यवान, सुमाली और माली!", "Agle bhaag mein: Sukesh ke teen bete, *Malyavan, Sumali* aur *Mali!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, ram=0, jal=1, bhookh=0, aagya=1, rakshami=2, naam=3, heti=1, bhaya=2, mandar=1, shiv=1, var=3, parvati=1, sukesh=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((98, .3), (147, .2), (196, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .25 * q)) * (1 + .3 * np.sin(2 * pi * .3 * q + f))
    sc = [392, 440, 494, 587, 659, 784]; r = random.Random(11)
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
        if n == "hook": au.add(f, s + .1, boom(1.6), .8); au.add(f, s + D * .52, au.bell(880, 2.5), .45)
        if n in ("ram", "heti", "parvati"): au.add(f, s + .1, au.bell(660, 2.5), .3)
        if n == "jal": au.add(f, s + .2, au.sweep(200, 700, 2.0, 3), .25); au.add(f, s + .4, au.bell(440, 3), .35)
        if n == "naam": au.add(f, s + .9, boom(1.3), .85); au.add(f, s + 1.8, au.bell(990, 2.5), .4)
        if n == "bhaya": au.add(f, s + D * .5, boom(1.2), .7)
        if n == "mandar": au.add(f, s + D * .45, au.bell(330, 3), .35)
        if n == "shiv": au.add(f, s + D * .45, au.sweep(300, 1200, 1.8, 3), .3); au.add(f, s + D * .5, au.bell(880, 3), .4)
        if n == "var": au.add(f, s + D * .3, boom(1.2), .6); au.add(f, s + D * .32, au.bell(990, 2.5), .45); wh(s + D * .62, .35, 1.0)
        if n == "sukesh": wh(s + .2, .45, 1.4); au.add(f, s + .2, boom(1.0), .5)
        if n == "end": au.add(f, s + .2, boom(1.4), .7)
if __name__ == "__main__": run("bhaag004", LINES, SH, ("RAMAYAN  |  BHAAG 4", "RAKSHAS KAISE BANE"), mus, fx)
