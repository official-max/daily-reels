"""Ramayan bhaag 14 (Uttar kaand, sarg 12): the marriages of the rakshasas. Newly crowned, Dashagreev gives his sister
Shurpanakha in marriage to Vidyujjihva. Out hunting, he meets Maya, son of Diti, with a young girl in an empty forest.
Maya tells him that the Gods gave him the apsara Hema and later took her away; grieving, he left the golden city he had
built by magic and came to the forest with their daughter (his sons are Mayavi and Dundubhi). Ravan says he is of
Pulastya's line, Dashagreev, son of Vishrava. Maya gives him Mandodari; Ravan lights the fire and takes her hand. Maya
also gives him a wonderful spear won by penance (with it Ravan later wounded Lakshman). Back in Lanka, Kumbhakarna
marries Vajrajvala, daughter of Virochana, and Vibhishan marries Sarama, daughter of the Gandharva king Shailusha.
Mandodari bears a son who roars like thunder at birth; Ravan names him Meghnad.
Script: scripts/014.md. New designs in cast/ramayan.json: Mandodari, Maya, Vidyujjihva, Sarama. 60 fps.
    python engine/bhaag014.py preview   -> out/preview_bhaag014.jpg
    python engine/bhaag014.py           -> out/sample_bhaag014.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, tree
import factory as fa
from bhaag001 import petals, throne, seated, pillar, arch, lamp, bolt
from bhaag003 import city, sparkle
from bhaag005 import fire
from bhaag006 import wgrad, walker
from bhaag011 import baby
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone named from the design file (Mandodari, Maya, Vidyujjihva, Sarama are new there)
CASTF = fa.load()
VAJRA = dict(name="Vajrajvala", kind="rakshas", sex="f", age="young", skin=[150, 110, 96], hair="braid", hair_rgb=[30, 20, 20], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[130, 170, 40], edge=[255, 210, 70], jewel=[230, 60, 60], weapon="none", size=.92)
RAK = [fa.auto("rakshas", k, CASTF, f"Rakshas {k}") for k in (3, 9)]
for sp in CASTF + [VAJRA] + RAK: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
R2 = tuple(s["name"].lower().replace(" ", "") for s in RAK)

# ---------------- places, painted once
def p_suna(c):
    """Hook / the hunt: an empty forest at dusk, tall dark trunks, orange light low between them, no animal anywhere."""
    r = random.Random(1401); wgrad(c, [(0, (40, 20, 60)), (.45, (170, 70, 60)), (.66, (250, 160, 90)), (1, (40, 26, 30))], -240, H + 240)
    glow(c, 560, 1000, 520, (255, 190, 110), .55)
    for i in range(9): x = -200 + i * 180 + r.uniform(-40, 40); c.drawRect(skia.Rect.MakeLTRB(x - 20, 300, x + 20, 1300), fill((70, 40, 60)))
    for x in (-120, 1200, 120, 960): tree(c, x, 1320, 900 if x in (-120, 1200) else 700, r, (40, 60, 50))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1290, W + 240, H + 240), fill((70, 48, 44)))
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1320, 1900); c.drawLine(x, y, x + r.uniform(-12, 12), y - 34, line((110, 90, 60), 5))
def p_vivaah(c):
    """Lanka courtyard for Shurpanakha's wedding: red-gold arches, marigold strings, a canopy."""
    r = random.Random(1411); vgrad(c, [(0, (90, 20, 40)), (.55, (200, 80, 60)), (1, (240, 170, 110))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1150, 110, 520, (255, 200, 80))
    for x in (60, 1020): pillar(c, x, 520, 1320, 34, (250, 230, 190), (250, 196, 60))
    shape(c, poly([(-40, 540), (540, 330), (1120, 540)]), (200, 40, 60), 6)
    for i in range(14): x = 30 + i * 74; c.drawPath(smooth([(x, 560), (x + 37, 620), (x + 74, 560)], False), line((255, 160, 30), 16))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1300, W + 320, H + 320), fill((150, 60, 50)))
    for k in range(10): a = k * pi / 5; c.drawCircle(540 + cos(a) * 260, 1440 + sin(a) * 60, 14, fill((255, 230, 120)))
def p_sona(c):
    """Maya's tale: the golden city he built by magic, far behind on a cliff, forest edge in front."""
    r = random.Random(1421); wgrad(c, [(0, (60, 40, 90)), (.5, (240, 150, 90)), (1, (60, 40, 40))], -240, H + 240)
    glow(c, 300, 620, 460, (255, 220, 120), .65)
    shape(c, poly([(-240, 1100), (-60, 860), (120, 820), (440, 860), (640, 1100)]), (120, 80, 90), 5)
    city(c, r, 260, 520, 220)
    for x in (900, 1180): tree(c, x, 1320, 860, r, (40, 70, 60))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1090, W + 240, H + 240), fill((80, 56, 50)))
    shape(c, smooth([(-240, 1300), (300, 1240), (800, 1300), (1320, 1260), (1320, H + 240), (-240, H + 240)]), (66, 46, 44), 6)
def p_agni(c):
    """Night clearing in the forest: dark trees round a patch of ground for the wedding fire."""
    r = random.Random(1431); wgrad(c, [(0, (10, 10, 36)), (.6, (40, 34, 80)), (1, (30, 20, 30))], -240, H + 240); stars(c, r, 90, 700)
    c.drawCircle(200, 320, 54, fill((250, 246, 230))); glow(c, 200, 320, 160, (230, 230, 255), .4)
    for x in (-60, 1140, 230, 860): tree(c, x, 1300, 860 if x in (-60, 1140) else 620, r, (24, 56, 50))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1280, W + 240, H + 240), fill((54, 40, 40)))
    c.drawOval(skia.Rect.MakeLTRB(160, 1330, 920, 1520), fill((90, 60, 50)))
def p_mahal(c):
    """Ravan's palace hall in Lanka, evening: blue-violet walls, gold lamps, a garlanded wedding seat."""
    r = random.Random(1441); vgrad(c, [(0, (30, 20, 70)), (.55, (90, 60, 150)), (1, (200, 150, 170))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1120, 110, 540, (255, 210, 110))
    for x in (-40, 1120): pillar(c, x, 360, 1320, 46, (230, 220, 250), (250, 196, 60))
    for x in (250, 830): lamp(c, x, 560)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1270, W + 320, H + 320), fill((70, 40, 90)))
    for y in (1320, 1440, 1600, 1800): c.drawLine(-320, y, W + 320, y, line((50, 30, 70), 3, .5))
    for i in range(14): x = -60 + i * 90; c.drawPath(smooth([(x, 300), (x + 45, 360), (x + 90, 300)], False), line((255, 190, 60), 16)); c.drawCircle(x + 45, 372, 10, fill((230, 60, 120)))
def p_raat(c):
    """Lanka palace by night in a storm: a big window on thunder clouds, dark red walls."""
    r = random.Random(1451); vgrad(c, [(0, (30, 10, 20)), (1, (90, 30, 40))], -320, H + 320)
    c.drawRect(skia.Rect.MakeLTRB(180, 340, 900, 1150), fill((20, 24, 50)))
    for _ in range(12): x, y, k = r.uniform(180, 900), r.uniform(360, 900), r.uniform(.7, 1.4); [c.drawCircle(x + q * 60 * k, y - (2 - abs(q)) * 20 * k, 80 * k, fill((60, 66, 100), .8)) for q in range(-2, 3)]
    shape(c, poly([(160, 1150), (160, 520), (540, 300), (920, 520), (920, 1150), (880, 1150), (880, 540), (540, 350), (200, 540), (200, 1150)]), (230, 170, 60), 6)
    for x in (60, 1020): pillar(c, x, 360, 1320, 46, (200, 120, 110), (250, 196, 60))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1270, W + 320, H + 320), fill((70, 24, 30)))
    for y in (1320, 1440, 1600, 1800): c.drawLine(-320, y, W + 320, y, line((50, 16, 20), 3, .5))
def p_sabha(c):
    """Ravan's court at night: deep purple walls, the throne in the middle, storm light in the arches."""
    vgrad(c, [(0, (20, 10, 40)), (.55, (80, 30, 90)), (1, (170, 90, 110))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, (200, 210, 255))
    glow(c, 540, 820, 560, (255, 220, 200), .4)
    throne(c, 540)
    for x in (-40, 1120): pillar(c, x, 360, 1320, 46, (200, 170, 220), (250, 196, 60))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1260, W + 320, H + 320), fill((50, 20, 50)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((30, 10, 30), 3, .5))
def p_upvan(c):
    """Teaser: a heavenly garden on fire at night."""
    r = random.Random(1461); wgrad(c, [(0, (30, 6, 20)), (.5, (160, 40, 30)), (1, (40, 16, 20))], -240, H + 240)
    for x in (-100, 160, 420, 700, 960, 1180): tree(c, x, 1300, r.uniform(560, 820), r, (60, 40, 40))
    glow(c, 540, 1200, 700, (255, 120, 40), .5)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1290, W + 240, H + 240), fill((50, 24, 24)))

# ---------------- things
def holder(c, who, x, T, s, d, y, talk=0., mood="n", rock=1.):
    """A mother standing, holding her newborn at her chest (side view); the child is drawn in her hands."""
    v = live(pose("stand", x=x, a1u=50, a1f=150, a2u=30, a2f=135, head=12), T); J = solve(v, rig.CAST[who]["bulk"])
    body(c, who, v, y, s, d, T, talk, mood, past=lambda q: live(pose("stand", x=x, a1u=50, a1f=150, a2u=30, a2f=135, head=12), T - q), weapon=False)
    hx, hy = world(J["a1"][2], v, y, s, d); a = 3 * sin(T * 2.4) * rock
    c.save(); c.translate(hx, hy - 6 * s); c.rotate(a); c.scale(d, 1)
    baby(c, 30 * s, -10 * s, 1.35 * s, T, (206, 132, 116), (250, 240, 226), (30, 20, 30)); c.restore()
def spear(c, x, y, k, ang, T, shine=1.):
    """Maya's spear: dark shaft, wide golden blade; one soft glow around the blade only."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    glow(c, 330, 0, 160, (255, 220, 120), .5 * shine)
    c.drawLine(-260, 0, 260, 0, line((70, 40, 30), 16)); c.drawLine(-260, 0, 260, 0, line((140, 90, 50), 7))
    shape(c, smooth([(250, -10), (300, -34), (400, 0), (300, 34), (250, 10)]), (250, 200, 70), 5)
    for q in (240, 228): c.drawLine(q, -18, q, 18, line((250, 200, 70), 8))
    L = 30 * max(0., sin(T * 3)); c.drawLine(360 - L, -40, 360 + L, -40, line((255, 255, 230), 4, shine)); c.restore()
def flash(c, t, at, a=.6):
    c.drawPaint(fill((230, 236, 255), a * max(0., 1 - abs(t - at) / .12)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.15, 1.0)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.04 - .04 * u, 600, 980); bg(c, "suna", p_suna, -40 * u)
    c.drawPaint(fill((255, 220, 170), .45 * max(0., 1 - t / .25)))
    k = ss((t - 1.0) / .5); m = ss((t - 1.4) / .8)
    if m > 0: c.saveLayerAlpha(None, int(255 * m)); stand(c, "mandodari", "namaste", 940, T, .9, -1, GY + 20, weapon=False, head=16); c.restore()
    stand(c, "ravan", "hero" if t < 1.0 else "point", 530, T, 1.0, 1, GY + 30, weapon=True, mood="n", a1u=52 + 40 * k, a1f=98 + 30 * k, head=-4 + 8 * k)
    embers(c, T, 24, (255, 200, 120)); vig(c)
def s_shurpa(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 + .06 * u, 540, 1000); bg(c, "vivaah", p_vivaah, 30 * u)
    fire(c, 540, 1420, .55, T)
    stand(c, "shurpanakha", "namaste", 300, T, .92, 1, GY + 30, weapon=False, head=10)
    k = ss((t - .5) / .5)
    stand(c, "vidyujjihva", "namaste" if t > D * .45 else "hero", 790, T, .98, -1, GY + 30, weapon=False, head=6 * k)
    petals(c, T, int(10 + 30 * ss(t / 1.5)), 1403); vig(c)
def s_shikar(c, t, D, tk, T):
    u = ss(t / D); cam(c, .96 + .04 * u, 600, 1000); bg(c, "suna", p_suna, 40 - 40 * u)
    q = ss(t / (D * .6)); x = 220 + 140 * q
    if q < 1: walker(c, "ravan", x, T, .9, 1, GY + 30, "n")
    else: stand(c, "ravan", "stand", x, T, .9, 1, GY + 30, weapon=False, head=-4)
    m = ss((t - .3) / .6); c.saveLayerAlpha(None, int(255 * m))
    stand(c, "mandodari", "namaste", 1040, T, .8, -1, GY - 10, weapon=False, head=14)
    stand(c, "maya", "stand", 900, T, .96, -1, GY + 20, weapon=True); c.restore()
    embers(c, T, 18, (255, 200, 120)); vig(c)
def s_prashn(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.2 + .06 * u, 520, 920); bg(c, "suna", p_suna, 20 * u)
    k = ss((t - .4) / .4)
    stand(c, "ravan", "talk", 480, T, 1.0, 1, GY + 30, talk=tk.get("RV", 0), weapon=False, a1u=50 + 40 * k, a1f=120 - 20 * k)
    vig(c)
def s_maya(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.32 + .08 * u, 640, 900); bg(c, "sona", p_sona, -30 * u)
    k = ss((t - D * .55) / .5)
    stand(c, "maya", "talk" if t < D * .55 else "point", 700, T, 1.0, -1, GY + 20, talk=tk.get("MY", 0), weapon=False, mood="sad", a1u=60 + 50 * k, a1f=110 + 20 * k, head=6 * k)
    sparkle(c, T, 8, 1421, 120, 440, 420, 760); vig(c)
def s_beti(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.34 + .06 * u, 560, 900); bg(c, "sona", p_sona, 20 - 20 * u)
    stand(c, "maya", "point", 340, T, .98, 1, GY + 20, talk=tk.get("MY", 0), weapon=False, a1u=70, a1f=100)
    stand(c, "mandodari", "namaste", 760, T, .9, -1, GY + 20, weapon=False, head=14 + 4 * sin(T * 1.3))
    petals(c, T, 16, 1433); vig(c)
def s_parichay(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.2, .8)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.2 + .06 * u, 560, 920); bg(c, "suna", p_suna, -20 * u)
    stand(c, "ravan", "hero" if t > .5 else "talk", 540, T, 1.04, 1, GY + 30, talk=tk.get("RV", 0), weapon=True, a1u=52, a1f=98)
    vig(c)
def s_vivaah(c, t, D, tk, T):
    u = ss(t / D); cam(c, .94 + .04 * u, 630, 1020); bg(c, "agni", p_agni, 20 * u)
    stand(c, "maya", "namaste" if t > D * .6 else "stand", 800, T, .62, -1, GY - 170, weapon=False)
    f = ss((t - D * .45) / .5); fire(c, 760, 1440, .25 + .4 * f, T)
    walk = ss(t / (D * .4)); stand(c, "mandodari", "namaste", 1010 - 20 * walk, T, .86, -1, GY + 30, weapon=False, head=16)
    stand(c, "ravan", "stand" if t < D * .7 else "point", 400, T, .8, 1, GY + 30, weapon=False, a1u=70, a1f=80, head=6)
    sparkle(c, T, 10, 1431, 200, 880, 300, 700); vig(c)
def s_bhaala(c, t, D, tk, T):
    u = ss(t / D); cam(c, .96 + .04 * u, 600, 980); bg(c, "agni", p_agni, -20 * u)
    stand(c, "ravan", "stand" if t < D * .5 else "hero", 400, T, .8, 1, GY + 30, weapon=False, a1u=60 + 20 * ss((t - D * .5) / .4), a1f=110, head=4)
    stand(c, "maya", "point", 970, T, .94, -1, GY + 20, weapon=False, a1u=90, a1f=100)
    q = ss((t - .4) / (D * .5)); spear(c, 780 - 160 * q, 1000 - 40 * q - 10 * sin(T * 2), .9, -12 - 10 * q, T, .6 + .4 * q)
    vig(c)
def s_bhai(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 + .06 * u, 540, 960); bg(c, "mahal", p_mahal, 30 * u)
    stand(c, "kumbhkaran", "namaste", 320, T, .82, 1, GY + 30, weapon=False, head=6)
    m = ss((t - .3) / .6); c.saveLayerAlpha(None, int(255 * m)); stand(c, "vajrajvala", "namaste", 780, T, .9, -1, GY + 30, weapon=False, head=12); c.restore()
    petals(c, T, int(10 + 30 * ss(t / 1.5)), 1441); vig(c)
def s_sarama(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.16 + .06 * u, 540, 960); bg(c, "mahal", p_mahal, -30 * u)
    stand(c, "vibhishan", "namaste", 330, T, .94, 1, GY + 30, weapon=False, head=10)
    m = ss((t - .2) / .6); c.saveLayerAlpha(None, int(255 * m)); stand(c, "sarama", "namaste", 770, T, .92, -1, GY + 30, weapon=False, head=14); c.restore()
    petals(c, T, 30, 1447); vig(c)
def s_janm(c, t, D, tk, T):
    at = D * .55; sx, sy = punchcam(t, [(at, 1.4)], amp=22); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.3 + .08 * u, 560, 900); bg(c, "raat", p_raat)
    if t > at - .1: bolt(c, T, int(t * 6), 420 + 200 * sin(t), 360, 900, max(0., 1 - (t - at) / .8))
    holder(c, "mandodari", 520, T, 1.0, 1, GY + 30)
    flash(c, t, at, .55); vig(c)
def s_naam(c, t, D, tk, T):
    at = D * .5; sx, sy = punchcam(t, [(at, 1.2)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .08 * u, 590, 980); bg(c, "sabha", p_sabha)
    seated(c, "ravan", T, x=540, s=.9, arms="abhay" if t > at else "talk", mood="n")
    holder(c, "mandodari", 930, T, .86, -1, GY + 40)
    if t > at: petals(c, T, int(40 * ss((t - at) / .6)), 1453)
    flash(c, t, at, .4); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.6, 1.0)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .04 * u, 600, 1000); bg(c, "upvan", p_upvan, 0, -20 * u)
    for x, k in ((180, .9), (900, 1.0)): fire(c, x, 1330, k, T, (255, 110, 40))
    k = sin(T * 3)
    stand(c, "ravan", "strike" if k > 0 else "wind", 640, T, .96, 1, GY + 40, weapon=True, mood="angry")
    embers(c, T, 50, (255, 140, 60)); vig(c); c.drawPaint(fill((10, 4, 20), .4 * ss((t - 3.2) / .5)))

N, RV, MY = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-6%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "शिकार पर निकले रावण को सूने जंगल में मिली एक कन्या, जो आगे चलकर लंका की रानी बनी!", "Shikaar par nikle Ravan ko soone jungle mein mili ek *kanya*, jo aage chalkar Lanka ki *rani* bani!", pad=.3),
 L("shurpa", "N", N, "पर उससे पहले, राजा बनते ही रावण ने बहन शूर्पणखा का विवाह विद्युज्जिह्व से कराया।", "Par usse pehle, raja bante hi Ravan ne behen *Shurpanakha* ka vivaah *Vidyujjihva* se karaaya.", pad=.3),
 L("shikar", "N", N, "फिर शिकार करते हुए, सूने वन में रावण को दिति का पुत्र मय मिला, साथ में एक कन्या।", "Phir shikaar karte hue, soone van mein Ravan ko Diti ka putra *Maya* mila, saath mein ek *kanya*.", pad=.3),
 L("prashn", "RV", RV, "तुम कौन हो? इस सूने वन में इस कन्या के साथ क्यों घूम रहे हो?", "Tum *kaun* ho? Is soone van mein is kanya ke saath *kyon* ghoom rahe ho?", pad=.3),
 L("maya", "MY", MY, "देवताओं ने मुझे अप्सरा हेमा दी थी, फिर वे उसे ले गए। उसके दुख में मैं सोने की नगरी छोड़कर वन में आ गया।", "Devtaon ne mujhe apsara *Hema* di thi, phir wo use le gaye. Uske dukh mein main *sone ki nagri* chhodkar van mein aa gaya.", pad=.2),
 L("beti", "MY", MY, "यह हेमा की और मेरी बेटी है, मंदोदरी।", "Yeh Hema ki aur meri beti hai, *Mandodari*.", pad=.3),
 L("parichay", "RV", RV, "मैं पुलस्त्य के कुल का दशग्रीव हूँ, विश्रवा मुनि का पुत्र।", "Main *Pulastya* ke kul ka *Dashagreev* hoon, Vishrava muni ka putra.", pad=.3),
 L("vivaah", "N", N, "यह सुनकर मय ने मंदोदरी रावण को सौंप दी। रावण ने अग्नि जलाई और उसका हाथ थामा।", "Yeh sunkar Maya ne *Mandodari* Ravan ko saunp di. Ravan ne *agni* jalaayi aur uska haath thaama.", pad=.3),
 L("bhaala", "N", N, "मय ने तप से पाया एक अद्भुत भाला भी दिया, जिससे आगे चलकर रावण ने लक्ष्मण को घायल किया!", "Maya ne tap se paaya ek adbhut *bhaala* bhi diya, jisse aage chalkar Ravan ne *Lakshman* ko ghayal kiya!", pad=.3),
 L("bhai", "N", N, "लंका लौटकर रावण ने कुंभकर्ण का विवाह विरोचन की बेटी वज्रज्वाला से कराया,", "Lanka lautkar Ravan ne *Kumbhakarna* ka vivaah Virochan ki beti *Vajrajvala* se karaaya,", pad=.15),
 L("sarama", "N", N, "और विभीषण का, गंधर्व राजा शैलूष की बेटी सरमा से।", "aur *Vibhishan* ka, Gandharva raja Shailush ki beti *Sarama* se.", pad=.3),
 L("janm", "N", N, "फिर मंदोदरी ने एक पुत्र को जन्म दिया। जन्म लेते ही वह बादल की तरह गरजा!", "Phir Mandodari ne ek *putra* ko janm diya. Janm lete hi wo *baadal* ki tarah garja!", pad=.3),
 L("naam", "N", N, "इसलिए रावण ने उसका नाम रखा, मेघनाद!", "Isliye Ravan ne uska naam rakha, *Meghnad!*", pad=.5),
 L("end", "N", N, "अगले भाग में: रावण के अत्याचार शुरू!", "Agle bhaag mein: Ravan ke *atyachar* shuru!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, shurpa=1, shikar=2, prashn=1, maya=0, beti=0, parichay=2, vivaah=1, bhaala=2, bhai=1, sarama=0, janm=3, naam=3, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73, .3), (110, .2), (147, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .27 * q + f))
    sc = [294, 330, 349, 440, 466, 587]; r = random.Random(14)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .7); au.add(f, s + 1.4, au.bell(880, 1.5), .2)
        if n == "shurpa": au.add(f, s + .2, au.bell(660, 2.0), .25)
        if n == "parichay": au.add(f, s + .2, boom(.9), .5)
        if n == "vivaah": au.add(f, s + D * .45, au.sweep(200, 500, 1.0, 2), .2); au.add(f, s + D * .7, au.bell(660, 2.0), .25)
        if n == "bhaala": au.add(f, s + .4, au.bell(1320, 1.2), .15); au.add(f, s + D * .55, boom(.9), .5)
        if n == "sarama": au.add(f, s + .2, au.bell(880, 1.5), .15)
        if n == "janm": au.add(f, s + D * .55, boom(1.8), .9)
        if n == "naam": au.add(f, s + D * .5, boom(1.4), .8); au.add(f, s + D * .5, au.bell(440, 2.5), .3)
        if n == "end": au.add(f, s + .6, boom(1.2), .7); wh(s + 1.0, .3, 1.0)
if __name__ == "__main__": run("bhaag014", LINES, SH, ("RAMAYAN  |  BHAAG 14", "RAKSHASON KE VIVAAH"), mus, fx)
