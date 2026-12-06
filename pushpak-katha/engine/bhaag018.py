"""Ramayan bhaag 18 (Uttar kaand, sarg 16): the origin of Ravan's name. After defeating his brother, Dashagriva comes to
the golden fen of reeds where Mahasena was born; on the mountain in its centre the Pushpak suddenly stops. Marica: it
serves only Dhanada and is motionless away from him. Nandi (yellow-black, stout, monkey-faced, leaning on his shining
trident) appears: begone, Shankara is disporting on this mountain, none may come here. Ravan laughs at his monkey face;
Nandi: monkeys like me, of prodigious strength, shall be born to destroy you and your race (gongs, rain of flowers).
Ravan seizes the mountain in his arms and shakes it; the ganas are troubled and Parvati clings to Maheshwara. Mahadev
presses the mountain with his great toe and crushes Ravan's arms; his terrible cry makes the three worlds tremble, the
oceans heave. On his ministers' advice he praises Shiva with hymns for a thousand years. Shiva, pleased with his courage,
frees him: because you cried out, your name shall be Ravana. Ravan asks for a longer life and a weapon; Shiva gives the
bright sword Chandrahasa (never treat it with contempt, or it returns to me). Ravan re-ascends the Pushpak.
Script: scripts/018.md. Ravan, Marich, Shiva, Parvati from cast/ramayan.json; Nandi is new in the cast file. 60 fps.
    python engine/bhaag018.py preview   -> out/preview_bhaag018.jpg
    python engine/bhaag018.py           -> out/sample_bhaag018.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, aura, vig, stars, moon, clouds, thump, boom, clang, GY, tree
import factory as fa
from bhaag001 import petals
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
from front import front
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone from the design file (Nandi is new there)
CASTF = fa.load()
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions

# ---------------- places, painted once
def p_sarkanda(c):
    """The great fen of golden reeds shining like a second sun, a rocky mountain rising in its centre."""
    r = random.Random(1801); wgrad(c, [(0, (70, 120, 200)), (.55, (250, 210, 140)), (1, (255, 236, 170))], -320, H + 320)
    glow(c, 860, 520, 420, (255, 240, 180), .7)
    shape(c, poly([(-60, 1260), (220, 760), (380, 560), (480, 480), (600, 560), (760, 780), (1040, 1260)]), (150, 130, 160), 6)
    shape(c, poly([(300, 660), (380, 560), (480, 480), (600, 560), (680, 660), (600, 630), (530, 690), (460, 620), (380, 690)]), (250, 248, 255), 4)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1240, W + 320, H + 320), fill((220, 170, 60)))
    for _ in range(420):
        x, y = r.uniform(-300, W + 300), r.uniform(1150, 1950); h = r.uniform(60, 150) * (.6 + (y - 1150) / 1600)
        c.drawLine(x, y, x + r.uniform(-14, 14), y - h, line(mix((250, 200, 60), (255, 240, 150), r.random()), r.uniform(3, 6)))
def p_tala(c):
    """The foot of the peak: open blue sky, a far snowy range, a stony slope (Nandi's post)."""
    r = random.Random(1811); wgrad(c, [(0, (40, 80, 160)), (.6, (160, 196, 236)), (1, (226, 232, 244))], -320, H + 320)
    mountains(c, r, 1180, 300, (170, 176, 210), (250, 250, 255))
    cloudbank(c, r, 5, 1100, 1220, (255, 255, 255), .6)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((176, 166, 150)))
    for _ in range(26): x, y = r.uniform(-260, W + 260), r.uniform(1320, 1900); shape(c, oval(x, y, r.uniform(18, 40), r.uniform(10, 20)), (150, 140, 124), 3)
def p_shikhar(c):
    """The summit where Mahadev sits: clear blue-white light, snow ridges, deodars, a flat rock seat."""
    r = random.Random(1821); wgrad(c, [(0, (60, 110, 190)), (.55, (190, 220, 250)), (1, (240, 248, 255))], -320, H + 320)
    mountains(c, r, 1060, 360, (170, 186, 222), (252, 252, 255))
    cloudbank(c, r, 6, 1000, 1140, (255, 255, 255), .7)
    for x in (-160, 0, 1080, 1240): tree(c, x, 1310, 520, random.Random(x + 9), (40, 110, 90), (70, 50, 40))
    shape(c, smooth([(-320, 1300), (300, 1280), (800, 1285), (1400, 1300), (1400, H + 320), (-320, H + 320)]), (236, 240, 250), 6)
    for _ in range(20): x, y = r.uniform(-260, W + 260), r.uniform(1340, 1900); c.drawLine(x, y, x + r.uniform(40, 110), y + r.uniform(-6, 6), line((190, 200, 226), 4, .6))
def p_lok(c):
    """The three worlds tremble: a dark sky over a heaving ocean."""
    r = random.Random(1831); wgrad(c, [(0, (20, 16, 50)), (.5, (80, 50, 110)), (1, (30, 50, 100))], -320, H + 320); stars(c, r, 60, 700)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1150, W + 320, H + 320), fill((20, 50, 110)))
def p_himvan(c):
    """Teaser: Himalayan forest at dusk, an ascetic's hut with a sacred fire."""
    r = random.Random(1841); wgrad(c, [(0, (60, 40, 110)), (.55, (240, 140, 110)), (1, (250, 210, 170))], -320, H + 320)
    mountains(c, r, 1000, 380, (150, 120, 170), (250, 240, 250))
    for x in (-200, -60, 80, 900, 1040, 1180): tree(c, x, 1290, r.uniform(560, 760), random.Random(x + 3), (40, 90, 70), (60, 40, 40))
    shape(c, poly([(380, 1290), (380, 1120), (540, 1010), (700, 1120), (700, 1290)]), (170, 130, 80), 6)
    shape(c, poly([(350, 1130), (540, 990), (730, 1130), (700, 1150), (540, 1040), (380, 1150)]), (210, 180, 110), 5)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((110, 120, 80)))

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 240, 220)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def fade(c, a, draw):
    c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()
def giri(c, x0, sh=0., tilt=0.):
    """The mountain Ravan grips: a steep left flank starting at x0 (where his hands are), the peak far up and right."""
    c.save(); c.translate(x0 + 300, GY + 40); c.rotate(tilt); c.translate(-x0 - 300 + sh, -GY - 40)
    shape(c, poly([(x0 - 20, GY + 60), (x0 - 30, 1150), (x0 + 10, 900), (x0 + 60, 700), (x0 + 170, 430), (x0 + 300, 200), (x0 + 430, 60), (x0 + 560, 0), (x0 + 1400, 0), (x0 + 1400, GY + 60)]), (150, 118, 96), 7)
    shape(c, poly([(x0 + 300, 200), (x0 + 430, 60), (x0 + 560, 0), (x0 + 900, 0), (x0 + 700, 120), (x0 + 520, 160), (x0 + 400, 260)]), (250, 250, 255), 4)
    for i in range(7): q = x0 + 80 + i * 110; c.drawLine(q, 520 + i * 60, q + 90, 1300, line((110, 84, 70), 6, .6))
    c.restore()
def lip(c, x, y, s=1.):
    """A ledge of the mountain pressing on Ravan's hands: they are pinned under it (one piece with giri)."""
    pts = [(x + 260 * s, y + 120 * s), (x + 40 * s, y + 96 * s), (x - 50 * s, y + 70 * s), (x - 84 * s, y - 10 * s), (x - 44 * s, y - 96 * s), (x + 60 * s, y - 130 * s), (x + 260 * s, y - 170 * s)]
    c.drawPath(poly(pts), fill((150, 118, 96))); c.drawPath(smooth(pts, False), line(INK, 7))
    c.drawPath(smooth([(x - 30 * s, y + 10 * s), (x + 80 * s, y + 30 * s), (x + 200 * s, y + 20 * s)], False), line((110, 84, 70), 6, .6))
def pinned(c, x, T, s, y, mood="angry", talk=0., head=-24, sh=0.):
    """Ravan on one knee, both arms crushed under the mountain (giri at his hands, rock lip on them)."""
    giri(c, x + 300 * s, sh)
    stand(c, "ravan", "kneel", x, T, s, 1, y, weapon=False, mood=mood, talk=talk, a1u=95, a1f=100, a2u=88, a2f=96, head=head)
    lip(c, x + 300 * s + sh, y - 375 * s, s)
def rockseat(c, x, top, w=190):
    """A flat rock seat for Mahadev (top = seat line)."""
    shape(c, smooth([(x - w, GY + 20), (x - w - 20, top + 60), (x - w + 10, top), (x + w - 10, top), (x + w + 20, top + 60), (x + w, GY + 20)]), (176, 180, 206), 7)
    c.drawLine(x - w + 20, top + 8, x + w - 20, top + 8, line((236, 240, 255), 10, .8))
def sword(c, x, y, ang, k=1., a=1.):
    """Chandrahas: a bright curved sword (crescent edge), point up when ang = 0."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    q = smooth([(-14, 0), (-22, -160), (-6, -330), (30, -420), (16, -300), (18, -150), (14, 0)]); c.drawPath(q, fill((236, 244, 255), a)); c.drawPath(q, line((90, 110, 150), 4, a))
    c.drawLine(0, -20, 20, -380, line((255, 255, 255), 5, .8 * a))
    shape(c, poly([(-56, 0), (56, 0), (50, 22), (-50, 22)]), (250, 200, 60), 4); shape(c, poly([(-12, 22), (12, 22), (12, 110), (-12, 110)]), (120, 40, 50), 4)
    c.drawCircle(0, 120, 16, fill((250, 200, 60), a)); c.restore()
def lahar(c, T, y, n=4):
    for j in range(n):
        yy = y + j * 160; w = 60 * sin(T * 5 + j)
        shape(c, smooth([(-320, yy + 120), (-100, yy - 40 + w), (200, yy + 30 - w), (540, yy - 80 + w), (860, yy + 20 - w), (1400, yy - 60 + w), (1400, yy + 200), (-320, yy + 200)]), (30 + 20 * j, 70 + 26 * j, 150 + 20 * j), 6)
        for i in range(6): c.drawCircle(-100 + i * 260 + 30 * sin(T * 3 + i + j), yy - 30 + 40 * sin(T * 5 + i), 26, fill((240, 248, 255), .6))
def pushing(c, x, T, s, y, sh=0., tilt=0., talk=0.):
    """Ravan seizes the mountain in his arms and shakes it."""
    giri(c, x + 290 * s, sh, tilt)
    stand(c, "ravan", "hero", x + sh * .5, T, s, 1, y, weapon=False, mood="angry", talk=talk, h=250, lean=16, a1u=95 + 4 * sin(T * 9), a1f=100, a2u=88 + 4 * sin(T * 9 + 1), a2f=96, head=-6, f1x=110, f2x=-130)
def shiva_seat(c, x, T, s=.92, arms="abhay", talk=0., mood="n", sh=0.):
    top = 1080; rockseat(c, x + sh, top); front(c, "shiva", x + sh, top + 150 * s, s, T, sit=1, arms=arms, talk=talk, mood=mood, shadow=False)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sh = 8 * sin(T * 40); sx, sy = punchcam(t, [(.05, 1.4), (D * .55, 1.4)], amp=22); c.translate(sx, sy)
    u = ss(t / D); z = 1.16 - .06 * u; cam(c, z, 600, fy(z) - 120); bg(c, "tala", p_tala, sh * .4, 0)
    pinned(c, 380, T, 1.08, GY + 20, talk=.75 + .25 * sin(T * 9), head=-30 + 4 * sin(T * 20), sh=sh)
    dust(c, 760, 560, (t % 1.1), 8, 200, (200, 190, 210)); dust(c, 700, GY - 20, ((t + .5) % 1.1), 8, 240, (200, 190, 210), 2)
    flash(c, t, D * .55, .35); vig(c)
def s_ruka(c, t, D, tk, T):
    st = D * .45; q = t - st; sx, sy = punchcam(t, [(st, 1.6)], amp=24); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1000); bg(c, "sarkanda", p_sarkanda, -40 * u)
    v = ss(t / st) if q < 0 else 1; x = -400 + 940 * v; jolt = 12 * sin(q * 30) * max(0., 1 - q / .6) if q >= 0 else 0
    rider = lambda c: stand(c, "ravan", "point" if q < 0 else "guard", 0, T, .62, 1, -40, weapon=False, mood="angry", shadow=False)
    pushpak(c, x, 1120 + jolt, 1.05, T, rider, tilt=(-6 if q < 0 else jolt * .8))
    if q >= 0: dust(c, x, 1240, q, 12, 360, (255, 230, 150))
    sparkle(c, T, 10, 1803, 0, 1080, 1000, 1400); vig(c)
def s_marich(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 560, fy(z) - 150); bg(c, "sarkanda", p_sarkanda, 40 * u)
    pushpak(c, 240, 780, .34, T)
    stand(c, "marich", "talk", 500, T, 1.04, 1, GY + 10, talk=tk.get("MA", 0), weapon=False, mood="n", a1u=60 + 22 * sin(T * 2.2), a1f=120, head=-4)
    vig(c)
def s_nandi(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 580, fy(z)); bg(c, "tala", p_tala, -30 * u)
    k = ss((t - .3) / .7); aura(c, 860, 1020, T, 380 * (.4 + .6 * k), (255, 240, 170))
    fade(c, k, lambda: stand(c, "nandi", "stand", 860, T, 1.22, -1, GY + 10, weapon=True, mood="n", a1u=40, a1f=70))
    stand(c, "ravan", "guard" if k < .6 else "stand", 280, T, .92, 1, GY + 20, weapon=False, mood="angry", head=-4)
    flash(c, t, .45, .4, (255, 250, 220)); vig(c)
def s_nandi2(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 600, fy(z) - 150); bg(c, "tala", p_tala, 30 * u)
    k = ss((t - D * .5) / .4)
    stand(c, "nandi", "talk" if k < .5 else "point", 640, T, 1.22, -1, GY + 10, talk=tk.get("ND", 0), weapon=True, mood="n", a1u=60 + 25 * k + 8 * sin(T * 2), a1f=120 - 30 * k)
    vig(c)
def s_hansa(c, t, D, tk, T):
    u = ss(t / D); z = 1.22 + .06 * u; cam(c, z, 560, fy(z) - 120); bg(c, "tala", p_tala, -40 * u)
    sh = 6 * sin(T * 22)
    stand(c, "ravan", "roar", 470, T, 1.0, 1, GY + 20 + abs(sh), weapon=False, mood="angry", talk=.5 + .5 * abs(sin(T * 11)), head=-18 + sh, a1u=40 + sh * 2, a1f=150, a2u=30, a2f=150)
    vig(c)
def s_shraap(c, t, D, tk, T):
    u = ss(t / D); z = 1.56 + .08 * u; cam(c, z, 600, fy(z) - 170); bg(c, "tala", p_tala, 20 * u)
    k = ss((t - D * .35) / .4)
    stand(c, "nandi", "point" if k > .5 else "talk", 660, T, 1.22, -1, GY + 10, talk=tk.get("ND", 0), weapon=True, mood="angry", a1u=70 + 25 * k, a1f=110 - 20 * k, head=-6 * k)
    if t > D * .7: petals(c, T, int(40 * ss((t - D * .7) / .5)), 1807)
    vig(c)
def s_uthaa(c, t, D, tk, T):
    half = D * .5
    if t < half:
        k = ss(t / .5); sh = 14 * sin(T * 30) * k; z = 1.0; cam(c, z, 560, fy(z) - 40); bg(c, "tala", p_tala, sh * .5, sh * .2)
        pushing(c, 300, T, 1.0, GY + 20, sh, 2.0 * sin(T * 14) * k, talk=.4)
        dust(c, 640, GY - 20, (t % .9), 10, 300, (190, 180, 200)); vig(c)
    else:
        q = t - half; sh = 10 * sin(T * 30); z = 1.34; cam(c, z, 600, fy(z) - 120); bg(c, "shikhar", p_shikhar, sh, sh * .3)
        shiva_seat(c, 480, T, .92, "knees", sh=sh * .5)
        k = ss(q / .6); stand(c, "parvati", "stand", 840 - 110 * k + sh * .5, T, .96, -1, GY + 10, weapon=False, mood="sad", a1u=60 + 40 * k, a1f=110, a2u=50 + 40 * k, a2f=110, head=10, lean=14 * k)
        vig(c)
def s_angootha(c, t, D, tk, T):
    hit = D * .4; q = t - hit; sx, sy = punchcam(t, [(hit, 1.6)], amp=22); c.translate(sx, sy)
    if t < D * .6:
        z = 1.14 + .1 * ss(t / D); cam(c, z, 540, 1060); bg(c, "shikhar", p_shikhar, 0)
        shiva_seat(c, 540, T, .96, "abhay")
        if q > 0: glow(c, 570, 1225, 200 * ss(q / .3), (255, 250, 220), .7 * (1 - ss((q - .6) / .4)))
    else:
        sh = 8 * sin(T * 40) * max(0., 1 - (t - D * .6) / .8); z = 1.12; cam(c, z, 560, fy(z) - 120); bg(c, "tala", p_tala, sh)
        pinned(c, 380, T, 1.08, GY + 20, mood="sad", talk=.6, head=-10, sh=sh); dust(c, 760, 560, t - D * .6, 12, 260, (200, 190, 210))
    flash(c, t, D * .6, .4); vig(c)
def s_cheekh(c, t, D, tk, T):
    half = D * .45
    if t < half:
        sh = 12 * sin(T * 44); z = 1.3; cam(c, z, 560, fy(z) - 190); bg(c, "tala", p_tala, sh)
        pinned(c, 380, T, 1.08, GY + 20, talk=1., head=-36 + sh * .3, sh=sh)
    else:
        q = t - half; sh = 12 * sin(T * 36); cam(c, 1.0, 540, 980); bg(c, "lok", p_lok, sh, sh * .4)
        mountains(c, random.Random(int(T * 20) % 3 + 1), 1150, 240 + 20 * sin(T * 30), (60, 50, 90), (230, 230, 250))
        lahar(c, T, 1180 - 60 * ss(q / .6)); clouds(c, T, 400, 5, 1833, (200, 190, 240), .35, 300, 900)
    flash(c, t, half, .5); vig(c)
def s_stuti(c, t, D, tk, T):
    u = ss(t / D); z = 1.16 + .08 * u; cam(c, z, 600, fy(z) - 120); bg(c, "tala", p_tala, -30 * u)
    ph = (t / D) * 3; dark = .5 - .5 * cos(ph * 2 * pi)
    c.drawPaint(fill((10, 14, 50), .55 * dark))
    if dark > .5: stars(c, random.Random(1851), 40, 600)
    sx = -200 + ((ph % 1) * 1500); c.drawCircle(sx, 380 - 120 * sin((ph % 1) * pi), 50, fill((255, 240, 200) if dark < .5 else (240, 240, 230), .9))
    pinned(c, 380, T, 1.08, GY + 20, mood="sad", talk=.35 + .35 * sin(T * 6), head=16)
    vig(c)
def s_naam(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 540, 900); bg(c, "shikhar", p_shikhar, 20 * u)
    aura(c, 540, 860, T, 420, (230, 240, 255))
    shiva_seat(c, 540, T, .96, ("abhay", "talk", .5 + .5 * sin(T * 1.4)), talk=tk.get("SV", 0))
    vig(c)
def s_khadga(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 560, fy(z) - 110); bg(c, "shikhar", p_shikhar, -30 * u)
    k = ss((t - .3) / (D * .45)); got = k >= 1
    if not got:
        stand(c, "ravan", "namaste", 400, T, 1.0, 1, GY + 20, weapon=False, mood="n", head=-10)
        glow(c, 820, 380 + 480 * k, 200, (220, 236, 255), .6); sword(c, 820, 520 + 480 * k, 10 * sin(T * 2), .9)
    else:
        q = t - .3 - D * .45; stand(c, "ravan", "hero", 400, T, 1.0, 1, GY + 20, weapon=True, mood="angry", a1u=52 + 110 * ss(q / .5), a1f=98 + 70 * ss(q / .5), head=-10)
    sparkle(c, T, 12, 1861, 560, 1000, 500, 1100); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 1000); bg(c, "himvan", p_himvan, -40 * u)
    for i in range(14): q = (T * .7 + i / 14) % 1; c.drawCircle(540 + 30 * sin(i * 2.1 + T * 3), 1270 - 160 * q, 30 * (1 - q) + 6, fill((255, int(170 - 80 * q), 60), .8 * (1 - q)))
    glow(c, 540, 1240, 220, (255, 170, 80), .5)
    rider = lambda c: stand(c, "ravan", "point", 0, T, .62, 1, -40, weapon=False, mood="angry", shadow=False)
    pushpak(c, 1400 - 860 * ss(t / 2.4), 900, .72, T, rider, tilt=4)
    vig(c)

N, MA, ND, SV = (S, "+2%", "+0Hz"), (M, "-2%", "-20Hz"), (M, "-4%", "-4Hz"), (M, "-6%", "-10Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "दशग्रीव का नाम रावण कैसे पड़ा? एक चीख से, जिससे तीनों लोक काँप उठे!", "Dashagriv ka naam *Ravan* kaise pada? Ek *cheekh* se, jisse teeno lok kaanp uthe!", pad=.2),
 L("ruka", "N", N, "कुबेर को हराकर रावण आगे बढ़ा, पर एक पर्वत पर पुष्पक अचानक रुक गया!", "Kuber ko haraakar Ravan aage badha, par ek parvat par *Pushpak* achaanak *ruk* gaya!", pad=.2),
 L("marich", "MA", MA, "महाराज, पुष्पक केवल कुबेर का साथ देता है, इसीलिए रुक गया है।", "Maharaj, Pushpak sirf *Kuber* ka saath deta hai, isiliye *ruk* gaya hai.", pad=.2),
 L("nandi", "N", N, "तभी त्रिशूल लिए प्रकट हुए शिव के सेवक नंदी।", "Tabhi *trishul* liye prakat hue Shiv ke sevak *Nandi*.", pad=.2),
 L("nandi2", "ND", ND, "दशग्रीव, लौट जाओ! इस पर्वत पर भगवान शंकर विहार कर रहे हैं!", "Dashagriv, *laut jao!* Is parvat par Bhagwan *Shankar* vihaar kar rahe hain!", pad=.2),
 L("hansa", "N", N, "नंदी का वानर जैसा मुख देखकर रावण ठहाका मारकर हँसा।", "Nandi ka *vaanar* jaisa mukh dekhkar Ravan thahaaka maarkar *hansa*.", pad=.2),
 L("shraap", "ND", ND, "मेरे रूप पर हँसे? मेरे जैसे बलशाली वानर जन्म लेंगे, और तुम्हारे कुल का नाश करेंगे!", "Mere roop par hanse? Mere jaise *balshaali vaanar* janm lenge, aur tumhare kul ka *naash* karenge!", pad=.2),
 L("uthaa", "N", N, "रावण ने पर्वत को भुजाओं में भरकर हिला डाला, और पार्वती जी डरकर महादेव से लिपट गईं।", "Ravan ne *parvat* ko bhujaon mein bharkar *hila* daala, aur Parvati ji darkar Mahadev se lipat gayin.", pad=.2),
 L("angootha", "N", N, "तब महादेव ने खेल-खेल में अंगूठे से पर्वत दबाया, और रावण की भुजाएँ नीचे दब गईं!", "Tab Mahadev ne khel-khel mein *angoothe* se parvat dabaaya, aur Ravan ki bhujaayen neeche *dab* gayin!", pad=.2),
 L("cheekh", "N", N, "रावण की भयानक चीख से देवता लड़खड़ाए, और सागर उछल पड़े!", "Ravan ki bhayaanak *cheekh* se devta ladkhadaaye, aur *saagar* uchhal pade!", pad=.2),
 L("stuti", "N", N, "मंत्रियों के कहने पर उसने हज़ार वर्ष तक शिव की स्तुति की।", "Mantriyon ke kehne par usne *hazaar varsh* tak Shiv ki *stuti* ki.", pad=.2),
 L("naam", "SV", SV, "तुम्हारे साहस से प्रसन्न हूँ। तुम्हारी चीख से तीनों लोक काँपे, इसलिए आज से तुम्हारा नाम होगा, रावण!", "Tumhare saahas se prasann hoon. Tumhari cheekh se teeno lok kaanpe, isliye aaj se tumhara naam hoga, *Ravan!*", pad=.3),
 L("khadga", "N", N, "शिव ने उसे लंबी आयु और तलवार चंद्रहास दी: इसका कभी अपमान मत करना!", "Shiv ne use lambi aayu aur talwaar *Chandrahas* di: iska kabhi *apmaan* mat karna!", pad=.3),
 L("end", "N", N, "अगले भाग में: तपस्विनी वेदवती, और रावण के विनाश की एक प्रतिज्ञा!", "Agle bhaag mein: tapasvini *Vedvati*, aur Ravan ke vinaash ki ek *pratigya!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, ruka=2, marich=0, nandi=1, nandi2=1, hansa=1, shraap=2, uthaa=3, angootha=3, cheekh=3, stuti=0, naam=1, khadga=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .3), (82, .2), (110, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(18)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.4), .8); au.add(f, s + D * .55, boom(1.2), .6)
        if n == "ruka": wh(s + .1, .4, 1.4); au.add(f, s + D * .45, boom(1.0), .6); au.add(f, s + D * .45, clang(), .25)
        if n == "nandi": au.add(f, s + .4, au.bell(660, 2.5), .3)
        if n == "shraap": au.add(f, s + D * .72, au.bell(523, 3.0), .3); au.add(f, s + D * .72 + .3, au.bell(784, 2.5), .2)
        if n == "uthaa": au.add(f, s + .1, boom(1.6), .7); au.add(f, s + D * .5, boom(1.0), .4)
        if n == "angootha": au.add(f, s + D * .38, boom(1.5), .9); au.add(f, s + D * .62, boom(1.0), .5)
        if n == "cheekh": au.add(f, s + .1, boom(1.8), .9); au.add(f, s + D * .45, boom(1.6), .7)
        if n == "naam": au.add(f, s + .2, au.bell(440, 3.0), .3); au.add(f, s + D - 1.0, au.bell(660, 2.5), .3)
        if n == "khadga": wh(s + .3, .3, 1.0); au.add(f, s + .3 + D * .45, clang(), .4)
        if n == "end": wh(s + .1, .4, 1.6)
if __name__ == "__main__": run("bhaag018", LINES, SH, ("RAMAYAN  |  BHAAG 18", "RAVAN NAAM KAISE PADA"), mus, fx)
