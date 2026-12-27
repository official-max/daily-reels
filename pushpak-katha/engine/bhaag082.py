"""Ramayan bhaag 82 (Baal kaand, sarg 31): after the sacrifice Ram and Lakshman spend the night in the hermitage; at
dawn they bow to Vishvamitra: "we are your servants, what are your commands?" The sages: Janak, king of Mithila, holds
a sacrifice; there you will see a rare and wonderful bow, given by the devas to Janak; neither gandharvas nor asuras
can bend it, how much less man; great kings came, none could raise and string it. It is kept in the sacrificial
chamber and worshipped with incense, perfume and lights. Vishvamitra takes leave of the forest deity, circumambulates
the hermitage and turns north; the sages follow with their goods on hundreds of waggons; the birds and beasts follow
until the muni asks them to turn back. At sunset they reach the river Shona, bathe, pray and offer the fire; Ram asks:
"what country is this, covered with verdant groves?" and Vishvamitra begins to tell (bhaag 83).
Script: scripts/082.md. Ram, Lakshman, Vishvamitra from the cast (unchanged). The kings at the bow and the sages are
nameless (fa.auto).
    python engine/bhaag082.py preview   -> out/preview_bhaag082.jpg
    python engine/bhaag082.py           -> out/sample_bhaag082.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front, turn
from bhaag001 import petals, pillar
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag076 import fire
from bhaag079 import deer, bird
from bhaag081 import bow, p_dhanush
from bhaag070 import flash
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, (cl, jw) in enumerate((((150, 30, 40), (240, 190, 60)), ((30, 80, 140), (220, 220, 230)))):
    sp = fa.auto("sainik", 8201 + i, CASTF, f"Dhanush uthaane wala raja {i + 1}")
    sp.update(crown="low", top="bare", cloth=list(cl), jewel=list(jw), weapon="none"); rig.CAST[f"raja{i + 1}"] = fa.make(sp)
for i in range(2): rig.CAST[f"muni{i + 1}"] = fa.make(fa.auto("rishi", 8211 + i, CASTF, f"Siddhashram muni {i + 1}"))

# ---------------- places, painted once
G = GY + 40
def p_shaala(c):
    """The bow chamber, dark: deep brown-red walls, carved pillars fading into the dark, a stone floor."""
    r = random.Random(8201); wgrad(c, [(0, (18, 8, 14)), (.45, (60, 24, 26)), (.7, (110, 54, 40)), (1, (50, 26, 24))], -320, H + 320)
    for x in (-80, 230, 850, 1160): pillar(c, x, 200, 1330, 50, (120, 76, 60), (190, 140, 70))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((80, 50, 42)))
    for i in range(9): c.drawLine(-320 + i * 220, 1330, -1200 + i * 420, H + 320, line((64, 40, 34), 4))
def p_bhor(c):
    """Siddhashram at dawn: pink-gold sky, a pale sun low between the trees, thatched huts, dew-wet earth."""
    r = random.Random(8202); wgrad(c, [(0, (90, 110, 180)), (.35, (230, 170, 180)), (.6, (255, 214, 160)), (1, (190, 150, 110))], -320, H + 320)
    glow(c, 640, 1060, 300, (255, 230, 170), .5); c.drawCircle(640, 1060, 70, fill((255, 240, 200)))
    cloudbank(c, r, 4, 500, 800, (255, 220, 220), .55, .6, 1.1)
    for x, h in ((-200, 1050), (60, 820), (1040, 880), (1290, 1060)): tree(c, x, 1290, h, r, (70, 120, 80), (90, 60, 40))
    for hx in (300, 860):
        c.drawPath(poly([(hx - 110, 1290), (hx - 110, 1150), (hx + 110, 1150), (hx + 110, 1290)]), fill((170, 124, 86)))
        c.drawPath(poly([(hx - 150, 1164), (hx, 1030), (hx + 150, 1164)]), fill((204, 168, 100)))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((196, 164, 120)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1300, 2200); c.drawLine(x, y, x + 30, y, line((172, 140, 98), 4))
def p_van(c):
    """The forest road north: green hills, tall trees on both sides, a dusty track across the frame."""
    r = random.Random(8203); wgrad(c, [(0, (120, 180, 235)), (.5, (210, 230, 240)), (.62, (190, 220, 170)), (1, (110, 150, 80))], -320, H + 320)
    mountains(c, r, 1080, 260, (120, 160, 130), (210, 230, 220))
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((110, 160, 80)))
    for x, h in ((-260, 1200), (-60, 900), (1100, 960), (1330, 1180)): tree(c, x, 1250, h, r, (50, 110, 60), (80, 56, 40))
    for i in range(10): tree(c, r.uniform(100, 1000), 1080, r.uniform(240, 380), r, (80, 140, 80), (90, 66, 46))
    c.drawPath(poly([(-320, 1180), (W + 320, 1160), (W + 320, 1500), (-320, 1520)]), fill((206, 176, 130)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1190, 1500); c.drawLine(x, y, x + 40, y, line((186, 154, 110), 4))
def p_shona(c):
    """The bank of the river Shona at sunset: orange-violet sky, the sun on the far hills, a sandy bank with reeds."""
    r = random.Random(8204); wgrad(c, [(0, (70, 50, 120)), (.35, (220, 110, 90)), (.58, (255, 180, 90)), (.62, (180, 110, 80)), (1, (120, 80, 60))], -320, H + 320)
    glow(c, 760, 1150, 320, (255, 200, 110), .6); c.drawCircle(760, 1150, 90, fill((255, 226, 150)))
    mountains(c, r, 1200, 160, (110, 70, 90), (150, 100, 110))
    c.drawRect(R(-320, 1190, W + 320, 1300), fill((200, 120, 80)))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((190, 150, 110)))
    for x in range(-300, 1400, 46): h = r.uniform(60, 140); c.drawLine(x, 1300, x + r.uniform(-14, 14), 1300 - h, line((110, 90, 50), 5))
    for x, h in ((-220, 900), (1240, 980)): tree(c, x, 1300, h, r, (70, 70, 50), (60, 40, 34))
def p_shona_raat(c):
    """The same bank at night: deep blue sky with stars and a thin moon, dark reeds."""
    r = random.Random(8205); wgrad(c, [(0, (6, 8, 30)), (.5, (24, 30, 80)), (.62, (40, 40, 80)), (1, (30, 26, 40))], -320, H + 320)
    stars(c, r, 160, 1100); moon(c, 850, 380, 50)
    mountains(c, r, 1200, 160, (30, 30, 60), (50, 50, 80))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((60, 48, 50)))
    for x in range(-300, 1400, 46): h = r.uniform(60, 140); c.drawLine(x, 1300, x + r.uniform(-14, 14), 1300 - h, line((30, 30, 30), 5))
    for x, h in ((-220, 900), (1240, 980)): tree(c, x, 1300, h, r, (24, 26, 36), (20, 20, 30))

# ---------------- things
def great_bow(c, x, y, s, lift=0., a=1.):
    """Janak's bow on its stand; lift (degrees) raises its right end a little (a king straining at it)."""
    c.save(); c.translate(x - 420 * s, y); c.rotate(-lift); c.translate(-(x - 420 * s), -y); bow(c, x, y, s, a); c.restore()
def cart(c, x, y, s, T, a=1.):
    """A bullock cart going right with the sages' goods: white bull, wooden bed with bundles, two spoked wheels."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); st = sin(T * 6 + x * .01)
    bull, dk = (236, 230, 220), (150, 140, 130)
    for lx, ph in ((150, 0), (190, pi), (270, pi), (310, 0)): c.drawLine(lx, -110, lx + 14 * sin(T * 6 + ph + x * .01), 0, line(dk, 14))
    c.drawOval(R(120, -200, 340, -100), fill(bull)); c.drawOval(R(170, -240, 240, -180), fill(bull))
    c.drawOval(R(320, -230, 400, -170 + 4 * st), fill(bull)); c.drawCircle(370, -210, 6, fill(INK))
    c.drawPath(smooth([(340, -228), (330, -270), (350, -290)], False), line((200, 180, 140), 8))
    c.drawPath(smooth([(360, -228), (372, -272), (394, -286)], False), line((200, 180, 140), 8))
    c.drawLine(20, -150, 200, -170, line((110, 70, 40), 10))
    c.drawRect(R(-280, -210, 40, -140), fill((150, 96, 56))); c.drawRect(R(-280, -210, 40, -140), line(INK, 4))
    for i, (bx, rgb) in enumerate(((-250, (220, 120, 60)), (-160, (200, 190, 150)), (-70, (180, 70, 60)))):
        c.drawOval(R(bx, -300, bx + 110, -205), fill(rgb)); c.drawLine(bx + 55, -300, bx + 55, -205, line((120, 80, 50), 4))
    for wx in (-200, -20):
        c.drawCircle(wx, -80, 80, line((90, 60, 36), 14)); q = -x / 80
        for k in range(6): a_ = q + k * pi / 3; c.drawLine(wx, -80, wx + cos(a_) * 76, -80 + sin(a_) * 76, line((110, 74, 44), 7))
        c.drawCircle(wx, -80, 14, fill((90, 60, 36)))
    c.restore()
def smoke(c, x, y, T, n=5, a=.5, seed=0):
    """Thin incense smoke curling up from a lamp stand."""
    for i in range(n):
        u = (T * .25 + i / n) % 1; c.drawCircle(x + 30 * sin(T * 1.3 + i * 2 + seed) * u, y - 400 * u, 16 + 40 * u, fill((180, 170, 180), a * (1 - u) * u * 2))
def rock(c, x, y, w, h):
    c.drawPath(smooth([(x - w, y), (x - w * .9, y - h), (x, y - h * 1.1), (x + w * .9, y - h), (x + w, y)]), fill((90, 80, 84)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: in a dark lamp-lit hall a king, big, crouches at the huge bow and heaves with all his strength; the bow's
    end only trembles and thumps back down, dust jumps. Where was this bow?"""
    drops = (1.5, 3.1); sx, sy = punchcam(t, [(0, .8)] + [(q, .7) for q in drops], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .07 * u; cam(c, z, 560, 1010); bg(c, "shaala", p_shaala, -20 * u, 10)
    for i, x in enumerate((60, 1020)): look.diya(c, x, 1360, 1.4, T, i)
    ph = min(1.6, t % 1.6) if t < 3.2 else (t - 3.2); heave = sin(pi * min(1., ph / 1.45)) if ph < 1.45 else 0.
    lift = 5.0 * heave + .8 * heave * sin(T * 40)
    stand(c, "raja1", "crouch", 870, T, 1.2, -1, G, weapon=False, mood="angry", a1u=18 + 10 * heave, a1f=30 + 14 * heave,
          a2u=10 + 10 * heave, a2f=26, h=170 + 26 * heave, lean=30 - 14 * heave, head=-10 - 10 * heave)
    great_bow(c, 500, 1300, 1.1, lift)
    for q in drops: dust(c, 900, 1330, t - q, 14, 380, (150, 120, 100), 8221)
    vig(c)
def s_pranaam(c, t, D, tk, T):
    """Dawn at Siddhashram: Ram and Lakshman bow low with joined palms before Vishvamitra, who raises his hand in blessing."""
    u = ss(t / D); z = 1.02 + .06 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 900, 560)); bg(c, "bhor", p_bhor, 20 * u, 10)
    b = ss((t - .4) / .8)
    stand(c, "lakshman", "namaste", 110, T + .5, .96, 1, y0, weapon=False, mood="happy", lean=10 + 22 * b, head=14 + 14 * b)
    stand(c, "ram", "namaste", 360, T, 1.0, 1, y0, weapon=False, mood="happy", lean=10 + 24 * ss((t - .2) / .8), head=14 + 14 * b)
    front(c, "vishvamitra", 880, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .9) / .5)), mood="happy", shadow=False)
    petals(c, T, 6, 8231); vig(c)
def s_sevak(c, t, D, tk, T):
    """Ram, close, palms half-joined, speaks to the muni; Lakshman behind him nods."""
    u = ss(t / D); z = 1.26 + .06 * u; y0 = G; cam(c, z, 480, hy(z, y0 - 900 * 1.02, 620)); bg(c, "bhor", p_bhor, -20 * u, 10)
    stand(c, "lakshman", "namaste", 150, T + .5, .96, 1, y0, weapon=False, mood="n", head=14 + 6 * sin(T * 1.8))
    stand(c, "ram", "talk", 520, T, 1.02, 1, y0, weapon=False, mood="n", talk=tk.get("RM", 0), a1u=50, a1f=118, lean=8, head=8)
    vig(c)
def s_vaani(c, t, D, tk, T):
    """Vishvamitra, close, facing us, speaks of the wonderful bow, his hand open; Ram listens at the side, amazed."""
    u = ss(t / D); z = 1.2 + .06 * u; y0 = G; cam(c, z, 600, hy(z, y0 - 940, 620)); bg(c, "bhor", p_bhor, 30 * u, 10)
    stand(c, "ram", "stand", 210, T, .98, 1, y0, weapon=False, mood="happy" if t > D * .5 else "n", head=-4 + 10 * ss((t - D * .5) / .4) + 3 * sin(T * 1.5))
    front(c, "vishvamitra", 700, y0, 1.06, T, sit=0, arms=("rest", "talk", .5 + .5 * sin(T * 1.7)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    vig(c)
def s_raja(c, t, D, tk, T):
    """Great kings tried: one king heaves at the bow and falls back; a second king who waited looks down, defeated."""
    fall = D * .55; u = ss(t / D); z = 1.04 + .06 * u; cam(c, z, 540, 1000); bg(c, "shaala", p_shaala, 20 * u, 10)
    for i, x in enumerate((60, 1020)): look.diya(c, x, 1360, 1.4, T, i + 3)
    stand(c, "raja2", "stand", 160, T + .7, .98, 1, G, weapon=False, mood="sad" if t > fall else "n", head=-4 + 22 * ss((t - fall) / .5))
    if t < fall:
        heave = sin(pi * min(1., t / fall)) ** .5; lift = 2.6 * heave + .6 * heave * sin(T * 40)
        stand(c, "raja1", "crouch", 880, T, 1.04, -1, G, weapon=False, mood="angry", a1u=18 + 10 * heave, a1f=30 + 14 * heave,
              a2u=10 + 10 * heave, a2f=26, h=170 + 26 * heave, lean=30 - 14 * heave, head=-10 - 10 * heave)
    else:
        k = ss((t - fall) / .5); v = {q: POSE["crouch"][q] + (POSE["stagger"][q] - POSE["crouch"][q]) * k for q in BASE if q != "x"}
        v["lean"] = 30 - 50 * k; v["head"] = -10 + 26 * k
        stand(c, "raja1", "crouch", 880 + 90 * k, T, 1.04, -1, G, weapon=False, mood="sad", **v); lift = 0
    great_bow(c, 560, 1310, .96, lift)
    dust(c, 900, 1330, t - fall, 14, 380, (150, 120, 100), 8241); vig(c)
def s_vida(c, t, D, tk, T):
    """Vishvamitra bows to the forest (the Vanadevata), then walks on round the hermitage; Ram and Lakshman follow."""
    t0 = 1.3; u = ss(t / D); z = 1.0 + .04 * u; y0 = G; cam(c, z, 540 + 60 * u, hy(z, y0 - 920, 580)); bg(c, "bhor", p_bhor, -40 * u, 10)
    if t < t0: stand(c, "vishvamitra", "namaste", 640, T, 1.04, -1, y0, weapon=False, mood="happy", lean=10 + 12 * ss(t / .6))
    else: walk(c, "vishvamitra", 640, 1000, t, t0, D + 1.5, 1.04, 1, y0, mood="happy")
    walk(c, "lakshman", -20, 240, t, t0 + .4, D + 1.5, .96, 1, y0, mood="n")
    walk(c, "ram", 290, 560, t, t0 + .2, D + 1.5, 1.0, 1, y0, mood="n")
    vig(c)
def s_yatra(c, t, D, tk, T):
    """The road north: bullock carts piled with the sages' goods roll along, a sage walks with them; deer and birds of
    the hermitage follow, until Vishvamitra turns and raises his hand, and they turn back."""
    back = D * .62; u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 1000); bg(c, "van", p_van, -50 * u, 10)
    for i in range(3): cart(c, -300 + 460 * i + 120 * t, 1260, .62, T)
    for i in range(7): bird(c, ((240 + i * 130 + 90 * t) if t < back else (240 + i * 130 + 90 * back - 160 * (t - back))) % 1300, 520 + 40 * sin(i * 2.1 + T), 1.4, T, i)
    stand(c, "vishvamitra", "point" if t > back - .3 else "stand", 840, T, 1.02, -1, G, weapon=False, mood="happy",
          a1u=60 + 90 * ss((t - back + .3) / .4), a1f=80 + 80 * ss((t - back + .3) / .4))
    for i, (x0, s) in enumerate(((120, 1.3), (380, 1.15))):
        if t < back: x = x0 + 60 * ss(t / back); deer(c, x, G + 20 + 40 * i, s, T, 1, i * 1.5)
        else: k = ss((t - back - .2) / 1.0); deer(c, x0 + 60 - 260 * k, G + 20 + 40 * i, s, T, 1 if k < .05 else -1, i * 1.5)
    vig(c)
def s_pooja(c, t, D, tk, T):
    """Payoff: Mithila, Janak's sacrificial hall, lit: the bow given by the devas rests on its stand; lamps burn before
    it and incense smoke rises; the camera rises slowly over it."""
    cut = D * .48
    if t < cut: u = ss(t / cut); z = 1.0 + .1 * u; cam(c, z, 540, 1040 - 60 * u)
    else: u = ss((t - cut) / (D - cut)); z = 1.14 - .05 * u; cam(c, z, 540 + 20 * u, 1040)
    bg(c, "dhanush", p_dhanush, 20 * u, 10)
    for x in (110, 970): c.drawRect(R(x - 14, 1170, x + 14, 1330), fill((160, 120, 70))); smoke(c, x, 1150, T, 6, .7, x)
    for i, x in enumerate((180, 300, 420, 660, 780, 900)): look.diya(c, x, 1340, 1.3, T, i, .35)
    glow(c, 540, 1060, 480 + 30 * sin(T * 2), (255, 210, 130), .22 * ss(t / .6))
    bow(c, 540, 1160, 1.1 + .02 * sin(T * 2))
    if t >= cut:
        b = ss((t - cut - .3) / .8)
        stand(c, "muni1", "namaste", 140, T, .95, 1, G, weapon=False, mood="happy", lean=8 + 10 * b, head=14 + 8 * b)
        stand(c, "muni2", "namaste", 950, T + 1, .95, -1, G, weapon=False, mood="happy", lean=8 + 10 * ss((t - cut - .6) / .8), head=14 + 8 * b)
    vig(c)
def s_shona(c, t, D, tk, T):
    """Sunset on the river Shona: Ram turns to Vishvamitra and asks what country this is; the muni smiles and nods;
    the river mirrors them."""
    look.mood("sandhya"); look.sun(-.5, .1, .25)
    u = ss(t / D); z = 1.12 + .05 * u; y0 = G - 60; cam(c, z, 540, hy(z, y0 - 920, 600)); bg(c, "shona", p_shona, 20 * u, 10)
    stand(c, "ram", "talk", 330, T, 1.0, 1, y0, weapon=False, mood="n", talk=tk.get("RM", 0), a1u=50, a1f=118, head=-4)
    stand(c, "vishvamitra", "stand", 800, T, 1.04, -1, y0, weapon=False, mood="happy", head=4 + 8 * ss((t - D * .7) / .3) + 2 * sin(T * 1.4))
    look.water(c, y0 + 40, y0, (60, 50, 70))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: night by the Shona, the sacred fire burns; Vishvamitra, seated on a rock and facing us, begins the story of
    his forefathers; Ram and Lakshman listen with joined palms."""
    look.mood("raat"); u = ss(t / D); z = 1.08 + .06 * u; y0 = G; cam(c, z, 560, 1000 - 30 * u); bg(c, "shona_raat", p_shona_raat, 20 * u, 10)
    rock(c, 800, y0, 190, 150)
    front(c, "vishvamitra", 800, y0, 1.0, T, sit=1, arms=("knees", "talk", .5 + .5 * sin(T * 1.6)), talk=.3 * abs(sin(T * 6)), mood="happy", shadow=False)
    stand(c, "lakshman", "namaste", 150, T + .5, .9, 1, y0 + 10, weapon=False, mood="n", head=14 + 4 * sin(T * 1.3))
    stand(c, "ram", "namaste", 340, T, .94, 1, y0 + 10, weapon=False, mood="happy", head=14 + 4 * sin(T * 1.1))
    fire(c, 570, y0 + 150, T, 1.1); look.light(c, 570, y0 + 40, (255, 150, 60), 520, 1.2)
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "सोचो, जिस धनुष को गंधर्व और असुर भी न झुका सके, वो कहाँ था?", "Socho, jis *dhanush* ko gandharv aur asur bhi na jhuka sake, woh *kahan* tha?", pad=.1),
 L("pranaam", "N", (S, "+0%", "+0Hz"), "यज्ञ के अगले दिन सुबह, राम-लक्ष्मण ने विश्वामित्र को प्रणाम किया।", "Yagya ke agle din *subah*, Ram-Lakshman ne Vishwamitra ko *pranaam* kiya.", pad=.15),
 L("sevak", "RM", (M, "-2%", "+4Hz"), "गुरुदेव, हम दोनों आपके सेवक हैं। अब क्या आज्ञा है?", "Gurudev, hum dono aapke *sevak* hain. Ab kya *aagya* hai?", pad=.15),
 L("vaani", "VM", (M, "-4%", "-16Hz"), "राम, चलो एक अद्भुत धनुष देखने। उसे गंधर्व और असुर भी झुका न सके!", "Ram, chalo ek *adbhut dhanush* dekhne. Use gandharv aur asur bhi *jhuka na sake*!", pad=.15),
 L("raja", "VM", (M, "+2%", "-18Hz"), "बड़े-बड़े राजा आए, पर कोई उसे उठा भी न सका!", "Bade-bade *raja* aaye, par koi use *utha* bhi na saka!", pad=.2),
 L("vida", "N", (S, "-4%", "+0Hz"), "मुनि ने वनदेवता से विदा ली, आश्रम की परिक्रमा की, और उत्तर की ओर चल पड़े।", "Muni ne *vandevata* se vida li, ashram ki *parikrama* ki, aur uttar ki or chal pade.", pad=.15),
 L("yatra", "N", (S, "+8%", "+2Hz"), "सैकड़ों गाड़ियों में मुनियों का सामान चला, और आश्रम के पशु-पक्षी भी पीछे चल पड़े!", "Saikdon *gaadiyon* mein muniyon ka saamaan chala, aur ashram ke *pashu-pakshi* bhi peeche chal pade!", pad=.2),
 L("pooja", "N", (S, "-8%", "+2Hz"), "वो धनुष देवताओं ने राजा जनक को दिया था। मिथिला की यज्ञशाला में उसकी धूप-दीप से पूजा होती है!", "Woh dhanush *devtaon* ne Raja Janak ko diya tha. Mithila ki *yagyashala* mein uski dhoop-deep se pooja hoti hai!", pad=.25, pre=.5),
 L("shona", "RM", (M, "-2%", "+6Hz"), "गुरुदेव, हरे-भरे वनों वाला यह कौन सा देश है?", "Gurudev, hare-bhare vano wala yeh *kaun sa desh* hai?", pad=.2),
 L("agle", "N", (S, "+6%", "+4Hz"), "अगले भाग में: विश्वामित्र सुनाते हैं राजा कुश के वंश की कथा!", "Agle bhaag mein: Vishwamitra sunaate hain *Raja Kush* ke *vansh* ki katha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, pranaam=0, sevak=0, vaani=1, raja=2, vida=0, yatra=1, pooja=1, shona=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(82)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .4 if k % 8 == 0 else .26)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .1)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            au.add(f, s + .02, boom(1.0), .35)
            for q in (1.5, 3.1): au.add(f, s + q, thump(50, .6, 7), .5)
        if n == "raja": au.add(f, s + D * .55, thump(50, .6, 7), .5)
        if n == "pranaam": au.add(f, s + .9, au.bell(523, 2.4), .12)
        if n == "pooja": au.add(f, s + .3, au.bell(392, 3.0), .16); au.add(f, s + 1.6, au.bell(587, 2.4), .1)
        if n == "agle": au.add(f, s + .3, boom(1.0), .22)
if __name__ == "__main__": run("bhaag082", LINES, SH, ("RAMAYAN  |  BHAAG 82", "MITHILA KI OR"), mus, fx)
