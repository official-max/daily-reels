"""Ramayan bhaag 15 (Uttar kaand, sarg 13): Ravan's crimes. Sleep overcomes Kumbhakarna; he asks his brother for a
dwelling, and Ravan has craftsmen build a palace a yojana wide and two long, with crystal pillars set in gold, emerald
stairs and floors of diamond and crystal, where Kumbhakarna sleeps for thousands of years. Meanwhile Ravan harasses the
Devas, Rishis, Yakshas and Gandharvas, lays waste their gardens, churns rivers like an elephant, shakes trees like a
storm and breaks hills like the thunderbolt. Kuber (Dhanada), for the honour of the family and out of love, sends a
messenger; Vibhishan receives him and brings him to Ravan's court. The messenger tells Ravan to give up adharma: the
Nandana gardens are ruined, the Rishis harassed, the Gods plan his end; Kuber won Mahadev's friendship by penance on the
Himalaya. Ravan, enraged, spares Kuber only because he is the elder brother, vows to conquer the three worlds, kills
the messenger with one stroke of the sword (not shown in detail) and sets out on his chariot.
Script: scripts/015.md. No new named character; the messenger and the yaksha guards are one-time designs. 60 fps.
    python engine/bhaag015.py preview   -> out/preview_bhaag015.jpg
    python engine/bhaag015.py           -> out/sample_bhaag015.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, tree
import factory as fa
from bhaag001 import petals, throne, seated, pillar, arch, lamp, bolt
from bhaag003 import city, sparkle
from bhaag006 import wgrad, walker
from bhaag007 import rath
from bhaag012 import zz
from front import front
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Ravan, Kumbhkaran, Vibhishan, Kuber from the design file; messenger and yaksha guards one-time
CASTF = fa.load()
DOOT = fa.auto("sainik", 15, CASTF, "Doot")
YAK = [fa.auto("sainik", k, CASTF + [DOOT], f"Yaksh {k}") for k in (21, 26)]
for sp in CASTF + [DOOT] + YAK: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
Y2 = tuple(s["name"].lower().replace(" ", "") for s in YAK)

# ---------------- places, painted once
def p_sabha(c):
    """Ravan's court in Lanka, red and gold, the throne in the middle; fire-light from braziers."""
    wgrad(c, [(0, (40, 8, 20)), (.55, (130, 30, 40)), (1, (210, 120, 80))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, (255, 170, 80))
    glow(c, 540, 820, 560, (255, 200, 140), .4)
    throne(c, 540)
    for x in (-40, 1120): pillar(c, x, 360, 1320, 46, (190, 110, 100), (250, 196, 60))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1260, W + 320, H + 320), fill((70, 20, 30)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((40, 10, 20), 3, .5))
def p_mahal(c):
    """Lanka palace corridor at dusk, violet walls, hanging lamps: where Kumbhakarna, heavy with sleep, asks for a home."""
    wgrad(c, [(0, (30, 20, 60)), (.6, (110, 70, 140)), (1, (190, 140, 160))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1160, 110, 560, (230, 190, 120))
    for x in (250, 830): lamp(c, x, 520)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((60, 40, 80)))
def p_sphatik(c):
    """Kumbhakarna's sleeping palace: crystal pillars set in gold, emerald stairs, a shining floor of diamond and crystal."""
    r = random.Random(1511); wgrad(c, [(0, (20, 40, 70)), (.6, (70, 120, 160)), (1, (170, 210, 230))], -320, H + 320)
    glow(c, 540, 700, 600, (200, 240, 255), .45)
    for x in (-60, 200, 880, 1140):
        shape(c, poly([(x - 40, 1250), (x - 40, 300), (x + 40, 300), (x + 40, 1250)]), (200, 235, 250), 5)
        c.drawLine(x - 14, 320, x - 14, 1230, line((255, 255, 255), 8, .7))
        for y in (300, 620, 940, 1220): shape(c, poly([(x - 56, y + 30), (x - 56, y), (x + 56, y), (x + 56, y + 30)]), (250, 200, 60), 4)
    for i in range(5): y = 1120 + i * 34; w = 260 - i * 30; shape(c, poly([(540 - w, y + 34), (540 - w, y), (540 + w, y), (540 + w, y + 34)]), (40, 170, 110), 4)
    for i in range(12): x = 60 + i * 90; c.drawLine(x, 260, x, 300, line((240, 230, 210), 4)); c.drawCircle(x, 306, 10, fill((250, 200, 60)))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((190, 220, 235)))
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1310, 1900); c.drawPath(poly([(x, y - 10), (x + 7, y), (x, y + 10), (x - 7, y)]), fill((255, 255, 255), .8))
def p_upvan(c):
    """A garden of the Devas in daylight: flowering trees, a stream, soft hills."""
    r = random.Random(1521); wgrad(c, [(0, (110, 170, 230)), (.6, (220, 230, 240)), (1, (150, 200, 140))], -320, H + 320)
    mountains(c, r, 980, 180, (130, 160, 180), None)
    for x in (-100, 160, 920, 1180): tree(c, x, 1320, r.uniform(700, 860), r, (50, 120, 70))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1290, W + 240, H + 240), fill((90, 150, 80)))
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1320, 1900); c.drawCircle(x, y, 9, fill(r.choice([(255, 120, 160), (255, 230, 100), (255, 255, 255)])))
def p_nadi(c):
    """A river among hills at dusk, a rocky hill on the right that Ravan strikes."""
    r = random.Random(1531); wgrad(c, [(0, (40, 30, 80)), (.55, (200, 100, 90)), (1, (60, 40, 50))], -240, H + 240)
    shape(c, poly([(560, 1300), (760, 760), (880, 640), (1000, 720), (1320, 1300)]), (110, 80, 90), 5)
    shape(c, poly([(-240, 1300), (-240, 900), (60, 800), (300, 1000), (440, 1300)]), (90, 70, 80), 5)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1280, W + 240, H + 240), fill((70, 54, 50)))
    shape(c, smooth([(-240, 1500), (300, 1440), (800, 1480), (1320, 1440), (1320, 1720), (800, 1760), (300, 1700), (-240, 1760)]), (60, 110, 160), 5)
def p_alaka(c):
    """Kuber's city on Kailash: white-gold palaces under a moonlit sky, snow peaks behind."""
    r = random.Random(1541); wgrad(c, [(0, (20, 30, 70)), (.6, (90, 110, 170)), (1, (200, 210, 230))], -240, H + 240); stars(c, r, 80, 700)
    mountains(c, r, 900, 260, (200, 210, 230), (255, 255, 255))
    city(c, r, 540, 640, 300)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1270, W + 240, H + 240), fill((210, 210, 225)))
def p_dwar(c):
    """The golden gate of Lanka by day: a tall arch, guard towers, the sea far behind."""
    r = random.Random(1551); wgrad(c, [(0, (90, 140, 200)), (.6, (240, 200, 150)), (1, (200, 150, 100))], -320, H + 320)
    c.drawRect(skia.Rect.MakeLTRB(-320, 900, W + 320, 1000), fill((70, 120, 170)))
    for x in (-60, 1140): shape(c, poly([(x - 140, 1300), (x - 140, 360), (x - 100, 300), (x + 100, 300), (x + 140, 360), (x + 140, 1300)]), (230, 170, 60), 6)
    c.drawPath(smooth([(80, 1300), (80, 600), (300, 380), (540, 330), (780, 380), (1000, 600), (1000, 1300)], False), line((240, 180, 60), 60))
    c.drawPath(smooth([(80, 1300), (80, 600), (300, 380), (540, 330), (780, 380), (1000, 600), (1000, 1300)], False), line((200, 60, 60), 18))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((180, 140, 100)))
    for y in (1340, 1460, 1620, 1820): c.drawLine(-320, y, W + 320, y, line((150, 110, 80), 3, .6))
def p_dawn(c):
    """Leaving Lanka at sunrise: the golden city behind on Trikut, a red-orange sky."""
    r = random.Random(1561); wgrad(c, [(0, (60, 30, 70)), (.5, (240, 120, 70)), (.7, (255, 200, 120)), (1, (80, 50, 40))], -240, H + 240)
    glow(c, 820, 900, 420, (255, 230, 150), .7)
    city(c, r, 800, 640, 220)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1260, W + 240, H + 240), fill((100, 60, 50)))
def p_himgiri(c):
    """Teaser: a snowy mountain pass at dawn where the yaksha warriors guard the way."""
    r = random.Random(1571); wgrad(c, [(0, (60, 90, 150)), (.6, (230, 200, 210)), (1, (230, 235, 245))], -320, H + 320)
    mountains(c, r, 800, 380, (150, 160, 190), (255, 255, 255))
    mountains(c, r, 1060, 200, (180, 190, 215), (255, 255, 255))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((225, 230, 240)))

# ---------------- things
def sleeper(c, x, y, s, T):
    """Kumbhakarna asleep on his bed, slumped against a big bolster, front view, eyes shut (face time fixed at a closed
    blink); he sways slowly with his breath."""
    c.drawRect(skia.Rect.MakeLTRB(x - 460 * s, y - 40 * s, x + 460 * s, y + 90 * s), fill((250, 196, 60)))
    shape(c, smooth([(x - 440 * s, y - 20 * s), (x - 420 * s, y - 120 * s), (x + 420 * s, y - 120 * s), (x + 440 * s, y - 20 * s)]), (150, 40, 70), 6)
    shape(c, oval(x, y - 430 * s, 300 * s, 200 * s), (200, 70, 100), 6)
    c.save(); c.translate(x, y - 100 * s); c.rotate(-7 + 2 * sin(T * .9)); sc = 1 + .012 * sin(T * 1.8); c.scale(sc, sc)
    front(c, "kumbhkaran", 0, 0, s, .1, sit=1, arms="rest", shadow=False); c.restore()
def leaves(c, T, n, seed, a=1.):
    """Leaves torn off and blown sideways."""
    r = random.Random(seed)
    for i in range(n):
        x0, y0, v = r.uniform(-200, W), r.uniform(300, 1300), r.uniform(300, 600); x = (x0 + T * v) % (W + 400) - 200; y = y0 + 60 * sin(T * 3 + i)
        c.save(); c.translate(x, y); c.rotate(T * 300 + i * 40); c.drawOval(skia.Rect.MakeLTRB(-16, -7, 16, 7), fill((60, 140, 70), a)); c.restore()
def splash(c, x, y, t, a=1.):
    """Water thrown up in drops."""
    for i in range(14):
        ang = -pi / 2 + (i - 7) * .13; v = 700 + 90 * (i % 4); q = t % 1.2
        px, py = x + cos(ang) * v * q, y + sin(ang) * v * q + 900 * q * q
        c.drawCircle(px, py, 14 - i % 3 * 3, fill((180, 220, 255), a * max(0., 1 - q / 1.2)))
def rocks(c, x, y, t, a=1.):
    for i in range(9):
        ang = -pi / 2 + (i - 4) * .3; q = max(0., t); px, py = x + cos(ang) * 500 * q, y + sin(ang) * 500 * q + 700 * q * q
        c.drawPath(poly([(px - 20, py), (px, py - 22), (px + 24, py - 4), (px + 8, py + 18)]), fill((100, 80, 80), a))
def flash(c, t, at, a=.6, rgb=(230, 236, 255)):
    c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.15, 1.2), (D * .55, 1.0)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.42 - .1 * u, 520, 900); bg(c, "sabha", p_sabha, -30 * u)
    c.drawPaint(fill((255, 200, 150), .45 * max(0., 1 - t / .25)))
    k = ss((t - D * .45) / .3)
    stand(c, "ravan", "hero" if k < .5 else "wind", 470, T, 1.0, 1, GY + 30, weapon=True, mood="angry", a1u=52 + 150 * k, a1f=98 + 130 * k, head=-4 - 8 * k)
    embers(c, T, 30, (255, 160, 80)); flash(c, t, D * .55, .35, (255, 120, 90)); vig(c)
def s_neend(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .06 * u, 640, 980); bg(c, "mahal", p_mahal, 30 * u)
    stand(c, "ravan", "stand", 400, T, .8, 1, GY + 30, weapon=False, head=6)
    k = ss((t - .3) / .5)
    stand(c, "kumbhkaran", "talk" if t > D * .4 else "stagger", 920, T, .96, -1, GY + 30, weapon=False, mood="sad", head=16 - 10 * k, a1u=20 + 30 * k, a1f=70 + 40 * k)
    zz(c, 1020, 720, T, ss((t - .4) / .6)); vig(c)
def s_bhavan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 760 + 300 * u); bg(c, "sphatik", p_sphatik)
    sparkle(c, T, 18, 1513, 0, 1080, 300, 1400)
    stand(c, "ravan", "point", 420, T, .78, 1, GY + 20, weapon=False, a1u=110, a1f=120, head=-6 * ss(t / 1.5)); vig(c)
def s_soya(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.2 + .1 * u, 540, 1080); bg(c, "sphatik", p_sphatik, 20 * u)
    sleeper(c, 540, 1420, 1.0, T)
    zz(c, 760, 760, T); sparkle(c, T, 8, 1517, 200, 900, 700, 1000); c.drawPaint(fill((10, 20, 50), .2 * u)); vig(c)
def s_upvan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .8), (1.5, .8), (2.5, .8)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.12 + .08 * u, 540, 980); bg(c, "upvan", p_upvan, -40 * u)
    k = sin(T * 3.5)
    stand(c, "ravan", "strike" if k > 0 else "wind", 520, T, 1.0, 1, GY + 30, weapon=True, mood="angry")
    c.drawPaint(fill((90, 40, 20), .3 * ss((t - 1) / 2))); leaves(c, T, 30, 1523); vig(c)
def s_nadi(c, t, D, tk, T):
    hit = D * .6; sx, sy = punchcam(t, [(.4, .9), (hit, 1.4)], amp=20); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.06 + .08 * u, 560, 1020); bg(c, "nadi", p_nadi, 30 * u)
    if t < hit - .4: stand(c, "ravan", "stand" if t < .3 else "duck", 380, T, .98, 1, GY + 160, weapon=False, mood="angry"); splash(c, 520, 1540, t, 1.)
    else:
        q = ss((t - hit + .4) / .4); stand(c, "ravan", "wind" if q < 1 else "strike", 560, T, .98, 1, GY + 30, weapon=True, mood="angry")
        if t > hit: bolt(c, T, int(t * 8), 820, 300, 820, max(0., 1 - (t - hit) / .7)); rocks(c, 860, 820, t - hit)
    flash(c, t, hit, .5); vig(c)
def s_kuber(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.3 + .06 * u, 480, 900); bg(c, "alaka", p_alaka, -20 * u)
    aura(c, 360, 860, T, 280, (255, 240, 200))
    stand(c, "kuber", "talk" if t < D * .55 else "point", 360, T, 1.0, 1, GY + 10, weapon=False, mood="sad", a1u=60 + 40 * ss((t - D * .55) / .4), a1f=110)
    q = ss((t - D * .55) / (D * .45)); m = ss((t - .3) / .5)
    c.saveLayerAlpha(None, int(255 * m))
    if q > 0: walker(c, "doot", 800 + 220 * q, T, .9, 1, GY + 10, "n")
    else: stand(c, "doot", "namaste", 800, T, .9, -1, GY + 10, weapon=False)
    c.restore(); sparkle(c, T, 8, 1543, 100, 1000, 300, 600); vig(c)
def s_dwar(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .06 * u, 570, 1000); bg(c, "dwar", p_dwar, -30 * u)
    q = ss(t / (D * .45)); x = 1000 - 160 * q
    if q < 1: walker(c, "doot", x, T, .9, -1, GY + 30, "n")
    else: stand(c, "doot", "namaste", x, T, .9, -1, GY + 30, weapon=False, head=12)
    k = ss((t - D * .55) / .4)
    stand(c, "vibhishan", "namaste" if t < D * .55 else "point", 300, T, .96, 1, GY + 30, weapon=False, head=12 - 12 * k, a1u=42 + 40 * k, a1f=140 - 30 * k)
    petals(c, T, 16, 1553); vig(c)
def s_sandesh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 660, 960); bg(c, "sabha", p_sabha, -20 * u)
    seated(c, "ravan", T, x=540, s=.9, arms="knees", mood="n" if t < D * .6 else "angry")
    k = ss((t - .3) / .5)
    stand(c, "doot", "talk", 1000, T, .96, -1, GY + 60, talk=tk.get("DT", 0), weapon=False, a1u=40 + 40 * k + 15 * sin(T * 2), a1f=120)
    embers(c, T, 14, (255, 180, 100)); vig(c)
def s_krodh(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.2, 1.0), (D * .7, 1.2)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.4 + .08 * u, 470, 900); bg(c, "sabha", p_sabha, 40 * u)
    k = ss((t - D * .65) / .4)
    stand(c, "ravan", "talk" if t < D * .65 else "roar", 440, T, 1.0, 1, GY + 30, talk=tk.get("RV", 0), weapon=False, mood="angry", a1u=60 + 40 * sin(T * 2.5) * (1 - k), a1f=120 + 40 * (1 - k))
    stand(c, "doot", "namaste", 980, T, .96, -1, GY + 40, weapon=False, head=16)
    embers(c, T, 30, (255, 140, 60)); vig(c)
def s_vadh(c, t, D, tk, T):
    hit = D * .5; sx, sy = punchcam(t, [(hit, 1.6)], amp=22); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.4 + .1 * u, 480, 900); bg(c, "sabha", p_sabha, -30 * u)
    q = ss((t - hit + .35) / .35)
    stand(c, "ravan", "wind" if q < 1 else "follow", 440, T, 1.0, 1, GY + 30, weapon=True, mood="angry")
    if t > hit: c.drawPath(smooth([(300, 500), (700, 760), (980, 1200)], False), line((255, 240, 220), 22, max(0., 1 - (t - hit) / .3)))
    flash(c, t, hit, .7, (255, 90, 70)); c.drawPaint(fill((60, 0, 10), .35 * ss((t - hit) / .6))); vig(c)
def s_rath(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .06 * u, 520, 1000); bg(c, "dawn", p_dawn, -60 * u)
    x = 420 + 120 * u
    rath(c, x, GY + 30, 1.45, T, 1, rider=lambda c: stand(c, "ravan", "hero", x - 30, T, .9, 1, GY - 230, weapon=True, mood="angry", shadow=False))
    embers(c, T, 24, (255, 210, 120)); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.6, .8)]); c.translate(sx, sy)
    u = ss(t / D); cam(c, .98 + .04 * u, 580, 1000); bg(c, "himgiri", p_himgiri, 0, -20 * u)
    for i, (who, x) in enumerate(((Y2[0], 850), (Y2[1], 1040))): stand(c, who, "guard", x, T + i, .88, -1, GY + 20 + i * 30, weapon=True, mood="angry")
    k = sin(T * 3)
    stand(c, "ravan", "strike" if k > 0 else "wind", 340, T, .92, 1, GY + 50, weapon=True, mood="angry")
    vig(c); c.drawPaint(fill((10, 4, 20), .4 * ss((t - 3.2) / .5)))

N, RV, DT = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "+6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "बड़े भाई कुबेर का संदेश लाया दूत, और रावण ने उसी को मार डाला! ऐसा क्यों?", "Bade bhai *Kuber* ka sandesh laaya *doot*, aur Ravan ne usi ko maar daala! Aisa kyon?", pad=.3),
 L("neend", "N", N, "यह सब शुरू हुआ जब कुंभकर्ण पर गहरी नींद छा गई, और उसने रावण से रहने की जगह माँगी।", "Yeh sab shuru hua jab *Kumbhakarna* par gehri *neend* chha gayi, aur usne Ravan se rehne ki jagah maangi.", pad=.3),
 L("bhavan", "N", N, "रावण ने बनवाया विशाल भवन: स्फटिक के खंभे, पन्ने की सीढ़ियाँ, हीरे के फ़र्श!", "Ravan ne banwaaya vishaal *bhavan*: *sphatik* ke khambhe, panne ki seedhiyaan, heere ke farsh!", pad=.3),
 L("soya", "N", N, "वहाँ कुंभकर्ण हज़ारों वर्ष तक सोता रहा।", "Wahan Kumbhakarna *hazaaron varsh* tak sota raha.", pad=.3),
 L("upvan", "N", N, "और इधर रावण ने देवों, ऋषियों, यक्षों और गंधर्वों को सताना शुरू किया, उनके उपवन उजाड़ दिए!", "Aur idhar Ravan ne devon, rishiyon, yakshon aur gandharvon ko *sataana* shuru kiya, unke *upvan* ujaad diye!", pad=.3),
 L("nadi", "N", N, "नदियों को हाथी की तरह मथा, पेड़ों को आँधी की तरह झकझोरा, पर्वतों को वज्र की तरह तोड़ा!", "Nadiyon ko *haathi* ki tarah matha, pedon ko *aandhi* ki tarah jhakjhora, parvaton ko *vajra* ki tarah toda!", pad=.3),
 L("kuber", "N", N, "यह सुनकर कुबेर ने, कुल की मर्यादा और भाई के प्रेम से, लंका एक दूत भेजा।", "Yeh sunkar Kuber ne, kul ki *maryaada* aur bhai ke *prem* se, Lanka ek doot bheja.", pad=.3),
 L("dwar", "N", N, "विभीषण ने दूत का सम्मान किया और उसे रावण की सभा में ले गए।", "*Vibhishan* ne doot ka *sammaan* kiya aur use Ravan ki sabha mein le gaye.", pad=.3),
 L("sandesh", "DT", DT, "धनपति कहते हैं: अधर्म छोड़ो! नंदन वन उजड़ गया है। देवता तुम्हारा विनाश चाहते हैं!", "Dhanpati kehte hain: *adharm* chhodo! Nandan van ujad gaya hai. Devta tumhara *vinaash* chahte hain!", pad=.3),
 L("krodh", "RV", RV, "बड़े भाई हैं, इसलिए उन्हें छोड़ रहा हूँ। पर अब मैं तीनों लोक जीतूँगा!", "*Bade bhai* hain, isliye unhe chhod raha hoon. Par ab main *teenon lok* jeetunga!", pad=.3),
 L("vadh", "N", N, "और रावण ने तलवार के एक ही वार से दूत को मार डाला!", "Aur Ravan ne talwaar ke *ek hi vaar* se doot ko maar daala!", pad=.3),
 L("rath", "N", N, "फिर रथ पर चढ़कर वह तीनों लोक जीतने और कुबेर को ढूँढने निकल पड़ा!", "Phir *rath* par chadhkar wo teenon lok jeetne aur *Kuber* ko dhoondhne nikal pada!", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण और यक्षों का युद्ध!", "Agle bhaag mein: Ravan aur *yakshon* ka *yuddh!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, neend=0, bhavan=1, soya=0, upvan=3, nadi=3, kuber=0, dwar=1, sandesh=1, krodh=2, vadh=3, rath=2, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((69, .3), (104, .2), (138, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .27 * q + f))
    sc = [277, 311, 330, 415, 440, 554]; r = random.Random(15)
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .7); wh(s + D * .5, .4, .4); au.add(f, s + D * .55, boom(.9), .6)
        if n == "bhavan": au.add(f, s + .3, au.bell(1320, 1.5), .15); au.add(f, s + 1.2, au.bell(990, 1.5), .12)
        if n == "upvan": [wh(s + .5 + i, .3, .4) for i in range(4)]
        if n == "nadi": au.add(f, s + .4, boom(.8), .4); au.add(f, s + D * .6, boom(1.6), .9)
        if n == "kuber": au.add(f, s + .2, au.bell(660, 2.0), .2)
        if n == "krodh": au.add(f, s + D * .7, boom(1.2), .6)
        if n == "vadh": wh(s + D * .5 - .3, .5, .4); au.add(f, s + D * .5, boom(1.4), .8)
        if n == "rath": au.add(f, s + .3, boom(1.0), .5)
        if n == "end": au.add(f, s + .6, boom(1.2), .7); wh(s + 1.0, .3, 1.0)
if __name__ == "__main__": run("bhaag015", LINES, SH, ("RAMAYAN  |  BHAAG 15", "RAVAN KE ATYACHAR"), mus, fx)
