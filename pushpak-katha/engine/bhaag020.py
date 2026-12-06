"""Ramayan bhaag 20 (Uttar kaand, sarg 18): Marutta's sacrifice. After Vedavati enters the fire, Ravana comes to
Ushirabija, where King Marutta performs a sacrifice with the gods; Samvarta, brother of Brihaspati, leads the rite.
Afraid of Ravana (made invincible by his boon) the gods take other forms: Indra a peacock, Dharmaraja a crow, Kubera a
chameleon, Varuna a swan. Ravana: "Fight or submit!"; he names himself Kubera's younger brother who took the Pushpak.
Marutta: unrighteous deeds are never praised; stay, my arrows will send you to Yama. Samvarta stops him: the sacrifice
to Maheshwara must be finished or the race perishes, one consecrated for a sacrifice may not fight or be angry. Marutta
lays down bow and arrows and returns to the rite; Shuka proclaims Ravana the victor; Ravana roams the earth again.
The gods take back their forms and bless the creatures: the peacock (no fear of serpents, a thousand eyes on the tail,
joy in the rains), the crow (free of disease, long life), the swan (white as foam), the chameleon (a golden head).
Script: scripts/020.md. Ravan, Indra, Marutt from cast/ramayan.json (Indra and Marutt added). 60 fps.
    python engine/bhaag020.py preview   -> out/preview_bhaag020.jpg
    python engine/bhaag020.py           -> out/sample_bhaag020.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, thump, boom, clang, GY, tree
import factory as fa
import bhaag001                                    # registers the vajra weapon of Indra
from bhaag001 import petals, p_dwar
from bhaag003 import pushpak, sparkle
from bhaag005 import fire
from bhaag006 import wgrad, cloudbank
from front import front
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: everyone from the design file; Samvart and Shuk made by the factory
CASTF = fa.load()
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
rig.CAST["samvart"] = fa.make(fa.auto("rishi", 2001, CASTF, "Samvart"))
rig.CAST["shuk"] = fa.make(fa.auto("rakshas", 2002, CASTF, "Shuk"))

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions

# ---------------- places, painted once
def p_yagyashala(c):
    """Marutta's sacrifice ground at Ushirabija: morning sky, green hills, a mandap with banded posts and a saffron
    canopy, banana plants, kalash pots, the brick altar in the middle."""
    r = random.Random(2001); wgrad(c, [(0, (80, 150, 220)), (.55, (200, 226, 240)), (1, (250, 236, 200))], -320, H + 320)
    mountains(c, r, 1060, 260, (120, 160, 130), (200, 230, 200))
    for x in (-230, -90, 1030, 1190): tree(c, x, 1300, r.uniform(560, 700), random.Random(x + 3), (40, 120, 70), (80, 56, 40))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((206, 166, 110)))
    for i in range(6): c.drawLine(-320, 1330 + i * 100, W + 320, 1330 + i * 100, line((180, 140, 90), 3, .5))
    shape(c, poly([(-120, 600), (540, 430), (1200, 600), (1200, 650), (-120, 650)]), (250, 160, 40), 6)
    for i in range(16): x = -100 + i * 84; c.drawPath(smooth([(x, 650), (x + 42, 700), (x + 84, 650)], False), line((90, 170, 60), 14)); c.drawCircle(x + 42, 712, 10, fill((255, 140, 30)))
    for x in (-40, 1120, 120, 960):
        c.drawRect(R(x - 22, 650, x + 22, 1300), fill((250, 240, 220))); c.drawRect(R(x - 22, 650, x + 22, 1300), line(INK, 6))
        for y in range(690, 1290, 90): c.drawRect(R(x - 22, y, x + 22, y + 40), fill((200, 50, 40)))
    for x in (250, 830):
        for a in (-1, 1): shape(c, smooth([(x, 1300), (x + a * 30, 1120), (x + a * 110, 1010), (x + a * 70, 1090), (x + a * 20, 1300)]), (80, 160, 70), 4)
    for x in (330, 750):
        shape(c, oval(x, 1290, 46, 40), (220, 140, 50), 5); c.drawRect(R(x - 18, 1236, x + 18, 1254), fill((220, 140, 50)))
        for a in (-1, 0, 1): shape(c, smooth([(x, 1236), (x + a * 30, 1196), (x + a * 40 + 8, 1206)]), (60, 150, 60), 3)
        c.drawCircle(x, 1206, 20, fill((190, 120, 60)))
    shape(c, poly([(410, 1330), (410, 1270), (670, 1270), (670, 1330)]), (190, 80, 50), 6)
    for y in (1290, 1310): c.drawLine(414, y, 666, y, line((140, 50, 30), 3))
def p_sarovar(c):
    """A lotus lake by a forest: water, reeds, a leaning tree with a long branch."""
    r = random.Random(2011); wgrad(c, [(0, (120, 180, 230)), (.6, (220, 236, 240)), (1, (240, 240, 220))], -320, H + 320)
    mountains(c, r, 980, 240, (140, 170, 200), (230, 240, 250))
    for x in (-200, 1180, 60, 960): tree(c, x, 1100, r.uniform(500, 640), random.Random(x + 11), (40, 120, 80), (80, 56, 40))
    c.drawRect(R(-320, 1080, W + 320, H + 320), fill((60, 130, 170)))
    for i in range(16): y = 1110 + i * i * 4.4; c.drawLine(-320, y, W + 320, y, line((150, 200, 230), 3, .5))
    for i in range(14):
        x, y = r.uniform(-260, W + 260), r.uniform(1200, 1900); shape(c, oval(x, y, 70, 22), (60, 140, 70), 4)
        if i % 3 == 0:
            for a in range(5): shape(c, poly([(x, y - 10), (x - 22 + a * 11, y - 60), (x - 10 + a * 5, y - 14)]), (250, 150, 190), 3)
def p_aakash(c):
    """High sky over the plains: Ravan's flight to Ushirabija."""
    r = random.Random(2021); wgrad(c, [(0, (60, 110, 200)), (.6, (170, 210, 240)), (1, (250, 230, 200))], -320, H + 320)
    cloudbank(c, r, 6, 1400, 1700, (255, 255, 255), .7); mountains(c, r, 1750, 200, (110, 150, 120), (200, 220, 200))

# ---------------- creatures (drawn with ink outlines, big and proud, not toys)
def mor(c, x, y, k, T, eyes=1., d=1, fan=1.):
    """A peacock with its train spread. eyes 0: the old dark blue tail, 1: Indra's thousand eyes."""
    c.save(); c.translate(x, y); c.scale(k * d, k); cx, cy = -20, -170; R0 = 360 * fan
    dark = (24, 50, 110); stem = mix((30, 60, 120), (120, 160, 70), eyes)
    pts = [(cx + cos(a) * R0 * 1.06, cy + sin(a) * R0 * 1.06) for a in np.linspace(pi * 1.0, pi * 2.0, 25)] + [(cx + 60, cy + 60), (cx - 60, cy + 60)]
    shape(c, smooth(pts), mix(dark, (36, 110, 80), eyes), 6)
    for ring, (rr, n) in enumerate(((R0, 21), (R0 * .72, 15), (R0 * .44, 10))):
        for i in range(n):
            a = pi * 1.03 + i * (pi * .94) / (n - 1) + .012 * sin(T * 2 + i + ring); ex, ey = cx + cos(a) * rr, cy + sin(a) * rr
            c.drawLine(cx, cy, ex, ey, line(stem, 3, .6))
            c.save(); c.translate(ex, ey); c.rotate(a * 180 / pi + 90)
            c.drawOval(R(-22, -30, 22, 30), fill(mix((30, 70, 140), (40, 160, 90), eyes)))
            if eyes > .01:
                c.drawOval(R(-15, -21, 15, 21), fill((236, 196, 60), eyes)); c.drawOval(R(-11, -15, 11, 15), fill((30, 80, 190), eyes)); c.drawCircle(0, -2, 6, fill((16, 20, 50), eyes))
            c.restore()
    for f in (-24, 18):
        c.drawLine(f, -20, f + 6, 50, line(INK, 13)); c.drawLine(f, -20, f + 6, 50, line((170, 140, 100), 8))
        for g in (-22, 0, 22): c.drawLine(f + 6, 50, f + 6 + g, 60, line((170, 140, 100), 6))
    shape(c, smooth([(-100, -40), (-70, -130), (10, -160), (66, -130), (76, -50), (24, 0), (-60, 4)]), (30, 80, 200), 6)
    shape(c, smooth([(-90, -50), (-50, -116), (26, -104), (36, -50), (-20, -24)]), (176, 140, 90), 5)
    for i in range(4): c.drawLine(-70 + i * 22, -90, -50 + i * 22, -40, line((120, 90, 60), 3))
    nk = smooth([(26, -120), (60, -200), (52, -270), (70, -318)], False); c.drawPath(nk, line(INK, 50)); c.drawPath(nk, line((30, 90, 210), 40))
    shape(c, oval(84, -326, 34, 28), (30, 90, 210), 5)
    c.drawPath(smooth([(80, -344), (108, -338), (112, -322), (92, -324)]), fill((255, 255, 255))); c.drawCircle(96, -334, 6, fill(INK))
    shape(c, poly([(112, -330), (152, -320), (112, -310)]), (200, 160, 110), 3)
    for i in range(4): c.drawLine(72, -350, 52 + i * 14, -396, line(INK, 3)); c.drawCircle(52 + i * 14, -398, 8, fill((30, 90, 210)))
    c.restore()
def kauva(c, x, y, k, T, d=1):
    """A crow perched (feet at y), bobbing its head."""
    c.save(); c.translate(x, y); c.scale(k * d, k); b = 5 * sin(T * 4); B_ = (34, 34, 46)
    shape(c, poly([(-60, -70), (-190, -30), (-180, -6), (-50, -36)]), (40, 40, 54), 5)
    for f in (-10, 20): c.drawLine(f, -30, f + 4, 0, line((70, 70, 70), 8))
    shape(c, smooth([(-90, -70), (-30, -130), (50, -130), (90, -90), (50, -30), (-40, -30)]), B_, 6)
    shape(c, smooth([(-70, -80), (-20, -118), (40, -100), (10, -56), (-50, -50)]), (54, 58, 80), 4)
    shape(c, oval(80, -150 + b, 44, 40), B_, 6)
    shape(c, poly([(112, -162 + b), (186, -146 + b), (112, -130 + b)]), (70, 70, 76), 4)
    c.drawCircle(92, -162 + b, 10, fill((255, 255, 255))); c.drawCircle(95, -162 + b, 6, fill(INK))
    c.restore()
def hans(c, x, y, k, T, white=1., d=1):
    """A swan on the water (waterline at y). white 0: dark wing tips and an emerald breast, 1: white as foam."""
    c.save(); c.translate(x, y + 6 * sin(T * 1.6)); c.scale(k * d, k)
    wb = mix((40, 150, 110), (252, 252, 248), white); tip = mix((40, 40, 50), (236, 236, 236), white)
    shape(c, smooth([(-170, -50), (-110, -130), (40, -130), (120, -80), (110, 0), (-130, 0)]), wb, 6)
    shape(c, smooth([(-150, -70), (-60, -150), (40, -110), (-10, -60), (-120, -40)]), mix(wb, (255, 255, 255), .3), 5)
    shape(c, poly([(-150, -70), (-220, -120), (-190, -60), (-120, -40)]), tip, 5)
    nk = smooth([(90, -90), (140, -180), (100, -270), (130, -320)], False); c.drawPath(nk, line(INK, 46)); c.drawPath(nk, line(wb, 36))
    shape(c, oval(140, -322, 34, 28), wb, 5); c.drawCircle(150, -330, 6, fill(INK))
    shape(c, poly([(166, -334), (226, -318), (166, -304)]), (250, 140, 40), 3); c.drawCircle(170, -330, 8, fill(INK))
    c.restore()
    for i in range(3): c.drawLine(x - 200 * k + i * 30, y + 14 + i * 14, x + 200 * k - i * 30, y + 14 + i * 14, line((200, 230, 250), 4, .7))
def girgit(c, x, y, k, T, gold=0., d=1):
    """A chameleon on a branch (feet at y), curled tail, tall casque, turret eye. gold 0: green, 1: Kubera's gift, a golden head."""
    c.save(); c.translate(x, y); c.scale(k * d, k); gr = (90, 170, 70); hd = mix(gr, (250, 196, 40), gold)
    tl = [(-110, -40), (-170, -36), (-220, -20)] + [(-250 + 46 * (1 - i / 14) * cos(-pi / 2 + i * .5), 20 + 46 * (1 - i / 14) * sin(-pi / 2 + i * .5) + 6) for i in range(15)]
    c.drawPath(smooth(tl, False), line(INK, 30)); c.drawPath(smooth(tl, False), line(gr, 20))
    for lx, f in ((-70, -1), (70, 1)):
        for o in (0, 22):
            q = smooth([(lx + o, -40), (lx + o - 24 * f, -14), (lx + o + 6, 4)], False); c.drawPath(q, line(INK, 22)); c.drawPath(q, line(mix(gr, INK, .15 * (o > 0)), 13))
    shape(c, smooth([(-120, -34), (-80, -88), (0, -100), (80, -84), (116, -40), (60, -12), (-80, -14)]), gr, 6)
    for i in range(9): x0 = -84 + i * 20; c.drawPath(poly([(x0, -92 - (5 - abs(i - 4))), (x0 + 10, -110 - (5 - abs(i - 4)) * 2), (x0 + 20, -92 - (5 - abs(i - 4)))]), fill(mix(gr, (40, 90, 40), .4)))
    c.drawPath(smooth([(-100, -40), (0, -56), (100, -50)], False), line((230, 240, 150), 6, .8))
    shape(c, poly([(96, -36), (112, -136), (214, -78), (236, -36), (176, -10)]), hd, 6)
    c.drawLine(150, -30, 230, -38, line(INK, 4))
    shape(c, oval(168, -74, 26), hd, 5); c.drawCircle(176 + 6 * sin(T * 2.3), -76, 9, fill(INK))
    c.restore()
def branch(c, x0, x1, y):
    c.drawPath(smooth([(x0, y + 20), ((x0 + x1) / 2, y - 4), (x1, y + 10)], False), line(INK, 46)); c.drawPath(smooth([(x0, y + 20), ((x0 + x1) / 2, y - 4), (x1, y + 10)], False), line((110, 76, 50), 34))
    for a in (x0 + 80, x1 - 120): shape(c, oval(a, y - 30, 40, 18), (50, 130, 70), 4)

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 250, 230)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .14)))
def fade(c, a, draw):
    if a <= 0.01: return
    c.saveLayerAlpha(None, int(255 * min(1., a))); draw(); c.restore()
def indra(c, n, x, T, s=1.05, d=-1, y=GY + 10, **k): stand(c, "indra", n, x, T, s, d, y, **k)
def ravan(c, n, x, T, s=1.0, d=1, y=GY + 20, mood="angry", **k): stand(c, "ravan", n, x, T, s, d, y, weapon=False, mood=mood, **k)
def marutt(c, n, x, T, s=1.05, d=-1, y=GY + 10, **k): stand(c, "marutt", n, x, T, s, d, y, **k)
def ravan_in(T): return lambda c: stand(c, "ravan", "hero", -150, T, 1.15, 1, -40, weapon=False, mood="angry", shadow=False)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = 1.5; u = ss(t / D); z = 1.42 + .1 * u; sx, sy = punchcam(t, [(e, 1.0)], amp=12); c.translate(sx, sy)
    cam(c, z, 560, fy(z) - 150); bg(c, "yagya", p_yagyashala, -30 * u)
    c.drawPaint(fill((40, 10, 40), .25 + .1 * sin(T * 2)))
    m = ss((t - e) / .3)
    fade(c, 1 - m, lambda: indra(c, "guard", 620, T, 1.12, -1, mood="sad", weapon=True, head=-12, lean=-6 * ss(t / e)))
    fade(c, m, lambda: mor(c, 600, GY - 10, 1.25 + .05 * ss((t - e) / 2), T, 0, -1))
    if t > e: sparkle(c, T, int(14 * m), 2003, 260, 900, 600, 1100)
    flash(c, t, e, .7); vig(c)
def s_yagya(c, t, D, tk, T):
    h = D * .32
    if t < h:
        u = ss(t / h); cam(c, 1.05, 540, 960); bg(c, "aakash", p_aakash, -120 * u)
        clouds(c, T * 3, 30, 3, 7, (255, 255, 255), .5, 1200, 1700)
        pushpak(c, 980 - 520 * u, 820 + 60 * sin(T), .62, T, rider=ravan_in(T), tilt=-4)
    else:
        q = t - h; u = ss(q / (D - h)); z = 1.12 + .08 * u; cam(c, z, 540, fy(z) - 80); bg(c, "yagya", p_yagyashala, 30 * u)
        fire(c, 540, GY - 80, 1.0 + .08 * sin(T * 4), T)
        stand(c, "samvart", "talk", 250, T, 1.0, 1, GY + 10, weapon=True, a1u=60 + 25 * sin(T * 1.8), a1f=110)
        marutt(c, "namaste", 840, T, 1.05, -1, weapon=False)
    vig(c)
def s_roop(c, t, D, tk, T):
    u = ss(t / D); z = 1.5; xc = 200 + 700 * ss((t - D * .3) / (D * .62)); cam(c, z, xc, fy(z) - 120); bg(c, "yagya", p_yagyashala, 0)
    fire(c, 540, GY - 80, .9, T)
    at = [D * (.38 + .15 * i) for i in range(4)]; ap = lambda i: ss((t - at[i]) / .35)
    if t < at[0]: indra(c, "guard", 200, T, 1.08, 1, mood="sad", weapon=True, head=-10)
    fade(c, ap(0), lambda: mor(c, 200, GY - 10, 1.0, T, 0, 1))
    fade(c, ap(1), lambda: (shape(c, poly([(360, GY), (360, GY - 260), (460, GY - 260), (460, GY)]), (170, 110, 70), 6), kauva(c, 410, GY - 260, 1.1, T, 1)))
    fade(c, ap(2), lambda: (shape(c, poly([(620, GY), (620, GY - 120), (820, GY - 120), (820, GY)]), (150, 140, 130), 6), girgit(c, 700, GY - 120, .85, T, 0, 1)))
    fade(c, ap(3), lambda: hans(c, 980, GY - 10, 1.0, T, 0, -1))
    for i in range(4): burst(c, (200, 410, 720, 980)[i], GY - 300, t - at[i], 150)
    vig(c)
def s_lalkaar(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; k = ss((t - D * .6) / .4); cam(c, z, 560, fy(z) - 150); bg(c, "yagya", p_yagyashala, -40 * u)
    ravan(c, "point" if k > .5 else "talk", 560, T, 1.0, 1, talk=tk.get("RV", 0), a1u=55 + 30 * k + 15 * sin(T * 2) * (1 - k), a1f=120 - 28 * k, head=-6)
    vig(c)
def s_marutt(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; k = ss((t - D * .55) / .4); sx, sy = punchcam(t, [(D * .55, .8)], amp=10); c.translate(sx, sy)
    cam(c, z, 540, fy(z) - 150); bg(c, "yagya", p_yagyashala, 40 * u)
    marutt(c, "guard" if k > .5 else "talk", 560, T, 1.08, -1, talk=tk.get("MR", 0), mood="angry", weapon=k > .5, head=-6)
    vig(c)
def s_samvart(c, t, D, tk, T):
    u = ss(t / D); z = 1.24 + .06 * u; cam(c, z, 560, fy(z) - 110); bg(c, "yagya", p_yagyashala, -30 * u)
    g = ss(t / .7); calm = ss((t - D * .6) / .6)
    marutt(c, "guard" if calm < .5 else "stand", 860, T, 1.05, -1, mood="angry" if calm < .5 else "n", weapon=True)
    stand(c, "samvart", "point", 160 + 220 * g, T, 1.02, 1, GY + 10, talk=tk.get("SV", 0), weapon=False, a1u=110 + 8 * sin(T * 2), a1f=170, lean=-4)
    vig(c)
def s_shant(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .06 * u; cam(c, z, 600, fy(z) - 110); bg(c, "yagya", p_yagyashala, 30 * u)
    fire(c, 330, GY - 80, 1.0 + .1 * sin(T * 4), T)
    k = ss((t - D * .15) / .5)
    fa.bow(c, (700 - 40 * k, 900 + 380 * k), (720 + 60 * k, 1000 + 290 * k))
    marutt(c, "stand" if t < D * .45 else "namaste", 790, T, 1.05, -1, weapon=False, head=10 * k, a1u=40 - 30 * k + 20 * (t < D * .15), a1f=90)
    vig(c)
def s_shuk(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 560, fy(z) - 110); bg(c, "yagya", p_yagyashala, -30 * u)
    k = ss((t - D * .5) / .8)
    stand(c, "shuk", "point", 270, T, 1.0, 1, GY + 10, weapon=False, mood="angry", a1u=140 + 10 * sin(T * 4), a1f=160, head=-12)
    ravan(c, "hero", 820 + 500 * k, T, 1.02, -1 if k < .3 else 1, mood="angry", head=-8)
    vig(c)
def s_laute(c, t, D, tk, T):
    e = .6; u = ss(t / D); z = 1.25 + .06 * u; cam(c, z, 560, fy(z) - 120); bg(c, "yagya", p_yagyashala, 30 * u)
    mor(c, 300, GY - 10, .95, T, 0, 1)
    m = ss((t - e) / .3)
    if t > e: fade(c, m, lambda: indra(c, "talk" if t > D * .5 else "stand", 820, T, 1.08, -1, weapon=False, a1u=40 + 15 * sin(T * 2), a1f=100))
    flash(c, t, e, .5); petals(c, T, int(30 * ss((t - e) / 1.0)), 2005); vig(c)
def s_indra(c, t, D, tk, T):
    u = ss(t / D); z = 1.32 + .1 * u; cam(c, z, 560, fy(z) - 140); bg(c, "yagya", p_yagyashala, -30 * u)
    ey = ss((t - D * .35) / (D * .35))
    mor(c, 270, GY - 10, 1.05, T, ey, 1)
    if 0 < ey < 1: sparkle(c, T, 12, 2006, 0, 560, 700, 1200)
    indra(c, "talk", 850, T, 1.08, -1, talk=tk.get("IN", 0), weapon=False, a1u=52 + 12 * sin(T * 2), a1f=110)
    vig(c)
def s_baaki(c, t, D, tk, T):
    p = min(2, int(t / (D / 3))); q = t - p * D / 3; v = q / (D / 3); z = 1.5 + .08 * v
    xc = (330, 560, 760)[p]; cam(c, z, xc, fy(z) - 220); bg(c, "sarovar", p_sarovar, -40 * (t / D) * 3 + 60)
    if p == 0:
        branch(c, -100, 700, 1120); kauva(c, 330, 1120, 1.5, T, 1)
        if v > .4: petals(c, T, 20, 2007)
    elif p == 1:
        w = ss((v - .25) / .4); hans(c, 560, 1330, 1.3, T, w, 1)
        if 0 < w < 1: sparkle(c, T, 10, 2008, 300, 820, 900, 1250)
    else:
        g = ss((v - .25) / .4); branch(c, 300, 1300, 1150); girgit(c, 760, 1150, 1.25, T, g, -1)
        if 0 < g < 1: sparkle(c, T, 10, 2009, 560, 1000, 900, 1150)
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .1 * u; cam(c, z, 540, 1040); bg(c, "dwar", p_dwar, -30 * u)
    k = ss(t / (D * .55)); pushpak(c, 1300 - 640 * k, 620 + 320 * k, .3 + .16 * k, T, rider=ravan_in(T))
    vig(c)

N, RV, MR, SV, IN = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+2%", "+8Hz"), (M, "-6%", "-12Hz"), (M, "-2%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण के डर से देवराज इंद्र बन गए मोर! ऐसा क्या हुआ था?", "Ravan ke dar se devraj *Indra* ban gaye *mor*! Aisa kya hua tha?", pad=.2),
 L("yagya", "N", N, "वेदवती के बाद रावण उशीरबीज पहुँचा, जहाँ राजा मरुत्त देवताओं के साथ यज्ञ कर रहे थे।", "Vedvati ke baad Ravan *Usheerbeej* pahuncha, jahan raja *Marutt* devtaon ke saath *yagya* kar rahe the.", pad=.2),
 L("roop", "N", N, "रावण को देखते ही डरे देवताओं ने रूप बदल लिए: इंद्र मोर, धर्मराज कौआ, कुबेर गिरगिट, और वरुण हंस!", "Ravan ko dekhte hi devtaon ne *roop* badal liye: Indra mor, Dharmaraj kauva, Kuber girgit, aur Varun *hans!*", pad=.2),
 L("lalkaar", "RV", RV, "मैं कुबेर का छोटा भाई रावण हूँ! उन्हें हराकर यह पुष्पक छीना है। राजा, युद्ध करो या हार मानो!", "Main Kuber ka chhota bhai *Ravan* hoon! Unhe haraakar yeh Pushpak chheena hai. Raja, *yuddh* karo ya haar maano!", pad=.2),
 L("marutt", "MR", MR, "बड़े भाई को हराया, पर अधर्म की प्रशंसा कभी नहीं होती! वहीं रुको, मेरे बाण तुम्हें यमलोक भेजेंगे!", "Bade bhai ko haraaya, par *adharm* ki prashansa kabhi nahi hoti! Wahin ruko, mere *baan* tumhe Yamlok bhejenge!", pad=.2),
 L("samvart", "SV", SV, "रुको राजन! माहेश्वर यज्ञ अधूरा रहा तो वंश नष्ट होगा। यज्ञ में दीक्षित क्रोध नहीं करता!", "Ruko rajan! *Maheshwar yagya* adhoora raha to vansh nasht hoga. Yagya mein deekshit *krodh* nahi karta!", pad=.2),
 L("shant", "N", N, "मरुत्त ने धनुष-बाण नीचे रख दिए, और शांत होकर यज्ञ में लौट गए।", "Marutt ne *dhanush-baan* neeche rakh diye, aur *shaant* hokar yagya mein laut gaye.", pad=.2),
 L("shuk", "N", N, "तब शुक ने घोषणा की: रावण जीत गया! और रावण फिर पृथ्वी पर घूमने निकल पड़ा।", "Tab *Shuk* ne ghoshna ki: *Ravan jeet gaya!* Aur Ravan phir prithvi par ghoomne nikal pada.", pad=.2),
 L("laute", "N", N, "रावण के जाते ही देवता अपने रूप में लौटे, और उन जीवों को वरदान दिए।", "Ravan ke jaate hi devta apne roop mein laute, aur un jeevon ko *vardaan* diye.", pad=.2),
 L("indra", "IN", IN, "हे मोर, तुम्हें साँपों से भय नहीं होगा, पूँछ पर हज़ार नेत्र होंगे, और वर्षा में तुम आनंद मनाओगे!", "He mor, tumhe *saanpon* se bhay nahi hoga, poonch par *hazaar netra* honge, aur varsha mein tum aanand manaoge!", pad=.2),
 L("baaki", "N", N, "धर्मराज ने कौए को लंबी आयु दी, वरुण ने हंस को झाग जैसा सफ़ेद रूप, और कुबेर ने गिरगिट को सुनहरा सिर!", "Dharmaraj ne kauve ko *lambi aayu* di, Varun ne hans ko jhaag jaisa *safed* roop, aur Kuber ne girgit ko sunehra sir!", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण पहुँचा अयोध्या, राजा अनरण्य के सामने!", "Agle bhaag mein: Ravan pahuncha *Ayodhya*, raja *Anaranya* ke saamne!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, yagya=1, roop=2, lalkaar=3, marutt=3, samvart=2, shant=0, shuk=2, laute=1, indra=1, baaki=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .26), (82, .18), (110, .12)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(20)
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
        if n == "hook": au.add(f, s + .05, boom(1.2), .6); chime(s + 1.5, .35)
        if n == "yagya": wh(s + .1, .4, 1.6); au.add(f, s + D * .32, au.bell(523, 3.0), .25)
        if n == "roop":
            for i in range(4): chime(s + D * (.38 + .15 * i), .2)
        if n == "lalkaar": au.add(f, s + D * .6, boom(1.0), .5)
        if n == "marutt": au.add(f, s + D * .55, clang(), .4)
        if n == "shant": au.add(f, s + D * .4, thump(), .6)
        if n == "shuk": au.add(f, s + .2, boom(1.2), .5); wh(s + D * .5, .4, 1.4)
        if n == "laute": au.add(f, s + .6, boom(1.0), .4); chime(s + .6, .3)
        if n == "indra": au.add(f, s + D * .35, au.bell(660, 3.0), .3); au.add(f, s + D * .55, au.bell(880, 2.5), .2)
        if n == "baaki":
            for i in range(3): chime(s + D * (i / 3 + .1), .2)
        if n == "end": wh(s + .1, .4, 1.6)
if __name__ == "__main__": run("bhaag020", LINES, SH, ("RAMAYAN  |  BHAAG 20", "DEVTAON KE ROOP"), mus, fx)
