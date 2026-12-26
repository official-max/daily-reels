"""Ramayan bhaag 80 (Baal kaand, sarg 29): asked whose hermitage this is, Vishvamitra tells Ram: here the Blessed Lord
Vishnu practised austerities for immeasurable years; it is called Siddhashram. Bali, son of Virochana, conquered Indra
and the devas and ruled the three worlds; while his sacrifice was still going on, the devas led by Agni came to Vishnu
here: "take the form of a dwarf (Vamana) and help us". Kashyap with Aditi, after a thousand years of tapas, praised
Vishnu and asked as a boon: "become the son of my wife and me". Vishnu was born of Aditi as Vamana, went to Bali as a
mendicant, asked for ground of three strides and covered the whole universe in three steps. "Here the rakshasas wreak
destruction; remain here and slay them. This hermitage is not only mine but thine also." The sages of Siddhashram
welcome them, the sacrifice begins and the two princes keep vigil through the night.
Script: scripts/080.md. Ram, Lakshman, Vishvamitra, Vishnu, Indra, Bali, Marich, Subahu from the cast (unchanged);
Vamana, Agni, Kashyap, Aditi added to the cast. The sages of the hermitage are nameless (fa.auto).
    python engine/bhaag080.py preview   -> out/preview_bhaag080.jpg
    python engine/bhaag080.py           -> out/sample_bhaag080.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import fire
from bhaag056 import bowman
from bhaag070 import altar, soar
from bhaag073 import flash
from bhaag077 import fade, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Vishnu", "Indra", "Bali", "Marich", "Subahu", "Vamana", "Agni", "Kashyap", "Aditi"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i in range(2): rig.CAST[f"muni{i + 1}"] = fa.make(fa.auto("rishi", 8001 + i, CASTF, f"Siddhashram muni {i + 1}"))

# ---------------- places, painted once
def p_siddh(c):
    """Siddhashram at an autumn dusk: soft rose-gold sky with a round moon, huts of thatch, tall trees, a swept yard."""
    r = random.Random(8001); wgrad(c, [(0, (90, 110, 180)), (.4, (220, 170, 180)), (.62, (250, 214, 160)), (1, (190, 150, 100))], -320, H + 320)
    moon(c, 820, 520, 80)
    for x, h in ((-200, 1000), (60, 820), (1040, 880), (1290, 1040)): tree(c, x, 1300, h, r, (60, 110, 70), (80, 56, 40))
    for hx in (300, 700):
        c.drawPath(poly([(hx - 130, 1260), (hx - 130, 1100), (hx + 130, 1100), (hx + 130, 1260)]), fill((170, 120, 80)))
        c.drawPath(poly([(hx - 170, 1120), (hx, 960), (hx + 170, 1120)]), fill((200, 160, 90)))
        for i in range(8): c.drawLine(hx - 150 + i * 42, 1116, hx, 970, line((160, 120, 66), 3))
        c.drawRect(R(hx - 34, 1170, hx + 34, 1260), fill((70, 46, 36)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((200, 164, 112)))
    for i in range(46): x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); c.drawLine(x, y, x + 34, y, line((176, 138, 90), 4))
def p_tap(c):
    """The tapovan of the old days: golden mist, white peaks far away, a lotus pond, flowering trees."""
    r = random.Random(8002); wgrad(c, [(0, (250, 200, 120)), (.45, (255, 236, 196)), (.65, (190, 220, 170)), (1, (110, 160, 100))], -320, H + 320)
    c.drawPath(smooth([(-320, 1150), (0, 820), (260, 900), (520, 700), (800, 880), (1100, 760), (1400, 1150)]), fill((220, 214, 230)))
    c.drawPath(smooth([(440, 760), (520, 700), (600, 760), (520, 750)]), fill((255, 255, 255), .9))
    for x, h in ((-150, 980), (90, 800), (990, 820), (1240, 980)): tree(c, x, 1280, h, r, (90, 150, 80), (100, 70, 50))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(300, 520); c.drawCircle(x, y + 400 * (x < 200 or x > 900), 9, fill((255, 160, 190), .8))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((130, 176, 100)))
    c.drawOval(R(-200, 1560, 440, 1760), fill((90, 150, 190))); c.drawOval(R(700, 1580, 1300, 1780), fill((90, 150, 190)))
    for x, y in ((40, 1640), (200, 1610), (880, 1660), (1060, 1640)): c.drawCircle(x, y, 22, fill((250, 150, 180))); c.drawCircle(x, y, 9, fill((255, 220, 90)))
def p_bali(c):
    """Bali's sacrifice ground: a red-gold sky, tall striped banners, golden pillars, a stone floor."""
    r = random.Random(8003); wgrad(c, [(0, (120, 30, 40)), (.45, (230, 110, 60)), (.66, (255, 200, 120)), (1, (150, 90, 60))], -320, H + 320)
    cloudbank(c, r, 5, 300, 620, (255, 170, 120), .45, .7, 1.4)
    for x in (-60, 220, 860, 1140):
        c.drawRect(R(x - 34, 620, x + 34, 1280), fill((230, 180, 70))); c.drawRect(R(x - 46, 600, x + 46, 640), fill((250, 214, 110)))
        c.drawRect(R(x - 46, 1260, x + 46, 1290), fill((250, 214, 110)))
    for x in (80, 1000):
        c.drawLine(x, 1280, x, 420, line((90, 50, 30), 8))
        for k in range(4): c.drawPath(poly([(x, 440 + k * 60), (x + 130, 470 + k * 60), (x, 500 + k * 60)]), fill((200, 40, 40) if k % 2 else (250, 210, 60)))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((180, 130, 100)))
    for i in range(8): c.drawLine(-320 + i * 240, 1280, -800 + i * 400, H + 320, line((150, 104, 80), 4))
def p_brahmaand(c):
    """The universe: deep blue-violet space full of stars, the round edge of the earth below."""
    r = random.Random(8004); wgrad(c, [(0, (10, 8, 40)), (.5, (40, 30, 100)), (.8, (90, 60, 140)), (1, (30, 30, 60))], -900, H + 900)
    for i in range(260): c.drawCircle(r.uniform(-900, 2000), r.uniform(-900, 1700), r.uniform(1.5, 5), fill((255, 248, 220), r.uniform(.3, 1)))
    for i in range(6): c.drawCircle(r.uniform(-600, 1700), r.uniform(-800, 600), r.uniform(80, 200), fill((160, 120, 220), .12))
    c.drawCircle(540, 1500 + 2200, 2200, fill((60, 130, 190))); c.drawCircle(540, 1500 + 2200, 2200, line((180, 230, 255), 16, .7))
    for x, y, rr in ((100, 1600, 160), (700, 1560, 220), (1100, 1640, 180), (-300, 1700, 200)): c.drawOval(R(x - rr, y - rr * .4, x + rr, y + rr * .4), fill((80, 160, 90)))
def p_raat(c):
    """Siddhashram at night: deep blue sky with stars and the moon, black trees, a dark yard."""
    r = random.Random(8005); wgrad(c, [(0, (8, 10, 34)), (.55, (30, 36, 80)), (.66, (50, 50, 90)), (1, (40, 30, 30))], -320, H + 320)
    stars(c, r, 130, 1000); moon(c, 860, 420, 70)
    for x, h in ((-200, 1000), (60, 820), (1040, 880), (1290, 1040)): tree(c, x, 1300, h, r, (16, 30, 30), (20, 16, 20))
    for hx in (300, 760): c.drawPath(poly([(hx - 170, 1270), (hx - 170, 1110), (hx, 960), (hx + 170, 1110), (hx + 170, 1270)]), fill((26, 26, 40)))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((70, 50, 40)))
def p_ghor(c):
    """The same night gone dark and smoky: purple-black clouds roll over the sky, the trees black."""
    r = random.Random(8006); wgrad(c, [(0, (10, 4, 16)), (.5, (60, 18, 40)), (.75, (120, 40, 40)), (1, (40, 20, 24))], -320, H + 320)
    for i in range(20):
        x, y, k = r.uniform(-250, W + 250), r.uniform(-100, 1100), r.uniform(.8, 1.6)
        for q in range(-2, 3): c.drawCircle(x + q * 80 * k, y - (2 - abs(q)) * 28 * k, 110 * k, fill(mix((40, 16, 40), (100, 40, 60), r.random()), .7))
    for x, h in ((-200, 900), (80, 700), (1020, 760), (1300, 920)): tree(c, x, 1320, h, r, (14, 10, 18), (14, 10, 18))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((40, 26, 26)))

# ---------------- things
G = GY + 40
def foot(c, x, y, s, a=1., rot=0.):
    """A glowing golden footprint (Vamana's step) in the air or on the ground, never on a person."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawOval(R(-110, -190, 110, 170), fill((255, 220, 120), .22 * a))
    q = smooth([(-30, 140), (-46, 90), (-34, 30), (-50, -40), (-44, -90), (0, -110), (44, -90), (52, -30), (36, 40), (40, 100), (24, 146), (-4, 156)])
    c.drawPath(q, fill((255, 210, 80), a)); c.drawPath(q, line((190, 90, 20), 7, a))
    for tx, ty, tr in ((-34, -136, 22), (2, -150, 18), (30, -144, 15), (52, -130, 13), (68, -110, 11)):
        c.drawCircle(tx, ty, tr, fill((255, 210, 80), a)); c.drawCircle(tx, ty, tr, line((190, 90, 20), 6, a))
    c.restore()
def rock(c, x, top, w, bottom):
    """A flat stone seat for a sage sitting facing us."""
    shape(c, smooth([(x - w, bottom), (x - w - 20, top + 40), (x - w + 30, top), (x + w - 30, top), (x + w + 20, top + 40), (x + w, bottom)]), (150, 140, 130), 6)
    c.drawLine(x - w + 40, top + 50, x + w - 60, top + 54, line((120, 110, 104), 5))
def lotus_seat(c, x, y, w):
    for k in range(7):
        q = (k - 3) / 3; shape(c, smooth([(x + q * w - 50, y), (x + q * w, y - 60 + abs(q) * 20), (x + q * w + 50, y)]), (250, 160, 190), 4)
def W2(z, cx, cy, sx, sy): return cx + (sx - 540) / z, cy + (sy - 960) / z   # screen point -> world point under cam(z, cx, cy)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the little brahmachari Vamana, big, facing us at Bali's sacrifice; behind him three golden footprints
    appear one after another, climbing into the sky: three steps ... and the three worlds?"""
    u = ss(t / D); z = 1.28 + .08 * u; y0 = G + 10; top = y0 - 900 * .86 * 1.15; cy = hy(z, top, 600); cam(c, z, 470, cy); bg(c, "bali", p_bali, 20 * u, 10)
    altar(c, 150, y0 - 10, .8, T)
    for i, (sx, sy, rt) in enumerate(((800, 1260, 10), (850, 960, 20), (780, 680, 30))):
        x, y = W2(z, 470, cy, sx, sy); foot(c, x, y, .8, ss((t - .2 - i * .6) / .3), rt)
    front(c, "vamana", 470, y0, 1.15, T, sit=0, arms=("rest", "abhay", ss(t / .5)), mood="happy", shadow=False)
    petals(c, T, 8, 8011); vig(c)
def s_poochh(c, t, D, tk, T):
    """Siddhashram at dusk: Ram walks in and points at the hermitage; Vishvamitra turns to him and begins to tell."""
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900, 470)); bg(c, "siddh", p_siddh, -30 * u, 10)
    k = ss((t - D * .5) / .3)
    stand(c, "vishvamitra", "talk" if k > .5 else "stand", 880, T, 1.04, -1, y0, weapon=False, mood="happy", talk=.3 * abs(sin(T * 5)) * k, a1u=30 + 20 * k, a1f=80 + 30 * k, head=6 * sin(T * 1.4))
    walk(c, "ram", 20, 230, t, 0, D * .45, 1.0, 1, y0, mood="n", weapon=True, n="point", a1u=130, a1f=140, head=-14)
    petals(c, T, 10, 8021); vig(c)
def s_vishnu(c, t, D, tk, T):
    """The old days: Lord Vishnu, facing us, seated on a stone in deep tapas, a soft light around him, sparks circling."""
    u = ss(t / D); s = 1.06; z = 1.32 + .1 * u; seat = G - 260; y0 = seat + 150 * s; cam(c, z, 540, hy(z, y0 - 900 * 1.08 * s + 150 * s, 600)); bg(c, "tap", p_tap, 20 * u, 10)
    glow(c, 540, y0 - 560, 520, (255, 240, 190), .45 + .1 * sin(T * 2))
    rock(c, 540, seat, 230, G + 40)
    front(c, "vishnu", 540, y0, s, T, sit=1, arms="abhay", mood="n", shadow=False)
    sparks(c, T, 540, y0 - 520, 14, .8, 8031, (255, 236, 170), 420); petals(c, T, 10, 8032); vig(c)
def s_bali(c, t, D, tk, T):
    """Bali, son of Virochana, facing us, proud and mighty at his sacrifice; the defeated Indra kneels, head bowed."""
    hit = .5; sx, sy = punchcam(t, [(hit, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900 * 1.12 * 1.0, 520)); bg(c, "bali", p_bali, -20 * u, 10)
    altar(c, 180, y0 - 40, .7, T)
    front(c, "bali", 450, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .5)), talk=.15 * abs(sin(T * 4)), mood="happy", shadow=False)
    stand(c, "indra", "kneel", 870, T, .92, -1, y0, weapon=False, mood="sad", head=20 + 14 * ss((t - 1.) / .6))
    vig(c)
def s_binti(c, t, D, tk, T):
    """The devas led by Agni come to Vishnu with joined palms: 'take the Vamana form and protect us!' Vishnu nods."""
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900 * 1.08, 520)); bg(c, "tap", p_tap, -20 * u, 10)
    glow(c, 900, y0 - 520, 380, (255, 236, 180), .35)
    stand(c, "vishnu", "stand", 920, T, 1.0, -1, y0, weapon=True, mood="happy", a1u=26, a1f=70, head=6 * ss((t - D * .7) / .3) + 3 * sin(T * 1.3))
    stand(c, "indra", "namaste", 110, T, .96, 1, y0, weapon=False, mood="sad", head=14 + 4 * sin(T * 1.5))
    stand(c, "agni", "talk", 420, T, 1.0, 1, y0, weapon=False, talk=tk.get("AG", 0), mood="n", a1u=50, a1f=118)
    vig(c)
def s_var(c, t, D, tk, T):
    """Kashyap and Aditi pray with joined palms; Vishnu blesses them, a flash, and in his place stands the boy Vamana,
    their son."""
    hit = D * .62; u = ss(t / D); z = 1.1 + .06 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900 * 1.08, 500)); bg(c, "tap", p_tap, 20 * u, 10)
    k = ss((t - hit) / .3)
    if k < 1: glow(c, 790, y0 - 560, 420, (255, 236, 180), .4 * (1 - k))
    stand(c, "kashyap", "namaste", 160, T, 1.0, 1, y0, weapon=False, mood="happy", head=10 + 4 * sin(T * 1.2))
    stand(c, "aditi", "namaste", 380, T + .7, 1.0, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.4))
    fade(c, 1 - k, lambda: front(c, "vishnu", 790, y0, .96, T, sit=0, arms="abhay", mood="happy", shadow=False))
    fade(c, k, lambda: front(c, "vamana", 760, y0, 1.06, T, sit=0, arms="namaste", mood="happy", shadow=False))
    if t > hit: sparks(c, T, 760, y0 - 420, 14, .8 * (1 - ss((t - hit - 1.4) / .6)), 8061, (255, 236, 170), 320)
    flash(c, t, hit, .6, (255, 248, 230)); vig(c)
def s_teen(c, t, D, tk, T):
    """The answer: Vamana asks Bali for three steps of ground, Bali grants it; then in the universe Vamana grows
    immense and his three golden steps cover the earth, the sky and beyond."""
    cut = D * .4; y0 = G + 10
    if t < cut:
        u = ss(t / cut); z = 1.16 + .06 * u; cam(c, z, 540, hy(z, y0 - 900 * 1.12, 500)); bg(c, "bali", p_bali, 30 * u, 10)
        stand(c, "bali", "talk", 850, T, 1.0, -1, y0, weapon=False, mood="happy", talk=.2 * abs(sin(T * 4)), a1u=40 + 20 * ss((t - 1.) / .5), a1f=100)
        stand(c, "vamana", "talk", 250, T, 1.1, 1, y0, weapon=True, mood="happy", a1u=40 + 14 * ss((t - .3) / .4), a1f=96 + 20 * sin(T * 3), head=-10)
        vig(c); flash(c, t, cut - .05, .5, (255, 248, 230)); return
    q = t - cut; k = ss(q / 2.4); s = .45 + 1.2 * k; yb = 1500; z = .62 + .03 * ss(q / 5)
    cy = hy(z, yb - 900 * .86 * 1.65, 600); cam(c, z, 540, cy); bg(c, "brahmaand", p_brahmaand, 0, 0, 900)
    for i, (sx, sy, rt) in enumerate(((260, 1330, -10), (820, 900, 15), (330, 520, 25))):   # step 1 on the earth, 2 in the sky, 3 beyond
        x, y = W2(z, 540, cy, sx, sy); foot(c, x, y, .9 / z * .8, ss((q - .6 - i * .8) / .3), rt)
    glow(c, 540, yb - 900 * .86 * s * .55, 700 * s, (255, 230, 160), .3)
    front(c, "vamana", 540, yb, s, T, sit=0, arms="abhay", mood="happy", step=(T * 3.5 if q < 2.4 else 0), shadow=False)
    vig(c); flash(c, t, cut + .05, .5, (255, 248, 230))
def s_rakshas(c, t, D, tk, T):
    """Vishvamitra, close, facing us: angry at the rakshasas who ruin the hermitage, then warm: 'it is yours too';
    Ram beside him listens and nods."""
    u = ss(t / D); z = 1.34 + .06 * u; y0 = G + 10; cam(c, z, 500, hy(z, y0 - 900 * 1.02, 600)); bg(c, "siddh", p_siddh, 20 * u, 10)
    md = "angry" if t < D * .6 else "happy"
    front(c, "vishvamitra", 740, y0, 1.02, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood=md, shadow=False)
    stand(c, "ram", "stand", 210, T, 1.0, 1, y0, weapon=False, mood="n" if t < D * .6 else "happy", a1u=10, a1f=30, head=6 * sin(T * 1.6) + 6 * ss((t - D * .5) / .3))
    vig(c)
def s_yagya(c, t, D, tk, T):
    """The sages of Siddhashram greet them with joined palms; then night: the sacrifice fire, Vishvamitra in it,
    Ram and Lakshman on guard with their bows."""
    cut = D * .36; y0 = G + 10
    if t < cut:
        u = ss(t / cut); z = .94 + .06 * u; cam(c, z, 540, hy(z, y0 - 900, 500)); bg(c, "siddh", p_siddh, -20 * u, 10)
        for i, x in ((1, 790), (2, 990)): stand(c, f"muni{i}", "namaste", x, T + i, .98, -1, y0, weapon=False, mood="happy", lean=10 + 6 * sin(T * 2 + i))
        stand(c, "lakshman", "namaste", 90, T + .5, .96, 1, y0, weapon=False, mood="happy")
        stand(c, "ram", "namaste", 320, T, 1.0, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.7))
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.06 + .08 * u; cam(c, z, 540, hy(z, y0 - 900, 470)); bg(c, "raat", p_raat, 20 * u, 10)
    s = .9; front(c, "vishvamitra", 540, y0 - 140, s, T, sit=1, arms="namaste", mood="n", shadow=False)
    altar(c, 540, y0 + 20, .9, T)
    stand(c, "lakshman", "guard", 160, T + .5, .98, 1, y0, weapon=True, mood="n", head=-6 + 10 * sin(T * .9))
    stand(c, "ram", "guard", 920, T, 1.0, -1, y0, weapon=True, mood="n", head=-6 + 10 * sin(T * .8 + 1))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: the dark sky over the sacrifice; Marich and Subahu come in a smoke cloud, Ram draws his bow at them."""
    u = ss(t / D); cam(c, 1.0, 540, 960 - 30 * u); bg(c, "ghor", p_ghor, 20 * u, 10)
    altar(c, 560, G + 40, .7, T, smoke=.4)
    k = ss(t / 1.2)
    soar(c, "marich", 600 + 30 * sin(T * .8), 1130 - 80 * (1 - k), .8, T, ph=0.)
    soar(c, "subahu", 910 + 20 * sin(T * .7 + 1), 1200 - 80 * (1 - k), .78, T, ph=1.3)
    bowman(c, "ram", 170, G + 30, 1.0, T, .5 + .4 * ss((t - .6) / .6), 1, mood="angry", up=.6)
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz"); AG = (M, "+8%", "-6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+16%", "+6Hz"), "सिर्फ़ तीन कदम ज़मीन माँगी, और तीनों लोक नाप लिए, कौन था वो?", "Sirf *teen kadam* zameen maangi, aur *teeno lok* naap liye, kaun tha woh?", pad=.1),
 L("poochh", "N", (S, "+8%", "+2Hz"), "राम ने पूछा, यह आश्रम किसका है? विश्वामित्र बोले,", "Ram ne poochha, yeh *ashram* kiska hai? *Vishwamitra* bole,", pad=.1),
 L("vishnu", "VM", (M, "-6%", "-18Hz"), "राम, यहाँ भगवान विष्णु ने अनगिनत वर्ष तप किया। यही है सिद्धाश्रम!", "Ram, yahan *Bhagwan Vishnu* ne anginat varsh tap kiya. Yahi hai *Siddhashram*!", pad=.15),
 L("bali", "N", (S, "+10%", "-2Hz"), "तब विरोचन के पुत्र बलि ने इंद्र को जीतकर तीनों लोकों पर राज किया।", "Tab *Virochan* ke putra *Bali* ne Indra ko jeetkar teeno lokon par raaj kiya.", pad=.15),
 L("binti", "AG", AG, "प्रभु, बलि का यज्ञ पूरा होने से पहले, वामन रूप लेकर हमारी रक्षा कीजिए!", "Prabhu, Bali ka *yagya* poora hone se pehle, *Vaaman* roop lekar hamari raksha kijiye!", pad=.15),
 L("var", "N", (S, "-4%", "+0Hz"), "कश्यप और अदिति के तप से प्रसन्न होकर, विष्णु उनके पुत्र बने।", "*Kashyap* aur *Aditi* ke tap se prasann hokar, Vishnu unke *putra* bane.", pad=.2),
 L("teen", "N", (S, "-2%", "+4Hz"), "भिक्षु वामन ने बलि से तीन कदम ज़मीन माँगी, और तीन कदम में पूरा ब्रह्मांड नाप लिया!", "Bhikshu Vaaman ne Bali se teen kadam zameen maangi, aur teen kadam mein *poora brahmaand* naap liya!", pad=.4, pre=.4),
 L("rakshas", "VM", (M, "-2%", "-20Hz"), "अब यहाँ राक्षस विनाश करते हैं। राम, उन्हें मारो! यह आश्रम तुम्हारा भी है।", "Ab yahan *rakshas* vinaash karte hain. Ram, unhe maaro! Yeh ashram *tumhara* bhi hai.", pad=.15),
 L("yagya", "N", (S, "+2%", "+0Hz"), "मुनियों ने स्वागत किया। यज्ञ शुरू हुआ, और राम-लक्ष्मण रात भर पहरा देते रहे।", "Muniyon ne swagat kiya. *Yagya* shuru hua, aur Ram-Lakshman raat bhar *pehra* dete rahe.", pad=.2),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: मारीच और सुबाहु यज्ञ तोड़ने आ पहुँचे!", "Agle bhaag mein: *Maarich* aur *Subahu* yagya todne aa pahunche!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, poochh=0, vishnu=0, bali=1, binti=1, var=1, teen=2, rakshas=1, yagya=0, agle=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .08), (110.0, .06)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(80)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .42 if k % 8 == 0 else .3)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .12)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            for i in range(3): au.add(f, s + .2 + i * .6, boom(.6), .18); au.add(f, s + .25 + i * .6, au.bell(392 * 2 ** (i / 4), 1.6), .1)
        if n == "vishnu": au.add(f, s + .3, au.bell(523, 3.0), .14)
        if n == "bali": au.add(f, s + .5, boom(1.0), .3)
        if n == "var": au.add(f, s + D * .62, au.bell(784, 3.0), .18); wh(s + D * .6, .2, .6)
        if n == "teen":
            au.add(f, s + D * .4, boom(1.6), .45)
            for i in range(3): au.add(f, s + D * .4 + .6 + i * .8, boom(.8), .3); au.add(f, s + D * .4 + .65 + i * .8, au.bell(330 * 2 ** (i / 3), 2.0), .12)
        if n == "yagya": au.add(f, s + D * .36, au.bell(659, 2.4), .1)
        if n == "agle": wh(s + .1, .3, 1.0); au.add(f, s + .3, boom(1.2), .3)
if __name__ == "__main__": run("bhaag080", LINES, SH, ("RAMAYAN  |  BHAAG 80", "SIDDHASHRAM KA RAHASYA"), mus, fx)
