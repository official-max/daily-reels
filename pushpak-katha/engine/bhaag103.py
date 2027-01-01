"""Ramayan bhaag 103 (Baal kaand, sarg 52): King Vishvamitra, full of joy at the sight of the hermitage, bows low to
Vasishtha, who is telling his rosary. Vasishtha welcomes him, seats him, offers fruits and roots; they ask after each
other's welfare (Vasishtha: your subjects, army, treasury, friends, sons?). "All is well, my Lord!" Vasishtha wishes to
entertain the king and his whole army; the king declines (your sweet words and the fruits are enough, let me go); the
sage insists, the king gives in, and Vasishtha calls his beloved spotted cow Shabala, the wish-fulfilling cow, to
prepare food of the six tastes for the king and his army.
Left out: the king's questions about the fire sacrifice and disciples, the long talk of old traditions, the rest of
Vasishtha's questions about ruling.
Script: scripts/103.md. Vasishtha and Raja Vishvamitra from the cast (unchanged); Shabala drawn by shabala().
    python engine/bhaag103.py preview   -> out/preview_bhaag103.jpg
    python engine/bhaag103.py           -> out/sample_bhaag103.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag036 import kalash
from bhaag040 import hut
from bhaag080 import rock
from bhaag101 import agni, smoke, tent
from bhaag102 import p_vashram
from bhaag056 import flag, birds
from bhaag079 import deer
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (set after the imports, so nothing imported can change them)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["vasishtha"] = fa.make(BY["Vasishtha"])
rig.CAST["raja"] = fa.make(BY["Raja Vishvamitra"])
for i, (seed, wpn, cl) in enumerate(((10301, "bow", (230, 150, 40)), (10302, "khadga", (150, 40, 50)), (10303, "danda", (60, 110, 170)))):
    sp = fa.auto("sainik", seed, CASTF, f"Vishvamitra sainik {i}"); sp.update(weapon=wpn, cloth=cl, crown="helmet"); rig.CAST[f"sainik{i}"] = fa.make(sp)

G = GY + 40
SEAT = G - 240                       # top of Vasishtha's stone seat

# ---------------- Shabala, the spotted wish-fulfilling cow (side view, head towards +x; (x, y) = hooves)
def shabala(c, x, y, k, T, d=1, step=0., bow=0., halo=.5):
    """White with brown patches, gold-tipped horns, a flower garland, gentle eyes. step: walking phase (legs swing),
    bow: 0..1 lowers the head, halo: soft light around her (the only glow in her shots)."""
    if halo > 0: glow(c, x + d * 40 * k, y - 300 * k, 460 * k, (255, 236, 180), halo)
    c.save(); c.translate(x, y); c.scale(k * d, k); sw = 10 * sin(T * 1.6); bob = -abs(sin(step)) * 5 if step else 0
    WH, SH, BR = (252, 249, 242), (226, 220, 210), (140, 84, 48)
    for lx, ph, near in ((-150, 0., 0), (110, pi, 0), (-110, pi, 1), (150, 0., 1)):
        sx = 26 * sin(step + ph) if step else 0; lift = max(0., sin(step + ph)) * 18 if step else 0
        shape(c, poly([(lx - 20, -170 + bob), (lx + 20, -170 + bob), (lx + 14 + sx, -lift), (lx - 14 + sx, -lift)]), WH if near else SH, 4)
        shape(c, oval(lx + sx, -lift, 22, 12), (110, 80, 60), 3)
    tail = smooth([(-190, -270 + bob), (-250, -180 + sw), (-236, -70 + sw)], False)
    c.drawPath(tail, line(INK, 14)); c.drawPath(tail, line(WH, 8)); c.drawCircle(-236, -64 + sw, 14, fill(BR))
    bodyp = smooth([(-205, -285 + bob), (-120, -345 + bob), (90, -345 + bob), (195, -295 + bob), (205, -190 + bob), (120, -150 + bob), (-150, -150 + bob), (-215, -205 + bob)])
    shape(c, bodyp, WH, 6)
    c.save(); c.clipPath(bodyp, True)
    for px, py, rx, ry in ((-120, -290, 70, 50), (20, -320, 56, 34), (120, -230, 50, 44), (-40, -200, 40, 30)): c.drawOval(R(px - rx, py - ry + bob, px + rx, py + ry + bob), fill(BR))
    c.restore(); c.drawPath(bodyp, line(INK, 6))
    c.drawPath(smooth([(60, -170 + bob), (110, -120 + bob), (160, -170 + bob)]), fill((240, 200, 190)))        # dewlap
    hx, hy_ = 0, 0
    c.save(); c.translate(185, -300 + bob); c.rotate(28 * bow + 3 * sin(T * 1.2))
    shape(c, smooth([(-50, -20), (10, -80), (60, -70), (40, 10), (-30, 40)]), WH, 5)                              # neck
    shape(c, smooth([(0, -60), (60, -120), (130, -110), (160, -40), (120, 0), (40, 10)]), WH, 6)                    # head
    c.drawOval(R(70, -118, 118, -84), fill(BR))
    shape(c, oval(140, -30, 32, 26), (240, 190, 180), 4); c.drawCircle(150, -36, 5, fill((120, 70, 70)))
    for sx in (-1, 1): hp = smooth([(70 + sx * 16, -118), (60 + sx * 40, -180), (84 + sx * 64, -200)], False); c.drawPath(hp, line(INK, 16)); c.drawPath(hp, line((236, 196, 70), 11))
    shape(c, oval(30, -100, 38, 16), (240, 236, 230), 4)                                                           # ear
    c.drawCircle(96, -74, 9, fill(INK)); c.drawCircle(99, -77, 3, fill((255, 255, 255)))
    c.drawPath(smooth([(84, -86), (96, -92), (110, -86)], False), line(INK, 3))
    c.restore()
    for i in range(10): q = i / 9; c.drawCircle(150 + 80 * q, -250 + 50 * sin(q * pi) + bob, 13, fill((255, 150, 40) if i % 2 else (230, 50, 80)))
    c.restore()

def leafplate(c, x, y, k=1.):
    """Fruits and roots of the hermitage on a big leaf, with a pot of clear water beside."""
    shape(c, smooth([(x - 150 * k, y), (x - 90 * k, y - 30 * k), (x + 90 * k, y - 30 * k), (x + 150 * k, y), (x, y + 24 * k)]), (70, 150, 70), 4)
    r = random.Random(10310)
    for i in range(9): c.drawCircle(x + r.uniform(-90, 90) * k, y - (26 + abs(r.gauss(0, 1)) * 18) * k, r.uniform(18, 25) * k, fill(r.choice([(250, 140, 40), (230, 50, 60), (255, 200, 60), (170, 110, 60)])))
    kalash(c, x + 200 * k, y, .6 * k)

# ---------------- places
def p_tapovan(c):
    """Vasishtha's yard, close: a huge banyan with hanging roots, two leaf huts, a tulsi stand, flowering bushes, the
    green ground under soft morning light."""
    r = random.Random(10311); wgrad(c, [(0, (110, 170, 226)), (.45, (232, 240, 226)), (.62, (250, 236, 190)), (1, (140, 170, 90))], -320, H + 320)
    cloudbank(c, r, 5, 180, 480, (255, 255, 255), .5, .8, 1.2)
    c.drawPath(smooth([(-320, 1150), (200, 1090), (600, 1120), (1000, 1080), (1400, 1120), (1400, 1300), (-320, 1300)]), fill((96, 150, 84)))
    for x, h in ((1250, 900), (-250, 860)): tree(c, x, 1250, h, r, (50, 124, 64), (86, 60, 42))
    c.drawRect(R(-300, 300, 120, 1260), fill((96, 70, 48))); c.drawRect(R(-300, 300, 120, 1260), line(INK, 6))
    for i in range(6): c.drawCircle(-260 + i * 90, 300 + (i % 2) * 60, 260, fill((44, 110, 58)))
    for i in range(8): x = -200 + i * 44; c.drawLine(x, 380, x + 6, 900 + (i % 3) * 120, line((110, 80, 56), 5))
    hut(c, 860, 1220, .95); hut(c, 1180, 1200, .7)
    shape(c, poly([(560, 1210), (680, 1210), (660, 1120), (580, 1120)]), (200, 120, 80), 5)
    for i in range(7): a = -pi / 2 + (i - 3) * .35; c.drawLine(620, 1110, 620 + cos(a) * 80, 1110 + sin(a) * 80, line((50, 130, 60), 9))
    for i in range(40):
        x = r.uniform(-300, 1380); y = r.uniform(1120, 1240)
        c.drawCircle(x, y, r.uniform(8, 12), fill(r.choice([(250, 160, 190), (255, 230, 120), (255, 255, 255)]), .9))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((136, 172, 92)))
    c.drawPath(poly([(420, 1240), (660, 1240), (900, H + 320), (180, H + 320)]), fill((190, 166, 110)))
    for i in range(70): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawLine(x, y, x + r.uniform(-8, 8), y - 26, line((96, 150, 70), 4))

def p_shivir(c):
    """The king's army camped just outside the hermitage forest: rows of tents in the king's colours, the trees of
    the ashram behind, smoke rising, far hills."""
    r = random.Random(10312); wgrad(c, [(0, (100, 150, 220)), (.45, (220, 230, 236)), (.6, (246, 228, 190)), (1, (190, 160, 110))], -320, H + 320)
    pts = [(-320, 1000)]; x = -320
    while x < W + 320: x += r.uniform(160, 260); pts.append((x, 1000 - r.uniform(120, 300)))
    pts.append((W + 320, 1000)); c.drawPath(poly(pts), fill((120, 146, 180)))
    for i in range(12): tree(c, -300 + i * 150 + r.uniform(-30, 30), 1080, r.uniform(500, 700), r, (40, 110, 60), (86, 60, 42))
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((180, 160, 110)))
    for row, (y, k) in enumerate(((1130, .6), (1200, .8), (1290, 1.0))):
        for i in range(9):
            tx = -260 + i * 200 + (row % 2) * 100
            tent(c, tx, y, 90 * k, 160 * k, ((236, 150, 30), (200, 50, 50), (240, 220, 180))[(i + row) % 3])
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 34, y, line((156, 130, 86), 4))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def vas_seat(c, x, T, s=1., arms="namaste", talk=0., mood="n"):
    rock(c, x, SEAT, 210 * s, G + 40)
    front(c, "vasishtha", x, SEAT + 150 * s, s, T, sit=1, arms=arms, talk=talk, mood=mood, shadow=False)

def s_hook(c, t, D, tk, T):
    """Hook: the sage Vasishtha, big, facing us on his stone seat in the hermitage, hands folded in japa; far behind,
    the flags of a whole army rise over the trees; the camera pushes in."""
    look.mood("din"); look.sun(.4, .12, .3); u = ss(t / D); z = 1.36 + .12 * u
    cam(c, z, 540, hy(z, SEAT + 150 - 780, 660)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
    for i, x in enumerate((760, 860, 980, 1080)):
        flag(c, x, 1120 - 20 * (i % 2), T + i * .7, .8, ((236, 150, 30), (200, 40, 50))[i % 2])
    smoke(c, 260, 1180, T, .8, .22)
    vas_seat(c, 540, T, 1.0, arms="namaste", mood="n")
    vig(c)
def s_pranaam(c, t, D, tk, T):
    """King Vishvamitra walks in from the left, full of joy, and bows low with folded hands; Vasishtha on his seat
    raises his hand in blessing."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.12 + .06 * u
    cam(c, z, 560, hy(z, G - 900, 560)); bg(c, "tapovan", p_tapovan, 20 * u, 0)
    b = ss((t - 1.6) / .6)
    vas_seat(c, 780, T, .92, arms=("namaste", "abhay", ss((t - 2.2) / .5)), mood="happy" if t > 2.2 else "n")
    if t < 1.6: walk(c, "raja", -140, 300, t, 0, 1.5, 1.02, 1, G + 20, weapon=False, mood="happy")
    else: stand(c, "raja", "namaste", 300, T, 1.02, 1, G + 20, weapon=False, mood="happy", head=6 + 24 * b, lean=4 + 22 * b)
    vig(c)
def s_phal(c, t, D, tk, T):
    """In front of the hut: Vasishtha, standing, offers the fruits and roots of the hermitage on a leaf and a pot of
    water; the king smiles and nods."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.22 + .06 * u; y0 = G + 30
    cam(c, z, 560, hy(z, y0 - 920, 620)); bg(c, "tapovan", p_tapovan, -40 + 30 * u, 0)
    leafplate(c, 520, y0 + 60, 1.0)
    g = ss((t - .3) / .6)
    nod = 8 * ss((t - D * .5) / .3) * (.5 + .5 * sin(T * 5))
    stand(c, "raja", "stand", 220, T, 1.0, 1, y0, weapon=False, mood="happy", a1u=20, a1f=60, head=4 + nod)
    stand(c, "vasishtha", "stand", 860, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", a1u=20 + 45 * g, a1f=60 + 50 * g, head=6 + 8 * g, lean=4 * g)
    vig(c)
def s_kushal(c, t, D, tk, T):
    """Vasishtha, close, facing us, asks after the king's people, army, treasury, friends and sons."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.52 + .12 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "tapovan", p_tapovan, 40 - 40 * u, 0)
    front(c, "vasishtha", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), talk=tk.get("VS", 0), mood="n", shadow=True)
    vig(c)
def s_uttar(c, t, D, tk, T):
    """The king, close, folds his hands and smiles: all is well, my Lord!"""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.5 + .08 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "tapovan", p_tapovan, -20 * u, 0)
    b = ss((t - .3) / .5)
    stand(c, "raja", "namaste", 470, T, 1.04, 1, y0, weapon=False, mood="happy", talk=tk.get("RV", 0), head=4 + 12 * b, lean=2 + 8 * b)
    stand(c, "vasishtha", "stand", 1010, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", a1u=20, a1f=60, head=4 + 4 * sin(T * 2))
    vig(c)
def s_satkaar(c, t, D, tk, T):
    """First the king's great army, camped outside the hermitage forest (short wide shot, soldiers and flags); then
    Vasishtha, close, smiling, raises his hand: I will feed your whole army too!"""
    cut = D * .38
    if t < cut:
        look.sun(.4, .12, .3); u = ss(t / cut); z = 1.0 + .06 * u; y0 = G + 60
        cam(c, z, 540, hy(z, y0 - 800, 760)); bg(c, "shivir", p_shivir, -40 * u, 0)
        smoke(c, 300, 1100, T, .9, .25)
        for i, x in enumerate((150, 430, 700, 950)):
            flag(c, x + 40, y0 - 480, T + i, .7, ((236, 150, 30), (200, 40, 50))[i % 2])
        for i in range(5):
            x0 = -120 + i * 240
            walk(c, f"sainik{i % 3}", x0, x0 + 90, t, .1 * i, cut, .74, 1 if i % 2 else -1, y0 - 60 + 24 * (i % 2), weapon=True, mood="n")
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.48 + .06 * v; y0 = G + 40
    look.sun(.4, .12, .2); cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "tapovan", p_tapovan, 20 * v, 0)
    stand(c, "raja", "stand", 150, T, 1.0, 1, y0, weapon=False, mood="shock" if q < 1.5 else "n", a1u=20, a1f=60, head=-4 + 4 * sin(T * 1.5))
    stand(c, "vasishtha", "stand", 700, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", talk=tk.get("VS", 0), a1u=40, a1f=100)
    vig(c)
def s_mana(c, t, D, tk, T):
    """The king, hands folded, politely declines and turns to leave; Vasishtha, smiling, shakes his head: no."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.24 + .06 * u; y0 = G + 30
    cam(c, z, 560, hy(z, y0 - 940, 620)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
    gone = D * .7; k = ss((t - D * .85) / .3)
    if t < gone:
        stand(c, "raja", "namaste", 330, T, 1.04, 1, y0, weapon=False, mood="n", talk=tk.get("RV", 0), head=8 + 6 * sin(T * 1.4), lean=6)
    else:
        turn(c, 330, (t - gone) / .3, lambda: stand(c, "raja", "namaste", 330, T, 1.04, 1, y0, weapon=False, mood="n", head=8, lean=6),
             lambda: walk(c, "raja", 330, 240, t, gone + .3, D, 1.04, -1, y0, weapon=False, mood="n"))
    shake = 10 * sin(T * 7) * k
    stand(c, "vasishtha", "stand", 820, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", a1u=20 + 50 * k, a1f=60 + 50 * k, head=4 + shake)
    vig(c)
def s_shabala(c, t, D, tk, T):
    """Payoff: the sage will not take no: he raises his hand and calls (the king beside him looks on); then Shabala,
    the beloved spotted cow, big, walks in through the glowing hermitage and stops, gently turning her head."""
    look.sun(.4, .12, .3); cut = D * .45; y0 = G + 40
    if t < cut:
        u = ss(t / cut); z = 1.2 + .06 * u
        cam(c, z, 560, y0 - 940 + 420 / z); bg(c, "tapovan", p_tapovan, 20 * u, 0)
        call = ss((t - .8) / .5)
        stand(c, "raja", "stand", 250, T, 1.0, 1, y0, weapon=False, mood="n", a1u=20, a1f=60, head=-2 + 4 * sin(T * 1.4))
        stand(c, "vasishtha", "stand", 800, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", a1u=20 + 50 * call, a1f=60 + 60 * call, head=-4 * call, lean=-4 * call)
        vig(c); return
    q = t - cut; w = ss(q / ((D - cut) * .7)); z = 1.0 + .06 * ss(q / (D - cut))
    cam(c, z, 540, y0 - 480); bg(c, "vashram", p_vashram, -20 * w, 0)
    birds(c, T, 5, 420, 10330)
    xs = 1500 - 820 * w
    shabala(c, xs, y0, 1.45, T, -1, step=(xs * .025 if 0 < w < 1 else 0.), halo=.3 + .25 * w)
    vig(c)
def s_aagya(c, t, D, tk, T):
    """Vasishtha beside Shabala, close, raises his hand and asks her to make food of the six tastes for the king and
    his army; Shabala gently bows her head."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 30
    cam(c, z, 560, y0 - 480); bg(c, "tapovan", p_tapovan, -20 * u, 0)
    b = ss((t - D * .55) / .5)
    stand(c, "vasishtha", "stand", 220, T, 1.0, 1, y0, weapon=False, mood="happy", talk=tk.get("VS", 0), a1u=45, a1f=110)
    shabala(c, 880, y0, 1.25, T, -1, bow=b, halo=.35 + .1 * sin(T * 2))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 53): the king, big, stares at the wondrous cow; Shabala glows softly at the right; the camera
    moves in on his face."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.0 + .1 * u; y0 = G + 40
    cam(c, z, 540 - 40 * u, y0 - 480 - 40 * u); bg(c, "vashram", p_vashram, -30 * u, 0)
    shabala(c, 940, y0, 1.25, T, -1, halo=.4)
    k = ss((t - 1.0) / .6)
    stand(c, "raja", "stand", 190, T, 1.0, 1, y0, weapon=False, mood="shock" if k < .5 else "happy", a1u=20 + 20 * k, a1f=60 + 20 * k, head=-6 - 4 * k, lean=4 * k)
    vig(c)

N = (S, "+2%", "+0Hz"); VS = (M, "-6%", "-14Hz"); RV = (M, "+0%", "-6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "फल-मूल खाने वाले ऋषि, एक राजा की पूरी सेना को कैसे खिलाते?", "Phal-mool khaane wale rishi, ek raja ki *poori sena* ko kaise khilaate?", pad=.1),
 L("pranaam", "N", (S, "+6%", "+2Hz"), "गाधि के पुत्र राजा विश्वामित्र ने, जप करते वसिष्ठ को झुककर प्रणाम किया।", "Gaadhi ke putra *Raja Vishvamitra* ne, japa karte *Vasishtha* ko jhukkar pranaam kiya.", pad=.1),
 L("phal", "N", (S, "+2%", "+0Hz"), "वसिष्ठ ने स्वागत करके उन्हें बिठाया, और आश्रम के फल-मूल दिए।", "Vasishtha ne swagat karke unhe bithaaya, aur ashram ke *phal-mool* diye.", pad=.1),
 L("kushal", "VS", (M, "-2%", "-12Hz"), "राजन, क्या प्रजा सुखी है? सेना, खज़ाना, मित्र, पुत्र, सब कुशल हैं?", "Rajan, kya *praja* sukhi hai? Sena, khazana, mitra, putra, sab *kushal* hain?", pad=.1),
 L("uttar", "RV", (M, "-4%", "-6Hz"), "सब कुशल है, भगवन!", "Sab *kushal* hai, bhagvan!", pad=.15),
 L("satkaar", "VS", VS, "राजन, आप विशेष अतिथि हैं। मैं आपकी पूरी सेना का भी सत्कार करूँगा!", "Rajan, aap vishesh *atithi* hain. Main aapki *poori sena* ka bhi satkaar karunga!", pad=.1),
 L("mana", "RV", (M, "+4%", "-4Hz"), "नहीं भगवन! आपके मधुर वचन ही बहुत हैं। अब जाने की आज्ञा दीजिए।", "Nahi bhagvan! Aapke *madhur vachan* hi bahut hain. Ab jaane ki *aagya* dijiye.", pad=.1),
 L("shabala", "N", (S, "-4%", "+0Hz"), "पर वसिष्ठ नहीं माने। और तब उन्होंने पुकारा अपनी प्यारी चितकबरी गाय, शबला को!", "Par Vasishtha nahi maane. Aur tab unhone pukaara apni pyaari chitkabri gaay, *Shabala* ko!", pad=.15, pre=.4),
 L("aagya", "VS", (M, "+4%", "-12Hz"), "शबला, तुम कामधेनु हो! राजा और सेना के लिए छह रस का भोजन तुरंत बनाओ!", "Shabala, tum *kaamdhenu* ho! Raja aur sena ke liye *chhah ras* ka bhojan turant banao!", pad=.15),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: शबला को देखकर राजा विश्वामित्र के मन में क्या आया?", "Agle bhaag mein: Shabala ko dekhkar Raja Vishvamitra ke *mann* mein kya aaya?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, pranaam=1, phal=0, kushal=0, uttar=0, satkaar=1, mana=1, shabala=2, aagya=2, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(103)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .27
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .26 if k % 8 == 0 else .16)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 500 * x) * np.exp(-x * 50), .05)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); au.add(f, s + .4, au.bell(523, 3.0), .1)
        if n == "pranaam": au.add(f, s + 2.2, au.bell(659, 2.5), .08)
        if n == "satkaar":
            for k in range(int(D * .38 / .5)): au.add(f, s + k * .5, thump(), .1)
        if n == "shabala": au.add(f, s, boom(1.0), .16); au.add(f, s + D * .3, au.bell(784, 3.0), .12)
        if n == "aagya": au.add(f, s + D * .55, au.bell(880, 3.0), .1)
        if n == "agle": au.add(f, s + .2, boom(.9), .1)
if __name__ == "__main__": run("bhaag103", LINES, SH, ("RAMAYAN  |  BHAAG 103", "VASISHTHA KA SATKAAR"), mus, fx)
