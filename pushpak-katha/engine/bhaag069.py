"""Ramayan bhaag 69 (Baal kaand, sarg 18): the yagya ends, the guests go home. Twelve months later, on the ninth day of
Chaitra, under Punarvasu, with five planets exalted, Kaushalya gives birth to Shri Ram, Vishnu himself; Kaikeyi to
Bharat (a quarter of Vishnu's glory), Sumitra to Lakshman and Shatrughna. Gandharvas sing, apsaras dance, celestial
drums sound and the gods shower flowers; Ayodhya rejoices. On the twelfth day Vasishtha names the four. They learn the
Veda, elephant, horse, chariot and archery; Ram excels all in truth and energy. Lakshman loves Ram as his own life:
neither sleeps nor eats without the other, and when Ram goes hunting Lakshman follows with bow to guard him. Bharat
and Shatrughna love each other the same way. (Vishvamitra's arrival at the end of the sarg is the teaser for bhaag 70.)
Script: scripts/069.md. Ram, Lakshman, Bharat, Kaushalya, Kaikeyi, Sumitra, Vasishtha, Dashrath from the cast
(unchanged); Shatrughna and Vishvamitra are new designs in cast/ramayan.json; dancers and drummers are extras. 60 fps.
    python engine/bhaag069.py preview   -> out/preview_bhaag069.jpg
    python engine/bhaag069.py           -> out/sample_bhaag069.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front, turn
from bhaag001 import petals, pillar, arch, lamp, p_sabha, p_dwar
from bhaag002 import dancer, notes
from bhaag006 import wgrad, cloudbank
from bhaag024 import fade
from bhaag034 import hy
from bhaag036 import drum, stick
from bhaag056 import bowman, baan, hand, flag, birds
from bhaag067 import held
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Bharat", "Shatrughna", "Kaushalya", "Kaikeyi", "Sumitra", "Vasishtha", "Dashrath", "Vishvamitra"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for n in ("kaushalya", "kaikeyi", "sumitra", "vasishtha", "dashrath", "bharat"): rig.CAST[n]["weapon"] = None
GIRL = lambda n, hair, crown, cl, eg, jw, sk: dict(name=n, kind="human", sex="f", age="young", skin=sk, hair=hair, crown=crown, tilak="dot", eyes="kind", top="blouse", lower="saree", cloth=cl, edge=eg, jewel=jw, weapon="none", size=.86)
for sp in (GIRL("Nartaki1", "braid", "tiara", [250, 120, 60], [255, 230, 150], [40, 150, 200], "wheat"),
           GIRL("Nartaki2", "long", "none", [60, 170, 150], [250, 210, 90], [230, 60, 90], "fair")):
    p = fa.make(sp); p["weapon"] = None; rig.CAST[sp["name"].lower()] = p

# ---------------- places, painted once
def nagari(c, r, y, k=1., rgb=(250, 244, 230), roof=(250, 196, 60)):
    """Ayodhya's white palaces: rows of houses with round domes and golden finials (not golden Lanka)."""
    for i in range(13):
        x = -300 + i * 140 + r.uniform(-20, 20); h = r.uniform(140, 340) * k; w = r.uniform(50, 70) * k
        c.drawRect(R(x - w, y - h, x + w, y + 40), fill(rgb)); c.drawRect(R(x + w * .4, y - h, x + w, y + 40), fill(mix(rgb, (150, 120, 140), .25)))
        c.drawPath(smooth([(x - w - 6, y - h + 4), (x - w * .7, y - h - w * .9), (x, y - h - w * 1.5), (x + w * .7, y - h - w * .9), (x + w + 6, y - h + 4)]), fill(roof))
        c.drawLine(x, y - h - w * 1.5, x, y - h - w * 1.5 - 30 * k, line(roof, 5)); c.drawCircle(x, y - h - w * 1.5 - 32 * k, 7 * k, fill((255, 250, 220)))
        for q in range(int(h / 90)): c.drawPath(smooth([(x - 14 * k, y - h + 80 + q * 80), (x - 14 * k, y - h + 56 + q * 80), (x, y - h + 44 + q * 80), (x + 14 * k, y - h + 56 + q * 80), (x + 14 * k, y - h + 80 + q * 80)]), fill((190, 60, 70)))
def p_mahal(c):
    """A palace terrace of Ayodhya at golden evening: rose-gold sky, white domes far away, a carved balustrade."""
    r = random.Random(6911); wgrad(c, [(0, (120, 70, 140)), (.4, (240, 150, 120)), (.7, (255, 210, 150)), (1, (255, 236, 200))], -320, H + 320)
    glow(c, 540, 900, 500, (255, 236, 180), .5); cloudbank(c, r, 8, 300, 700, (255, 220, 220), .4, .7, 1.6)
    nagari(c, r, 1100, .9)
    for x in (-110, 1190): pillar(c, x, 200, 1300, 70, (250, 240, 226), (250, 196, 60))
    c.drawRect(R(-320, 1150, W + 320, 1190), fill((250, 236, 214)))
    for i in range(24): x = -300 + i * 72; shape(c, smooth([(x, 1300), (x - 14, 1240), (x, 1190), (x + 14, 1240)]), (240, 226, 200), 3)
    c.drawRect(R(-320, 1290, W + 320, 1320), fill((250, 236, 214)))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((210, 150, 120)))
    for i in range(8): c.drawLine(-320, 1360 + i * 100, W + 320, 1360 + i * 100, line((180, 120, 100), 3, .6))
def p_raat(c):
    """Ayodhya at night under a clear sky of stars; the palace with lit windows."""
    from hanuman import sky
    r = random.Random(6912); sky(c, (8, 14, 50), (60, 70, 130), H); stars(c, r, 220, 1300)
    nagari(c, r, 1500, 1.1, (200, 200, 220), (220, 170, 70))
    for i in range(26): x, y = r.uniform(-200, 1280), r.uniform(1260, 1520); c.drawRect(R(x, y, x + 16, y + 26), fill((255, 210, 110), .9))
    c.drawRect(R(-320, 1540, W + 320, H + 320), fill((30, 30, 60)))
def p_sutika(c):
    """The queens' birth chamber: warm rose walls, flower garlands, brass lamps, a swinging cradle, a soft carpet."""
    r = random.Random(6913); wgrad(c, [(0, (120, 30, 60)), (.5, (210, 90, 100)), (1, (250, 180, 150))], -320, H + 320)
    for x in range(-200, W + 300, 300): arch(c, x + 150, 1150, 120, 600, (255, 210, 160))
    for i in range(16): x = -100 + i * 84; c.drawPath(smooth([(x, 240), (x + 42, 320), (x + 84, 240)], False), line((255, 240, 240), 16)); c.drawCircle(x + 42, 330, 9, fill((255, 160, 40)))
    for x in (-130, 1210): pillar(c, x, 220, 1300, 60, (240, 200, 170), (250, 196, 60))
    for x in (120, 960): lamp(c, x, 620)
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((170, 60, 70))); c.drawPath(poly([(300, 1280), (780, 1280), (1100, H + 320), (-20, H + 320)]), fill((230, 180, 80)))
    for i in range(10): c.drawCircle(r.uniform(320, 760), r.uniform(1320, 1900), 14, fill((200, 60, 60), .6))
def p_nagar(c):
    """An Ayodhya street on the day of joy: white houses with flags, garlands across the street, a bright sky."""
    from hanuman import sky
    r = random.Random(6914); sky(c, (110, 180, 240), (255, 236, 200), H); glow(c, 540, 500, 400, (255, 250, 220), .5)
    nagari(c, r, 1150, 1.3)
    for k in range(3):
        y = 500 + k * 160; c.drawPath(smooth([(-200, y), (540, y + 120), (1280, y)], False), line((255, 150, 30), 10))
        for i in range(16): x = -160 + i * 92; c.drawCircle(x, y + 120 * (1 - ((x - 540) / 740) ** 2) + 10, 12, fill((230, 40, 70) if i % 2 else (255, 210, 40)))
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((226, 196, 150)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1240, 2200); c.drawCircle(x, y, r.uniform(8, 16), fill(r.choice([(230, 60, 80), (255, 180, 40), (250, 240, 230)]), .7))
def p_mandap(c):
    """The naming hall: saffron-gold walls, a canopy of marigold garlands, two brass kalash on stands, a carpet."""
    r = random.Random(6917); wgrad(c, [(0, (150, 70, 30)), (.5, (240, 170, 80)), (1, (255, 220, 150))], -320, H + 320)
    for x in range(-200, W + 300, 260): arch(c, x + 130, 1180, 100, 560, (255, 230, 170))
    for k in range(4):
        y = 220 + k * 50
        for i in range(18): x = -120 + i * 80; c.drawPath(smooth([(x, y), (x + 40, y + 60), (x + 80, y)], False), line((255, 150, 30) if k % 2 else (250, 210, 40), 14))
    for x in (-120, 1200): pillar(c, x, 200, 1300, 64, (250, 230, 200), (250, 196, 60))
    for x in (110, 970):
        c.drawRect(R(x - 40, 1000, x + 40, 1280), fill((150, 60, 40)))
        shape(c, smooth([(x - 60, 1000), (x - 76, 930), (x - 40, 880), (x + 40, 880), (x + 76, 930), (x + 60, 1000)]), (240, 180, 60), 5)
        for q in (-30, 0, 30): c.drawPath(smooth([(x + q, 880), (x + q * 1.6, 820), (x + q * 2.2, 800)], False), line((60, 140, 60), 10))
        c.drawCircle(x, 840, 30, fill((200, 140, 60)))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((180, 70, 50))); c.drawPath(poly([(320, 1280), (760, 1280), (1080, H + 320), (0, H + 320)]), fill((230, 60, 60)))
def p_akhada(c):
    """The royal training ground: a sandy field, the palace wall with flags behind, morning sun."""
    from hanuman import sky
    r = random.Random(6915); sky(c, (130, 190, 240), (250, 236, 200), H); glow(c, 860, 420, 300, (255, 250, 220), .6)
    nagari(c, r, 960, .8)
    c.drawRect(R(-320, 1000, W + 320, 1180), fill((220, 170, 120))); [c.drawRect(R(-320 + i * 80, 970, -280 + i * 80, 1000), fill((220, 170, 120))) for i in range(22)]
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((230, 200, 140)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1200, 2200); c.drawLine(x, y, x + 30, y, line((200, 170, 110), 4))
def p_shikaar(c):
    """A deep forest for the hunt: tall trunks, green shade, shafts of light, ferns."""
    from hanuman import sky
    r = random.Random(6916); sky(c, (120, 170, 120), (220, 236, 190), H)
    for i in range(10): q = -pi / 2 + .5 + i * .06; c.drawPath(poly([(900, -100), (900 + cos(q) * 2400, -100 + sin(q + pi) * -2400), (930 + cos(q) * 2400, -100 + sin(q + pi) * -2400)]), fill((255, 250, 210), .06))
    for x, h in ((-140, 1100), (120, 900), (420, 1000), (760, 950), (1100, 1100), (1300, 900)): tree(c, x, 1340, h, r, (50, 110, 60), (70, 50, 40))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((80, 120, 60)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1330, 2200); c.drawPath(poly([(x, y), (x + 10, y - 50), (x + 20, y)]), fill((50, 96, 40)))

# ---------------- things
G = GY + 40
def shishu(c, x, y, k, who, T, a=1.):
    """A newborn wrapped in silk, lying across the mother's arms (y = the joined hands). Face: calm closed eyes."""
    sk = rig.CAST[who]["skin"]; cl = {"ram": (250, 220, 120), "bharat": (240, 236, 226), "lakshman": (250, 190, 120), "shatrughna": (190, 210, 250)}[who]
    c.save(); c.translate(x, y - 30 * k); c.scale(k, k); c.rotate(-6 + 2 * sin(T * 1.6))
    shape(c, smooth([(-120, 10), (-90, -40), (40, -50), (120, -20), (130, 30), (60, 56), (-80, 50)]), cl, 6)
    for i in range(3): c.drawPath(smooth([(-40 + i * 50, -40), (-20 + i * 50, 0), (-40 + i * 50, 40)], False), line(mix(cl, INK, .25), 4))
    shape(c, oval(-110, -22, 52, 50), sk, 5)
    c.drawPath(smooth([(-150, -40), (-120, -76), (-80, -60)], False), line((30, 20, 24), 12))       # soft hair
    for ex in (-128, -98): c.drawPath(smooth([(ex - 9, -24), (ex, -18), (ex + 9, -24)], False), line(INK, 4))
    c.drawPath(smooth([(-120, 0), (-112, 6), (-104, 0)], False), line((200, 80, 90), 4))
    shape(c, oval(-56, -46, 18), sk, 4); c.restore()
def mother(c, who, x, y, s, T, babies, t, mood="happy"):
    """A queen facing us, holding her newborn(s) in her arms."""
    front(c, who, x, y, s, T, sit=0, arms="namaste", mood=mood, shadow=False)
    hy_ = held(y, s)
    for i, b in enumerate(babies): shishu(c, x + 30 * s + (i - (len(babies) - 1) / 2) * 60 * s, hy_ - 70 * s - i * 70 * s, .9 * s, b, T + i)
def graha(c, x, y, a, T, k=1.):
    """An exalted planet: a bright four-pointed sparkle (no ring)."""
    if a <= 0: return
    q = (18 + 4 * sin(T * 4 + x)) * k * a
    c.drawPath(poly([(x, y - q * 3), (x + q * .5, y - q * .5), (x + q * 3, y), (x + q * .5, y + q * .5), (x, y + q * 3), (x - q * .5, y + q * .5), (x - q * 3, y), (x - q * .5, y - q * .5)]), fill((255, 246, 200), .95 * a))
    c.drawCircle(x, y, q * .7, fill((255, 255, 255), a))
def target(c, x, y, k=1., hit=0.):
    c.drawLine(x, y, x, y - 300 * k, line((110, 70, 40), 14 * k))
    for i, rgb in enumerate(((250, 250, 240), (220, 40, 50), (250, 250, 240), (220, 40, 50), (250, 200, 40))): c.drawCircle(x, y - 380 * k, (110 - i * 22) * k, fill(rgb))
    c.drawCircle(x, y - 380 * k, 110 * k, line(INK, 5))
    if hit > 0: c.drawLine(x - 10, y - 380 * k, x - 150 * k, y - 380 * k - 6, line((60, 30, 20), 7)); [c.drawLine(x - 150 * k, y - 386 * k, x - 176 * k, y - 386 * k + sg * 16, line((230, 60, 60), 5)) for sg in (-1, 1)]

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Two princes, big, facing us on the palace terrace; they join hands in namaste (faces under the hook)."""
    u = ss(t / D); z = 1.36 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 650)); bg(c, "mahal", p_mahal, 40 * u, -20 * u)
    front(c, "lakshman", 770, y0 + 10, .96, T + .7, sit=0, arms=("rest", "namaste", ss((t - .5) / .5)), mood="n", shadow=False)
    front(c, "ram", 320, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - 1.0) / .5)), mood="happy", shadow=False)
    petals(c, T, 14, 6921); vig(c)
def s_nakshatra(c, t, D, tk, T):
    """Night over Ayodhya: one by one five planets blaze up in the sky; the camera tilts down to the palace."""
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 820 + 300 * u); bg(c, "raat", p_raat, 0, 0)
    for i, (x, y) in enumerate(((220, 420), (520, 300), (820, 460), (360, 700), (700, 760))): graha(c, x, y, ss((t - .3 - i * .45) / .4), T, 1.0)
    moon(c, 900, 220, 70); vig(c)
def s_ram(c, t, D, tk, T):
    """Kaushalya, big and radiant, holds the newborn Ram; golden light behind them, petals fall."""
    u = ss(t / D); z = 1.4 + .16 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 860, 560 - 60 * u)); bg(c, "sutika", p_sutika, -30 * u)
    glow(c, 560, held(y0, 1.04) - 60, 300 + 120 * ss(t / 1.2) + 20 * sin(T * 2), (255, 236, 170), .55)
    mother(c, "kaushalya", 540, y0, 1.04, T, ["ram"], t)
    petals(c, T, 8 + int(14 * ss(t / 2)), 6931); vig(c)
def s_bhai(c, t, D, tk, T):
    """Kaikeyi with baby Bharat; then Sumitra with the twins Lakshman and Shatrughna."""
    h = D * .45; i = 0 if t < h else 1; tl = t - i * h; dd = D - h if i else h
    u = ss(tl / dd); z = 1.36 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 860, 560)); bg(c, "sutika", p_sutika, 120 - 240 * i - 30 * u)
    if i == 0: mother(c, "kaikeyi", 540 + 20 * sin(T), y0, 1.02, T, ["bharat"], tl)
    else: mother(c, "sumitra", 540 + 20 * sin(T), y0, 1.04, T, ["lakshman", "shatrughna"], tl)
    if tl < .25: c.drawPaint(fill((255, 240, 220), .5 * (1 - tl / .25)))
    petals(c, T, 10, 6941 + i); vig(c)
def s_utsav(c, t, D, tk, T):
    """Ayodhya rejoices: two dancers whirl, celestial drums are struck, music rises, flowers shower from the sky."""
    sx, sy = punchcam(t, [(.4, .5), (D * .5, .4)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 540, hy(z, G - 900, 480)); bg(c, "nagar", p_nagar, -40 * u)
    for x, ph in ((150, 0.), (930, .5)): drum(c, x, G - 40, .9, stick(T + ph))
    dancer(c, "nartaki1", 380, T, 1.02, 1, 0, G + 40); dancer(c, "nartaki2", 700, T + .4, 1.02, -1, 1, G + 40)
    notes(c, T, 10, 6951, 200, 900); petals(c, T, 30 + int(20 * u), 6952); vig(c)
def s_naam(c, t, D, tk, T):
    """The naming on the twelfth day: Vasishtha, close, raises his hand and speaks the four names."""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 560)); bg(c, "mandap", p_mandap, 0, -30 * u)
    front(c, "vasishtha", 540 + 6 * sin(T * .8), y0, 1.02, T, sit=0, arms=("rest", "abhay", .6 + .4 * ss((t - .3) / .5)), talk=tk.get("VA", 0), mood="happy", shadow=False)
    petals(c, T, 10, 6961); vig(c)
def s_shiksha(c, t, D, tk, T):
    """The training ground: Ram, big, draws the bow and the arrow strikes the centre of the target."""
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 520, hy(z, G - 1000, 420)); bg(c, "akhada", p_akhada, -30 * u)
    pull = ss((t - .4) / 1.0); rel = D * .42; k = .9
    if t > rel: pull = 1 - ss((t - rel) / .08)
    target(c, 900, G + 20, k, 1. if t > rel + .5 else 0.)
    bowman(c, "ram", 300, G + 60, 1.12, T, pull, 1, mood="n")
    if rel < t < rel + .5: baan(c, 520, G - 620, 890, G + 20 - 380 * k, (t - rel) / .5)
    if t > rel + .5: flag(c, 120, G - 600, T, .8)          # a pennant snaps in the wind: the shot is done
    birds(c, T, 4, 400); vig(c)
def s_jodi(c, t, D, tk, T):
    """Payoff: Ram and Lakshman, close; Lakshman turns to his brother and bows, Ram lays his hand on his shoulder."""
    tu = .6; u = ss(t / D); z = 1.3 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 1000, 520)); bg(c, "mahal", p_mahal, -30 * u)
    glow(c, 540, y0 - 600, 420 + 20 * sin(T * 2), (255, 236, 180), .35)
    q = ss((t - tu) / .3)
    turn(c, 280, q, lambda: front(c, "ram", 280, y0, 1.0, T, sit=0, arms="rest", mood="happy", shadow=False),
         lambda: stand(c, "ram", "stand", 280, T, 1.08, 1, y0 + 30, weapon=False, mood="happy", a1u=30 + 40 * ss((t - 1.6) / .6), a1f=50 + 30 * ss((t - 1.6) / .6), head=-4 + 6 * ss((t - 1.6) / .6)))
    bow_ = ss((t - 1.2) / .6)
    turn(c, 810, q, lambda: front(c, "lakshman", 810, y0 + 10, .96, T + .7, sit=0, arms="rest", mood="happy", shadow=False),
         lambda: stand(c, "lakshman", "namaste", 810, T, 1.04, -1, y0 + 40, weapon=False, mood="happy", lean=4 + 8 * bow_, head=6 + 10 * bow_))
    petals(c, T, 16, 6971); vig(c)
def s_shikaar(c, t, D, tk, T):
    """The hunt: Ram walks ahead through the forest, Lakshman follows with his bow ready; then Bharat and Shatrughna."""
    cut = D * .6
    if t < cut:
        u = ss(t / cut); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 980, 420)); bg(c, "shikaar", p_shikaar, -60 * u)
        walk(c, "ram", 160, 700, t, .1, cut - .2, 1.05, None, G + 60, weapon=True, mood="n")
        walk(c, "lakshman", -260, 280, t, .3, cut, 1.0, None, G + 70, weapon=True, mood="angry", head=-4 + 6 * sin(T * 1.5))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.34 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 520)); bg(c, "mahal", p_mahal, 60 - 30 * u)
        front(c, "shatrughna", 760, y0 + 10, .96, T + .5, sit=0, arms=("rest", "namaste", ss((q - .3) / .4)), mood="happy", shadow=False)
        front(c, "bharat", 320, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((q - .5) / .4)), mood="happy", shadow=False)
        if q < .2: c.drawPaint(fill((255, 240, 220), .5 * (1 - q / .2)))
        petals(c, T, 12, 6981)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 18-19): the great sage Vishvamitra walks up to the gate of Ayodhya, staff in hand, stern."""
    w = ss(t / 2.0); s = .82 + .2 * w; y0 = G - 40 + 120 * w
    z = 1.12 + .06 * ss(t / D); cam(c, z, 540, hy(z, G - 900, 470)); bg(c, "dwar", p_dwar, -20 * w)
    front(c, "vishvamitra", 540, y0, s, T, sit=0, arms=("rest", "abhay", ss((t - 2.2) / .5)), mood="angry", step=T * 6 if w < 1 else 0., shadow=False)
    petals(c, T, 8, 6991); vig(c)

N = (S, "+2%", "+0Hz"); VA = (M, "-6%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "सोचो, दो भाई, जो एक दूसरे के बिना न सोते, न खाते... कौन?", "Socho, do bhai, jo ek doosre ke *bina* na sote, na *khaate*... kaun?", pad=.12),
 L("nakshatra", "N", (S, "+4%", "+2Hz"), "यज्ञ के बारह महीने बाद, चैत्र की नवमी को, आकाश में पाँच ग्रह चमके!", "Yagya ke baarah mahine baad, *Chaitra ki navami* ko, aakash mein paanch *grah* chamke!", pad=.12),
 L("ram", "N", (S, "-8%", "+0Hz"), "रानी कौशल्या ने जन्म दिया श्री राम को... स्वयं भगवान विष्णु!", "Rani Kaushalya ne janm diya *Shri Ram* ko... swayam *Bhagwan Vishnu*!", pad=.15, pre=.2),
 L("bhai", "N", (S, "+6%", "+2Hz"), "कैकेयी से जन्मे भरत, और सुमित्रा से लक्ष्मण और शत्रुघ्न!", "Kaikeyi se janme *Bharat*, aur Sumitra se *Lakshman* aur *Shatrughna*!", pad=.12),
 L("utsav", "N", (S, "+12%", "+4Hz"), "गंधर्व गाए, अप्सराएँ नाचीं, देवताओं ने फूल बरसाए!", "Gandharv gaaye, *apsaraayein* naachin, devtaon ne *phool* barsaaye!", pad=.12),
 L("naam", "VA", VA, "इनके नाम होंगे: राम, भरत, लक्ष्मण और शत्रुघ्न!", "Inke naam honge: *Ram*, Bharat, Lakshman aur *Shatrughna*!", pad=.15),
 L("shiksha", "N", (S, "+8%", "+2Hz"), "चारों ने वेद और धनुष विद्या सीखी, पर राम सबसे आगे थे!", "Chaaron ne *Ved* aur *dhanush* vidya seekhi, par Ram sabse aage the!", pad=.12),
 L("jodi", "N", (S, "-8%", "+0Hz"), "और वो दो भाई थे... राम और लक्ष्मण! एक दूसरे को प्राणों जैसे प्यारे।", "Aur woh do bhai the... *Ram aur Lakshman*! Ek doosre ko *praanon* jaise pyaare.", pad=.15, pre=.5),
 L("shikaar", "N", (S, "+4%", "+0Hz"), "शिकार पर लक्ष्मण धनुष लेकर राम की रक्षा करते। ऐसा ही प्रेम था भरत और शत्रुघ्न में।", "Shikaar par Lakshman *dhanush* lekar Ram ki *raksha* karte. Aisa hi prem tha *Bharat* aur Shatrughna mein.", pad=.2),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: महर्षि विश्वामित्र आए, और दशरथ से क्या माँगा?", "Agle bhaag mein: Maharishi *Vishwamitra* aaye, aur Dashrath se kya *maanga*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, nakshatra=1, ram=1, bhai=2, utsav=3, naam=1, shiksha=3, jodi=1, shikaar=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .14), (82.4, .1), (110, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(69)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .6 if k % 8 == 0 else .45)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .22)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, au.bell(784, 2.4), .16)
        if n == "nakshatra":
            for i in range(5): au.add(f, s + .3 + i * .45, au.bell(880 + i * 110, 1.4), .1)
        if n == "ram": au.add(f, s + .3, au.bell(523, 3.0), .2); au.add(f, s + .5, au.bell(784, 3.0), .12)
        if n == "bhai": au.add(f, s + .3, au.bell(659, 2.0), .14); au.add(f, s + D * .45, au.bell(587, 2.0), .14)
        if n == "utsav":
            for k in range(int(D / .62)): au.add(f, s + .1 + k * .62, boom(.6), .18)
        if n == "naam": au.add(f, s + .2, au.bell(440, 2.6), .16)
        if n == "shiksha": wh(s + D * .42, .35, .4); au.add(f, s + D * .42 + .5, thump(90, .3, 20), .5)
        if n == "jodi": au.add(f, s + .5, au.bell(523, 3.0), .16)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2); au.add(f, s + .4, boom(1.0), .25)
if __name__ == "__main__": run("bhaag069", LINES, SH, ("RAMAYAN  |  BHAAG 69", "CHAAR BHAIYON KA JANM"), mus, fx)
