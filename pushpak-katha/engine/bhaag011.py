"""Ramayan bhaag 11 (Uttar kaand, sarg 9): Sumali comes up from the nether world with his daughter, sees Kuber blazing in
the Pushpak and asks: how can our power grow? He sends Kaikasi to the muni Vishrava. She comes at dusk during his fire
sacrifice and stands with eyes down, scratching the earth with her toe. Vishrava: you came at this hour, your sons will
be rakshasas of cruel deeds. She begs; he: the last son will be like me, virtuous. Dashagriva is born (ten necks, twenty
arms, fiery hair; jackals circle, clouds roar, the sun loses its light, winds blow, the ocean rises); the father names
him. Then Kumbhakarna, Shurpanakha and Vibhishan (flowers rain at his birth). Kumbhakarna becomes the terror of the
rishis, Vibhishan lives by the Veda. Kaikasi shows Dashagriva his brother Kuber's glory; he vows to equal or surpass
him and goes with his younger brother to Gokarna for penance.
Script: scripts/011.md. New designs in cast/ramayan.json: Kaikasi, Shurpanakha. 60 fps.
    python engine/bhaag011.py preview   -> out/preview_bhaag011.jpg
    python engine/bhaag011.py           -> out/sample_bhaag011.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, GY, tree, seated as sitx
import factory as fa
from bhaag001 import petals, shadow_of, bolt
from bhaag002 import rings
from bhaag003 import pushpak, kuber_in, vedi, sparkle
from bhaag005 import quake, fire
from bhaag006 import wgrad, cloudbank, flee, walker
from bhaag009 import wind
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone named from the design file (Kaikasi and Shurpanakha are new there); rishis one-time
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
RISHI = [fa.auto("rishi", k, CASTF, f"Rishi {k}") for k in (31, 33, 35)]
for sp in CASTF + RISHI: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
RIS = tuple(s["name"].lower().replace(" ", "") for s in RISHI)

# ---------------- places, painted once
def p_toofan(c):
    """The night of the birth: storm clouds, a dimmed sun, a raging sea under a cliff with a small hut."""
    r = random.Random(1101); wgrad(c, [(0, (20, 8, 30)), (.45, (90, 30, 50)), (.62, (150, 60, 50)), (1, (16, 10, 24))], -240, H + 240)
    glow(c, 820, 520, 260, (255, 120, 60), .35); c.drawCircle(820, 520, 80, fill((120, 50, 40))); c.drawCircle(820, 520, 80, line((255, 140, 80), 4, .6))
    cloudbank(c, r, 16, 200, 760, (50, 24, 50), .85)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1000, W + 240, H + 240), fill((24, 30, 60)))
    for i in range(14): y = 1010 + i * 24; x = r.uniform(-200, 800); c.drawLine(x, y, x + r.uniform(200, 500), y + 4, line((150, 170, 220), 4, .35))
    shape(c, smooth([(-240, 1150), (200, 1120), (600, 1150), (880, 1220), (980, 1400), (-240, 1400)]), (56, 40, 48), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((40, 28, 36)))
    x = 130; c.drawRect(skia.Rect.MakeLTRB(x - 90, 1000, x + 90, 1170), fill((110, 76, 56)))
    shape(c, smooth([(x - 140, 1020), (x - 70, 930), (x, 900), (x + 70, 930), (x + 140, 1020)]), (120, 100, 60), 5)
def p_dharti(c):
    """The world of men by day: green plains, blue hills, a river, big sky for the Pushpak."""
    r = random.Random(1111); wgrad(c, [(0, (90, 150, 230)), (.6, (200, 230, 250)), (1, (120, 170, 90))], -240, H + 240)
    for y in (300, 620): cloudbank(c, r, 7, y, y + 120, (255, 255, 255), .8)
    mountains(c, r, 1150, 260, (120, 150, 200), (240, 246, 255)); mountains(c, r, 1250, 150, (90, 150, 110), None)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1250, W + 240, H + 240), fill((110, 170, 80)))
    c.drawPath(smooth([(-240, 1300), (300, 1280), (700, 1320), (W + 240, 1290), (W + 240, 1330), (700, 1360), (300, 1320), (-240, 1340)]), fill((90, 170, 220)))
    for x in (60, 1010): tree(c, x, 1420, 520, r, (60, 140, 70))
def p_rasatal(c):
    """Rasatal: a violet cave hall below the earth, glowing crystals, a dark throne of rock far back."""
    r = random.Random(1121); wgrad(c, [(0, (14, 6, 30)), (.6, (60, 26, 80)), (1, (20, 10, 30))], -240, H + 240)
    for i in range(16): x = -200 + i * 100; L = r.uniform(120, 340); c.drawPath(poly([(x - 40, -240), (x, -240 + L), (x + 40, -240)]), fill((40, 20, 60)))
    for x in (60, 1020):
        shape(c, poly([(x - 60, 1400), (x - 50, 500), (x + 50, 500), (x + 60, 1400)]), (70, 40, 90), 5)
    glow(c, 540, 820, 500, (180, 90, 255), .3)
    for _ in range(14):
        x, y, k = r.uniform(-100, W + 100), r.uniform(1100, 1380), r.uniform(.6, 1.3); glow(c, x, y - 30 * k, 90 * k, (170, 110, 255), .4)
        c.drawPath(poly([(x - 20 * k, y), (x - 8 * k, y - 90 * k), (x + 4 * k, y - 110 * k), (x + 18 * k, y)]), fill((190, 140, 255)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((34, 20, 46)))
def p_saanjh(c):
    """Vishrava's hermitage at dusk: orange-violet sky, a thatched hut, a banyan, the evening star."""
    r = random.Random(1131); wgrad(c, [(0, (60, 40, 110)), (.5, (240, 120, 90)), (.68, (255, 190, 110)), (1, (90, 60, 50))], -240, H + 240)
    glow(c, 300, 1050, 300, (255, 200, 120), .6); c.drawCircle(300, 1080, 90, fill((255, 170, 90)))
    c.drawCircle(860, 260, 8, fill((255, 255, 240))); glow(c, 860, 260, 40, (255, 255, 240), .6)
    mountains(c, r, 1180, 200, (110, 70, 110), None)
    tree(c, 1060, 1420, 900, r, (70, 90, 60))
    x = 120; c.drawRect(skia.Rect.MakeLTRB(x - 130, 1080, x + 130, 1380), fill((170, 120, 80)))
    for y in range(1090, 1380, 28): c.drawLine(x - 130, y, x + 130, y, line((130, 90, 60), 4))
    shape(c, smooth([(x - 190, 1100), (x - 110, 970), (x, 920), (x + 110, 970), (x + 190, 1100)]), (170, 140, 80), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((110, 80, 60)))
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1400, 1900); c.drawLine(x, y, x + 40, y, line((80, 56, 40), 4, .6))
def p_chandra(c):
    """The same hermitage after dusk: deep blue night, a big soft moon with a bright star near it (Rohini)."""
    r = random.Random(1141); wgrad(c, [(0, (10, 14, 50)), (.6, (50, 60, 120)), (1, (30, 30, 50))], -240, H + 240); stars(c, r, 90, 900)
    glow(c, 760, 420, 380, (220, 230, 255), .5); c.drawCircle(760, 420, 110, fill((246, 244, 230)))
    c.drawCircle(930, 340, 10, fill((255, 230, 230))); glow(c, 930, 340, 60, (255, 200, 200), .7)
    mountains(c, r, 1180, 200, (40, 50, 90), None)
    tree(c, 40, 1420, 900, r, (30, 60, 60))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((40, 40, 60)))
def p_kutir(c):
    """Inside the hut at night: mud walls, a lamp niche, a straw mat."""
    r = random.Random(1151); wgrad(c, [(0, (60, 34, 30)), (.7, (140, 90, 60)), (1, (70, 44, 34))], -240, H + 240)
    for y in range(-200, 1380, 70): c.drawLine(-240, y + r.uniform(-6, 6), W + 240, y + r.uniform(-6, 6), line((110, 70, 50), 4, .5))
    shape(c, smooth([(820, 760), (820, 640), (880, 580), (940, 640), (940, 760)]), (70, 40, 30), 5); glow(c, 880, 700, 260, (255, 200, 110), .7)
    c.drawPath(smooth([(860, 720), (880, 670), (900, 720)]), fill((255, 230, 120)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((100, 70, 50)))
    c.drawPath(poly([(160, 1420), (920, 1420), (980, 1500), (100, 1500)]), fill((200, 170, 100)))
def p_phool(c):
    """Dawn after the storm: pink-gold sky, the sea calm again, a field of flowers."""
    r = random.Random(1161); wgrad(c, [(0, (120, 90, 190)), (.5, (255, 170, 180)), (.7, (255, 220, 170)), (1, (120, 160, 90))], -240, H + 240)
    glow(c, 540, 900, 600, (255, 240, 200), .7); cloudbank(c, r, 8, 300, 600, (255, 230, 230), .7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1000, W + 240, 1200), fill((120, 160, 210)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1200, W + 240, H + 240), fill((120, 170, 90)))
    for _ in range(60):
        x, y = r.uniform(-200, W + 200), r.uniform(1220, 1900); g = r.choice([(255, 255, 255), (255, 200, 80), (250, 120, 160)])
        for k in range(5): a = k * 2 * pi / 5; c.drawCircle(x + cos(a) * 8, y + sin(a) * 5, 6, fill(g))
def p_kaal(c):
    """Dark red forest of the three worlds: dead trees, smoke, a blood-orange moon (no blood)."""
    r = random.Random(1171); wgrad(c, [(0, (30, 8, 20)), (.6, (130, 40, 40)), (1, (30, 12, 20))], -240, H + 240)
    glow(c, 820, 400, 260, (255, 140, 70), .5); c.drawCircle(820, 400, 90, fill((240, 120, 60)))
    for x in (-60, 200, 980, 1180):
        c.drawLine(x, 1400, x + 20, 700, line((30, 14, 20), 26))
        for k in range(4): c.drawLine(x + 10, 1000 - k * 70, x + (90 + k * 20) * (1 if k % 2 else -1), 880 - k * 80, line((30, 14, 20), 10))
    cloudbank(c, r, 8, 1000, 1250, (90, 40, 50), .5)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1390, W + 240, H + 240), fill((50, 24, 30)))
def p_ved(c):
    """Bright hermitage morning: palm-leaf books on a stand, a tulsi, gentle gold light."""
    r = random.Random(1181); wgrad(c, [(0, (150, 210, 250)), (.6, (255, 246, 210)), (1, (150, 190, 120))], -240, H + 240)
    glow(c, 540, 700, 600, (255, 250, 220), .8)
    mountains(c, r, 1150, 220, (160, 200, 220), (255, 255, 255))
    tree(c, -20, 1420, 820, r, (70, 150, 80))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((150, 180, 110)))
    x = 920; shape(c, poly([(x - 70, 1380), (x - 50, 1260), (x + 50, 1260), (x + 70, 1380)]), (200, 120, 80), 5)
    for k in range(5): c.drawCircle(x - 40 + k * 20, 1220 - abs(k - 2) * 20, 22, fill((60, 150, 70)))
def p_aangan(c):
    """The family hermitage in the forest at noon, open sky above for the passing Pushpak."""
    r = random.Random(1191); wgrad(c, [(0, (70, 130, 220)), (.55, (190, 220, 250)), (1, (140, 160, 100))], -240, H + 240)
    cloudbank(c, r, 6, 200, 380, (255, 255, 255), .7)
    mountains(c, r, 1200, 200, (110, 150, 170), None)
    for x in (-40, 1120): tree(c, x, 1420, 840, r, (50, 120, 60))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((170, 140, 90)))
    x = 900; c.drawRect(skia.Rect.MakeLTRB(x - 110, 1150, x + 110, 1380), fill((160, 110, 70)))
    shape(c, smooth([(x - 170, 1170), (x - 90, 1060), (x, 1020), (x + 90, 1060), (x + 170, 1170)]), (160, 130, 70), 5)
def p_krodh(c):
    """Dashagriva's vow: black-red sky split by a gold glow far away (Kuber's glory he wants)."""
    r = random.Random(1201); wgrad(c, [(0, (10, 4, 14)), (.6, (90, 20, 30)), (1, (20, 6, 14))], -240, H + 240); stars(c, r, 40, 600)
    glow(c, 860, 340, 300, (255, 210, 110), .5)
    shape(c, smooth([(-240, 1400), (-100, 1100), (200, 1000), (500, 1080), (800, 980), (W + 240, 1100), (W + 240, 1400)]), (40, 14, 24), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1390, W + 240, H + 240), fill((30, 10, 16)))
def p_gokarna(c):
    """Gokarna: a holy shore hermitage, a small shrine on a rock, the western sea, green hills."""
    r = random.Random(1211); wgrad(c, [(0, (80, 120, 200)), (.55, (250, 200, 150)), (1, (90, 130, 110))], -240, H + 240)
    glow(c, 900, 900, 260, (255, 220, 150), .6); c.drawCircle(900, 920, 70, fill((255, 210, 120)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 980, W + 240, 1250), fill((60, 110, 170)))
    for i in range(10): y = 990 + i * 24; x = r.uniform(-200, 900); c.drawLine(x, y, x + r.uniform(150, 400), y, line((220, 230, 250), 3, .5))
    shape(c, smooth([(-240, 1000), (-100, 780), (100, 700), (260, 820), (380, 1000), (300, 1250), (-240, 1250)]), (70, 120, 80), 6)
    x = 120; shape(c, poly([(x - 60, 760), (x - 60, 680), (x - 30, 620), (x, 580), (x + 30, 620), (x + 60, 680), (x + 60, 760)]), (240, 220, 190), 5)
    c.drawLine(x, 580, x, 540, line((200, 60, 40), 4)); c.drawPath(poly([(x, 540), (x + 40, 550), (x, 562)]), fill((240, 120, 40)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1250, W + 240, H + 240), fill((210, 190, 140)))
def p_tap(c):
    """End: a ring of fires on a dark mountain top, a faint lotus glow high above."""
    r = random.Random(1221); wgrad(c, [(0, (8, 6, 30)), (.6, (50, 20, 60)), (1, (20, 10, 20))], -240, H + 240); stars(c, r, 100, 900)
    glow(c, 540, 200, 300, (255, 220, 160), .3)
    shape(c, smooth([(-240, 1500), (100, 1250), (400, 1180), (700, 1200), (1000, 1280), (W + 240, 1500)]), (36, 24, 40), 6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1450, W + 240, H + 240), fill((30, 20, 30)))

# ---------------- things
def baby(c, x, y, k, T, skin, cloth, hair=None, a=1.):
    """A child wrapped in cloth, eyes closed; light only around it, never on the face."""
    c.save(); c.translate(x, y); c.scale(k, k)
    shape(c, oval(0, 0, 110, 60), cloth, 5); shape(c, oval(-66, -22, 46), skin, 5)
    if hair: c.drawPath(smooth([(-108, -36), (-90, -70), (-60, -76), (-30, -56)], False), line(hair, 14))
    for e in (-84, -58): c.drawPath(smooth([(e - 7, -30), (e, -26), (e + 7, -30)], False), line(INK, 3))
    c.drawPath(smooth([(-20, -46), (60, -36), (100, 16)], False), line(mix(cloth, INK, .4), 8)); c.restore()
def baby10(c, x, y, k, T):
    """Dashagriva as a newborn: a dark bundle with a fan of ten small heads, fiery red hair, dark-red light around."""
    c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, -60, 300, (200, 40, 50), .5 + .15 * sin(T * 5))
    sk = (96, 74, 96); hr = (250, 80, 40)
    shape(c, oval(0, 10, 130, 66), (110, 30, 44), 5)
    for i in range(4): c.drawPath(smooth([(-120 + i * 70, 30), (-90 + i * 70, 60), (-70 + i * 70, 40)], False), line(mix(sk, INK, .2), 12))
    side = sorted([(-1) ** i * (i // 2 + 1) for i in range(9)], key=lambda q: -abs(q))
    for q in side + [0]:
        hx, hy, R = q * 30, -40 - (5 - abs(q)) * 10, 30 if q else 40
        c.drawPath(smooth([(hx - R, hy - R * .4), (hx - R * .5, hy - R * 1.4), (hx, hy - R * 1.1), (hx + R * .5, hy - R * 1.5), (hx + R, hy - R * .4)]), fill(hr))
        shape(c, oval(hx, hy, R), sk if q else mix(sk, (120, 90, 100), .3), 4)
        for e in (-.35, .35): c.drawPath(smooth([(hx + e * R - 6, hy - 2), (hx + e * R, hy + 3), (hx + e * R + 6, hy - 2)], False), line(INK, 3))
    c.restore()
def cradle(c, x, y, T, inner, k=1.):
    """A rocking wooden cradle; inner(c) draws the child at (0, 130) inside it."""
    a = 4 * sin(T * 2.2); c.save(); c.translate(x, y); c.scale(k, k)
    for d in (-1, 1): c.drawLine(d * 150, 0, d * 110, -230, line((170, 120, 70), 12))
    c.drawLine(-120, -226, 120, -226, line((170, 120, 70), 12)); c.translate(0, -226); c.rotate(a)
    for d in (-1, 1): c.drawLine(d * 100, 0, d * 110, 150, line((200, 160, 100), 4))
    inner(c); shape(c, smooth([(-160, 130), (160, 130), (130, 196), (-130, 196)]), (170, 100, 50), 5); c.restore()
def jackal(c, x, y, k, d, T, ph=0.):
    """A dark jackal running, a fiery glow at its jaws (an omen)."""
    c.save(); c.translate(x, y); c.scale(k * d, k); g = (60, 44, 40); w = sin(T * 14 + ph)
    for lx, s in ((-60, 1), (-40, -1), (50, 1), (70, -1)): c.drawLine(lx, -60, lx + 30 * w * s, 0, line(g, 12))
    shape(c, smooth([(-90, -70), (-40, -100), (50, -100), (90, -80), (80, -50), (-80, -46)]), g, 4)
    c.drawPath(smooth([(-90, -70), (-150, -60 + 14 * w), (-180, -40)], False), line(g, 18))
    shape(c, smooth([(80, -90), (110, -120), (150, -110), (190, -96), (150, -80), (100, -70)]), g, 4)
    c.drawPath(poly([(104, -116), (110, -160), (126, -118)]), fill(g)); c.drawCircle(140, -104, 5, fill((255, 220, 90)))
    glow(c, 196, -94, 50, (255, 120, 40), .8); c.restore()
def gongs(c, T, a=1.):
    """Celestial gongs: gold rings ringing high in the sky."""
    for x, y, ph in ((220, 380, 0.), (860, 330, .4), (540, 240, .7)):
        glow(c, x, y, 80, (255, 230, 150), .4 * a); c.drawCircle(x, y, 36, fill((250, 200, 70), a)); c.drawCircle(x, y, 14, fill((200, 140, 40), a))
        for i in range(2): u = (T * 1.2 + ph + i * .5) % 1; c.drawCircle(x, y, 40 + 120 * u, line((255, 240, 170), 5, .6 * (1 - u) * a))
def waves(c, T, y=1100, a=1., amp=60):
    """Rising storm waves with white crests."""
    for i in range(3):
        yy = y + i * 60; pts = [(-240 + j * 80, yy - amp * (.5 + .5 * sin(T * 3 + j * .9 + i))) for j in range(20)]
        c.drawPath(poly(pts + [(W + 240, H), (-240, H)]), fill(mix((30, 40, 80), (60, 80, 130), i / 3), a))
        for px, py in pts[::2]: c.drawCircle(px, py, 12, fill((230, 240, 255), .6 * a))
def book(c, x, y, k=1.):
    """A palm-leaf manuscript."""
    c.save(); c.translate(x, y); c.scale(k, k); shape(c, poly([(-70, -16), (70, -16), (70, 16), (-70, 16)]), (220, 190, 120), 4)
    for q in (-6, 6): c.drawLine(-60, q, 60, q, line((120, 80, 40), 3)); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    hits = [.25, 1.6, 3.1]; sx, sy = punchcam(t, [(h, 1.0) for h in hits]); c.translate(sx, sy); qx, qy = quake(t, 6); c.translate(qx, qy)
    u = ss(t / D); cam(c, 1.0 + .12 * u, 540, 1020); bg(c, "toofan", p_toofan, 30 * u)
    c.drawPaint(fill((0, 0, 0), .35 * ss(t / 1.5)))                                 # the sun loses its light
    g = ss(t / 2.); c.save(); c.translate(0, 120 * (1 - g))
    shadow_of(c, lambda: stand(c, "ravan", "roar", 640, T, .74, -1, 1060, weapon=False, shadow=False), a=.9, rim=(255, 70, 50)); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-600, -600, W + 600, 1135)); waves(c, T, 1030, 1., 40 + 30 * u); c.restore()
    wind(c, T, 22, 11, .5, -1)
    aura(c, 400, 1150, T, 340, (200, 40, 60)); cradle(c, 400, 1400, T * 2, lambda q: baby10(q, 0, 130, 1.1, T), 1.3)
    for i, h in enumerate(hits):
        if h <= t < h + .5: bolt(c, T, i * 5 + 3, 300 + 300 * i, -200, 900, 1 - (t - h) / .5)
        c.drawPaint(fill((230, 230, 255), .35 * max(0., 1 - abs(t - h) / .1)))
    vig(c)
def s_dekha(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "dharti", p_dharti, -40 * u)
    stop = D * .4; q = ss(t / stop); px = 1300 - 900 * ss(t / (D * .75))
    pushpak(c, px, 560, .42, T, kuber_in(T), tilt=-4)
    sparkle(c, T, 10, 7, px - 200, px + 200, 300, 600)
    if t < stop:
        walker(c, "sumali", 300 + 140 * q, T, .72, 1, GY + 10, "n", 5.); walker(c, "kaikasi", 90 + 140 * q, T + .3, .64, 1, GY + 20, "n", 5.)
    else:
        stand(c, "sumali", "stagger" if t < stop + .6 else "point", 440, T, .72, 1, GY + 10, weapon=False, head=-28, mood="n")
        stand(c, "kaikasi", "stand", 210, T, .64, 1, GY + 20, weapon=False, head=-20)
        burst(c, 540, 600, t - stop, 200, (255, 250, 200))
    vig(c)
def s_sumali(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .08 * u, 540, 1020); bg(c, "rasatal", p_rasatal, 30 - 40 * u)
    aura(c, 300, 1000, T, 340, (170, 90, 255))
    stand(c, "sumali", "talk" if t < D * .35 else "point", 290 + 20 * sin(T * .8), T, .9, 1, GY + 10, talk=tk.get("SU", 0), weapon=False, head=-6 if t < D * .3 else 6)
    stand(c, "kaikasi", "namaste" if t > D * .55 else "stand", 860, T, .88, -1, GY + 20, weapon=False, head=16)
    sparkle(c, T, 10, 13, 100, 1000, 900, 1300); vig(c)
def s_saanjh(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 560, 1020); bg(c, "saanjh", p_saanjh, 40 - 60 * u)
    aura(c, 800, 1000, T, 360 + 30 * sin(T * 4), (255, 150, 60))               # the muni like a fourth fire
    for i, dx in enumerate((-120, 0, 120)): fire(c, 640 + dx, 1400, .5, T + i)
    stand(c, "vishrava", "namaste", 880, T, .9, -1, GY + 10, weapon=False, head=6)
    w = sin(T * 5)
    stand(c, "kaikasi", "stand", 260 + 120 * ss(t / 1.2), T, .86, 1, GY + 20, weapon=False, head=22, a1u=18, a1f=60, a2u=10, a2f=50, f1x=60 + 26 * w, f1y=max(0., 10 * w))
    embers(c, T, 20, (255, 170, 70)); vig(c)
def s_vs1(c, t, D, tk, T):
    u = ss(t / D); qx, qy = quake(t, 5 if t > D * .55 else 0); c.translate(qx, qy); cam(c, 1.18 + .1 * u, 700, 960); bg(c, "saanjh", p_saanjh, -60, -20)
    c.drawPaint(fill((140, 20, 30), .3 * ss((t - D * .4) / 1.)))
    aura(c, 800, 950, T, 380 + 120 * ss((t - D * .5) / .6), (255, 90, 50))
    fire(c, 600, 1400, .55 + .25 * ss((t - D * .5) / .5), T)
    stand(c, "vishrava", "talk" if t < D * .5 else "point", 840, T, .92, -1, GY + 10, talk=tk.get("VS", 0), weapon=False, mood="angry" if t > D * .5 else "n")
    stand(c, "kaikasi", "stand", 380, T, .86, 1, GY + 20, weapon=False, head=22, a1u=18, a1f=60)
    embers(c, T, 30, (255, 120, 60)); vig(c)
def s_vinti(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.12 + .06 * u, 500, 1040); bg(c, "saanjh", p_saanjh, 60, -10)
    k = ss(t / .7); fire(c, 620, 1400, .45, T)
    stand(c, "kaikasi", "kneel" if k > .5 else "stand", 380, T, .9, 1, GY + 20, talk=tk.get("KK", 0), weapon=False, mood="sad", head=6, a1u=42, a1f=140, a2u=38, a2f=138)
    stand(c, "vishrava", "stand", 790, T, .92, -1, GY + 10, weapon=False, head=10)
    for i in range(4): y = 900 - ((T * 60 + i * 120) % 500); c.drawCircle(380 + 30 * sin(T * 2 + i), y, 6, fill((255, 230, 200), .6))
    vig(c)
def s_vs2(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .08 * u, 560, 1000); bg(c, "chandra", p_chandra, -30 * u, 20 * u)
    rings(c, 760, 420, t, (230, 236, 255), 3, 600, 300, 6)
    aura(c, 720, 1000, T, 360, (200, 220, 255))
    stand(c, "vishrava", "talk" if t < D * .5 else "namaste", 720, T, .92, -1, GY + 10, talk=tk.get("VS", 0), weapon=False, a1u=110 if t < D * .5 else 42, a1f=150 if t < D * .5 else 140)
    stand(c, "kaikasi", "namaste", 330, T, .86, 1, GY + 20, weapon=False, head=12)
    sparkle(c, T, 10, 27, 100, 1000, 200, 800); vig(c)
def s_janm(c, t, D, tk, T):
    qx, qy = quake(t, 5); c.translate(qx, qy); u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1080); bg(c, "toofan", p_toofan, -60 + 40 * u)
    c.drawPaint(fill((10, 0, 20), .35)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-600, -600, W + 600, 1135)); waves(c, T, 1030, 1., 40); c.restore()
    cx, cy = 540, 1300
    js = [(cos(T * 1.6 + i * 2.1), sin(T * 1.6 + i * 2.1), i) for i in range(3)]
    for a, b, i in sorted(js, key=lambda q: q[1]):
        if b < 0: jackal(c, cx + 400 * a, cy + 40 + 80 * b, 1.0 + .2 * b, -1 if -sin(T * 1.6 + i * 2.1) < 0 else 1, T, i)
    aura(c, cx, cy - 150, T, 380, (190, 30, 50)); cradle(c, cx, cy + 100, T, lambda q: baby10(q, 0, 130, 1.1, T), 1.35)
    for a, b, i in sorted(js, key=lambda q: q[1]):
        if b >= 0: jackal(c, cx + 400 * a, cy + 40 + 80 * b, 1.0 + .2 * b, -1 if -sin(T * 1.6 + i * 2.1) < 0 else 1, T, i)
    if int(t * 2) % 3 == 0: bolt(c, T, int(t * 2), 200 + 600 * ((int(t * 2) * 7) % 2), -200, 800, .7)
    wind(c, T, 16, 5, .4, -1); vig(c)
def s_naam(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .08 * u, 560, 1060); bg(c, "kutir", p_kutir, 20 * u)
    aura(c, 400, 1080, T, 320, (200, 40, 60)); cradle(c, 400, 1400, T, lambda q: baby10(q, 0, 130, 1.1, T), 1.2)
    stand(c, "vishrava", "talk" if t < D * .4 else "point", 800, T, .92, -1, GY + 10, talk=tk.get("VS", 0), weapon=False, a1u=110 + 10 * sin(T * 2), a1f=150)
    stand(c, "kaikasi", "namaste", 110, T, .84, 1, GY + 20, weapon=False, head=12)
    if t > D * .45: rings(c, 400, 1080, t - D * .45, (255, 200, 120), 3, 600, 400, 8)
    vig(c)
def s_bhai(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.15 + .05 * u, 540, 1180); bg(c, "phool", p_phool, -40 * u)
    KS, SH, VB = rig.CAST["kumbhkaran"], rig.CAST["shurpanakha"], rig.CAST["vibhishan"]
    for i, (x, k, sp, hair, g) in enumerate(((250, 1.25, KS, (96, 62, 40), (150, 150, 140)), (540, .9, SH, (150, 40, 30), (200, 90, 30)), (830, .95, VB, (60, 44, 50), (255, 240, 200)))):
        a = ss((t - i * D * .22) / .5)
        if a <= 0: continue
        c.saveLayerAlpha(None, int(255 * a))
        if i == 2: aura(c, x, 1150, T, 320, (255, 230, 160))
        cradle(c, x, 1420, T + i, lambda q, sp=sp, hair=hair, k=k: baby(q, 0, 130, k, T, sp["skin"], sp["cloth"] if i < 2 else (250, 246, 230), hair), 1.0)
        c.restore()
    v = ss((t - D * .55) / .5)
    if v > 0: gongs(c, T, v); petals(c, T, int(50 * v), 23)
    vig(c)
def s_bade(c, t, D, tk, T):
    half = D * .5
    if t < half:
        u = ss(t / half); qx, qy = quake(t, 7 * abs(sin(t * 3))); c.translate(qx, qy); cam(c, 1.0 + .08 * u, 540, 1020); bg(c, "kaal", p_kaal, 40 * u)
        for i in range(3): flee(c, RIS[i], 600 + i * 150 + 90 * t, T + i * .3, .5, 1, GY + 10 + (i % 2) * 14)
        stand(c, "kumbhkaran", "roar" if (t % 1.2) < .6 else "guard", 300 + 80 * u, T, .72, 1, GY + 20, mood="angry", weapon=False)
        dust(c, 300 + 80 * u, GY + 30, T, 10, 500, (140, 80, 70), 3); embers(c, T, 20, (255, 120, 60))
    else:
        u = ss((t - half) / half); cam(c, 1.04 + .06 * u, 540, 1020); bg(c, "ved", p_ved, -40 * u)
        aura(c, 480, 1000, T, 360, (255, 240, 180))
        stand(c, "vibhishan", "namaste" if (t - half) > half * .5 else "stand", 480, T, .9, 1, GY + 10, weapon=False, head=14, a1u=60, a1f=120)
        book(c, 640, 1120 + 6 * sin(T * 2), 1.0); petals(c, T, 16, 31); sparkle(c, T, 8, 41, 300, 800, 600, 1000)
    c.drawPaint(fill((255, 255, 255), .6 * max(0., 1 - abs(t - half) / .12))); vig(c)
def s_taana(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "aangan", p_aangan, 30 * u)
    px = 1200 - 700 * ss(t / D); pushpak(c, px, 520, .4, T, kuber_in(T)); sparkle(c, T, 10, 9, px - 200, px + 200, 260, 560)
    for i in range(10): a = i * pi / 5 + T * .4; c.drawPath(poly([(px, 400), (px + cos(a) * 900, 400 + sin(a) * 900), (px + cos(a + .06) * 900, 400 + sin(a + .06) * 900)]), fill((255, 250, 210), .12))
    stand(c, "kaikasi", "point" if t < D * .55 else "talk", 250, T, .86, 1, GY + 20, talk=tk.get("KK", 0), weapon=False, head=-18 if t < D * .55 else 4, a1u=140 if t < D * .55 else 50, a1f=150 if t < D * .55 else 120)
    stand(c, "ravan", "stand" if t < D * .55 else "guard", 720, T, .78, -1 if t > D * .55 else 1, GY + 20, weapon=False, head=-24 if t < D * .55 else 0, mood="angry" if t > D * .55 else "n")
    vig(c)
def s_pran(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .45, 1.1)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.12 + .1 * u, 520, 980); bg(c, "krodh", p_krodh, -40 * u)
    pushpak(c, 860, 330, .14, T)
    aura(c, 480, 900, T, 400 + 160 * ss((t - D * .4) / .5), (255, 70, 40))
    stand(c, "ravan", "talk" if t < D * .4 else "roar" if t < D * .7 else "hero", 480, T, .9, 1, GY + 20, talk=tk.get("RV", 0), weapon=False, mood="angry")
    if t > D * .45: rings(c, 480, 900, t - D * .45, (255, 140, 80), 3, 700, 600, 10)
    embers(c, T, 50, (255, 120, 50)); vig(c)
def s_gokarna(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "gokarna", p_gokarna, -50 * u)
    walker(c, "ravan", 450 + 150 * u, T, .74, 1, GY + 20, "angry", 5.)
    walker(c, "vibhishan", 90 + 150 * u, T + .4, .66, 1, GY + 10, "n", 5.)
    for i in range(10): x = (i * 130 - T * 40) % 1300 - 100; c.drawLine(x, 1000 + i * 22, x + 70, 1002 + i * 22, line((240, 240, 255), 3, .4))
    petals(c, T, 12, 51); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 540, 1000); bg(c, "tap", p_tap, 0, 30 - 60 * u)
    for i, (x, y) in enumerate(((240, 1330), (840, 1330), (330, 1200), (750, 1200))): fire(c, x, y, .5, T + i)
    g = ss(t / 1.2); c.save(); c.translate(0, 120 * (1 - g))
    shadow_of(c, lambda: stand(c, "ravan", "hero", 540, T, 1.0, 1, 1260, weapon=False, shadow=False, a1u=170, a1f=180, a2u=160, a2f=176, f1y=60, f1x=0), a=.95, rim=(255, 120, 60)); c.restore()
    v = ss((t - 1.) / 1.); glow(c, 540, 160, 300, (255, 230, 170), .5 * v); rings(c, 540, 160, t, (255, 240, 180), 3, 500, 300, 6)
    embers(c, T, 40, (255, 160, 70)); vig(c); c.drawPaint(fill((6, 4, 20), .4 * ss((t - 3.2) / .5)))

N, SU, VS, KK, RV = (S, "+2%", "+0Hz"), (M, "-4%", "-28Hz"), (M, "-2%", "-6Hz"), (S, "+0%", "+18Hz"), (M, "+2%", "-22Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "जब रावण जन्मा, सूरज बुझ गया, समुद्र उफन उठा! आखिर क्यों?", "Jab *Ravan* janma, suraj bujh gaya, *samudra* uphan utha! Aakhir kyon?", pad=.3),
 L("dekha", "N", N, "पाताल से निकले सुमाली ने पुष्पक में चमकते कुबेर को देखा।", "Patal se nikle *Sumali* ne *Pushpak* mein chamakte Kuber ko dekha.", pad=.3),
 L("sumali", "SU", SU, "बेटी कैकसी, मुनि विश्रवा को वर लो! तुम्हारे पुत्र भी कुबेर जैसे तेजस्वी होंगे।", "Beti *Kaikasi*, Muni *Vishrava* ko var lo! Tumhare putra bhi Kuber jaise tejasvi honge.", pad=.3),
 L("saanjh", "N", N, "कैकसी साँझ के समय पहुँची, जब मुनि अग्निहोत्र कर रहे थे, और नज़रें झुकाए खड़ी रही।", "Kaikasi *saanjh* ke samay pahunchi, jab Muni *agnihotra* kar rahe the, aur nazrein jhukaaye khadi rahi.", pad=.3),
 L("vs1", "VS", VS, "तुम असमय आई हो, तुम्हारे पुत्र क्रूर राक्षस होंगे!", "Tum *asamay* aayi ho, tumhare putra *krur* rakshas honge!", pad=.3),
 L("vinti", "KK", KK, "हे मुनि, ऐसे पुत्र नहीं चाहिए! कृपा कीजिए।", "He Muni, aise putra *nahi chahiye!* *Kripa* kijiye.", pad=.3),
 L("vs2", "VS", VS, "तुम्हारा सबसे छोटा पुत्र मेरे जैसा धर्मात्मा होगा।", "Tumhara sabse *chhota* putra mere jaisa *dharmatma* hoga.", pad=.3),
 L("janm", "N", N, "फिर जन्मा दस गर्दन, बीस भुजाओं वाला बालक, और सियार उसके चारों ओर घूमने लगे!", "Phir janma *das gardan*, bees bhujaon wala baalak, aur *siyaar* uske chaaron or ghoomne lage!", pad=.3),
 L("naam", "VS", VS, "इसकी दस ग्रीवाएँ हैं, यह दशग्रीव कहलाएगा!", "Iski das greevaayein hain, yeh *Dashagreev* kahlaayega!", pad=.3),
 L("bhai", "N", N, "फिर कुम्भकर्ण, शूर्पणखा, और सबसे छोटे विभीषण जन्मे, जिन पर फूल बरसे!", "Phir *Kumbhakarna*, Shurpanakha, aur sabse chhote *Vibhishan* janme, jin par phool barse!", pad=.3),
 L("bade", "N", N, "कुम्भकर्ण ऋषियों का काल बना, पर विभीषण वेद और धर्म में लगे रहे।", "Kumbhakarna *rishiyon* ka kaal bana, par Vibhishan *Ved* aur dharm mein lage rahe.", pad=.3),
 L("taana", "KK", KK, "बेटा, अपने भाई कुबेर का तेज देखो, और अपनी दशा! उनके जैसे बनो।", "Beta, apne bhai *Kuber* ka tej dekho, aur apni *dasha!* Unke jaise bano.", pad=.3),
 L("pran", "RV", RV, "मैं सच कहता हूँ, मैं अपने भाई के बराबर, बल्कि उससे भी बड़ा बनूँगा!", "Main sach kehta hoon, main apne bhai ke *barabar*, balki usse bhi *bada* banoonga!", pad=.3),
 L("gokarna", "N", N, "जलन से भरा दशग्रीव, तप करने गोकर्ण चल पड़ा!", "Jalan se bhara Dashagreev, *tap* karne *Gokarna* chal pada!", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण की तपस्या और वरदान!", "Agle bhaag mein: Ravan ki *tapasya* aur *vardaan!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, dekha=1, sumali=1, saanjh=0, vs1=2, vinti=1, vs2=0, janm=3, naam=2, bhai=1, bade=2, taana=1, pran=3, gokarna=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .3), (73, .2), (98, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .27 * q + f))
    sc = [196, 220, 233, 294, 311, 392, 440]; r = random.Random(29)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 360 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            for h in (.25, 1.6, 3.1): au.add(f, s + h, boom(1.2), .7)
            for i in range(int(D / .4)): wh(s + i * .4, .15, .45)
        if n == "dekha": au.add(f, s + D * .4, au.sweep(400, 1200, 1.0, 3), .2)
        if n == "sumali": au.add(f, s + .2, au.sweep(300, 120, 1.5, 2), .2)
        if n == "saanjh":
            for i in range(3): au.add(f, s + .4 + i * D / 4, au.bell(660, 1.0), .12)
        if n == "vs1": au.add(f, s + D * .5, boom(1.0), .5)
        if n == "vs2":
            for i in range(3): au.add(f, s + .3 + i * D / 4, au.bell(1320, .8), .1)
        if n == "janm":
            au.add(f, s + .1, boom(1.4), .7)
            for i in range(int(D / .5)): wh(s + i * .5, .15, .5)
        if n == "naam": au.add(f, s + D * .45, boom(1.0), .5)
        if n == "bhai":
            for i in range(4): au.add(f, s + D * .55 + i * .35, au.bell(880, 1.0), .16)
        if n == "bade": au.add(f, s + .3, boom(.9), .5); au.add(f, s + D * .5, au.bell(1320, 1.0), .15)
        if n == "taana": au.add(f, s + .3, au.sweep(500, 1300, 1.0, 3), .15)
        if n == "pran": au.add(f, s + D * .45, boom(1.4), .8)
        if n == "gokarna":
            for i in range(int(D / .9)): wh(s + i * .9, .06, .7)
        if n == "end": au.add(f, s + .2, boom(1.4), .6); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag011", LINES, SH, ("RAMAYAN  |  BHAAG 11", "RAVAN KA JANM"), mus, fx)
