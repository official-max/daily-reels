"""Ramayan bhaag 9 (Uttar kaand, sarg 7, second half): while Sumali is carried off, Mali charges Vishnu with his bow; his
golden arrows strike Hari like birds entering Mount Krauncha, but Hari stays calm; Hari's arrows bring down Mali's
diadem, banner, bow and horses; Mali leaps with a mace like a lion from a height and strikes Garud on the forehead;
Garud carries Vishnu away and the rakshasas shout; Hari, angered, looses his sun-bright discus and Mali falls (shown
only as a flash and a fading shadow); the gods cry victory; Sumali and Malyavan go back to Lanka in grief; Garud returns
and scatters the rakshasas with his wings; Hari's arrows fall like lightning and they flee like clouds before the wind.
Script: scripts/009.md. No new named character (Mali only changes weapon: bow, then mace). 60 fps.
    python engine/bhaag009.py preview   -> out/preview_bhaag009.jpg
    python engine/bhaag009.py           -> out/sample_bhaag009.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, clouds, thump, boom, GY, speed
import factory as fa
from bhaag001 import petals, shadow_of, bolt
from bhaag002 import rings
from bhaag003 import sparkle, city
from bhaag005 import quake
from bhaag006 import chakra, wgrad, cloudbank, flee, floater
from bhaag007 import garud, hari, rath, baan
from bhaag008 import hbaan, volley, ghoda
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Vishnu, Mali, Sumali, Malyavan from the design file; army and gods one-time
CASTF = fa.load()
RAK = [fa.auto("rakshas", k, CASTF, f"Yoddha {k}") for k in (61, 63, 67, 71, 73)]
DEV = [fa.auto("sainik", k, CASTF, f"Dev {k}") for k in (14, 18, 22)]
for sp in CASTF + RAK + DEV: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
_mali = next(s for s in CASTF if s["name"] == "Mali")
rig.CAST["malibow"] = fa.make(dict(_mali, weapon="bow")); rig.CAST["maligada"] = fa.make(dict(_mali, weapon="gada"))
ARMY = tuple(s["name"].lower().replace(" ", "") for s in RAK)
GODS = tuple(s["name"].lower().replace(" ", "") for s in DEV)

# ---------------- places, painted once
def p_ran9(c):
    """Battle plain in a hot noon: saffron sky, pale hills, cracked red earth."""
    r = random.Random(901); wgrad(c, [(0, (60, 90, 170)), (.45, (240, 170, 90)), (.7, (250, 210, 140)), (1, (120, 60, 40))], -240, H + 240)
    cloudbank(c, r, 8, 150, 550, (250, 220, 190), .5)
    mountains(c, r, 1180, 240, (150, 90, 70), (220, 160, 120))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1220, W + 240, H + 240), fill((150, 70, 46)))
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1240, 1900); c.drawLine(x, y, x + r.uniform(-90, 90), y + r.uniform(10, 40), line((110, 50, 36), 5, .7))
def p_kraunch(c):
    """A tall grey-violet peak (like Krauncha) in a pink morning sky, with bird flocks around it."""
    r = random.Random(911); wgrad(c, [(0, (90, 120, 200)), (.5, (240, 180, 200)), (1, (90, 70, 110))], -240, H + 240)
    shape(c, smooth([(-240, 1500), (-100, 900), (60, 520), (180, 300), (300, 520), (420, 700), (560, 1000), (700, 1500), (-240, H + 240)]), (110, 90, 140), 6)
    c.drawPath(poly([(140, 380), (180, 300), (230, 400)]), fill((240, 236, 250)))
    cloudbank(c, r, 12, 1250, 1450, (230, 200, 220), .8, 1.0, 1.6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1440, W + 240, H + 240), fill((96, 80, 110)))
def p_chattaan(c):
    """A rocky cliff on the left at stormy dusk, open sky on the right."""
    r = random.Random(921); wgrad(c, [(0, (30, 20, 50)), (.55, (150, 70, 90)), (.8, (240, 140, 80)), (1, (40, 30, 40))], -240, H + 240)
    cloudbank(c, r, 10, 100, 600, (60, 34, 70), .8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1420, W + 240, H + 240), fill((70, 44, 50)))
    shape(c, poly([(-240, 900), (120, 880), (300, 960), (380, 1420), (-240, 1420)]), (90, 60, 66), 6)
def p_aakash9(c):
    """Open blue sky, high clouds, a strip of land far below."""
    r = random.Random(931); wgrad(c, [(0, (30, 60, 140)), (.6, (120, 170, 230)), (1, (220, 230, 240))], -240, H + 240)
    cloudbank(c, r, 12, 200, 900, (240, 244, 255), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1400, W + 240, H + 240), fill((120, 90, 70)))
def p_surya(c):
    """Blazing sun-gold sky for the discus."""
    r = random.Random(941); wgrad(c, [(0, (200, 80, 30)), (.4, (255, 190, 80)), (1, (120, 40, 30))], -240, H + 240)
    glow(c, 540, 700, 900, (255, 250, 200), .8)
    for i in range(24): a = i * pi / 12; c.drawLine(540 + 260 * cos(a), 700 + 260 * sin(a), 540 + 1500 * cos(a), 700 + 1500 * sin(a), line((255, 240, 180), 18, .25))
def p_saanjh(c):
    """Battlefield at dark dusk: purple sky, black plain."""
    r = random.Random(951); wgrad(c, [(0, (20, 10, 40)), (.6, (90, 40, 90)), (.8, (220, 110, 70)), (1, (20, 16, 30))], -240, H + 240); stars(c, r, 50, 600)
    mountains(c, r, 1200, 200, (40, 26, 50), (80, 50, 80))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1240, W + 240, H + 240), fill((36, 24, 40)))
def p_devlok(c):
    """Heaven: soft white-blue sky, rows of clouds, golden light from above."""
    r = random.Random(961); wgrad(c, [(0, (150, 190, 255)), (.6, (240, 236, 255)), (1, (255, 220, 200))], -240, H + 240)
    glow(c, 540, 0, 900, (255, 240, 180), .7)
    for y in (600, 1100, 1550): cloudbank(c, r, 10, y, y + 200, (255, 255, 255), .85, 1.0, 1.6)
def p_tat(c):
    """Grey sea shore at evening, golden Lanka far away on the left."""
    r = random.Random(971); wgrad(c, [(0, (40, 46, 80)), (.55, (130, 110, 140)), (.72, (210, 150, 120)), (1, (40, 50, 70))], -240, H + 240)
    city(c, r, 200, 880, 170); glow(c, 200, 940, 260, (255, 190, 100), .35)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1040, W + 240, H + 240), fill((40, 60, 90)))
    for i in range(10): y = 1060 + i * 30; c.drawLine(-240, y, W + 240, y + 6, line((110, 140, 180), 4, .3))
    shape(c, poly([(-240, 1340), (W + 240, 1280), (W + 240, H + 240), (-240, H + 240)]), (150, 130, 110), 6)
def p_aandhi9(c):
    """Wind-swept plain: green-grey sky, bent grass."""
    r = random.Random(981); wgrad(c, [(0, (30, 60, 60)), (.55, (120, 160, 140)), (1, (60, 70, 50))], -240, H + 240)
    cloudbank(c, r, 12, 100, 700, (80, 110, 110), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((70, 90, 50)))
    for _ in range(80): x, y = r.uniform(-200, W + 200), r.uniform(1390, 1900); c.drawLine(x, y, x + 30, y - 40, line((110, 140, 70), 5, .8))
def p_megh(c):
    """Black storm clouds over a dark sea."""
    r = random.Random(991); wgrad(c, [(0, (8, 10, 24)), (.6, (40, 46, 80)), (1, (14, 20, 40))], -240, H + 240)
    cloudbank(c, r, 18, 0, 900, (22, 24, 44), .9)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((16, 26, 50)))
    for i in range(12): y = 1400 + i * 40; c.drawLine(-240, y, W + 240, y + 6, line((60, 80, 130), 4, .35))
def p_end9(c):
    """End: deep blue night with a gold rim."""
    r = random.Random(999); wgrad(c, [(0, (6, 8, 30)), (.6, (30, 30, 80)), (.8, (200, 140, 60)), (1, (14, 14, 30))], -240, H + 240)
    cloudbank(c, r, 12, 50, 800, (20, 24, 60), .85)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((14, 16, 30)))

# ---------------- things
def bird(c, x, y, k, T, rgb=(40, 30, 50), a=1.):
    f = 18 * sin(T * 16 + x * .01) * k
    c.drawPath(smooth([(x - 30 * k, y - f), (x, y - 4 * k), (x + 30 * k, y - f), (x, y + 8 * k)]), fill(rgb, a))
def mukut(c, x, y, k, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    shape(c, poly([(-40, 20), (-46, -20), (-24, 0), (0, -40), (24, 0), (46, -20), (40, 20)]), (240, 190, 50), 4); c.drawCircle(0, -6, 8, fill((220, 40, 90))); c.restore()
def wind(c, T, n=20, seed=7, a=.6, d=1):
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(300, 1700); L = r.uniform(200, 500); x = (r.uniform(0, 1600) + d * T * r.uniform(900, 1500)) % 1700 - 300
        c.drawLine(x, y, x - d * L, y + 20, line((240, 250, 250), r.uniform(3, 8), a))
def tumble(c, who, x, y, s, T, rot, d=1):
    c.save(); c.translate(x, y - 200 * s); c.rotate(rot); c.translate(-x, -(y - 200 * s))
    stand(c, who, "hit", x, T, s, d, y, weapon=False, shadow=False, mood="sad"); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.15, 1.2), (1.2, .8)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.08 - .06 * u, 540, 1000); bg(c, "ran9", p_ran9, -40 + 80 * u)
    gx, gy = 830, 760 + 18 * sin(T * 2); aura(c, gx, gy - 60, T, 400, (255, 220, 120)); garud(c, gx, gy, .6, T, -1, hari(T))
    x = 220 + 140 * u; j = 8 * sin(T * 12)
    for i in range(2): ghoda(c, x + 420 + i * 50, 1460 - i * 26, .6, T + i * .13, 1, ((40, 30, 36), (120, 60, 40))[i])
    rath(c, x, 1440 + j, .9, T, 1, flag=(40, 180, 160), rider=lambda c: stand(c, "malibow", "point", x - 20, T, .52, 1, 1440 + j - 180, weapon=True, shadow=False, a1u=110 + 6 * sin(T * 5), a1f=120))
    volley(c, T, t + .4, 16, 91, (x + 60, x + 140, 1000, 1100), (gx - 200, gx + 160, gy - 300, gy + 80), (1.4, 2.2))
    dust(c, x + 300, 1470, T, 12, 600, (200, 140, 110), 3)
    c.drawPaint(fill((255, 240, 220), .3 * max(0., 1 - abs(t - .15) / .1))); vig(c)
def s_kraunch(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 600, 900); bg(c, "kraunch", p_kraunch, 40 - 80 * u)
    r = random.Random(13)
    for i in range(18): bird(c, r.uniform(-100, 600) + 60 * sin(T * .7 + i), r.uniform(300, 900) + 30 * sin(T + i), r.uniform(.6, 1.2), T)
    gx, gy = 760, 980 + 16 * sin(T * 1.6); aura(c, gx, gy - 60, T, 380, (255, 230, 140)); garud(c, gx, gy, .58, T, -1, hari(T))
    r = random.Random(17)
    for i in range(12):
        ph = r.uniform(0, 1); w = (t * .9 + ph) % 1.; x0, y0 = r.uniform(-300, 100), r.uniform(500, 1400); x1, y1 = gx - 180 + r.uniform(-40, 40), gy - 140 + r.uniform(-120, 120)
        if w < .85: bird(c, x0 + (x1 - x0) * w, y0 + (y1 - y0) * w, 1.1, T * 1.5 + i, (250, 200, 60))
        else: burst(c, x1, y1, (w - .85) * 3, 70, (255, 230, 140))
    vig(c)
def s_shant(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .12 * u, 600, 860); bg(c, "kraunch", p_kraunch, -60 + 40 * u, 40)
    gx, gy = 620, 820 + 14 * sin(T * 1.3); aura(c, gx, gy - 80, T, 520 + 30 * sin(T * 2), (200, 230, 255))
    c.drawCircle(gx, gy - 80, 420, line((230, 240, 255), 7, .4 + .2 * sin(T * 3)))
    r = random.Random(23)
    for i in range(14):
        ang = r.uniform(pi * .6, pi * 1.4); ph = r.uniform(0, 1); w = (t * 1.3 + ph) % 1.
        x0, y0 = gx + 1100 * cos(ang), gy - 80 + 1100 * sin(ang); x1, y1 = gx + 420 * cos(ang), gy - 80 + 420 * sin(ang)
        if w < .8: baan(c, x0, y0, x1, y1, w / .8, .9)
        else: burst(c, x1, y1, (w - .8) * 2, 80, (220, 240, 255))
    garud(c, gx, gy, .8, T, -1, hari(T, "stand"), flap=2.5); sparkle(c, T, 10, 31, 200, 1000, 300, 1100); vig(c)
def s_mukut(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, 1.), (1.4, .9), (2.3, .9)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .06 * u, 480, 1000); bg(c, "ran9", p_ran9, 60 - 60 * u, 20)
    x = 340; tl = -90 * ss((t - 1.4) / .6); bowon = t < 2.3
    rath(c, x, 1440, 1.0, T, 1, flag=(40, 180, 160), tilt=tl, rider=lambda c: stand(c, "malibow" if bowon else "mali", "block" if t > .5 else "point", x - 20, T, .56, 1, 1440 - 190, weapon=bowon, shadow=False, mood="sad" if t > .5 else "n"))
    volley(c, T, t, 12, 41, (1100, 1300, 200, 500), (x - 100, x + 200, 900, 1300), (1.4, 2.), gold=True)
    q = ss((t - .5) / 1.)
    if q > 0: mukut(c, x - 10 + 420 * q, 880 - 360 * sin(pi * q * .8), 1.5, 540 * q)
    g = ss((t - 2.3) / .8)
    if g > 0:
        for k in (-1, 1): c.save(); c.translate(x + 120 + k * 120 * g, 1000 + 400 * g * g); c.rotate(k * 200 * g); c.drawPath(smooth([(0, -120), (30, -60), (0, 0)], False), line((150, 80, 40), 10)); c.restore()
        burst(c, x + 120, 1000, t - 2.3, 140, (255, 230, 140))
    if t > 3.0: dust(c, x + 300, 1470, T, 10, 500, (200, 140, 110), 5)
    vig(c)
def s_gada(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 960); bg(c, "chattaan", p_chattaan, 30 * u)
    gx, gy = 840, 620 + 14 * sin(T * 2); aura(c, gx, gy - 60, T, 340, (255, 220, 120)); garud(c, gx, gy, .52, T, -1, hari(T))
    q = ss((t - D * .4) / (D * .55))
    if q <= 0: stand(c, "maligada", "roar" if t > D * .2 else "guard", 200, T, .5, 1, 900, weapon=True)
    else:
        x = 200 + 380 * q; y = 1150 - 160 * sin(pi * q * .8)
        stand(c, "maligada", "leap", x, T, .5, 1, y, weapon=True, shadow=False)
        speed(c, T, 8, 37)
    if q <= 0: aura(c, 200, 700, T, 200 + 200 * ss((t - D * .2) / .4), (255, 90, 60))
    embers(c, T, 24, (255, 140, 60)); vig(c)
def s_maatha(c, t, D, tk, T):
    hit = .7; qx, qy = quake(t, 16 if t > hit else 0); qq = max(0., 1 - (t - hit) / 1.0) if t > hit else 0; c.translate(qx * qq, qy * qq)
    u = ss(t / D); cam(c, 1.1 - .06 * u, 560, 900); bg(c, "chattaan", p_chattaan, 120, -40)
    gx, gy = 720 + 40 * ss((t - hit) / .4), 1080 + 14 * sin(T * 2); garud(c, gx, gy, .7, T, -1, hari(T, ch=0.))
    stand(c, "maligada", "strike" if t > hit * .6 else "wind", 220 + 60 * ss(t / hit), T, .55, 1, 1280, weapon=True, shadow=False)
    hx, hy = gx - 250 * .7, gy - 190 * .7
    if t > hit: burst(c, hx, hy, t - hit, 260, (255, 250, 200)); rings(c, hx, hy, t - hit, (255, 230, 150), 3, 900, 900, 14)
    c.drawPaint(fill((255, 255, 240), .5 * max(0., 1 - abs(t - hit) / .1))); vig(c)
def s_door(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0, 540, 960); bg(c, "aakash9", p_aakash9, -60 + 120 * u, 20)
    k = .72 - .5 * u; garud(c, 560 + 420 * u, 760 - 360 * u + 14 * sin(T * 3), k, T, 1, hari(T, ch=0.), flap=9.)
    g = ss((t - D * .4) / .4)
    for i in range(4): stand(c, ARMY[i], "roar" if g > .5 and (i + int(t * 3)) % 2 else "hero" if g > .5 else "guard", 120 + i * 180, T + i, .42, 1, GY + 40 - (i % 2) * 20, weapon=True)
    if g > 0: embers(c, T, int(30 * g), (255, 120, 60))
    vig(c)
def s_chakra(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .1 * u, 560, 900); bg(c, "surya", p_surya, 0, 20 * sin(T))
    g = ss((t - .4) / (D * .5)); gx, gy = 700, 1080 + 12 * sin(T * 2)
    aura(c, gx, gy - 100, T, 460 + 200 * g, (255, 120, 60))
    garud(c, gx, gy, .82, T, -1, hari(T, ch=0.))
    cx, cy = gx - 250 * .82 * .5 - 60, gy - 640 * .82 * .5 - 200 - 120 * g
    rings(c, cx, cy, t, (255, 240, 170), 3, 600 + 400 * g, 500, 10)
    chakra(c, cx, cy, .8 + 1.0 * g, T * (1 + 3 * g)); vig(c)
def s_ant(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "saanjh", p_saanjh, 40 * u)
    hitt = D * .45; q = ss(t / hitt); mx = 320
    fade = 1 - ss((t - hitt) / .8)
    if fade > 0: shadow_of(c, lambda: stand(c, "maligada", "guard" if t < hitt * .6 else "duck", mx, T, .6, 1, GY + 20, weapon=True, shadow=False), a=.95 * fade, rim=(80, 255, 200))
    if t < hitt:
        x = 1300 - (1300 - mx) * q; y = 300 + (900 - 300) * q
        c.drawLine(x, y, x + 400, y - 260, line((255, 230, 140), 40, .25)); chakra(c, x, y, 1.1, T * 3)
    else:
        burst(c, mx, 900, t - hitt, 500, (255, 250, 220)); rings(c, mx, 900, t - hitt, (255, 240, 170), 3, 1200, 900, 18)
        sparkle(c, T, 14, 51, 100, 700, 500, 1200)
    c.drawPaint(fill((255, 255, 240), .7 * max(0., 1 - abs(t - hitt) / .15))); vig(c)
def s_jai(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 960); bg(c, "devlok", p_devlok, 0, -40 + 80 * u)
    for i, (who, x, y) in enumerate(zip(GODS, (220, 540, 860), (820, 700, 820))):
        g = ss((t - .3 - i * .25) / .4)
        floater(c, who, x, y, T + i, .44, 1 if x < 540 else -1, "roar" if g > .5 and (int(t * 2) + i) % 2 else "namaste")
    petals(c, T, 40, 913); sparkle(c, T, 10, 61, 100, 980, 300, 1200); vig(c)
def s_lanka(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .04 * u, 600 - 60 * u, 1000); bg(c, "tat", p_tat, 60 * u)
    from bhaag006 import walker
    walker(c, "malyavan", 620 - 200 * u, T, .56, -1, GY + 20, "sad", 4.)
    walker(c, "sumali", 860 - 200 * u, T + .4, .58, -1, GY + 40, "sad", 4.)
    for i in range(3): walker(c, ARMY[i], 1060 + i * 150 - 200 * u, T + i * .3, .4, -1, GY - 10 - (i % 2) * 20, "sad", 5.)
    r = random.Random(77)
    for i in range(8): x = (r.uniform(0, 1200) - T * 30) % 1300 - 100; c.drawLine(x, 1100 + i * 20, x + 80, 1102 + i * 20, line((200, 220, 240), 3, .4))
    vig(c)
def s_pankh(c, t, D, tk, T):
    qx, qy = quake(t, 6); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "aandhi9", p_aandhi9, -40 * u)
    g = ss((t - .3) / .6); gx = 340 - 500 * (1 - g); gy = 720 + 20 * sin(T * 3)
    aura(c, gx, gy - 60, T, 420, (255, 220, 120)); garud(c, gx, gy, .7, T, 1, hari(T, ch=0.), flap=10.)
    wind(c, T, 26, 19, .5 * g, 1)
    for i in range(4):
        k = ss((t - .7 - i * .2) / 1.2); x = 460 + i * 160 + 220 * k; y = GY + 20 - (i % 2) * 20 - 300 * sin(pi * min(1., k))
        tumble(c, ARMY[i], x, y, .42, T + i, 300 * k, -1)
    dust(c, 700, GY + 40, T, 14, 900, (170, 170, 130), 21); vig(c)
def s_megh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "megh", p_megh, 40 - 80 * u)
    for i in range(2): bolt(c, T, int(t * 6) + i * 3, 300 + 500 * i, -100, 700, .8 * max(0., sin(t * 7 + i * 2)))
    gx, gy = 820, 560 + 16 * sin(T * 2); aura(c, gx, gy - 60, T, 500, (200, 220, 255)); glow(c, gx, gy, 500, (220, 230, 255), .5)
    garud(c, gx, gy, .58, T, -1, hari(T, ch=0.))
    volley(c, T, t, 12, 81, (gx - 200, gx - 120, gy - 200, gy - 100), (-200, 700, 1200, 1500), (1.6, 2.4), gold=True)
    for i in range(4): flee(c, ARMY[i + 1], 620 - i * 160 - 260 * u, T + i * .25, .4, -1, GY + 20 - (i % 2) * 30)
    r = random.Random(5)
    for i in range(4):
        q = ss((t - .6 - i * .5) / 1.); x0 = 600 - i * 150
        if 0 < q < 1: c.save(); c.translate(x0 - 200 * q, 1200 - 500 * sin(pi * q) + 200 * q); c.rotate(-600 * q); c.drawLine(-60, 0, 60, 0, line((180, 180, 190), 10)); c.restore()
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "end9", p_end9, 0, 30 - 60 * u)
    for i in range(2): bolt(c, T, int(t * 5) + i * 7, 200 + 680 * i, -100, 600, .7 * max(0., sin(t * 6 + i * 2)))
    garud(c, 700 - 60 * u, 560 + 20 * sin(T * 2), .72, T, -1, hari(T))
    shadow_of(c, lambda: stand(c, "malyavan", "point" if (t % 2) > 1 else "guard", 260, T, .62, 1, GY + 30, weapon=True, shadow=False), a=.95, rim=(255, 120, 200))
    embers(c, T, 30, (255, 140, 60)); vig(c); c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "सुमाली के भागते ही, माली धनुष ताने नारायण पर टूट पड़ा!", "Sumali ke bhaagte hi, *Mali* dhanush taane *Narayan* par toot pada!", pad=.3),
 L("kraunch", "N", N, "उसके सोने से सजे बाण हरि को ऐसे लगे, जैसे क्रौंच पर्वत में पंछी समा जाएँ।", "Uske *sone* se saje baan Hari ko aise lage, jaise *Kraunch parvat* mein panchhi samaa jaayein.", pad=.3),
 L("shant", "N", N, "पर विष्णु जी ऐसे शांत रहे, जैसे इंद्रियों को जीतने वाला संकट में शांत रहता है।", "Par Vishnu ji aise *shaant* rahe, jaise *indriyon* ko jeetne wala sankat mein shaant rehta hai.", pad=.3),
 L("mukut", "N", N, "फिर हरि के बाणों ने माली का मुकुट, ध्वज, धनुष और घोड़े, सब गिरा दिए!", "Phir Hari ke baanon ne Mali ka *mukut*, dhwaj, *dhanush* aur ghode, sab gira diye!", pad=.3),
 L("gada", "N", N, "रथ के बिना माली ने गदा उठाई, और पर्वत से कूदते शेर की तरह गरुड़ पर झपटा!", "Rath ke bina Mali ne *gada* uthaai, aur parvat se kudte *sher* ki tarah Garud par jhapta!", pad=.2),
 L("maatha", "N", N, "और गदा गरुड़ के माथे पर दे मारी!", "Aur gada *Garud* ke *maathe* par de maari!", pad=.4),
 L("door", "N", N, "दर्द से व्याकुल गरुड़, नारायण को रणभूमि से दूर ले चले, और राक्षस जीत की गर्जना करने लगे!", "Dard se vyakul Garud, Narayan ko ranbhoomi se *door* le chale, aur rakshas *jeet* ki garjana karne lage!", pad=.3),
 L("chakra", "N", N, "यह सुनकर हरि क्रोधित हुए, और सूरज जैसा चमकता अपना चक्र छोड़ दिया!", "Yeh sunkar Hari *krodhit* hue, aur suraj jaisa chamakta apna *chakra* chhod diya!", pad=.2),
 L("ant", "N", N, "काल के पहिये जैसा वह चक्र माली पर गिरा, और माली का अंत हो गया।", "*Kaal* ke pahiye jaisa woh chakra Mali par gira, aur Mali ka *ant* ho gaya.", pad=.4),
 L("jai", "N", N, "देवता हर्ष से गरज उठे, जय हो प्रभु!", "Devta harsh se garaj uthe, \"*Jai ho Prabhu!*\"", pad=.3),
 L("lanka", "N", N, "माली को गिरा देख, सुमाली और माल्यवान दुख में डूबे, और सेना लेकर लंका लौट गए।", "Mali ko gira dekh, Sumali aur *Malyavan* dukh mein doobe, aur sena lekar *Lanka* laut gaye.", pad=.3),
 L("pankh", "N", N, "तब गरुड़ सँभल कर लौट आए, और पंखों की आँधी से राक्षसों को तितर-बितर कर दिया!", "Tab Garud sambhal kar laut aaye, aur *pankhon* ki *aandhi* se rakshason ko titar-bitar kar diya!", pad=.3),
 L("megh", "N", N, "चमकते मेघ जैसे नारायण के बाण बिजली बन कर बरसे, और राक्षस हथियार फेंक कर, हवा में उड़ते काले बादलों जैसे भागे।", "Chamakte megh jaise Narayan ke baan *bijli* ban kar barse, aur rakshas hathiyaar phenk kar, *kaale baadalon* jaise bhaage.", pad=.5),
 L("end", "N", N, "अगले भाग में: माल्यवान का नारायण से युद्ध, और राक्षस पाताल की ओर!", "Agle bhaag mein: *Malyavan* ka Narayan se yuddh, aur rakshas *Patal* ki or!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, kraunch=2, shant=1, mukut=3, gada=3, maatha=3, door=2, chakra=3, ant=3, jai=1, lanka=0, pankh=3, megh=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((62, .3), (93, .2), (124, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .35 * q + f))
    sc = [247, 277, 330, 370, 415, 494, 554]; r = random.Random(19)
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
        if n == "hook":
            au.add(f, s + .05, boom(1.2), .7)
            for i in range(8): wh(s + .4 + i * .35, .2, .25)
        if n == "kraunch":
            for i in range(6): wh(s + .3 + i * D / 7, .15, .3)
        if n == "shant":
            for i in range(5): au.add(f, s + .3 + i * D / 6, au.bell(1320, .6), .15)
        if n == "mukut":
            for k in (.5, 1.4, 2.3): au.add(f, s + k, boom(.8), .5)
        if n == "gada": wh(s + D * .4, .4, D * .5)
        if n == "maatha": au.add(f, s + .7, boom(1.6), 1.0)
        if n == "door":
            for i in range(int(D / .4)): wh(s + i * .4, .15, .3)
        if n == "chakra": au.add(f, s + .4, au.sweep(300, 1200, 1.2, 3), .3)
        if n == "ant": wh(s, .4, D * .4); au.add(f, s + D * .45, boom(1.6), .9)
        if n == "jai":
            for i in range(4): au.add(f, s + .3 + i * D / 5, au.bell(990, .8), .2)
        if n == "pankh":
            for i in range(int(D / .3)): wh(s + i * .3, .3, .35)
        if n == "megh": au.add(f, s + .4, boom(1.2), .6); au.add(f, s + 1.8, boom(1.0), .5)
        if n == "end": au.add(f, s + .2, boom(1.2), .5); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag009", LINES, SH, ("RAMAYAN  |  BHAAG 9", "MALI AUR CHAKRA"), mus, fx)
