"""Ramayan bhaag 8 (Uttar kaand, sarg 7, first half): the rakshasas surround Vishnu on Garud and rain weapons; Hari
stands firm like Mount Anjana, shoots, blows the conch Panchajanya; the army breaks and flees toward Lanka; Sumali
covers him with arrows like fog over the sun and charges, but Vishnu's arrow brings down his charioteer and the
runaway horses carry Sumali off the field. Script: scripts/008.md. No new named character. 60 fps.
    python engine/bhaag008.py preview   -> out/preview_bhaag008.jpg
    python engine/bhaag008.py           -> out/sample_bhaag008.mp4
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
from bhaag006 import chakra, wgrad, cloudbank, walker, flee
from bhaag007 import garud, hari, rath, baan
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Vishnu, Sumali, Mali from the design file; army and charioteer one-time
CASTF = fa.load()
RAK = [fa.auto("rakshas", k, CASTF, f"Yoddha {k}") for k in (41, 43, 47, 49, 53)]
SAR = fa.auto("rakshas", 57, CASTF, "Saarthi")
for sp in CASTF + RAK + [SAR]: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
ARMY = tuple(s["name"].lower().replace(" ", "") for s in RAK)

# ---------------- places, painted once
def p_narayangiri(c):
    """Storm round the Narayana peak: indigo sky, a black-blue mountain (Anjana-like) under rain clouds."""
    r = random.Random(801); wgrad(c, [(0, (10, 12, 40)), (.5, (40, 50, 110)), (.75, (110, 80, 140)), (1, (30, 24, 50))], -240, H + 240)
    cloudbank(c, r, 14, 0, 500, (24, 26, 60), .85)
    shape(c, smooth([(-240, 1500), (-60, 1100), (200, 900), (420, 980), (620, 820), (860, 1000), (1100, 940), (1320, 1500), (1320, H + 240), (-240, H + 240)]), (24, 28, 56), 6)
    cloudbank(c, r, 16, 1350, 1500, (60, 60, 100), .9, 1.0, 1.8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1460, W + 240, H + 240), fill((36, 34, 66)))
def p_maidan(c):
    """The battle plain at dusk: teal-green sky with a red band, a rocky plain."""
    r = random.Random(811); wgrad(c, [(0, (16, 40, 50)), (.5, (50, 110, 110)), (.72, (230, 110, 70)), (1, (60, 40, 40))], -240, H + 240)
    cloudbank(c, r, 10, 200, 700, (40, 70, 80), .6)
    mountains(c, r, 1180, 260, (40, 50, 60), (90, 110, 110))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1200, W + 240, H + 240), fill((96, 70, 56)))
    for _ in range(40): x, y = r.uniform(-200, W + 200), r.uniform(1220, 1900); c.drawCircle(x, y, r.uniform(6, 18), fill((70, 50, 44), .7))
def p_shankh(c):
    """Pure light: a white-gold sky with rays from the centre for the conch."""
    r = random.Random(821); wgrad(c, [(0, (120, 150, 230)), (.45, (250, 240, 220)), (1, (250, 200, 120))], -240, H + 240)
    glow(c, 540, 780, 900, (255, 255, 240), .9)
    for i in range(32): a = i * pi / 16; c.drawLine(540 + 200 * cos(a), 780 + 200 * sin(a), 540 + 1400 * cos(a), 780 + 1400 * sin(a), line((255, 230, 150), 14, .3))
    cloudbank(c, r, 12, 1300, 1500, (255, 250, 240), .9, 1.0, 1.7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1480, W + 240, H + 240), fill((240, 220, 190)))
def p_samudra(c):
    """Toward Lanka: night sea, Lanka small and gold far on the left, a cliff on the right."""
    r = random.Random(831); wgrad(c, [(0, (14, 10, 40)), (.55, (70, 40, 100)), (.72, (220, 120, 90)), (1, (20, 30, 60))], -240, H + 240); stars(c, r, 80, 700)
    city(c, r, 160, 900, 160); glow(c, 160, 960, 260, (255, 180, 90), .4)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1060, W + 240, H + 240), fill((24, 40, 80)))
    for i in range(14): y = 1080 + i * 50; c.drawLine(-240, y, W + 240, y + 8, line((90, 120, 180), 4, .35))
    shape(c, poly([(-240, 1360), (W + 240, 1300), (W + 240, H + 240), (-240, H + 240)]), (70, 50, 70), 6)
def p_dhundh(c):
    """Grey fog plain: the sun half hidden in mist."""
    r = random.Random(841); wgrad(c, [(0, (70, 70, 90)), (.5, (150, 150, 160)), (1, (90, 80, 90))], -240, H + 240)
    glow(c, 780, 600, 420, (255, 230, 160), .6); c.drawCircle(780, 600, 120, fill((255, 236, 190), .8))
    cloudbank(c, r, 14, 1150, 1400, (120, 120, 130), .9, 1.0, 1.8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((80, 74, 84)))
def p_raah(c):
    """A long road into the distance at red evening, for the runaway horses."""
    r = random.Random(851); wgrad(c, [(0, (40, 16, 40)), (.5, (180, 70, 60)), (.7, (250, 170, 100)), (1, (70, 40, 40))], -240, H + 240)
    glow(c, 300, 980, 360, (255, 220, 150), .6)
    mountains(c, r, 1100, 200, (90, 40, 60), (150, 80, 80))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1080, W + 240, H + 240), fill((110, 64, 54)))
    c.drawPath(poly([(240, 1080), (360, 1080), (W + 240, H + 240), (-240, H + 240)]), fill((160, 110, 80)))
def p_end8(c):
    """End: black-green storm with a red rim."""
    r = random.Random(861); wgrad(c, [(0, (6, 14, 18)), (.6, (30, 60, 60)), (.8, (200, 80, 60)), (1, (20, 20, 30))], -240, H + 240)
    cloudbank(c, r, 14, 50, 800, (20, 36, 40), .85)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((18, 24, 30)))

# ---------------- things
def shankh(c, x, y, k, T, a=1.):
    """The conch Panchajanya: a white spiral shell lying sideways, pointed spire left, pink mouth below, gold bands."""
    c.save(); c.translate(x, y); c.rotate(-18 + 4 * sin(T * 2)); c.scale(k, k); glow(c, 0, 0, 300, (255, 250, 220), .7 * a)
    shape(c, poly([(-250, -4), (-170, -46), (-150, 30)]), (246, 240, 226), 5)
    shape(c, poly([(150, -10), (260, 34), (140, 60)]), (246, 240, 226), 5)
    shape(c, smooth([(-180, -30), (-110, -80), (-10, -110), (90, -90), (170, -30), (180, 30), (110, 80), (0, 96), (-110, 70), (-180, 30)]), (252, 248, 238), 6)
    for i in range(4): x0 = -220 + i * 45; c.drawPath(smooth([(x0 + 10, -36 + i * 4), (x0 + 30, 0), (x0 + 14, 34 - i * 4)], False), line((200, 170, 140), 6, .9))
    for i in range(4): c.drawCircle(-60 + i * 55, -100 + abs(i - 1.5) * 10, 14, fill((240, 230, 210))); c.drawCircle(-60 + i * 55, -100 + abs(i - 1.5) * 10, 14, line(INK, 4, .6))
    c.drawPath(smooth([(-60, 60), (40, 40), (150, 36), (120, 76), (20, 92), (-60, 82)]), fill((250, 160, 150)))
    c.drawPath(smooth([(-60, 60), (40, 40), (150, 36)], False), line((255, 255, 255), 8))
    c.drawLine(-120, -70, -120, 70, line((240, 190, 60), 12, a)); c.drawLine(110, -80, 120, 70, line((240, 190, 60), 12, a))
    c.restore()
def ghoda(c, x, y, k, T, d=1, rgb=(40, 26, 30)):
    """A galloping dark horse, side view (head toward d); (x, y) = ground under its middle."""
    g = T * 14; c.save(); c.translate(x, y); c.scale(k * d, k); mane = (200, 60, 50)
    def leg(hx, ph, back):
        a = 28 * sin(g + ph); c.save(); c.translate(hx, -170); c.rotate(a); c.drawLine(0, 0, 0, 90, line(mix(rgb, INK, .35 * back), 24))
        c.translate(0, 90); c.rotate(-a * .8 + (20 if hx < 0 else -20) * max(0., sin(g + ph))); c.drawLine(0, 0, 0, 80, line(mix(rgb, INK, .35 * back), 16)); c.drawCircle(0, 84, 11, fill((30, 20, 20))); c.restore()
    leg(-110, 1.6, 1); leg(90, 4.7, 1)
    c.drawPath(smooth([(-150, -230), (-210, -200 + 20 * sin(g)), (-240, -130), (-200, -150), (-170, -200)]), fill(mane))
    shape(c, smooth([(-160, -230), (-60, -260), (80, -255), (160, -230), (150, -170), (40, -150), (-100, -150), (-165, -175)]), rgb, 6)
    shape(c, smooth([(110, -240), (150, -320), (200, -370), (230, -350), (190, -280), (175, -200)]), rgb, 5)
    shape(c, smooth([(190, -380), (260, -340), (290, -300), (270, -285), (220, -310), (180, -340)]), rgb, 5)
    c.drawPath(poly([(195, -380), (205, -410), (215, -372)]), fill(rgb))
    c.drawPath(smooth([(195, -375), (160, -330), (130, -270), (115, -235)], False), line(mane, 16))
    c.drawLine(230, -320, 150, -240, line((240, 190, 60), 5))
    leg(-90, 0, 0); leg(110, 3.1, 0)
    c.restore()
def mist(c, T, a=1., y0=600, y1=1500, seed=5):
    r = random.Random(seed)
    for i in range(14):
        x = (r.uniform(-300, 1400) + T * r.uniform(20, 60)) % 1700 - 300; y = r.uniform(y0, y1); c.drawCircle(x, y, r.uniform(160, 300), fill((210, 210, 220), .35 * a, 40))
def volley(c, T, t, n, seed, src, dst, sp=(1.3, 2.), a=.9, gold=False):
    """n arrows streaming from a box src (x0,x1,y0,y1) to a box dst; gold arrows are Hari's."""
    r = random.Random(seed)
    for i in range(n):
        x0, y0 = r.uniform(src[0], src[1]), r.uniform(src[2], src[3]); x1, y1 = r.uniform(dst[0], dst[1]), r.uniform(dst[2], dst[3])
        ph = r.uniform(0, 1); v = r.uniform(*sp); w = (t * v + ph) % 1.0
        if t * v + ph > 1 or ph > .5:
            if gold: hbaan(c, x0, y0, x1, y1, w, a)
            else: baan(c, x0, y0, x1, y1, w * .85, a)
def hbaan(c, x0, y0, x1, y1, u, a=1.):
    """Hari's golden arrow: a bright streak."""
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; q = math.atan2(y1 - y0, x1 - x0); dx, dy = cos(q), sin(q)
    c.drawLine(x - dx * 260, y - dy * 260, x, y, line((255, 230, 120), 16, .3 * a)); c.drawLine(x - dx * 120, y - dy * 120, x, y, line((255, 250, 200), 6, a))
    c.drawPath(poly([(x + dx * 28, y + dy * 28), (x - dy * 12, y + dx * 12), (x + dy * 12, y - dx * 12)]), fill((255, 210, 60), a))
def sky_army(c, T, n=4, y=560, s=.3, x0=60, gap=250, a=1., seed=0):
    for i in range(n):
        x = x0 + i * gap + 40 * sin(T * 1.2 + i); yy = y + 60 * sin(T * 1.6 + i * 1.3) + (i % 2) * 90
        shadow_of(c, lambda i=i, x=x, yy=yy: stand(c, ARMY[(i + seed) % 5], "leap" if i % 2 else "strike", x, T + i, s, 1, yy, weapon=True, shadow=False), rgb=(30, 14, 40), rim=(255, 90, 80), a=a)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, 1.2), (1.4, .8)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.06 - .06 * u, 540, 960); bg(c, "giri", p_narayangiri, 30 * sin(T * .6))
    for i in range(2): bolt(c, T, int(t * 7) + i * 5, 140 + 800 * i, -100, 800, .8 * max(0., sin(t * 8 + i * 2)))
    gx, gy = 600, 980 + 20 * sin(T * 2); aura(c, gx, gy - 60, T, 440, (255, 220, 120))
    garud(c, gx, gy, .82, T, -1, hari(T))
    volley(c, T, t + .6, 18, 21, (-200, 80, 400, 1500), (gx - 220, gx + 220, gy - 260, gy + 140))
    volley(c, T, t + .6, 14, 22, (1000, 1280, 300, 1500), (gx - 220, gx + 220, gy - 260, gy + 140))
    for i, (x, d) in enumerate(((150, 1), (940, -1))): stand(c, ARMY[i], "point", x, T + i, .4, d, GY + 40, weapon=True, a1u=150 + 6 * sin(T * 4 + i), a1f=160)
    c.drawPaint(fill((255, 240, 220), .3 * max(0., 1 - abs(t - .3) / .1))); vig(c)
def s_atal(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .14 * u, 560, 900); bg(c, "giri", p_narayangiri, -60 + 60 * u)
    gx, gy = 600, 760 + 16 * sin(T * 1.5); aura(c, gx, gy - 60, T, 560 + 40 * sin(T * 3), (255, 230, 140))
    c.drawCircle(gx, gy - 60, 430, line((255, 240, 170), 8, .45 + .2 * sin(T * 5)))
    r = random.Random(31)
    for i in range(16):
        ang = r.uniform(0, 2 * pi); ph = r.uniform(0, 1); w = (t * 1.6 + ph) % 1.
        x0, y0 = gx + 1100 * cos(ang), gy - 60 + 1100 * sin(ang); x1, y1 = gx + 430 * cos(ang), gy - 60 + 430 * sin(ang)
        if w < .8: baan(c, x0, y0, x1, y1, w / .8, .9)
        else: burst(c, x1, y1, (w - .8) * 2, 90, (255, 240, 170))
    garud(c, gx, gy, .82, T, -1, hari(T), flap=3.); sparkle(c, T, 10, 81, 200, 1000, 300, 1100); vig(c)
def s_tiddi(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 980); bg(c, "giri", p_narayangiri, 40, -30 * u)
    gx, gy = 760, 640; glow(c, gx, gy, 520, (255, 220, 120), .9); aura(c, gx, gy, T, 360, (255, 240, 170))
    garud(c, gx + 40, gy + 80, .62, T, -1, hari(T))
    r = random.Random(41)
    for i in range(90):
        a0 = r.uniform(0, 1); sp = r.uniform(.25, .45); w = (a0 + t * sp) % 1.; x0, y0 = r.uniform(-300, 500), r.uniform(800, 2000)
        x = x0 + (gx - 380 - x0) * w + 30 * sin(T * 9 + i); y = y0 + (gy + 100 - y0) * w + 20 * cos(T * 11 + i); f = 14 * sin(T * 30 + i)
        c.drawPath(smooth([(x - 26, y - f), (x, y - 6), (x + 26, y - f), (x, y + 8)]), fill((20, 10, 24), .85))
    sky_army(c, T, 3, 1080, .32, 120 + 60 * u, 220); vig(c)
def s_sena(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .04 * u, 480 + 100 * u, 1000); bg(c, "maidan", p_maidan, 60 - 120 * u)
    sky_army(c, T, 4, 840 - 40 * u, .3, 60 + 120 * u, 250, seed=2)
    for i, (x0, fl) in enumerate(((-60, (255, 190, 50)), (480, (60, 200, 160)))):
        x = x0 + 280 * u + 30 * i
        rath(c, x, 1320 - i * 40, .86, T + i, 1, flag=fl, rider=lambda c, x=x, i=i: stand(c, ARMY[i + 2], "guard", x - 20, T + i, .4, 1, 1320 - i * 40 - 165, weapon=True, shadow=False))
    for i in range(5): walker(c, ARMY[i], 60 + i * 200 + 260 * u, T + i * .3, .44, 1, GY + 40 - (i % 2) * 20, "n", 7.)
    dust(c, 400 + 260 * u, GY + 50, T, 12, 700, (180, 130, 110), 3); vig(c)
def s_dhanush(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .8)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.06 + .06 * u, 520, 960); bg(c, "maidan", p_maidan, -80 * u)
    gx, gy = 330, 700 + 16 * sin(T * 2); aura(c, gx, gy - 60, T, 460, (255, 220, 120))
    g = ss((t - .3) / .5)
    c.drawPath(smooth([(gx + 210, gy - 420), (gx + 290, gy - 200), (gx + 210, gy + 20)], False), line((255, 200, 60), 12, .9))
    c.drawLine(gx + 210, gy - 420, gx + 210 - 40 * (1 - g), gy - 200, line((255, 250, 220), 3)); c.drawLine(gx + 210 - 40 * (1 - g), gy - 200, gx + 210, gy + 20, line((255, 250, 220), 3))
    garud(c, gx, gy, .78, T, 1, hari(T, ch=.0))
    if g > .5: volley(c, T, t, 16, 51, (gx + 240, gx + 300, gy - 260, gy - 140), (900, 1400, 900, 1600), (1.4, 2.2), gold=True)
    for i in range(3): stand(c, ARMY[i], "hit" if (g > .5 and (t * 2 + i) % 1.6 < .5) else "guard", 700 + i * 140, T + i, .42, -1, GY + 20 - i * 20, weapon=True, mood="sad")
    vig(c)
def s_shankh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.08 - .06 * u, 540, 900); bg(c, "shankh", p_shankh, 0, 30 * sin(T))
    g = ss((t - D * .4) / .4)
    if g > 0: rings(c, 360, 640, t, (255, 220, 120), 4, 1100, 800, 22)
    garud(c, 640, 900 + 16 * sin(T * 2), .9, T, -1, hari(T, ch=1 - g))
    shankh(c, 330 + 30 * (1 - g), 640 - 40 * g, .9 + .3 * g, T); petals(c, T, 26, 211); vig(c)
def s_goonj(c, t, D, tk, T):
    qx, qy = quake(t, 12 if t > .2 else 0); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "maidan", p_maidan, 20 * sin(T * 3))
    rings(c, 900, 520, t, (255, 230, 150), 4, 1400, 900, 26)
    shankh(c, 900, 520, .55, T)
    for i, (x, fl) in enumerate(((60, (255, 190, 50)), (520, (60, 200, 160)))): rath(c, x, 1360, .72, T + i, 1, flag=fl, tilt=-30 + 14 * sin(T * 9 + i))
    for i in range(4): stand(c, ARMY[i], "stagger" if (i + int(t * 3)) % 2 else "duck", 150 + i * 230, T + i, .44, 1, GY + 30 - (i % 2) * 24, weapon=False, mood="sad")
    dust(c, 540, GY + 50, T, 16, 900, (200, 160, 130), 7); vig(c)
def s_toot(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.6, 1.), (1.6, .8)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .05 * u, 540, 1000); bg(c, "maidan", p_maidan, -50 * u)
    r = random.Random(61)
    for i in range(12):
        x = r.uniform(0, 1080); ph = r.uniform(0, 1); w = (t * 1.4 + ph) % 1.
        if w < .6: hbaan(c, x - 300, -200, x, 1400, w / .6)
        else: c.drawLine(x, 1400, x - 40, 1330, line((255, 220, 100), 8)); burst(c, x, 1400, (w - .6) * 1.6, 120, (255, 230, 150))
    for i, (x, fl) in enumerate(((180, (255, 190, 50)), (700, (60, 200, 160)))): rath(c, x, 1420, .7, T + i, 1, flag=fl, tilt=-90 * ss((t - .5 - i * .4) / .6))
    for i in range(5):
        q = ss((t - .4 - i * .2) / 1.2)
        if q > 0: c.save(); c.translate(200 + i * 170 + 200 * q, 1250 - 400 * q); c.rotate(-540 * q + i * 50); c.drawLine(-70, 0, 70, 0, line((180, 180, 190), 12, 1 - q * .5)); c.restore()
    vig(c)
def s_bhaag(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .04 * u, 560 - 60 * u, 1000); bg(c, "samudra", p_samudra, 60 * u)
    glow(c, 1080, 700, 600, (255, 220, 130), .7); garud(c, 790 - 40 * u, 740 + 20 * sin(T * 2), .62, T, -1, hari(T))
    for i in range(5): flee(c, ARMY[i], 860 - i * 170 - 220 * u, T + i * .25, .42 + .03 * (i % 2), -1, GY + 10 - (i % 3) * 30)
    dust(c, 500 - 200 * u, GY + 20, T, 10, 800, (160, 120, 120), 9); vig(c)
def s_kohra(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .06 * u, 520, 1000); bg(c, "dhundh", p_dhundh, -40 * u)
    g = ss((t - .4) / (D * .7))
    garud(c, 800, 620 + 16 * sin(T * 2), .55, T, -1, hari(T)); mist(c, T, g, 300, 1000)
    rath(c, 280, 1400, .95, T, 1, flag=(230, 60, 60), rider=lambda c: stand(c, "sumali", "point", 260, T, .5, 1, 1400 - 180, weapon=True, shadow=False, a1u=150 + 5 * sin(T * 5), a1f=160))
    stand(c, "saarthi", "stand", 420, T, .4, 1, 1400 - 175, weapon=False, shadow=False)
    volley(c, T, t, 22, 71, (360, 460, 900, 1000), (600, 1000, 450, 800), (1.6, 2.4))
    vig(c)
def s_garjan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .45, 1.)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.06 + .08 * u, 500 + 40 * u, 1000); bg(c, "dhundh", p_dhundh, 40 - 80 * u)
    g = ss((t - D * .4) / .4); aura(c, 470, 1100, T, 360 + 260 * g, (255, 90, 60))
    for i in range(3): stand(c, ARMY[i + 1], "roar" if g > .5 else "guard", 820 + i * 130, T + i, .4, -1, GY + 20 - i * 18, weapon=True, a1u=60 + 90 * g, a1f=110 + 50 * g)
    x = 380 + 120 * u; rath(c, x, 1420, 1.05, T, 1, flag=(230, 60, 60), rider=lambda c: stand(c, "sumali", "roar" if g > .5 else "guard", x - 20, T, .56, 1, 1420 - 200, weapon=True, shadow=False))
    stand(c, "saarthi", "stand", x + 150, T, .44, 1, 1420 - 190, weapon=False, shadow=False)
    embers(c, T, 20 + int(40 * g), (255, 120, 60)); vig(c)
def s_saarthi(c, t, D, tk, T):
    sx, sy = punchcam(t, [(1.0, 1.1)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .03 * u, 520, 1040); bg(c, "dhundh", p_dhundh, -20)
    x = 220; w = ss(t / 1.0)
    for i in range(2): ghoda(c, x + 520 + i * 60, 1480 - i * 30, .74, T + i * .13, 1, ((236, 230, 218), (160, 96, 54))[i])
    rath(c, x, 1440, 1.0, T, 1, flag=(230, 60, 60), tilt=8 * sin(T * 8), rider=lambda c: stand(c, "sumali", "block" if t > 1 else "guard", x - 20, T, .54, 1, 1440 - 190, weapon=True, shadow=False, head=-10))
    q = ss((t - 1.0) / .7)
    if q < 1: c.saveLayerAlpha(None, int(255 * (1 - q))); stand(c, "saarthi", "hit" if q > 0 else "stand", x + 150 + 160 * q, T, .42, 1, 1440 - 180 + 260 * q, weapon=False, shadow=False, mood="sad"); c.restore()
    if t < 1.0: hbaan(c, 1300, 300, x + 160, 1180, w)
    if t > .9: burst(c, x + 160, 1180, t - .9, 200, (255, 240, 170))
    vig(c)
def s_ghode(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "raah", p_raah, 40 * u)
    k = .9 - .55 * u; x = 720 - 400 * u; y = 1420 - 300 * u; j = 10 * sin(T * 14) * k
    dust(c, x + 200 * k, y, T, 14, 500 * k, (200, 150, 120), 11)
    for i in range(2): ghoda(c, x - 520 * k - i * 60 * k, y + 30 * k - i * 30 * k, .74 * k, T + i * .13, -1, ((236, 230, 218), (160, 96, 54))[i])
    rath(c, x, y + j, k, T, -1, flag=(230, 60, 60), tilt=10 * sin(T * 7), rider=lambda c: stand(c, "sumali", "block", x + 20 * k, T, .54 * k, -1, y + j - 190 * k, weapon=True, shadow=False, a1u=150 + 20 * sin(T * 6), a1f=170))
    g = ss((t - D * .5) / .5)
    if g > 0: glow(c, 860, 520, 380 * g, (180, 200, 255), .5 * g); sparkle(c, T, 8, 91, 700, 1000, 380, 680)
    speed(c, T, 10, 93); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "end8", p_end8, 0, 30 - 60 * u)
    for i in range(2): bolt(c, T, int(t * 5) + i * 7, 200 + 680 * i, -100, 600, .7 * max(0., sin(t * 6 + i * 2)))
    garud(c, 660 - 60 * u, 560 + 20 * sin(T * 2), .82, T, -1, hari(T))
    shadow_of(c, lambda: stand(c, "mali", "strike" if (t % 2) > 1 else "wind", 240, T, .62, 1, GY + 30, weapon=True, shadow=False), a=.95, rim=(80, 255, 200))
    embers(c, T, 30, (255, 140, 60)); vig(c); c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "हज़ारों राक्षसों ने नारायण को चारों ओर से घेर लिया, और हथियारों की बरसात कर दी!", "Hazaaron rakshason ne *Narayan* ko chaaron or se gher liya, aur hathiyaaron ki *barsaat* kar di!", pad=.3),
 L("atal", "N", N, "पर हरि ऐसे अटल रहे, जैसे तूफ़ान में अंजन पर्वत!", "Par Hari aise *atal* rahe, jaise toofan mein *Anjan parvat!*", pad=.3),
 L("tiddi", "N", N, "राक्षस उन पर ऐसे टूट पड़े, जैसे खेत पर टिड्डियाँ, जैसे आग पर पतंगे!", "Rakshas un par aise toot pade, jaise khet par *tiddiyaan*, jaise aag par *patange!*", pad=.3),
 L("sena", "N", N, "रथ, हाथी, घुड़सवार, और आकाश में उड़ते पैदल योद्धा, सब एक साथ आगे बढ़े।", "Rath, haathi, ghudsavaar, aur *aakash* mein udte paidal yoddha, sab *ek saath* aage badhe.", pad=.3),
 L("dhanush", "N", N, "तब हरि ने धनुष खींचा, और बाणों की झड़ी लगा दी!", "Tab Hari ne *dhanush* kheencha, aur baanon ki *jhadi* laga di!", pad=.3),
 L("shankh", "N", N, "फिर विष्णु जी ने बजाया अपना महान शंख, पाञ्चजन्य!", "Phir Vishnu ji ne bajaya apna mahaan shankh, *Panchjanya!*", pad=.3),
 L("goonj", "N", N, "उसकी गूँज से तीनों लोक काँप उठे, राक्षसों के घोड़े, हाथी और योद्धा भय से काँपने लगे।", "Uski *goonj* se teenon lok kaanp uthe, rakshason ke ghode, haathi aur yoddha *bhay* se kaanpne lage.", pad=.3),
 L("toot", "N", N, "हरि के बाण धरती में धँस गए, राक्षसों के ध्वज, रथ और हथियार टूट कर बिखर गए।", "Hari ke baan dharti mein dhans gaye, rakshason ke *dhwaj*, rath aur hathiyaar *toot* kar bikhar gaye.", pad=.3),
 L("bhaag", "N", N, "जैसे शेर को देख हाथी भागते हैं, वैसे राक्षस सेना लंका की ओर भाग चली!", "Jaise *sher* ko dekh haathi bhaagte hain, waise rakshas sena *Lanka* ki or bhaag chali!", pad=.3),
 L("kohra", "N", N, "तब सुमाली ने बाणों का ऐसा जाल बिछाया, जैसे कोहरा सूरज को ढक ले!", "Tab *Sumali* ne baanon ka aisa jaal bichhaaya, jaise *kohra* suraj ko dhak le!", pad=.3),
 L("garjan", "N", N, "राक्षसों का साहस लौट आया, और सुमाली गरजता हुआ आगे बढ़ा!", "Rakshason ka *saahas* laut aaya, aur Sumali *garajta* hua aage badha!", pad=.3),
 L("saarthi", "N", N, "पर विष्णु जी के एक बाण ने उसका सारथी गिरा दिया!", "Par Vishnu ji ke *ek baan* ne uska *saarthi* gira diya!", pad=.3),
 L("ghode", "N", N, "बेक़ाबू घोड़े सुमाली को रणभूमि से दूर ले भागे, जैसे बेक़ाबू इंद्रियाँ बुद्धि को खींच ले जाती हैं!", "Bekaabu *ghode* Sumali ko ranbhoomi se door le bhaage, jaise bekaabu *indriyaan* buddhi ko kheench le jaati hain!", pad=.5),
 L("end", "N", N, "अगले भाग में: माली का गरुड़ पर वार, और नारायण का चक्र!", "Agle bhaag mein: *Mali* ka Garud par vaar, aur Narayan ka *chakra!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, atal=2, tiddi=2, sena=3, dhanush=3, shankh=1, goonj=3, toot=3, bhaag=2, kohra=2, garjan=3, saarthi=3, ghode=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65, .3), (98, .2), (131, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .35 * q + f))
    sc = [262, 294, 330, 392, 440, 523, 587]; r = random.Random(18)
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
            au.add(f, s + .05, boom(1.2), .7); au.add(f, s + 1.4, boom(1.0), .6)
            for i in range(8): wh(s + .2 + i * .4, .2, .25)
        if n == "atal":
            for i in range(6): au.add(f, s + .3 + i * D / 7, au.bell(1320, .6), .15)
        if n == "tiddi": wh(s + .1, .3, D * .8)
        if n == "sena":
            for i in range(int(D / .5)): au.add(f, s + i * .5, thump(50, .4, 8), .5)
        if n == "dhanush":
            au.add(f, s + .5, au.sweep(900, 300, .4, 3), .3)
            for i in range(8): wh(s + .6 + i * .3, .2, .2)
        if n == "shankh": x = au.tarr(3.0); au.add(f, s + D * .4, (np.sin(2 * pi * 233 * x) + .5 * np.sin(2 * pi * 466 * x) + .25 * np.sin(2 * pi * 699 * x)) * np.minimum(1, x / .3) * np.exp(-x * .8), .35)
        if n == "goonj": au.add(f, s + .2, boom(2.0), .9)
        if n == "toot": au.add(f, s + .6, boom(1.2), .7); au.add(f, s + 1.6, boom(1.0), .6)
        if n == "bhaag":
            for i in range(int(D / .3)): au.add(f, s + i * .3, thump(70, .2, 14), .3)
        if n == "kohra":
            for i in range(8): wh(s + .3 + i * D / 9, .2, .25)
        if n == "garjan": au.add(f, s + D * .45, boom(1.4), .8)
        if n == "saarthi": wh(s, .4, 1.0); au.add(f, s + 1.0, boom(1.0), .8)
        if n == "ghode":
            for i in range(int(D / .25)): au.add(f, s + i * .25, thump(90, .12, 20), .35)
        if n == "end": au.add(f, s + .2, boom(1.2), .5); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag008", LINES, SH, ("RAMAYAN  |  BHAAG 8", "PANCHJANYA KI GOONJ"), mus, fx)
