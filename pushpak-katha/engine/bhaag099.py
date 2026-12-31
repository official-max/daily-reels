"""Ramayan bhaag 99 (Baal kaand, sarg 48): King Pramati asks who the two princes are; Vishvamitra tells him of the
Siddhashram and the slaying of the asuras. The princes spend the night in Vishala and leave next day for Mithila.
Seeing the city from afar they cry "How beautiful!"; then they find a charming hermitage that is deserted, and Ram
asks: "Why is this beautiful hermitage unfrequented? Whose was it?" Vishvamitra: it belonged to Rishi Gautam, who
lived here with Ahalya practising yoga for thousands of years. One day, when the sage had gone far away, Indra took
his form and came to the hut (told family-safe: "roop dharkar chhal karne aaye", no further detail). Leaving, Indra
saw Gautam returning, drenched with holy water, shining like fire, holding sacred fuel and kusha grass, and grew
pale with fear. Gautam cursed him ("assuming my form you have done this sin") and cursed Ahalya: to remain here for
thousands of years, living on air, invisible to all; when Ram, son of Dasharath, comes to this forest, she will be
cleansed. Then Gautam left the hermitage for penance on a peak of the Himalaya.
Left out: Pramati's long praise of the princes, the details of the sin and of Indra's curse, Gautam calling Ahalya
"wicked/deluded" (kept neutral), "having served him you will be restored to me".
Script: scripts/099.md. Ram, Lakshman, Vishvamitra, Gautam, Indra from the cast (unchanged); Ahalya (new, comes back
in bhaag 100) added to the cast.
    python engine/bhaag099.py preview   -> out/preview_bhaag099.jpg
    python engine/bhaag099.py           -> out/sample_bhaag099.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag006 import cloudbank, wgrad
from bhaag023 import ghost
from bhaag024 import fade
from bhaag034 import hy
from bhaag040 import hut
from bhaag080 import rock
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Vishvamitra", "Gautam", "Indra", "Ahalya"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places
G = GY + 40
SEAT = G - 260                       # top of Gautam's stone seat

def vedi(c, x, y, k=1., lit=False, T=0.):
    """A small square altar of bricks (cold in the deserted ashram)."""
    c.drawRect(R(x - 100 * k, y - 46 * k, x + 100 * k, y), fill((170, 100, 76) if lit else (130, 110, 100)))
    c.drawRect(R(x - 100 * k, y - 46 * k, x + 100 * k, y), line(INK, 5))
    for i in range(1, 4): c.drawLine(x - 100 * k + i * 50 * k, y - 46 * k, x - 100 * k + i * 50 * k, y, line((90, 70, 60), 3))
    if lit:
        for i in range(3):
            f = 1 + .15 * sin(T * 9 + i * 2)
            c.drawPath(smooth([(x - 40 * k + i * 30 * k, y - 46 * k), (x - 20 * k + i * 30 * k, y - (110 + 20 * i % 3) * k * f), (x + i * 30 * k, y - 46 * k)]), fill((255, 170 - i * 20, 60), .9))
def p_soona(c):
    """Today: a lovely hermitage that nobody lives in: flowering creepers run wild, a closed hut, a cold altar,
    tall grass grown over the swept yard; far behind, the golden towers of Mithila in a clear morning sky."""
    r = random.Random(9901); wgrad(c, [(0, (100, 160, 220)), (.45, (210, 230, 236)), (.62, (236, 230, 190)), (1, (150, 150, 96))], -320, H + 320)
    cloudbank(c, r, 5, 260, 560, (255, 255, 255), .5, .8, 1.2)
    for i in range(7):                                   # Mithila far away
        x = 560 + i * 60; h = 90 + 60 * (i in (2, 3, 4)) + r.uniform(-10, 10)
        c.drawRect(R(x, 1080 - h, x + 40, 1080), fill((236, 214, 170), .7)); c.drawPath(poly([(x - 6, 1080 - h), (x + 20, 1080 - h - 40), (x + 46, 1080 - h)]), fill((230, 180, 90), .7))
    c.drawPath(smooth([(-320, 1150), (0, 1050), (400, 1100), (800, 1040), (1400, 1090), (1400, 1250), (-320, 1250)]), fill((120, 160, 100)))
    for x, h in ((-160, 1100), (1180, 1050)): tree(c, x, 1300, h, r, (66, 120, 70), (84, 60, 44))
    hut(c, 860, 1290, .95, lit=False)
    for i in range(22): x = r.uniform(620, 1100); y = r.uniform(940, 1180); c.drawCircle(x, y, r.uniform(8, 14), fill((236, 120, 160), .85))
    vedi(c, 300, 1300, .9)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((170, 160, 100)))
    for i in range(220):
        x, y = r.uniform(-300, 1380), r.uniform(1240, 2200); c.drawLine(x, y, x + r.uniform(-24, 24), y - r.uniform(50, 130), line((120, 150, 70), 5, .85))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawCircle(x, y, 7, fill((250, 220, 90), .8))
def p_marg(c):
    """Morning road out of Vishala: open fields, a line of trees, and on the horizon the golden city of Mithila."""
    r = random.Random(9902); wgrad(c, [(0, (80, 140, 220)), (.45, (200, 220, 240)), (.6, (255, 236, 200)), (1, (170, 160, 100))], -320, H + 320)
    glow(c, 760, 1000, 360, (255, 236, 190), .5)
    for i in range(11):
        x = 420 + i * 62; h = 120 + 90 * (3 < i < 7) + r.uniform(-15, 15)
        c.drawRect(R(x, 1100 - h, x + 46, 1100), fill((246, 226, 180))); c.drawPath(poly([(x - 8, 1100 - h), (x + 23, 1100 - h - 56), (x + 54, 1100 - h)]), fill((240, 180, 60)))
    c.drawRect(R(380, 1060, 1140, 1100), fill((236, 214, 170)))
    for i in range(16): x = -300 + i * 110; c.drawCircle(x, 1110, r.uniform(40, 70), fill((80, 130, 80)))
    c.drawRect(R(-320, 1120, W + 320, H + 320), fill((190, 180, 110)))
    c.drawPath(poly([(380, 1120), (700, 1120), (1400, H + 320), (-320, H + 320)]), fill((214, 190, 140)))
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1150, 2200); c.drawLine(x, y, x + r.uniform(-14, 14), y - r.uniform(20, 60), line((150, 150, 80), 4, .8))
def p_gashram(c):
    """Long ago: the same hermitage alive and shining like a home of the gods: a neat hut, a lit altar, a tulsi stand,
    flowering trees, the swept yard."""
    r = random.Random(9903); wgrad(c, [(0, (70, 140, 220)), (.45, (220, 236, 246)), (.62, (255, 240, 200)), (1, (200, 170, 110))], -320, H + 320)
    glow(c, 540, 900, 520, (255, 240, 200), .5)
    c.drawPath(smooth([(-320, 1150), (0, 1060), (400, 1100), (800, 1040), (1400, 1090), (1400, 1250), (-320, 1250)]), fill((110, 170, 100)))
    for x, h in ((-140, 1100), (1200, 1080)): tree(c, x, 1300, h, r, (60, 130, 70), (90, 64, 44))
    for i in range(30): x = r.uniform(-280, 1360); y = r.uniform(300, 900); c.drawCircle(x, y, r.uniform(8, 14), fill((250, 160, 190), .8)) if (x < 140 or x > 960) else None
    hut(c, 870, 1290, 1.0)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((214, 184, 130)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 36, y, line((190, 160, 110), 4))
def p_sanjh(c):
    """Dusk at the old hermitage: purple-orange sky, the hut dark against it."""
    r = random.Random(9904); wgrad(c, [(0, (40, 30, 80)), (.45, (180, 90, 110)), (.62, (250, 160, 100)), (1, (90, 60, 60))], -320, H + 320)
    for x, h in ((-120, 1000), (1220, 1060)): tree(c, x, 1300, h, r, (40, 50, 50), (50, 36, 36))
    hut(c, 800, 1290, 1.0, lit=True)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((120, 86, 70)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 36, y, line((100, 70, 60), 4))
def p_krodh(c):
    """The curse: the yard of the hermitage under a dark, storm-lit sky."""
    r = random.Random(9905); wgrad(c, [(0, (24, 18, 34)), (.45, (110, 56, 56)), (.7, (230, 130, 60)), (1, (60, 34, 30))], -320, H + 320)
    cloudbank(c, r, 12, 120, 560, (56, 40, 52), .75, 1.0, 2.2)
    for x, h in ((-140, 900), (1220, 980)): tree(c, x, 1300, h, r, (40, 40, 30), (40, 26, 24))
    hut(c, 900, 1290, .9, lit=False)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((96, 64, 46)))
    for y in (1380, 1500, 1660): c.drawLine(-320, y, W + 320, y, line((72, 48, 34), 4, .5))
def p_himalaya(c):
    """Gautam goes away: snowy Himalaya peaks under a pale cold sky, a mountain path."""
    r = random.Random(9906); wgrad(c, [(0, (70, 110, 180)), (.5, (200, 214, 236)), (1, (150, 150, 160))], -320, H + 320)
    mountains(c, r, 1100, 620, (120, 140, 180), (250, 252, 255), n=7)
    mountains(c, r, 1300, 420, (90, 104, 130), (236, 242, 250), n=8)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((140, 130, 120)))
    c.drawPath(poly([(-320, 1500), (1400, 1290), (1400, 1360), (-320, 1640)]), fill((180, 170, 150)))

# ---------------- things
def leaves(c, T, n=14, seed=9907, rgb=(200, 150, 60)):
    """A few dry leaves drifting down (the empty ashram)."""
    r = random.Random(seed)
    for i in range(n):
        x0 = r.uniform(-100, 1180); v = r.uniform(70, 120); y = (r.uniform(0, 2000) + T * v) % 2100 - 100
        x = x0 + 60 * sin(T * .9 + i); a = T * 2 + i
        c.save(); c.translate(x, y); c.rotate((a * 57.2958) % 360); c.drawOval(R(-16, -7, 16, 7), fill(rgb, .8)); c.restore()
def gautam_seat(c, x, T, s=1., arms="namaste", talk=0., mood="n"):
    rock(c, x, SEAT, 200 * s, G + 40)
    front(c, "gautam", x, SEAT + 150 * s, s, T, sit=1, arms=arms, talk=talk, mood=mood, shadow=False)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: in the deserted, overgrown hermitage, Ram, big, bow on his shoulder, walks in and looks round, puzzled;
    dry leaves drift; the camera pushes in."""
    look.sun(.3, .1, .3); u = ss(t / D); z = 1.34 + .12 * u; y0 = G + 60; s = 1.1
    cam(c, z, 500, hy(z, y0 - 900 * s, 650)); bg(c, "soona", p_soona, -30 * u, 0)
    walk(c, "ram", 300, 480, t, 0, 1.0, s, 1, y0, weapon=True, mood="shock" if t > 1.2 else "n", head=-12 * ss((t - .9) / .5) + 10 * ss((t - 2.0) / .6))
    leaves(c, T)
    vig(c)
def s_marg(c, t, D, tk, T):
    """On the road from Vishala: Vishvamitra leads, Ram and Lakshman walk behind; Mithila shines on the horizon; Ram
    stops and points at it, delighted."""
    u = ss(t / D); z = .94 + .05 * u; y0 = G + 40
    cam(c, z, 520, hy(z, y0 - 900, 640)); bg(c, "marg", p_marg, -30 * u, 0)
    walk(c, "vishvamitra", 700, 880, t, 0, D * .8, .96, 1, y0 - 30, mood="n")
    walk(c, "lakshman", -40, 150, t, .1, D * .7, .9, 1, y0 - 10, weapon=True, mood="happy")
    p = ss((t - D * .6) / .4)
    walk(c, "ram", 290, 470, t, 0, D * .55, 1.0, 1, y0 + 10, weapon=True, mood="happy", a1u=20 + 90 * p, a1f=40 + 40 * p)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Ram, close, in the empty hermitage, looks round (front), then turns to Vishvamitra at the right and asks."""
    u = ss(t / D); z = 1.36 + .08 * u; y0 = G + 40; s = 1.02
    cam(c, z, 640, hy(z, y0 - 900 * s, 640)); bg(c, "soona", p_soona, 20 * u, 0)
    tu = ss((t - .6) / .35)
    stand(c, "vishvamitra", "stand", 930, T, 1.04, -1, y0 + 10, weapon=False, mood="n", a1u=20, a1f=60, head=6 * sin(T * 1.3))
    turn(c, 390, tu,
         lambda: front(c, "ram", 390, y0, s, T, sit=0, arms="rest", mood="shock", shadow=True),
         lambda: stand(c, "ram", "stand", 390, T, s, 1, y0, weapon=True, talk=tk.get("RAM", 0), mood="n", a1u=40, a1f=100))
    leaves(c, T, 8, 9911)
    vig(c)
def s_gautam(c, t, D, tk, T):
    """Vishvamitra, close, begins; then the hermitage long ago: Gautam sits on his stone facing us in yoga, eyes calm,
    Ahalya stands beside him with joined hands; the altar fire burns."""
    cut = 1.6
    if t < cut:
        u = ss(t / cut); z = 1.56 + .06 * u; y0 = G + 40
        cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "soona", p_soona, -10 * u, 0)
        stand(c, "vishvamitra", "stand", 600, T, 1.04, -1, y0, weapon=False, mood="n", talk=tk.get("VM", 0), a1u=40, a1f=100)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.2 + .1 * v; y0 = G + 40
    cam(c, z, 520, hy(z, SEAT - 700, 640)); bg(c, "gashram", p_gashram, -20 * v, 0)
    vedi(c, 180, G + 60, 1.0, lit=True, T=T); look.light(c, 180, G - 40, (255, 170, 70), 300, .5)
    gautam_seat(c, 430, T, 1.0, arms="namaste", mood="n")
    stand(c, "ahalya", "namaste", 800, T, .92, -1, G + 30, weapon=False, mood="happy", head=8 + 4 * sin(T * 1.2))
    vig(c)
def s_chhal(c, t, D, tk, T):
    """Dusk, the old hermitage: Indra walks towards the hut; on the way a soft silver shimmer and he takes the form of
    Gautam (the deceit)."""
    look.mood("sandhya"); u = ss(t / D); z = 1.18 + .08 * u; y0 = G + 40
    cam(c, z, 520, hy(z, y0 - 900, 640)); bg(c, "sanjh", p_sanjh, 30 * u)
    t0, t1 = .2, .2 + D * .8; x = 160 + (620 - 160) * ss((t - t0) / (t1 - t0)); m = ss((t - D * .35) / (D * .3))
    kw = dict(mood="n", head=-4)
    if m < 1: fade(c, 1 - m, lambda: walk(c, "indra", 160, 620, t, t0, t1, 1.02, 1, y0, weapon=False, **kw))
    gw = lambda: walk(c, "gautam", 160, 620, t, t0, t1, 1.0, 1, y0, weapon=False, **kw)
    if m > 0: fade(c, m, lambda: (gw(), ghost(c, gw, (200, 210, 255), .3 * (1 - m) + .1)))
    if 0 < m < 1: glow(c, x, y0 - 460, 320, (200, 210, 255), .45 * sin(pi * m))
    vig(c)
def s_tej(c, t, D, tk, T):
    """Leaving, Indra (his own form again) sees Gautam coming in, wet from his bath, shining like
    fire (warm light round him); Indra steps back, pale with fear."""
    look.mood("sandhya"); u = ss(t / D); z = 1.24 + .08 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "sanjh", p_sanjh, -20 * u)
    look.light(c, 300, y0 - 460, (255, 190, 90), 440, .6 + .1 * sin(T * 3))
    walk(c, "gautam", 40, 300, t, 0, D * .5, 1.02, 1, y0, weapon=True, mood="angry")
    back = ss((t - D * .35) / .6)
    stand(c, "indra", "stand", 780 + 50 * back, T, 1.0, -1, y0, weapon=False, mood="shock", lean=-10 * back, a1u=40 + 50 * back, a1f=80 + 50 * back, head=-6 + 3 * sin(T * 8) * back)
    vig(c)
def s_shrap(c, t, D, tk, T):
    """Gautam, close, angry, raises his hand and curses; Indra at the right sinks to his knees, head bowed."""
    u = ss(t / D); z = 1.3 + .08 * u; y0 = G + 40
    sx = 8 * sin(T * 30) * max(0., 1 - abs(t - .5) / .3); c.translate(sx, 0)
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "krodh", p_krodh, -20 * u)
    k = ss((t - .2) / .5)
    look.light(c, 330, y0 - 480, (255, 160, 60), 420, .4 + .1 * sin(T * 4))
    stand(c, "gautam", "stand", 330, T, 1.06, 1, y0, talk=tk.get("GT", 0), mood="angry", weapon=False, a1u=40, a1f=100, a2u=10 + 150 * k, a2f=40 + 110 * k, head=-6 + 2 * sin(T * 1.6))
    kn = ss((t - D * .5) / .4)
    stand(c, "indra", "kneel" if kn > .5 else "stand", 860, T, .94, -1, y0, mood="sad", weapon=False, head=8 + 16 * kn + 3 * sin(T * 1.3), a1u=30 + 40 * kn, a1f=80 + 60 * kn)
    vig(c)
def s_ahalya(c, t, D, tk, T):
    """Payoff 1: Gautam, close, facing us, curses Ahalya; at the left Ahalya kneels with head bowed, and slowly turns
    into soft dust, invisible; only a faint glow stays."""
    u = ss(t / D); z = 1.26 + .06 * u; y0 = G + 40; s = 1.02
    cam(c, z, 540, hy(z, y0 - 900 * s, 640)); bg(c, "krodh", p_krodh, 20 * u)
    f = ss((t - D * .5) / (D * .4))
    ax = 320
    if f < 1: fade(c, 1 - f, lambda: stand(c, "ahalya", "kneel", ax, T, .9, 1, y0, weapon=False, mood="sad", head=18 + 3 * sin(T * 1.4), a1u=60, a1f=120))
    if f > 0:
        look.light(c, ax, y0 - 260, (255, 230, 190), 300, .5 * f)
        r = random.Random(9912)
        for i in range(40):
            px = ax + r.uniform(-120, 120); py = y0 - r.uniform(0, 500) - 120 * f * r.uniform(.3, 1)
            c.drawCircle(px, py, r.uniform(3, 7), fill((255, 236, 200), .7 * sin(pi * min(1, f * 1.2)) + .1))
    front(c, "gautam", 750, y0, s, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), talk=tk.get("GT", 0), mood="angry" if t < D * .55 else "sad", shadow=True)
    vig(c)
def s_himalaya(c, t, D, tk, T):
    """Payoff 2: Gautam walks away up the mountain path into the snowy Himalaya; then back to the deserted ashram,
    Ram, close, understands, eyes lowered."""
    cut = D * .55
    if t < cut:
        look.sun(.3, .1, .2); u = ss(t / cut); z = 1.12 + .06 * u; y0 = G + 40
        cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "himalaya", p_himalaya, -20 * u, 0)
        walk(c, "gautam", 280, 680, t, 0, cut, 1.0, 1, y0, weapon=True, mood="sad")
        look.particles(c, "dust", T, 18, (0, 600, 1080, 1500), 9913, .5)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.6 + .06 * v; y0 = G + 40
    cam(c, z, 520, hy(z, y0 - 900, 640)); bg(c, "soona", p_soona, -20 * v, 0)
    stand(c, "ram", "namaste", 520, T, 1.02, 1, y0, weapon=True, mood="sad", head=10 + 6 * ss(q / .6))
    leaves(c, T, 8, 9914)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 49): Ram steps into the deserted hermitage; ahead of him a warm golden light rises from the ground
    (Ahalya, who will appear); Ram stops, amazed."""
    u = ss(t / D); z = 1.2 - .04 * u; y0 = G + 50
    cam(c, z, 560, hy(z, y0 - 900, 660)); bg(c, "soona", p_soona, -20 * u, 0)
    g = ss((t - 1.0) / 1.2)
    look.light(c, 800, y0 - 300, (255, 220, 150), 480 * (.4 + .6 * g), .8 * g)
    if g > 0: glow(c, 800, y0 - 300, 300 * (.5 + .5 * g), (255, 236, 190), .65 * g)
    walk(c, "ram", 200, 440, t, 0, 1.2, 1.02, 1, y0 + 10, weapon=True, mood="shock" if g > .3 else "n", a1u=20 + 60 * g, a1f=50 + 40 * g)
    vig(c)

N = (S, "+2%", "+0Hz"); RAMV = (M, "+0%", "+4Hz"); VMV = (M, "-4%", "-18Hz"); GT = (M, "+2%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "क्या आप जानते हैं, यह सुंदर आश्रम सूना क्यों पड़ा था?", "Kya aap jaante hain, yeh sundar ashram *soona* kyon pada tha?", pad=.1),
 L("marg", "N", (S, "+10%", "+2Hz"), "मिथिला जाते हुए, राम को राह में मिला एक वीरान आश्रम।", "*Mithila* jaate hue, Ram ko raah mein mila ek *veeraan* ashram.", pad=.1),
 L("prashn", "RAM", (M, "+2%", "+8Hz"), "मुनिवर, इतना सुंदर आश्रम सूना क्यों है? यह किसका था?", "Munivar, itna sundar ashram *soona* kyon hai? Yeh *kiska* tha?", pad=.1),
 L("gautam", "VM", VMV, "राम, यह गौतम ऋषि का आश्रम था। यहाँ वे अहल्या के साथ तप करते थे।", "Ram, yeh *Gautam rishi* ka ashram tha. Yahan woh *Ahalya* ke saath tap karte the.", pad=.1),
 L("chhal", "N", (S, "+6%", "-4Hz"), "एक दिन गौतम दूर गए, तो इंद्र उनका रूप धरकर छल करने आए।", "Ek din Gautam door gaye, to *Indra* unka *roop dharkar* chhal karne aaye.", pad=.1, pre=.2),
 L("tej", "N", (S, "+12%", "-2Hz"), "लौटते हुए इंद्र ने देखा, सामने अग्नि जैसे तेजस्वी गौतम! इंद्र काँप गए।", "Laut-te hue Indra ne dekha, saamne *agni* jaise tejasvi Gautam! Indra *kaanp* gaye.", pad=.1),
 L("shrap", "GT", (M, "+4%", "-20Hz"), "दुष्ट! मेरा रूप धरकर तूने यह पाप किया है!", "Dusht! Mera roop dharkar tune yeh *paap* kiya hai!", pad=.1),
 L("ahalya", "GT", (M, "-4%", "-16Hz"), "अहल्या, तुम हज़ारों वर्ष यहीं अदृश्य रहोगी। जब दशरथ-पुत्र राम आएँगे, तब पवित्र होगी!", "Ahalya, tum hazaaron varsh yahin *adrishya* rahogi. Jab Dasharath-putra *Ram* aayenge, tab pavitra hogi!", pad=.15, pre=.3),
 L("himalaya", "N", (S, "-8%", "-2Hz"), "फिर गौतम हिमालय पर तप करने चले गए। इसीलिए यह आश्रम सूना है!", "Phir Gautam *Himalaya* par tap karne chale gaye. Isiliye yeh ashram *soona* hai!", pad=.2, pre=.3),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: राम के आते ही, अदृश्य अहल्या प्रकट होती हैं!", "Agle bhaag mein: Ram ke aate hi, *adrishya* Ahalya *prakat* hoti hain!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, marg=1, prashn=0, gautam=0, chhal=1, tej=2, shrap=2, ahalya=1, himalaya=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(99)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .27
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .32 if k % 8 == 0 else .2)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 500 * x) * np.exp(-x * 50), .07)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    wind = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 300, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); wind(s, 3.0, .08)
        if n == "gautam": au.add(f, s + 1.6, au.bell(523, 3.0), .1)
        if n == "chhal": au.add(f, s + D * .4, au.bell(698, 2.5), .08)
        if n == "tej": au.add(f, s + .3, boom(.9), .14)
        if n == "shrap": au.add(f, s + .4, boom(1.2), .2)
        if n == "ahalya": wind(s + D * .5, D * .5, .12); au.add(f, s + D * .55, au.bell(440, 3.0), .1)
        if n == "himalaya": wind(s, D * .55, .08)
        if n == "agle": au.add(f, s + 1.0, au.bell(659, 3.0), .12)
if __name__ == "__main__": run("bhaag099", LINES, SH, ("RAMAYAN  |  BHAAG 99", "GAUTAM KA ASHRAM"), mus, fx)
