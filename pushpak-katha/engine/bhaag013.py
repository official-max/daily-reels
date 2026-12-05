"""Ramayan bhaag 13 (Uttar kaand, sarg 11): Dhanada (Kuber) gives Lanka to Dashagreev. Hearing of the boons, Sumali
comes up from Rasatal with his companions and urges Ravan to take back Lanka, the old home of the rakshasas, from which
Vishnu had driven them. Ravan refuses: Kuber is his elder brother. Later Prahasta argues that heroes owe no love to
brothers (the Devas and Asuras, both sons of Kashyapa, fought); Ravan agrees, waits on Trikut and sends Prahasta as envoy.
Kuber answers that his father gave him Lanka and that it is Ravan's too. He asks his father Vishrava, who calls Ravan
wicked, drunk with his boons, and tells him to leave Lanka for Kailash. Kuber leaves with family, ministers, vehicles
and wealth; Ravan enters Lanka with his brothers and army and the rakshasas place him on the throne. Kuber builds a city
on Kailash, bright as the moon, by the Mandakini with golden lotuses.
Script: scripts/013.md. New design in cast/ramayan.json: Prahasta. 60 fps.
    python engine/bhaag013.py preview   -> out/preview_bhaag013.jpg
    python engine/bhaag013.py           -> out/sample_bhaag013.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, tree
import factory as fa
from bhaag001 import petals, shadow_of, throne, seated, pillar, arch, lamp
from bhaag003 import city, sparkle, vedi
from bhaag005 import quake, fire
from bhaag006 import wgrad, cloudbank, walker
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone named from the design file (Prahasta is new there); followers and Kuber's wife one-time
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
KPATNI = dict(name="Kpatni", kind="human", sex="f", age="young", skin=[246, 214, 180], hair="braid", hair_rgb=[30, 20, 24], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[40, 150, 130], edge=[255, 210, 70], jewel=[220, 60, 80], weapon="none", size=.88)
RAK = [fa.auto("rakshas", k, CASTF, f"Rakshas {k}") for k in (2, 4, 7, 11)]
SEV = [fa.auto("sainik", k, CASTF, f"Sevak {k}") for k in (3, 8)]
DEV = [fa.auto("sainik", 5, CASTF, "Dev 5")]
for sp in CASTF + [KPATNI] + RAK + SEV + DEV: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
R4 = tuple(s["name"].lower().replace(" ", "") for s in RAK)

# ---------------- places, painted once
def p_shikhar(c):
    """Hook / Trikut: a dark rocky slope at dusk, golden Lanka glowing far away on the three peaks."""
    r = random.Random(1301); wgrad(c, [(0, (30, 14, 50)), (.4, (190, 80, 70)), (.62, (255, 180, 100)), (1, (40, 20, 30))], -240, H + 240)
    glow(c, 820, 640, 520, (255, 210, 120), .6)
    shape(c, poly([(420, 1120), (620, 820), (700, 860), (820, 690), (920, 840), (1000, 800), (1240, 1120)]), (110, 70, 90), 5)
    city(c, r, 820, 470, 200)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1110, W + 240, 1260), fill((60, 70, 120)))
    for y in range(1130, 1250, 20): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(150, 400), y, line((255, 190, 130), 4, .4))
    shape(c, smooth([(-240, 1300), (-100, 1150), (200, 1200), (500, 1280), (900, 1330), (1320, 1300), (1320, H + 240), (-240, H + 240)]), (60, 36, 44), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1460, W + 240, H + 240), fill((48, 28, 36)))
    for _ in range(14): x, y = r.uniform(-200, W + 200), r.uniform(1320, 1800); shape(c, oval(x, y, r.uniform(30, 70), r.uniform(14, 26)), (80, 54, 60), 4)
def p_daraar(c):
    """Night in the forest: a split in the earth glowing violet (the way up from Rasatal)."""
    r = random.Random(1311); wgrad(c, [(0, (8, 8, 24)), (.6, (34, 26, 60)), (1, (20, 14, 26))], -240, H + 240); stars(c, r, 80, 700)
    for i in range(10): x = -200 + i * 150 + r.uniform(-30, 30); h = r.uniform(350, 600); c.drawPath(smooth([(x - 90, 1250), (x - 60, 1250 - h), (x, 1250 - h - 90), (x + 60, 1250 - h), (x + 90, 1250)]), fill((24, 40, 44)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1240, W + 240, H + 240), fill((40, 30, 40)))
    glow(c, 540, 1380, 520, (170, 80, 255), .55)
    shape(c, poly([(120, 1380), (300, 1330), (460, 1350), (620, 1320), (800, 1350), (960, 1390), (780, 1430), (560, 1410), (340, 1440)]), (60, 20, 90), 5)
    c.drawPath(poly([(200, 1380), (330, 1350), (480, 1366), (620, 1345), (780, 1370), (880, 1390), (700, 1405), (520, 1395), (350, 1415)]), fill((200, 140, 255), .7))
def p_van(c):
    """The Shleshmatak forest by night: big dark trees, a fire glow, moonlight."""
    r = random.Random(1321); wgrad(c, [(0, (14, 20, 50)), (.6, (50, 60, 100)), (1, (30, 24, 30))], -240, H + 240); stars(c, r, 60, 600)
    glow(c, 860, 360, 260, (220, 226, 255), .5); c.drawCircle(860, 360, 70, fill((240, 240, 250)))
    for x in (-80, 1160, 260, 820): tree(c, x, 1300, 820 if x in (-80, 1160) else 600, r, (30, 70, 60))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1280, W + 240, H + 240), fill((50, 46, 44)))
    glow(c, 540, 1350, 420, (255, 140, 60), .35)
def p_mantra(c):
    """Prahasta's counsel: a camp on a hill at night, tents and torches, a red sky."""
    r = random.Random(1331); wgrad(c, [(0, (40, 10, 30)), (.55, (150, 50, 50)), (1, (40, 20, 24))], -240, H + 240); stars(c, r, 40, 500)
    mountains(c, r, 1150, 260, (60, 30, 50), None)
    for x in (80, 330, 760, 1000):
        shape(c, poly([(x - 130, 1300), (x, 1080), (x + 130, 1300)]), (120, 50, 50), 5); c.drawLine(x, 1060, x, 1300, line((60, 30, 20), 6))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1290, W + 240, H + 240), fill((60, 36, 36)))
def p_darbar(c, x0, wall, gem, hang):
    """A Lanka court with the throne at x0 (colours change: Kuber's emerald court, later Ravan's red one)."""
    r = random.Random(1341); vgrad(c, [(0, mix(wall, (0, 0, 0), .5)), (.55, wall), (1, mix(wall, (255, 230, 180), .3))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, gem)
    glow(c, x0, 820, 600, (255, 240, 200), .45)
    throne(c, x0)
    for x in (-40, 1120): pillar(c, x, 360, 1320, 46, mix(wall, (255, 255, 255), .5), (250, 196, 60))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1260, W + 320, H + 320), fill(mix(wall, (0, 0, 0), .35)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line(mix(wall, (0, 0, 0), .55), 3, .5))
    for i in range(14): x = -60 + i * 90; c.drawPath(smooth([(x, 300), (x + 45, 360), (x + 90, 300)], False), line(hang, 18)); c.drawCircle(x + 45, 372, 10, fill(gem))
def p_kdarbar(c): p_darbar(c, 360, (40, 110, 90), (250, 200, 80), (60, 200, 140))
def p_rdarbar(c): p_darbar(c, 540, (120, 30, 40), (250, 190, 60), (230, 60, 40))
def p_muni(c):
    """Vishrava's hermitage in the morning: river, huts, a banyan."""
    r = random.Random(1351); wgrad(c, [(0, (140, 200, 230)), (.6, (250, 236, 200)), (1, (150, 190, 120))], -240, H + 240)
    glow(c, 820, 500, 420, (255, 250, 220), .7)
    mountains(c, r, 1100, 240, (130, 170, 170), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1120, W + 240, 1220), fill((80, 160, 200)))
    for y in range(1130, 1220, 16): x = r.uniform(-200, 1000); c.drawLine(x, y, x + r.uniform(100, 300), y, line((230, 250, 255), 3, .6))
    tree(c, 1060, 1300, 820, r, (60, 130, 70))
    x = 120; shape(c, smooth([(x - 180, 1150), (x - 100, 1010), (x, 970), (x + 100, 1010), (x + 180, 1150)]), (190, 160, 90), 6); c.drawRect(skia.Rect.MakeLTRB(x - 120, 1140, x + 120, 1290), fill((180, 130, 90)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1270, W + 240, H + 240), fill((140, 170, 100)))
    for _ in range(50): x, y = r.uniform(-200, W + 200), r.uniform(1300, 1900); c.drawLine(x, y, x + r.uniform(-10, 10), y - 30, line((100, 140, 70), 5))
def p_vidaa(c):
    """Leaving Lanka: a golden road at sunrise, Lanka behind on the right."""
    r = random.Random(1361); wgrad(c, [(0, (100, 140, 220)), (.5, (255, 210, 170)), (1, (200, 150, 110))], -240, H + 240)
    glow(c, 840, 700, 500, (255, 236, 190), .6)
    shape(c, poly([(500, 1150), (700, 900), (780, 960), (880, 820), (980, 950), (1060, 900), (1320, 1150)]), (150, 120, 120), 5)
    city(c, r, 900, 620, 200)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1140, W + 240, H + 240), fill((190, 150, 100)))
    c.drawPath(poly([(-240, 1500), (1320, 1330), (1320, 1440), (-240, 1700)]), fill((230, 196, 130)))
def p_kailash(c):
    """Kailash: white snow peak, a moon-white city, the Mandakini with golden lotuses."""
    r = random.Random(1371); wgrad(c, [(0, (60, 90, 170)), (.55, (190, 210, 245)), (1, (120, 170, 210))], -240, H + 240); stars(c, r, 30, 400)
    shape(c, poly([(-240, 1100), (200, 760), (380, 560), (540, 420), (700, 560), (880, 760), (1320, 1100)]), (200, 210, 235), 6)
    shape(c, poly([(380, 560), (540, 420), (700, 560), (620, 600), (540, 540), (460, 610)]), (255, 255, 255), 4)
    for i, (dx, h) in enumerate(((-220, 140), (-140, 210), (-60, 260), (20, 300), (100, 240), (180, 190), (250, 130))):
        x = 520 + dx; y0 = 1060 - h; shape(c, poly([(x - 34, 1080), (x - 34, y0), (x + 34, y0), (x + 34, 1080)]), (250, 250, 255), 4)
        c.drawPath(smooth([(x - 40, y0 + 4), (x - 20, y0 - 44), (x, y0 - 80), (x + 20, y0 - 44), (x + 40, y0 + 4)]), fill((240, 244, 255))); c.drawCircle(x, y0 - 86, 8, fill((255, 220, 120)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1080, W + 240, 1300), fill((70, 140, 200)))
    for y in range(1100, 1300, 20): x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(150, 400), y, line((220, 240, 255), 4, .5))
    for _ in range(10):
        x, y = r.uniform(-100, W + 100), r.uniform(1120, 1280); shape(c, oval(x, y + 10, 50, 14), (60, 140, 90), 4)
        for k in range(5): a = pi + (k + .5) * pi / 5; c.drawPath(smooth([(x, y), (x + cos(a) * 26 - 8, y + sin(a) * 26), (x + cos(a) * 34, y + sin(a) * 34 - 8), (x + cos(a) * 26 + 8, y + sin(a) * 26)]), fill((255, 200, 60)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1290, W + 240, H + 240), fill((226, 232, 240)))
def p_mandap(c):
    """Teaser: a wedding pavilion with garlands, banana-leaf pillars and a sacred fire."""
    r = random.Random(1381); wgrad(c, [(0, (120, 30, 60)), (.5, (240, 120, 80)), (1, (120, 50, 40))], -240, H + 240)
    for x in (140, 940): pillar(c, x, 500, 1320, 34, (90, 170, 80), (250, 196, 60))
    shape(c, poly([(40, 520), (540, 300), (1040, 520)]), (220, 60, 60), 6)
    for i in range(12): x = 140 + i * 72; c.drawPath(smooth([(x, 540), (x + 36, 600), (x + 72, 540)], False), line((255, 170, 40), 16))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((150, 70, 50)))
    for k in range(6): a = k * pi / 3; c.drawCircle(540 + cos(a) * 200, 1500 + sin(a) * 60, 16, fill((255, 230, 120)))

# ---------------- things
def clash(c, T, a=1.):
    """Devas and Asuras, both sons of Kashyapa, fighting: two rim-lit silhouettes high in the red sky."""
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a))
    k = sin(T * 4); c.save(); c.translate(120, -760)
    shadow_of(c, lambda: stand(c, "dev5", "strike" if k > 0 else "guard", 330, T, .56, 1, GY, weapon=True, shadow=False), a=.9, rim=(255, 220, 120))
    shadow_of(c, lambda: stand(c, R4[3], "block" if k > 0 else "guard", 620, T, .58, -1, GY, weapon=True, shadow=False), a=.9, rim=(200, 80, 255))
    c.restore(); c.restore()
def chests(c, x, y, k=1.):
    """A small chest of treasure carried by a servant (gold edge, jewels)."""
    shape(c, poly([(x - 60 * k, y), (x - 60 * k, y - 60 * k), (x + 60 * k, y - 60 * k), (x + 60 * k, y)]), (150, 80, 40), 5)
    c.drawLine(x - 60 * k, y - 40 * k, x + 60 * k, y - 40 * k, line((250, 200, 60), 8)); [c.drawCircle(x + d * 26 * k, y - 66 * k, 12 * k, fill(g)) for d, g in ((-1, (255, 220, 80)), (0, (60, 200, 140)), (1, (230, 60, 80)))]

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.15, 1.2)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1000); bg(c, "shikhar", p_shikhar, -30 * u)
    c.drawPaint(fill((255, 220, 160), .5 * max(0., 1 - t / .25)))
    k = ss((t - 1.2) / .5)
    stand(c, "ravan", "hero" if t < 1.2 else "point", 400, T, .98, 1, GY + 60, weapon=False, mood="angry", a1u=52 + 70 * k, a1f=98 + 40 * k)
    embers(c, T, 40, (255, 190, 90)); vig(c)
def s_sumali(c, t, D, tk, T):
    qx, qy = quake(t, 10 * (1 - ss(t / 2.))); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1080); bg(c, "daraar", p_daraar, 0, -20 * u)
    for i, (who, x, s) in enumerate(((R4[0], 200, .7), (R4[1], 880, .72), (R4[2], 330, .64))):
        rise = ss((t - .6 - i * .3) / 1.2); c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -400, W + 400, 1370)); c.translate(0, 500 * (1 - rise))
        stand(c, who, "guard", x, T + i, s, 1 if x < 540 else -1, GY - 40, weapon=True, mood="angry", shadow=False); c.restore()
    rise = .3 + .7 * ss(t / 1.2); c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -400, W + 400, 1385)); c.translate(0, 700 * (1 - rise))
    stand(c, "sumali", "roar" if t < 1.6 else "hero", 600, T, .95, -1, GY - 10, weapon=True, mood="angry", shadow=False); c.restore()
    embers(c, T, 30, (200, 140, 255)); vig(c)
def s_salaah(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .04 * u, 540, 1000); bg(c, "van", p_van, 20 * u)
    stand(c, "ravan", "stand", 330, T, .82, 1, GY + 20, weapon=False, head=6)
    stand(c, "sumali", "talk" if t < D * .6 else "point", 830, T, 1.0, -1, GY + 20, talk=tk.get("SU", 0), weapon=False, mood="angry", a1u=80 + 30 * sin(T * 2), a1f=110)
    embers(c, T, 16, (255, 160, 80)); vig(c)
def s_inkaar(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .04 * u, 540, 1000); bg(c, "van", p_van, -30 * u)
    stand(c, "sumali", "stand", 880, T, .92, -1, GY + 20, weapon=False, mood="sad" if t > D * .5 else "n", head=14 * ss((t - D * .5) / .5))
    k = ss((t - .3) / .4)
    stand(c, "ravan", "talk", 380, T, .96, 1, GY + 20, talk=tk.get("RV", 0), weapon=False, mood="angry", a1u=60 + 90 * k, a1f=100 + 80 * k)
    vig(c)
def s_prahasta(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .06 * u, 540, 1000); bg(c, "mantra", p_mantra, 20 * u)
    clash(c, T, ss((t - D * .35) / .6))
    stand(c, "ravan", "stand", 300, T, .8, 1, GY + 20, weapon=False, head=6 * sin(T * 1.2))
    stand(c, "prahasta", "talk" if t < D * .35 else "point", 800, T, .98, -1, GY + 20, talk=.6 + .4 * sin(T * 9) if t < D * .35 else 0, weapon=False, a1u=80 + 40 * ss((t - D * .35) / .4), a1f=120)
    embers(c, T, 24, (255, 150, 80)); vig(c)
def s_doot(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .08 * u, 540, 1020); bg(c, "shikhar", p_shikhar, 40 - 30 * u, -10)
    stand(c, "ravan", "point", 340, T, .86, 1, GY + 60, weapon=False, a1u=110, a1f=120, mood="n")
    q = ss((t - D * .35) / (D * .65)); x = 720 + 300 * q
    walker(c, "prahasta", x, T, .82 - .2 * q, 1, GY + 40 - 60 * q, "n", 6. if q > 0 else 0)
    embers(c, T, 24, (255, 190, 90)); vig(c)
def s_sandesh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 560, 1000); bg(c, "kdarbar", p_kdarbar, -20 * u)
    seated(c, "kuber", T, x=360, s=.88, arms="knees")
    k = ss((t - .4) / .5)
    stand(c, "prahasta", "talk", 820, T, .98, -1, GY + 30, talk=tk.get("PR", 0), weapon=False, a1u=40 + 70 * k, a1f=100 + 30 * k)
    sparkle(c, T, 8, 13, 150, 560, 400, 700); vig(c)
def s_kuber(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.5 + .08 * u, 380, 860); bg(c, "kdarbar", p_kdarbar, 10 * u)
    aura(c, 360, 760, T, 300, (255, 236, 170))
    seated(c, "kuber", T, x=360, s=.88, arms="talk" if t < D * .6 else "abhay", talk=tk.get("KU", 0))
    petals(c, T, 18, 23); vig(c)
def s_puchha(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 540, 1020); bg(c, "muni", p_muni, -20 * u)
    q = ss(t / (D * .6)); x = 120 + 200 * q
    if q < 1: walker(c, "kuber", x, T, .9, 1, GY + 20, "n")
    else: stand(c, "kuber", "namaste", x, T, .9, 1, GY + 20, weapon=False, head=14)
    stand(c, "vishrava", "stand", 800, T, .94, -1, GY + 20, weapon=False, head=6 * sin(T * 1.3)); petals(c, T, 10, 29); vig(c)
def s_vishrava(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.3 + .06 * u, 640, 960); bg(c, "muni", p_muni, 30 * u)
    stand(c, "kuber", "namaste", 230, T, .9, 1, GY + 20, weapon=False, head=14)
    k = ss((t - D * .55) / .5)
    stand(c, "vishrava", "talk" if t < D * .55 else "point", 760, T, .96, -1, GY + 20, talk=tk.get("VI", 0), weapon=False, mood="sad" if t < D * .55 else "n", a1u=60 + 70 * k, a1f=100 + 40 * k)
    sparkle(c, T, 6, 31, 500, 900, 400, 700); vig(c)
def s_vidaa(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .06 * u, 520, 1040); bg(c, "vidaa", p_vidaa, 40 * u)
    sh = 280 * u
    for i, (who, x, s, y) in enumerate((("sevak8", 700, .72, GY - 40), ("sevak3", 920, .74, GY - 70), ("kpatni", 430, .82, GY + 10), ("kuber", 200, .9, GY + 40))):
        walker(c, who, x - sh, T + i * .4, s, -1, y, "sad" if who == "kuber" else "n", 5.)
        if who.startswith("sevak"): chests(c, x - sh - 70 * s, y - 330 * s, .9 * s)
    sparkle(c, T, 10, 37, 100, 900, 900, 1300); vig(c)
def s_raja(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, 1.0)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .2 * u, 540, 1000 - 60 * u); bg(c, "rdarbar", p_rdarbar)
    aura(c, 540, 820, T, 260 + 80 * ss((t - D * .55) / .5), (255, 170, 80))
    seated(c, "ravan", T, x=540, s=.9, arms="abhay" if t > D * .55 else "knees", mood="n")
    stand(c, "kumbhkaran", "stand", 140, T, .78, 1, GY + 60, weapon=False)
    stand(c, "vibhishan", "namaste", 950, T, .82, -1, GY + 60, weapon=False)
    for i, (who, x) in enumerate(((R4[0], -60), (R4[1], 1140))): stand(c, who, "roar" if t > D * .55 else "guard", x, T + i, .8, 1 if x < 540 else -1, GY + 120, weapon=True)
    if t > D * .55: petals(c, T, int(50 * ss((t - D * .55) / .6)), 41)
    vig(c)
def s_kailash(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .08 * u, 540, 1000); bg(c, "kailash", p_kailash, -30 * u)
    stand(c, "kuber", "namaste" if t > D * .4 else "point", 300, T, .92, 1, GY + 40, weapon=False, a1u=120, a1f=130, head=-6)
    stand(c, "kpatni", "namaste", 840, T, .84, -1, GY + 40, weapon=False)
    glow(c, 540, 540, 300 + 30 * sin(T * 2), (255, 255, 240), .3); petals(c, T, 16, 47); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1020); bg(c, "mandap", p_mandap, 0, -20 * u)
    fire(c, 760, 1460, .7, T)
    stand(c, "ravan", "namaste", 360, T, .84, 1, GY + 80, weapon=False, head=6)
    petals(c, T, 40, 53); vig(c); c.drawPaint(fill((10, 4, 20), .4 * ss((t - 3.2) / .5)))

N, SU, RV, PR, KU, VI = (S, "+2%", "+0Hz"), (M, "-10%", "-24Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "-28Hz"), (M, "+2%", "+8Hz"), (M, "-6%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "सोने की लंका पर बड़े भाई कुबेर का राज था, और अब रावण की नज़र उसी पर थी!", "Sone ki *Lanka* par bade bhai *Kuber* ka raaj tha, aur ab Ravan ki nazar usi par thi!", pad=.3),
 L("sumali", "N", N, "वरदान की खबर सुनते ही, नाना सुमाली अपने साथियों के साथ रसातल से निकल आया।", "Vardaan ki khabar sunte hi, nana *Sumali* apne saathiyon ke saath *Rasatal* se nikal aaya.", pad=.3),
 L("salaah", "SU", SU, "लंका हम राक्षसों की थी! विष्णु ने हमें रसातल भेज दिया। अब वहाँ कुबेर बैठा है, उसे वापस लो!", "Lanka hum *rakshason* ki thi! Vishnu ne hamein Rasatal bhej diya. Ab wahan Kuber baitha hai, use *waapas* lo!", pad=.3),
 L("inkaar", "RV", RV, "कुबेर मेरे बड़े भाई हैं! आपको ऐसा नहीं कहना चाहिए।", "Kuber mere *bade bhai* hain! Aapko aisa *nahi* kehna chahiye.", pad=.3),
 L("prahasta", "N", N, "पर बाद में प्रहस्त ने समझाया: देवता और असुर भी भाई थे, फिर भी लड़े!", "Par baad mein *Prahasta* ne samjhaaya: devta aur asur bhi *bhai* the, phir bhi lade!", pad=.3),
 L("doot", "N", N, "रावण मान गया। त्रिकूट पर्वत पर रुककर उसने प्रहस्त को दूत बनाकर भेजा।", "Ravan *maan* gaya. Trikut parvat par rukkar usne Prahasta ko *doot* banakar bheja.", pad=.3),
 L("sandesh", "PR", PR, "धनपति, लंका राक्षसों की है। इसे प्रेम से लौटा दीजिए!", "Dhanpati, Lanka rakshason ki hai. Ise *prem* se *lauta* dijiye!", pad=.3),
 L("kuber", "KU", KU, "पिता जी ने यह लंका मुझे दी थी। पर जो मेरा है, वो दशग्रीव का भी है!", "Pita ji ne yeh Lanka mujhe di thi. Par jo *mera* hai, wo Dashagreev ka *bhi* hai!", pad=.3),
 L("puchha", "N", N, "फिर कुबेर अपने पिता, विश्रवा मुनि के पास गए।", "Phir Kuber apne pita, *Vishrava* muni ke paas gaye.", pad=.2),
 L("vishrava", "VI", VI, "वरदान के मद में दशग्रीव बहुत दुष्ट हो गया है। उससे मत लड़ो, कैलाश चले जाओ!", "Vardaan ke *mad* mein Dashagreev bahut dusht ho gaya hai. Usse mat lado, *Kailash* chale jao!", pad=.3),
 L("vidaa", "N", N, "कुबेर परिवार, मंत्रियों, वाहनों और धन के साथ लंका छोड़कर चले गए।", "Kuber parivaar, mantriyon, vaahanon aur *dhan* ke saath Lanka *chhodkar* chale gaye.", pad=.3),
 L("raja", "N", N, "रावण भाइयों और सेना के साथ लंका आया, और राक्षसों ने उसे सिंहासन पर बिठाया!", "Ravan bhaaiyon aur sena ke saath Lanka aaya, aur rakshason ne use *singhasan* par bithaaya!", pad=.3),
 L("kailash", "N", N, "और कुबेर ने कैलाश पर, चाँद जैसी उजली नगरी बसाई।", "Aur Kuber ne *Kailash* par, chaand jaisi *ujli nagri* basaayi.", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण और उसके भाइयों के विवाह!", "Agle bhaag mein: Ravan aur uske bhaaiyon ke *vivaah!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, sumali=3, salaah=2, inkaar=1, prahasta=2, doot=1, sandesh=1, kuber=0, puchha=0, vishrava=1, vidaa=0, raja=3, kailash=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65, .3), (98, .2), (130, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .27 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(13)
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
        if n == "hook": au.add(f, s + .15, boom(1.4), .8); wh(s + 1.2, .25, .5)
        if n == "sumali": au.add(f, s + .1, boom(1.6), .8); au.add(f, s + .8, au.sweep(200, 600, 1.2, 2), .2)
        if n == "prahasta": au.add(f, s + D * .4, boom(.9), .5)
        if n == "sandesh": au.add(f, s + .1, au.bell(660, 2.0), .25)
        if n == "puchha": au.add(f, s + .2, au.bell(880, 1.5), .15)
        if n == "raja": au.add(f, s + D * .55, boom(1.3), .8); au.add(f, s + D * .55, au.bell(440, 2.5), .3)
        if n == "kailash":
            for i in range(3): au.add(f, s + .3 + i * .4, au.bell(1320, 1.0), .12)
        if n == "end": au.add(f, s + .2, au.bell(660, 2.5), .35); wh(s + .8, .3, 1.0)
if __name__ == "__main__": run("bhaag013", LINES, SH, ("RAMAYAN  |  BHAAG 13", "LANKA PAR KABZA"), mus, fx)
