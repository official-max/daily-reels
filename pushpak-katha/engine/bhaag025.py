"""Ramayan bhaag 25 (Uttar kaand, sarg 23): Ravan and the sons of Varuna. After overcoming Yama, Ravana rejoins his
followers; with Marica at their head they hail him and take their places in Pushpaka. He descends into Varuna's watery
region, reaches Bhogavati (Vasuki's city of gems) and subdues the Nagas. He challenges the Nivatakavacas, Daityas
protected by Brahma; the fight lasts a year with no victor. Brahma comes in his marvellous chariot: Ravana cannot be
overcome by Gods or Asuras, nor can you be destroyed; be friends. Before the fire Ravana becomes their friend, stays a
year, studies a hundred magics and masters one. At Ashma he slays his brother-in-law Vidyujjihva, Shurpanakha's
consort. He sees Surabhi, whose milk forms the Kshiroda ocean, and circumambulates her. At Varuna's palace (many
cataracts, like an autumn cloud) he strikes down the leaders: "Tell your King Ravana has come for battle; fight, or
say 'I am defeated'". Varuna's sons come out in chariots bright as the rising sun; Ravana's companions destroy their
army in an instant. The sons rise into the sky and with fiery shafts put Ravana to flight. Mahodara with his mace
brings their chariots down. Without cars they hold the sky, but Ravana's hail of missiles exhausts them; they fall and
their followers carry them home. Varuna's counsellor: the King has gone to Brahmaloka to hear Gandharva music, why
exhaust thyself? Ravana proclaims his name and returns towards Lanka.
Script: scripts/025.md. Ravan, Marich, Brahma, Vidyujjihva, Mahodar from cast/ramayan.json; Varun's sons from bhaag 24;
Nivatakavach, Nagas, Surabhi and Varun's minister made here. 60 fps.
    python engine/bhaag025.py preview   -> out/preview_bhaag025.jpg
    python engine/bhaag025.py           -> out/sample_bhaag025.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, embers, bubbles, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
from bhaag007 import rath, baan
from bhaag008 import ghoda
import bhaag024                       # registers the whole cast file (via bhaag023), ravanbow and Varun's sons
from bhaag023 import agni, flash, deck
from bhaag024 import VARUNP, baans, fade, fy, p_raakh
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: main ones from the design file (Mahodar added there in this part); one-time ones made here
CASTF = fa.load()
for sp in CASTF: rig.CAST.setdefault(sp["name"].lower().replace(" ", ""), fa.make(sp))
NIVAT = []
for i, w in enumerate(("trishul", "gada")):
    k = f"nivat{i}"; sp = fa.auto("rakshas", 2501 + i, CASTF, k)
    sp.update(top="kavach", crown="helmet", cloth=[150, 110, 30], edge=[255, 220, 90], jewel=[255, 220, 90], weapon=w, skin=[[70, 60, 110], [100, 60, 90]][i], eyes="fierce")
    rig.CAST[k] = fa.make(sp); NIVAT.append(k)
VMANTRI = dict(kind="human", name="Varun-mantri", age="old", build="normal", skin=[120, 170, 196], hair="long", hair_rgb=[240, 240, 236], beard="long", crown="turban",
               tilak="u", eyes="wise", top="robe", lower="long", cloth=[30, 120, 130], edge=[230, 240, 250], jewel=[120, 220, 240], weapon="danda", size=1.0)
rig.CAST["vmantri"] = fa.make(VMANTRI)
JALSENA = []
for i in range(3):
    k = f"jalsena{i}"; sp = fa.auto("sainik", 2510 + i, CASTF, k); sp.update(skin=[110, 160, 190], cloth=[30, 90, 150], crown="helmet", weapon="danda"); rig.CAST[k] = fa.make(sp); JALSENA.append(k)

# ---------------- places, painted once
def p_vgagan(c):
    """Sky over Varun's ocean: deep blue above, a bright horizon, dark waves below."""
    r = random.Random(2501); wgrad(c, [(0, (20, 40, 100)), (.45, (90, 150, 210)), (.6, (230, 220, 200)), (.63, (30, 90, 140)), (1, (8, 30, 70))], -320, H + 320)
    cloudbank(c, r, 10, 300, 1050, (240, 244, 255), .55)
    for j in range(10): y = 1260 + j * 70; c.drawPath(smooth([(-320 + i * 80, y + 14 * sin(i * 1.3 + j)) for i in range(24)], False), line((160, 210, 240), 5, .45))
def p_bhogavati(c):
    """Bhogavati under the water: green-blue depth, light rays, domes and towers studded with gems."""
    r = random.Random(2502); wgrad(c, [(0, (40, 140, 160)), (.5, (16, 80, 110)), (1, (6, 30, 50))], -320, H + 320)
    for i in range(6): x = -100 + i * 250; c.drawPath(poly([(x, -320), (x + 120, -320), (x + 360, 1300), (x + 200, 1300)]), fill((200, 255, 250), .08))
    for x, h, g in ((60, 420, (60, 200, 140)), (300, 560, (90, 120, 220)), (560, 640, (40, 190, 170)), (820, 520, (160, 80, 200)), (1060, 440, (60, 180, 220))):
        shape(c, poly([(x - 110, 1320), (x - 110, 1320 - h), (x + 110, 1320 - h), (x + 110, 1320)]), mix(g, (20, 40, 60), .45), 5)
        shape(c, smooth([(x - 120, 1320 - h), (x - 90, 1320 - h - 90), (x, 1320 - h - 150), (x + 90, 1320 - h - 90), (x + 120, 1320 - h)]), g, 5)
        for j in range(4): c.drawCircle(x - 60 + j * 40, 1320 - h + 60, 12, fill((255, 230, 120) if j % 2 else (255, 80, 120)))
        for j in range(3): shape(c, poly([(x - 30, 1300 - j * 120), (x + 30, 1300 - j * 120), (x + 30, 1220 - j * 120), (x - 30, 1220 - j * 120)]), (250, 220, 120), 3)
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((40, 90, 90)))
    for i in range(30): x = r.uniform(-300, W + 300); y = r.uniform(1340, 1800); c.drawCircle(x, y, r.uniform(6, 14), fill(r.choice([(255, 80, 120), (80, 220, 255), (255, 220, 90)]), .8))
def p_rasatal(c):
    """Rasatal of the Nivatakavachas: violet cavern, gold veins in the rock, a glowing floor."""
    r = random.Random(2503); wgrad(c, [(0, (14, 8, 30)), (.5, (70, 30, 90)), (1, (30, 14, 40))], -320, H + 320)
    for i in range(9):
        x = -300 + i * 190; h = r.uniform(300, 700)
        shape(c, poly([(x - 90, -320), (x + 90, -320), (x + 20, -320 + h)]), (40, 24, 60), 4)
    mountains(c, r, 1150, 160, (60, 34, 80), None)
    for i in range(14): x = r.uniform(-300, W + 300); y = r.uniform(700, 1200); c.drawPath(smooth([(x, y), (x + 40, y - 30), (x + 90, y - 10)], False), line((240, 190, 80), 4, .6))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((70, 44, 80)))
    glow(c, 540, 1300, 700, (200, 120, 255), .25)
def p_ashma(c):
    """The city of Ashma: dark stone towers under a grey-green gloom."""
    r = random.Random(2504); wgrad(c, [(0, (20, 30, 34)), (.5, (70, 90, 90)), (1, (30, 36, 40))], -320, H + 320)
    for i in range(8):
        x = -260 + i * 220; h = r.uniform(380, 720)
        shape(c, poly([(x - 80, 1280), (x - 80, 1280 - h), (x - 40, 1280 - h - 60), (x + 40, 1280 - h - 60), (x + 80, 1280 - h), (x + 80, 1280)]), (64, 70, 74), 5)
        for j in range(3): c.drawRect(R(x - 18, 1280 - h + 40 + j * 110, x + 18, 1280 - h + 90 + j * 110), fill((230, 150, 60), .5))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((80, 84, 86)))
    for i in range(16): x = r.uniform(-300, W + 300); y = r.uniform(1280, 1800); shape(c, oval(x, y, r.uniform(30, 60), r.uniform(12, 22)), (56, 60, 62), 3)
def p_ksheer(c):
    """The milk ocean Kshiroda: pearly pink sky, a white sea with soft silver waves."""
    r = random.Random(2505); wgrad(c, [(0, (40, 60, 140)), (.4, (190, 120, 170)), (.6, (250, 200, 190)), (.62, (200, 206, 224)), (1, (176, 186, 210))], -320, H + 320)
    cloudbank(c, r, 8, 250, 700, (255, 230, 240), .45)
    for j in range(12): y = 1180 + j * 60; c.drawPath(smooth([(-320 + i * 80, y + 12 * sin(i * 1.1 + j)) for i in range(24)], False), line((190, 196, 214), 5, .6))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((190, 196, 214)))
FALLS = (90, 330, 750, 990)
def p_varun(c):
    """Varun's palace: white and cloud-like, gleaming like Kailash, with many waterfalls into a blue pool."""
    r = random.Random(2506); wgrad(c, [(0, (60, 120, 190)), (.5, (180, 220, 240)), (1, (40, 100, 150))], -320, H + 320)
    cloudbank(c, r, 12, 350, 1000, (255, 255, 255), .75, 1.0, 1.8)
    for x, h in ((90, 700), (330, 860), (540, 980), (750, 860), (990, 700)):
        shape(c, poly([(x - 100, 1280), (x - 100, 1280 - h), (x + 100, 1280 - h), (x + 100, 1280)]), (236, 244, 250), 5)
        shape(c, smooth([(x - 116, 1280 - h), (x - 70, 1280 - h - 120), (x, 1280 - h - 200), (x + 70, 1280 - h - 120), (x + 116, 1280 - h)]), (250, 252, 255), 5)
        c.drawCircle(x, 1280 - h - 210, 18, fill((80, 200, 230)))
        for j in range(3): c.drawRect(R(x - 30, 1280 - h + 80 + j * 160, x + 30, 1280 - h + 150 + j * 160), fill((80, 160, 210), .6))
    for x in FALLS: c.drawRect(R(x - 36, 500, x + 36, 1280), fill((190, 230, 250), .85))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((40, 120, 170)))
    for j in range(8): y = 1300 + j * 60; c.drawPath(smooth([(-320 + i * 80, y + 10 * sin(i * 1.4 + j)) for i in range(24)], False), line((200, 240, 255), 4, .5))
def p_bali(c):
    """Teaser: Bali's golden city in Paataal, a glowing gate under a dark-violet sky."""
    r = random.Random(2507); wgrad(c, [(0, (30, 14, 50)), (.5, (120, 60, 80)), (1, (40, 20, 30))], -320, H + 320)
    glow(c, 700, 900, 650, (255, 200, 90), .5)
    for x, h in ((380, 600), (1020, 600)):
        shape(c, poly([(x - 90, 1300), (x - 90, 1300 - h), (x + 90, 1300 - h), (x + 90, 1300)]), (230, 170, 50), 5)
        shape(c, smooth([(x - 100, 1300 - h), (x, 1300 - h - 160), (x + 100, 1300 - h)]), (255, 210, 80), 5)
    c.drawPath(smooth([(470, 760), (700, 500), (930, 760)], False), line((255, 210, 80), 40))
    c.drawPath(smooth([(470, 760), (700, 500), (930, 760)], False), line((150, 90, 30), 6))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((110, 70, 50)))

# ---------------- things
def falls(c, T, dx=0.):
    """Moving water streaks on the palace waterfalls (painted ones stay in the bg)."""
    for x in FALLS:
        for i in range(5): y = 500 + (T * 500 + i * 160 + x) % 780; c.drawLine(x + dx - 20 + i * 10, y, x + dx - 20 + i * 10, y + 80, line((255, 255, 255), 5, .7))
        c.drawCircle(x + dx, 1290, 60 + 10 * sin(T * 6 + x), fill((255, 255, 255), .5))
def naag(c, x, y, k, T, d=1, bow=0., rgb=(40, 130, 90)):
    """A Naga: a big coiled serpent with a raised hood; bow 0..1 lowers the hood (submits)."""
    c.save(); c.translate(x, y); c.scale(k * d, k)
    for j in range(3): shape(c, oval(-20 + j * 30, -30 - j * 40, 150 - j * 30, 40), mix(rgb, (20, 40, 30), j * .1), 5)
    hy = -330 + 160 * bow + 10 * sin(T * 2); hx = 40 + 120 * bow
    neck = smooth([(40, -120), (70, -200), (hx - 10, hy + 60), (hx + 30, hy + 60), (110, -200), (80, -120)])
    shape(c, neck, rgb, 5); c.drawPath(smooth([(70, -140), (hx, hy + 40), (hx + 16, hy + 40), (90, -140)]), fill((230, 220, 150), .8))
    shape(c, oval(hx + 10, hy, 70, 90), rgb, 5)
    c.drawPath(smooth([(hx - 20, hy - 30), (hx + 10, hy + 10), (hx + 40, hy - 30)], False), line((240, 230, 160), 6))
    c.drawCircle(hx + 10, hy - 10, 10, fill((240, 230, 160)))
    shape(c, oval(hx + 30, hy - 80 + 20 * bow, 34, 22), mix(rgb, (255, 255, 255), .15), 4)
    c.drawCircle(hx + 42, hy - 84 + 20 * bow, 5, fill(INK)); c.drawCircle(hx + 66, hy - 80 + 20 * bow, 6, fill((255, 210, 80)))
    c.restore()
def gau(c, x, y, k, T, d=1):
    """Surabhi, the divine cow: white, gentle, gold-tipped horns, a flower garland, a soft halo of light."""
    c.save(); c.translate(x, y); c.scale(k * d, k); sw = 8 * sin(T * 1.5)
    glow(c, 0, -260, 420, (255, 240, 200), .5)
    for lx, ph in ((-150, 0), (-110, 1), (110, 2), (150, 3)): shape(c, poly([(lx - 18, -170), (lx + 18, -170), (lx + 14, 0), (lx - 14, 0)]), (246, 244, 238) if ph % 2 else (232, 230, 224), 4); shape(c, oval(lx, 0, 22, 12), (120, 90, 70), 3)
    c.drawPath(smooth([(-190, -260), (-250, -170 + sw), (-240, -60 + sw)], False), line(INK, 14)); c.drawPath(smooth([(-190, -260), (-250, -170 + sw), (-240, -60 + sw)], False), line((246, 244, 238), 8))
    shape(c, smooth([(-200, -280), (-120, -340), (90, -340), (190, -290), (200, -190), (120, -150), (-150, -150), (-210, -200)]), (252, 250, 246), 6)
    shape(c, smooth([(130, -330), (170, -380), (215, -360), (200, -300)]), (252, 250, 246), 5)
    shape(c, smooth([(170, -310), (220, -400), (300, -400), (330, -330), (290, -290), (220, -280)]), (252, 250, 246), 6)
    shape(c, oval(310, -320, 32, 26), (240, 190, 180), 4)
    for sx in (-1, 1): c.drawPath(smooth([(250 + sx * 14, -400), (240 + sx * 40, -460), (262 + sx * 60, -480)], False), line((230, 190, 70), 12))
    shape(c, oval(200, -385, 36, 16), (240, 236, 230), 4); c.drawCircle(272, -365, 7, fill(INK))
    for i in range(9): q = i / 8; c.drawCircle(190 + 70 * q, -300 + 60 * sin(q * pi), 13, fill((255, 150, 40) if i % 2 else (230, 50, 80)))
    c.restore()
def vrath(c, x, y, k, T, who, d=1, n="guard", horses=False, cloud=True, a=1., **kw):
    """A Varun-putra in his blue-and-gold chariot, bright as the rising sun; (x, y) = wheel ground."""
    def draw():
        glow(c, x, y - 220 * k, 300 * k, (255, 220, 140), .3)
        if cloud: [c.drawCircle(x + q * 90 * k, y + 10 * k - abs(q) * 10 * k, 80 * k, fill((245, 248, 255), .85)) for q in range(-2, 3)]
        if horses:
            for i in range(2): ghoda(c, x + d * (560 + i * 70) * k, y - i * 30 * k, .78 * k, T + i * .13, d, ((236, 236, 244), (210, 220, 236))[i])
        rath(c, x, y, k, T, d, rgb=(40, 110, 170), flag=(250, 250, 255),
             rider=lambda c: stand(c, who, n, x + d * 10 * k, T, .86 * k, d, y - 180 * k, weapon=True, mood="angry", shadow=False, **kw))
    if a >= 1: draw()
    else: fade(c, a, draw)
def swirl(c, T, x, y, r0, a=1., rgb=(200, 130, 255)):
    """Maaya: violet sparks circling AROUND a person (one ring effect)."""
    for i in range(16):
        q = T * 2.2 + i / 16 * 2 * pi; px, py = x + cos(q) * r0, y + sin(q) * r0 * .5
        c.drawCircle(px, py, 10 + 5 * sin(T * 6 + i), fill(rgb, .85 * a))
def clash(c, T, x, y, a=1.):
    r = random.Random(int(T * 12))
    for i in range(10): q = r.uniform(0, 2 * pi); L = r.uniform(40, 120); c.drawLine(x, y, x + cos(q) * L, y + sin(q) * L, line((255, 230, 120), 5, a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.35, 1.), (1.1, .8), (1.9, .8)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.2 - .06 * u; back = 90 * ss(t / 2.2)
    cam(c, z, 530, 800); bg(c, "vgagan", p_vgagan, -40 * u)
    vrath(c, 40, 1060, .5, T, VARUNP[0], 1, "guard")
    deck(c, 740 + back, 1420, .92, T, "stagger" if t < 2.2 else "guard", 0, -1, weapon=True, tilt=-6 * ss(t / 1) + 3 * sin(T * 3))
    baans(c, t + .4, T, 80, 600 + back, (1150, 1300), 9, 2501)
    vig(c)
def s_saath(c, t, D, tk, T):
    h = D * .5
    if t < h:
        q = ss(t / h); z = 1.12 + .04 * q; cam(c, z, 540, fy(z) - 110); bg(c, "raakh", p_raakh, -30 * q)
        stand(c, "marich", "namaste", 210, T, .98, 1, GY + 20, weapon=False, mood="happy", head=6 * sin(T * 2))
        stand(c, "ravan", "hero", 830, T, 1.0, -1, GY + 20, weapon=False, mood="n", head=-4)
        petals(c, T, 10, 2502)
    else:
        q = ss((t - h) / (D - h)); z = 1.08; cam(c, z, 540, 960); bg(c, "vgagan", p_vgagan, 30 * q)
        deck(c, 540, 1100 + 420 * q, .82, T, "point", 0, 1)
        for j in range(4): y = 1380 + j * 50; c.drawPath(smooth([(-320 + i * 90, y + 18 * sin(i * 1.2 + T * 2 + j)) for i in range(22)], False), line((220, 245, 255), 9, .8))
        c.drawPaint(fill((20, 100, 140), .5 * ss((t - D * .8) / (D * .2))))
    vig(c)
def s_naag(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 540, fy(z) - 90); bg(c, "bhogavati", p_bhogavati, -30 * u)
    bw = ss((t - D * .35) / 1.2)
    naag(c, 60, GY + 40, 1.3, T, 1, bw); naag(c, 330, GY + 90, 1.05, T + 1, 1, bw, (60, 110, 150))
    x = 1080 - 200 * ss(t / (D * .5))
    stand(c, "ravan", "hero" if t > D * .5 else "run", x, T, 1.02, -1, GY + 20, weapon=True, mood="angry", head=-6)
    bubbles(c, T, 30); vig(c)
def s_nivat(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u
    hits = [D * .25, D * .5, D * .75]; sx, sy = punchcam(t, [(e, .8) for e in hits], amp=12); c.translate(sx, sy)
    cam(c, z, 540, fy(z) - 90); bg(c, "rasatal", p_rasatal, 30 * u)
    ph = (t / (D / 4)) % 1; hit = ph > .5
    q = (t / D) % 1; c.drawCircle(-100 + 1300 * ((t / D * 6) % 1), 420, 40, fill((255, 230, 150) if int(t / D * 6) % 2 == 0 else (220, 230, 250), .8))
    stand(c, NIVAT[1], "guard", -40, T + .5, .8, 1, GY - 20, weapon=True, mood="angry")
    stand(c, NIVAT[0], "strike" if hit else "wind", 170, T, .98, 1, GY + 20, weapon=True, mood="angry")
    stand(c, "ravan", "block" if hit else "strike", 920, T, 1.0, -1, GY + 20, weapon=True, mood="angry")
    clash(c, T, 470, 980, .9 if hit else .3); vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .05 * u; cam(c, z, 560, fy(z) - 130); bg(c, "rasatal", p_rasatal, -20 * u)
    a = ss(t / .8); yb = GY - 60 - 60 * a + 12 * sin(T * 1.4)
    glow(c, 600, yb - 420, 560 * a, (255, 230, 150), .6 * a)
    fade(c, a, lambda: rath(c, 600, yb, 1.05, T * .2, 1, rgb=(230, 170, 50), flag=(255, 240, 200),
                            rider=lambda c: stand(c, "brahma", "talk", 600, T, .98, 1, yb - 190, talk=tk.get("BR", 0), weapon=True, a1u=100 + 25 * sin(T * 2), a1f=150, shadow=False)))
    sparkle(c, T, 10, 2508, 250, 950, 500, 1100); vig(c)
def s_mitra(c, t, D, tk, T):
    h = D * .55; u = ss(t / D)
    if t < h:
        z = 1.02 + .04 * u; cam(c, z, 540, fy(z) - 100); bg(c, "rasatal", p_rasatal, 20 * u)
        agni(c, 470, 1180, T, 1.2)
        stand(c, NIVAT[0], "namaste", 130, T, 1.0, 1, GY + 20, weapon=False, mood="happy")
        stand(c, "ravan", "namaste", 930, T, 1.0, -1, GY + 20, weapon=False, mood="happy")
        embers(c, T, 14, (255, 170, 70))
    else:
        q = ss((t - h) / (D - h)); z = 1.45 + .1 * q; cam(c, z, 560, fy(z) - 160); bg(c, "rasatal", p_rasatal, -20 * q)
        stand(c, "ravan", "talk", 560, T, 1.06, 1, GY + 20, weapon=False, mood="n", a1u=120 + 30 * sin(T * 2), a1f=150)
        swirl(c, T, 560, 1050, 330, ss((t - h) / .5))
    vig(c)
def s_ashma(c, t, D, tk, T):
    e = D * .5; sx, sy = punchcam(t, [(e, 1.2)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 540, fy(z) - 110); bg(c, "ashma", p_ashma, -30 * u)
    gone = ss((t - e - .1) / .6)
    if gone < 1: fade(c, 1 - gone, lambda: stand(c, "vidyujjihva", "stagger" if t > e else "guard", 230 - 60 * gone, T, 1.0, 1, GY + 20, weapon=True, mood="angry"))
    n = "wind" if t < e - .3 else ("strike" if t < e + .5 else "guard")
    stand(c, "ravan", n, 840, T, 1.0, -1, GY + 20, weapon=True, mood="angry", head=-6)
    if gone > 0: dust(c, 230, GY + 20, t - e, 10, 260, (150, 150, 150), 2509)
    flash(c, t, e, .55, (255, 255, 255)); vig(c)
def s_surabhi(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 540, fy(z) - 80); bg(c, "ksheer", p_ksheer, -20 * u)
    ph = pi * 1.08 + pi * .84 * ss(t / D); rx, ry = 540 + 470 * cos(ph), GY + 10 + 60 * sin(ph); k = .7 + .12 * sin(ph)
    behind = sin(ph) < 0; dd = 1
    who = lambda: stand(c, "ravan", "namaste", rx, T, k, dd, ry, weapon=False, mood="happy")
    if behind: who()
    gau(c, 560, GY + 30, 1.25, T, -1)
    if not behind: who()
    petals(c, T, 12, 2510); vig(c)
def s_lalkaar(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .06 * u; dx = 30 * u; cam(c, z, 580, 880); bg(c, "varun", p_varun, dx); falls(c, T, dx)
    k = ss((t - .3) / .4)
    stand(c, "ravan", "point" if k > .5 else "talk", 560, T, 1.06, -1, GY + 20, weapon=False, mood="angry", talk=tk.get("RV", 0), a1u=60 + 30 * k, a1f=110 - 20 * k, head=-6 * k + 4 * sin(T * 1.6))
    vig(c)
def s_putra(c, t, D, tk, T):
    h = D * .5; u = ss(t / D)
    if t < h:
        q = ss(t / h); z = 1.05; cam(c, z, 540, fy(z) - 60); dx = -30 * q; bg(c, "varun", p_varun, dx); falls(c, T, dx)
        for i, (m, x0) in enumerate(zip(VARUNP, (980, 1200))):
            vrath(c, x0 - 520 * q + 60 * i, GY + 30 - 70 * i, .78 - .1 * i, T + i * .3, m, -1, "guard", horses=True, cloud=False)
    else:
        q = ss((t - h) / (D - h)); z = 1.2; cam(c, z, 540, fy(z) - 80); dx = 20 * q; bg(c, "varun", p_varun, dx); falls(c, T, dx)
        for i, m in enumerate(JALSENA):
            a = ss((t - h - .2 * i) / .8); fade(c, 1 - a, lambda m=m, i=i, a=a: stand(c, m, "stagger", 130 + 150 * i - 120 * a, T + i, .82, -1, GY - 10 + 20 * i, weapon=True, mood="sad"))
        k = (t * 2) % 1
        stand(c, "mahodar", "strike" if k > .5 else "wind", 640, T, 1.0, -1, GY + 20, weapon=True, mood="angry")
        stand(c, "marich", "guard", 900, T, .9, -1, GY + 10, weapon=True, mood="angry")
        clash(c, T, 470, 1000, .7 if k > .5 else .2)
    vig(c)
def s_aakash(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 540, 960); bg(c, "vgagan", p_vgagan, -30 * u)
    up = ss(t / 1.2)
    for i, m in enumerate(VARUNP): vrath(c, 230 + 120 * i, 1300 - 330 * up - 240 * i, .6, T + i * .4, m, 1, "guard")
    back = 200 * ss((t - .8) / (D - .8))
    deck(c, 830 + back, 1300, .7, T, "stagger", 0, -1, weapon=True, tilt=-8 * ss((t - .8) / .6))
    baans(c, t, T, 300, 830 + back, (820, 1060), 10, 2511)
    vig(c)
def s_mahodar(c, t, D, tk, T):
    e = D * .4; sx, sy = punchcam(t, [(e, 1.2)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.15 + .05 * u; cam(c, z, 560, 900); bg(c, "vgagan", p_vgagan, 20 * u)
    fall = ss((t - e) / 1.4)
    if fall < 1:
        c.save(); c.translate(250, 980 + 700 * fall); c.rotate(-50 * fall); c.translate(-250, -980)
        vrath(c, 250, 980, .62, T, VARUNP[0], 1, "stagger" if fall > 0 else "guard", cloud=fall <= 0); c.restore()
    n = "wind" if t < e - .25 else ("strike" if t < e + .6 else "roar")
    deck(c, 760, 1520, .8, T, n, 0, -1, who="mahodar", weapon=True)
    if fall > 0: dust(c, 260, 1700, t - e, 10, 300, (230, 230, 240), 2512)
    flash(c, t, e, .4, (255, 240, 200)); vig(c)
def s_varsha(c, t, D, tk, T):
    u = ss(t / D); z = 1.28 + .06 * u; cam(c, z, 600, 920); bg(c, "vgagan", p_vgagan, -30 * u)
    drop = ss((t - D * .55) / 1.4)
    for i, m in enumerate(VARUNP):
        y = 900 + 120 * i + 900 * drop; fade(c, 1 - drop, lambda m=m, i=i, y=y: stand(c, m, "stagger" if drop > 0 else "guard", 130 + 150 * i, T + i, .62, 1, y, weapon=True, mood="sad", shadow=False))
    pull = (t * 1.6) % 1
    deck(c, 760, 1560, .85, T, "guard", 0, -1, who="ravanbow", weapon=True, a1u=88, a1f=90, a2u=80 + 30 * pull, a2f=150 + 30 * pull, head=-4)
    baans(c, t, T, 600, 60, (880, 1100), 9, 2513)
    vig(c)
def s_mantri(c, t, D, tk, T):
    u = ss(t / D); z = 1.18 + .05 * u; dx = -20 * u; cam(c, z, 540, fy(z) - 120); bg(c, "varun", p_varun, dx); falls(c, T, dx)
    stand(c, "vmantri", "namaste" if t < .8 else "talk", 270, T, 1.0, 1, GY + 20, weapon=False, mood="n", talk=tk.get("VM", 0), head=4 * sin(T * 1.2))
    stand(c, "ravan", "hero", 850, T, .96, -1, GY + 20, weapon=False, mood="angry", head=-4 + 6 * ss((t - D * .6) / .8))
    vig(c)
def s_laut(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .05 * u; dx = 30 * u; cam(c, z, 540, 1000); bg(c, "varun", p_varun, dx); falls(c, T, dx)
    deck(c, 540, 1520 - 380 * u, .9 - .1 * u, T, "roar" if t < 1.6 else "point", 0, 1, head=-12)
    sparkle(c, T, 8, 2514, 200, 900, 600, 1200); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .06 * u; cam(c, z, 600, 1000); bg(c, "bali", p_bali, 30 * u)
    sparkle(c, T, 10, 2515, 500, 900, 500, 900)
    deck(c, 250 + 160 * ss(t / 2), 1250 - 20 * sin(T), .6, T, "point", 0, 1)
    vig(c)

N, RV, BR, VM = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-12%", "-12Hz"), (M, "-6%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "वरुण के पुत्रों ने रावण को पीछे हटा दिया! पर कैसे?", "*Varun ke putron* ne Ravan ko *peeche* hata diya! Par kaise?", pad=.2),
 L("saath", "N", N, "यम को हराकर रावण साथियों संग पुष्पक से जल-लोक में उतरा।", "Yam ko haraakar Ravan saathiyon sang *Pushpak* se *jal-lok* mein utra.", pad=.2),
 L("naag", "N", N, "वासुकि की रत्नों की नगरी भोगवती में, रावण ने नागों को जीत लिया।", "Vasuki ki ratnon ki nagri *Bhogavati* mein, Ravan ne *Nagon* ko jeet liya.", pad=.2),
 L("nivat", "N", N, "फिर ब्रह्मा के वर वाले निवातकवच दैत्यों से वह पूरे एक साल लड़ा!", "Phir Brahma ke var waale *Nivatakavach* daityon se wah poore *ek saal* lada!", pad=.2),
 L("brahma", "BR", BR, "न रावण हार सकता है, न तुम मिट सकते हो। मित्र बन जाओ!", "Na Ravan haar sakta hai, na tum mit sakte ho. *Mitra* ban jao!", pad=.2),
 L("mitra", "N", N, "अग्नि के सामने रावण उनका मित्र बना, और वहाँ एक माया सीखी।", "*Agni* ke saamne Ravan unka mitra bana, aur wahaan ek *maaya* seekhi.", pad=.2),
 L("ashma", "N", N, "फिर अश्म नगर में रावण ने अपने ही बहनोई विद्युज्जिह्व को मार डाला!", "Phir Ashma nagar mein Ravan ne apne hi *behnoi* Vidyujjihva ko *maar* daala!", pad=.2),
 L("surabhi", "N", N, "आगे उसने सुरभि गौ की परिक्रमा की, जिसके दूध से क्षीर सागर बना।", "Aage usne *Surabhi* gau ki parikrama ki, jiske doodh se *Ksheer Sagar* bana.", pad=.2),
 L("lalkaar", "RV", RV, "वरुण से कहो, लड़ो या हार मानो!", "*Varun* se kaho, lado ya *haar* maano!", pad=.2),
 L("putra", "N", N, "वरुण के पुत्र चमकते रथों पर निकले, पर उनकी सेना पल में मिट गई।", "Varun ke putra *chamakte rathon* par nikle, par unki *sena* pal mein mit gayi.", pad=.2),
 L("aakash", "N", N, "फिर आकाश से उनके बाणों ने रावण को पीछे हटा दिया!", "Phir *aakash* se unke baanon ne Ravan ko *peeche* hata diya!", pad=.2),
 L("mahodar", "N", N, "तब महोदर ने गदा से उनके रथ धरती पर गिरा दिए!", "Tab *Mahodar* ne *gada* se unke rath dharti par gira diye!", pad=.2),
 L("varsha", "N", N, "पर रावण की बाण-वर्षा से पुत्र थककर गिरे, और सैनिक उन्हें घर ले गए।", "Par Ravan ki *baan-varsha* se putra thak kar gire, aur sainik unhe *ghar* le gaye.", pad=.2),
 L("mantri", "VM", VM, "वरुण तो ब्रह्मलोक में संगीत सुन रहे हैं। व्यर्थ क्यों थकते हो, वीर?", "Varun to *Brahmalok* mein sangeet sun rahe hain. *Vyarth* kyon thakte ho, veer?", pad=.2),
 L("laut", "N", N, "रावण ने अपने नाम की घोषणा की, और लंका की ओर चल पड़ा।", "Ravan ne apne *naam* ki ghoshna ki, aur *Lanka* ki or chal pada.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण और राजा बलि!", "Agle bhaag mein: *Ravan aur raja Bali!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, saath=1, naag=2, nivat=3, brahma=1, mitra=0, ashma=3, surabhi=0, lalkaar=2, putra=3, aakash=3, mahodar=3, varsha=2, mantri=0, laut=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .24), (73.5, .15), (98, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .13 * q + f))
    sc = [196, 220, 247, 294, 330, 392]; r = random.Random(25)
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
        if n == "hook": [wh(s + .1 + i * .4, .25, .3) for i in range(5)]; au.add(f, s + .35, boom(1.0), .5)
        if n == "saath": wh(s + D * .5, .4, 1.6)
        if n == "naag": au.add(f, s + .3, au.band(au.noise(1.2), 2000, 7000) * np.hanning(int(1.2 * SR)), .15)
        if n == "nivat": [au.add(f, s + D * q, clang(), .4) for q in (.25, .5, .75)]
        if n == "brahma": chime(s + .2, .3); au.add(f, s + .1, au.sweep(300, 1200, 1.8, 3), .25)
        if n == "mitra": chime(s + D * .55, .2)
        if n == "ashma": au.add(f, s + D * .5, clang(), .5); au.add(f, s + D * .5, boom(1.0), .4)
        if n == "surabhi": au.add(f, s + .4, au.bell(523, 2.5), .2)
        if n == "putra": [au.add(f, s + .2 + i * .25, thump(90, .2, 20), .3) for i in range(8)]; [au.add(f, s + D * .5 + i * .5, clang(), .3) for i in range(3)]
        if n == "aakash": [wh(s + .4 + i * .5, .2, .3) for i in range(int(D / .5) - 1)]
        if n == "mahodar": au.add(f, s + D * .4, boom(1.4), .7)
        if n == "varsha": [wh(s + .3 + i * .6, .2, .3) for i in range(int(D / .6))]
        if n == "laut": wh(s + .3, .4, 1.5); chime(s + D * .5, .2)
        if n == "end": wh(s + .2, .3, 1.5); chime(s + 1.2, .25)
if __name__ == "__main__": run("bhaag025", LINES, SH, ("RAMAYAN  |  BHAAG 25", "RAVAN AUR VARUN-PUTRA"), mus, fx)
