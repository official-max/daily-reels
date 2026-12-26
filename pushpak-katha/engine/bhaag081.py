"""Ramayan bhaag 81 (Baal kaand, sarg 30): the princes ask when the demons come; the sages say: guard the sacrifice for
six days, Vishvamitra keeps silence. Six days and nights they watch without sleep. On the sixth day Ram says: "Brother,
be prepared to-day." The altar fire blazes up, a fearful clamour fills the sky, Marich and Subahu and their demons
cover the sky like rain clouds by magic and defile the altar. Ram: "I shall destroy them with the Manava weapon as the
wind scatters the clouds." The Manava weapon strikes Marich in the breast and flings him a hundred miles into the sea,
senseless but not dead. The fire weapon fells Subahu, the Vayavya weapon destroys the rest. The sages worship Ram;
Vishvamitra: "to-day my purpose is fulfilled; you have made the Siddha-ashrama worthy of its name."
Script: scripts/081.md. Ram, Lakshman, Vishvamitra, Marich, Subahu from the cast (unchanged). The sages and the other
demons are nameless (fa.auto). Blood of the chapter is left out (the altar is only darkened by the demons' smoke).
    python engine/bhaag081.py preview   -> out/preview_bhaag081.jpg
    python engine/bhaag081.py           -> out/sample_bhaag081.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front
from bhaag001 import petals, pillar
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import waves
from bhaag056 import bowman, baan
from bhaag070 import altar, soar, flash, shake
from bhaag075 import fade_bg
from bhaag077 import fade, sparks, dustcloud
from bhaag078 import flame, wind
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Marich", "Subahu"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i in range(2): rig.CAST[f"muni{i + 1}"] = fa.make(fa.auto("rishi", 8101 + i, CASTF, f"Siddhashram muni {i + 1}"))
for i in range(2): rig.CAST[f"rak{i + 1}"] = fa.make(fa.auto("rakshas", 8111 + i, CASTF, f"Maarich ka saathi {i + 1}"))

# ---------------- places, painted once
def p_saagar(c):
    """The open sea at night: deep blue sky with stars and a low moon, a dark rolling sea to the horizon."""
    r = random.Random(8101); wgrad(c, [(0, (6, 10, 40)), (.5, (24, 40, 96)), (.6, (60, 70, 130)), (.61, (20, 40, 80)), (1, (8, 20, 46))], -320, H + 320)
    stars(c, r, 150, 1100); moon(c, 220, 380, 64)
    c.drawOval(R(60, 1180, 380, 1230), fill((220, 230, 255), .25))
    for i in range(60):
        x, y = r.uniform(-300, 1380), r.uniform(1190, 2200); c.drawLine(x, y, x + r.uniform(40, 120), y, line((90, 120, 190), 4, .5))
def p_vedi(c):
    """Siddhashram yagya ground by day: clear blue-gold sky, thatched huts, tall trees, a swept earthen yard."""
    r = random.Random(8102); wgrad(c, [(0, (110, 170, 230)), (.45, (200, 224, 240)), (.64, (250, 230, 180)), (1, (200, 160, 110))], -320, H + 320)
    cloudbank(c, r, 4, 300, 560, (255, 255, 255), .7, .6, 1.2)
    for x, h in ((-220, 1000), (40, 780), (1060, 840), (1300, 1020)): tree(c, x, 1300, h, r, (70, 130, 70), (90, 60, 40))
    for hx in (250, 830):
        c.drawPath(poly([(hx - 120, 1270), (hx - 120, 1120), (hx + 120, 1120), (hx + 120, 1270)]), fill((180, 130, 86)))
        c.drawPath(poly([(hx - 160, 1136), (hx, 990), (hx + 160, 1136)]), fill((214, 176, 100)))
        for i in range(8): c.drawLine(hx - 140 + i * 40, 1132, hx, 1000, line((170, 130, 70), 3))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((206, 170, 118)))
    for i in range(46): x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + 34, y, line((180, 142, 94), 4))
def p_andhi(c):
    """The same yard under the demons' magic: purple-black storm clouds, a red glow low in the sky, black trees."""
    r = random.Random(8103); wgrad(c, [(0, (16, 6, 24)), (.45, (70, 24, 60)), (.64, (150, 60, 50)), (1, (50, 30, 30))], -320, H + 320)
    for i in range(22):
        x, y, k = r.uniform(-250, W + 250), r.uniform(-100, 1000), r.uniform(.8, 1.6)
        for q in range(-2, 3): c.drawCircle(x + q * 80 * k, y - (2 - abs(q)) * 28 * k, 110 * k, fill(mix((36, 14, 40), (90, 34, 70), r.random()), .7))
    for x, h in ((-220, 1000), (40, 780), (1060, 840), (1300, 1020)): tree(c, x, 1300, h, r, (20, 14, 24), (20, 14, 24))
    for hx in (250, 830): c.drawPath(poly([(hx - 160, 1270), (hx - 120, 1136), (hx, 990), (hx + 120, 1136), (hx + 160, 1270)]), fill((34, 24, 36)))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((70, 46, 40)))
def p_dhanush(c):
    """Janak's sacrificial hall in Mithila: warm lamp-lit walls, carved pillars, a raised stone platform for the bow."""
    r = random.Random(8104); wgrad(c, [(0, (60, 26, 30)), (.5, (150, 70, 50)), (.7, (210, 130, 70)), (1, (110, 60, 40))], -320, H + 320)
    for x in (-40, 260, 820, 1120): pillar(c, x, 300, 1300, 46, (200, 150, 110), (240, 190, 90))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((140, 90, 70)))
    c.drawRect(R(160, 1180, 920, 1300), fill((190, 150, 110))); c.drawRect(R(130, 1160, 950, 1190), fill((230, 190, 120)))
    for i in range(10): c.drawCircle(r.uniform(-200, 1280), r.uniform(200, 900), r.uniform(60, 140), fill((255, 220, 160), .06))

# ---------------- things
G = GY + 40
AST = {"manav": (230, 236, 255), "agni": (255, 150, 50), "vayu": (200, 240, 255)}
def astra(c, x0, y0, x1, y1, u, kind):
    """A divine arrow: a shining shaft with a coloured trail, and the sign of the weapon (flame / wind) at its head."""
    if not 0 <= u <= 1: return
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; L = math.hypot(x1 - x0, y1 - y0) or 1; ux, uy = (x1 - x0) / L, (y1 - y0) / L
    rgb = AST[kind]; c.drawLine(x - ux * 420, y - uy * 420, x, y, line(rgb, 22, .35)); c.drawLine(x - ux * 260, y - uy * 260, x, y, line(rgb, 10, .7))
    baan(c, x0, y0, x1, y1, u)
    if kind == "agni": flame(c, x + ux * 20, y + uy * 20 + 30, .6, u * 20, .9)
    if kind == "vayu": wind(c, x - ux * 60, y - uy * 60, 1.0, u * 20, .9)
def drops(c, T, a, x0, x1, seed, y1=1300):
    """Dark smoky drops of the demons' magic falling on the yard (never on a face)."""
    if a <= 0: return
    r = random.Random(seed)
    for i in range(26):
        q = (T * r.uniform(.6, .9) + r.random()) % 1; x = r.uniform(x0, x1); y = 300 + (y1 - 300) * q
        c.drawLine(x, y - 60, x, y, line((40, 20, 40), 10, .7 * a)); c.drawCircle(x, y, 8, fill((60, 26, 60), .8 * a))
def splash(c, x, y, t, a=1.):
    """A tall white splash in the sea (t = time since the fall)."""
    if t < 0 or t > 1.6 or a <= 0: return
    k = ss(t / .35); f = 1 - ss((t - .6) / 1.0)
    for i in range(-4, 5):
        h = (380 - abs(i) * 60) * k; c.drawPath(smooth([(x + i * 40 - 26, y), (x + i * 48, y - h), (x + i * 40 + 26, y)]), fill((230, 240, 255), .8 * f * a))
    c.drawOval(R(x - 260 * k, y - 30, x + 260 * k, y + 40), fill((240, 250, 255), .6 * f * a))
def gust(c, T, a, seed=8120):
    """Long white wind strokes rushing across the sky (the Vayavya weapon sweeping the demons away)."""
    if a <= 0: return
    r = random.Random(seed)
    for i in range(16):
        y = r.uniform(200, 1200); x = ((T * r.uniform(1100, 1700) + r.uniform(0, 1600)) % 1900) - 400
        c.drawPath(smooth([(x - 300, y), (x - 120, y - 20 * sin(T * 4 + i)), (x + 60, y), (x + 200, y - 40)], False), line((230, 245, 255), r.uniform(6, 12), .6 * a))
def bow(c, x, y, s, a=1.):
    """The great bow of Janak on its platform: a huge dark-gold curved bow lying on a stand."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(smooth([(-420, 0), (-300, -120), (0, -170), (300, -120), (420, 0)], False), line(INK, 46, a))
    c.drawPath(smooth([(-420, 0), (-300, -120), (0, -170), (300, -120), (420, 0)], False), line((200, 150, 60), 30, a))
    for xx in (-300, 0, 300): c.drawCircle(xx, -120 if xx else -170, 16, fill((255, 230, 150), a))
    c.drawLine(-420, 0, 420, 0, line((240, 230, 200), 5, a))
    for xx in (-360, 360): c.drawRect(R(xx - 30, 0, xx + 30, 70), fill((120, 80, 50), a))
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Marich, big, facing us, hurled backwards through the night over the open sea, arms thrown out, afraid;
    the white wind of the blow rushes past him. Which weapon threw him?"""
    sx, sy = punchcam(t, [(.05, 1.)], amp=18); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.04 + .06 * u, 540, 980); bg(c, "saagar", p_saagar, -30 * u, 0)
    waves(c, T, 1300, .6)
    y = 1490 - 40 * ss(t / 1.2) + 14 * sin(T * 5); s = 1.2 - .08 * u
    glow(c, 540, y - 420 * s, 520, (200, 220, 255), .35)
    c.save(); c.translate(540, y); c.rotate(-8 + 6 * sin(T * 3)); c.translate(-540, -y)
    front(c, "marich", 540, y, s, T, sit=0, arms=("talk", "abhay", .5 + .5 * sin(T * 6)), mood="sad", shadow=False)
    c.restore()
    gust(c, T, .8); vig(c)
def s_pehra(c, t, D, tk, T):
    """Six days and nights: Vishvamitra sits in silence at the altar; Ram and Lakshman guard with bows while the sky
    turns from day to night and back again."""
    u = ss(t / D); z = .96 + .06 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900, 520)); bg(c, "vedi", p_vedi, 20 * u, 10)
    night = .5 - .5 * cos(t * 2.6); c.drawPaint(fill((10, 12, 46), .65 * night))
    front(c, "vishvamitra", 420, y0 - 150, .82, T, sit=1, arms="namaste", mood="n", shadow=False)
    altar(c, 720, y0 + 20, .7, T)
    stand(c, "lakshman", "guard", 90, T + .5, .96, 1, y0, weapon=True, mood="n", head=-6 + 12 * sin(T * .9))
    stand(c, "ram", "guard", 1010, T, 1.0, -1, y0, weapon=True, mood="n", head=-6 + 12 * sin(T * .8 + 1))
    vig(c)
def s_taiyaar(c, t, D, tk, T):
    """The sixth day, close: Ram turns to Lakshman: 'be ready to-day!'; Lakshman nods and grips his bow."""
    u = ss(t / D); z = 1.22 + .06 * u; y0 = G + 10; cam(c, z, 560, hy(z, y0 - 900 * 1.02, 600)); bg(c, "vedi", p_vedi, -20 * u, 10)
    stand(c, "lakshman", "guard", 200, T + .5, .98, 1, y0, weapon=True, mood="n", head=8 * ss((t - D * .55) / .3) + 3 * sin(T * 1.6))
    stand(c, "ram", "talk", 880, T, 1.02, -1, y0, weapon=False, mood="angry", talk=tk.get("RM", 0), a1u=50, a1f=118)
    vig(c)
def s_bhadak(c, t, D, tk, T):
    """The altar fire suddenly blazes up high; a flash, the camera shakes, the bright sky turns dark and stormy;
    Vishvamitra, still seated, and the princes look up."""
    hit = .5; k = ss((t - hit) / .5); dk = ss((t - hit - .3) / 1.4)
    sx, sy = shake(T, .8 * k * (1 - ss((t - 2.5) / 1.))); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .1 * u; y0 = G + 10; cam(c, z, 600, hy(z, y0 - 1000, 520)); bg(c, "vedi", p_vedi, 0, 10)
    fade_bg(c, dk, "andhi", p_andhi, 0, 10)
    front(c, "vishvamitra", 380, y0 - 150, .82, T, sit=1, arms="namaste", mood="n" if t < hit else "sad", shadow=False)
    altar(c, 740, y0 + 20, .7 + .5 * k, T)
    stand(c, "lakshman", "guard", 70, T + .5, .96, 1, y0, weapon=True, mood="angry" if t > hit else "n", head=-24 * k)
    stand(c, "ram", "guard", 1060, T, 1.0, -1, y0, weapon=True, mood="angry" if t > hit else "n", head=-24 * k)
    flash(c, t, hit, .55, (255, 200, 120)); vig(c)
def s_maaya(c, t, D, tk, T):
    """Marich and Subahu, big, rising in dark smoke clouds over the hermitage, with two more demons behind; dark smoky
    drops fall on the altar and its fire chokes."""
    sx, sy = punchcam(t, [(.3, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .1 * u; cam(c, z, 540, hy(z, 1380 - 900, 560)); bg(c, "andhi", p_andhi, 40 * u, 10)
    a = ss(t / .6)
    soar(c, "rak1", 160, 1080 + 200 * (1 - a), .62, T, ph=2.)
    soar(c, "rak2", 920, 1040 + 200 * (1 - a), .6, T, ph=3.)
    altar(c, 540, 1700, .9, T, 1 - .6 * ss((t - 1) / 1.5), ss((t - .8) / 1.))
    soar(c, "subahu", 780, 1400 + 300 * (1 - a), 1.0, T, ph=1.)
    soar(c, "marich", 310, 1440 + 300 * (1 - a), .98, T)
    drops(c, T, ss((t - .8) / .5), 380, 700, 8131, 1700); vig(c)
def s_krodh(c, t, D, tk, T):
    """Ram, close, angry, speaks to Lakshman beside him; the stormy sky churns; Lakshman looks up and draws closer."""
    u = ss(t / D); z = 1.22 + .06 * u; y0 = G + 10; cam(c, z, 560, hy(z, y0 - 900 * 1.02, 600)); bg(c, "andhi", p_andhi, 30 * u, 10)
    stand(c, "lakshman", "guard", 880 - 30 * ss((t - .8) / .6), T + .5, .98, -1, y0, weapon=True, mood="angry", head=-14 + 6 * sin(T * 1.3))
    stand(c, "ram", "talk", 250, T, 1.04, 1, y0, weapon=False, mood="angry", talk=tk.get("RM", 0), a1u=50, a1f=118, head=-6)
    drops(c, T, .5, 600, 1000, 8141); vig(c)
def s_maanav(c, t, D, tk, T):
    """Payoff: Ram draws and looses the shining Manava weapon up at Marich in the sky; flash; cut: over the sea Marich
    is thrown far away and falls with a great splash, senseless but alive."""
    cut = D * .42; y0 = G + 30
    if t < cut:
        rel = cut * .62; pull = ss((t - .2) / (rel - .3)) if t < rel else 1 - ss((t - rel) / .08)
        u = ss(t / cut); z = 1.0 + .06 * u; cam(c, z, 540, hy(z, y0 - 1000, 520)); bg(c, "andhi", p_andhi, -20 * u, 10)
        soar(c, "marich", 830, 760 + 10 * sin(T * 2), .62, T)
        if t < rel + .3: glow(c, 470, y0 - 640, 160 * pull, (230, 236, 255), .5 * pull)
        bowman(c, "ram", 300, y0, 1.1, T, pull, 1, mood="angry", up=.6)
        astra(c, 520, y0 - 760, 830, 520, (t - rel) / .3, "manav")
        flash(c, t, rel + .3, .7, (240, 245, 255)); vig(c); return
    q = t - cut; fall = 1.6; u = ss(q / fall)
    sx, sy = punchcam(q, [(.05, .8), (fall, 1.)], amp=16); c.translate(sx, sy)
    cam(c, 1.0, 540, 960); bg(c, "saagar", p_saagar, -60 * u, 0)
    waves(c, T, 1300, .7)
    if q < fall + .2:
        x = 260 + 280 * u; y = 1250 - 260 * sin(pi * min(1., q / fall)) + 70 * u; s = 1.0 - .5 * u
        c.save(); c.translate(x, y); c.rotate(-20 + 80 * u); c.translate(-x, -y)
        front(c, "marich", x, y, s, T, sit=0, arms=("talk", "abhay", .5 + .5 * sin(T * 6)), mood="sad", shadow=False); c.restore()
        c.drawLine(x - 300, y - 240 * s - 120, x - 60, y - 240 * s, line((230, 236, 255), 18, .4 * (1 - u)))
    splash(c, 560, 1320, q - fall)
    for i in range(3): c.drawOval(R(560 - (120 + 80 * i) * ss((q - fall - i * .3) / 1.), 1300, 560 + (120 + 80 * i) * ss((q - fall - i * .3) / 1.), 1340), line((230, 240, 255), 5, .5 * ss((q - fall) / .3)))
    vig(c); flash(c, t, cut + .02, .5, (240, 245, 255))
def s_subahu(c, t, D, tk, T):
    """The fire weapon: Ram looses a flaming arrow, Subahu is struck (a flash, no wound) and falls to the ground;
    then the Vayavya weapon: a great wind sweeps the other demons away and the dark sky clears."""
    cut = D * .5; y0 = G + 30
    if t < cut:
        rel = .7; pull = ss((t - .1) / .5) if t < rel else 1 - ss((t - rel) / .08); hit = rel + .3
        sx, sy = punchcam(t, [(hit, 1.)], amp=18); c.translate(sx, sy)
        u = ss(t / cut); z = 1.0 + .06 * u; cam(c, z, 540, hy(z, y0 - 1000, 520)); bg(c, "andhi", p_andhi, 20 * u, 10)
        bowman(c, "ram", 220, y0, 1.04, T, pull, 1, mood="angry", up=.15)
        astra(c, 420, y0 - 580, 800, y0 - 520, (t - rel) / .3, "agni")
        if t < hit: stand(c, "subahu", "roar", 840, T, 1.06, -1, y0, weapon=True, mood="angry")
        else:
            f = ss((t - hit - .3) / .7); v = {k: POSE["hit"][k] + (POSE["down"][k] - POSE["hit"][k]) * f for k in BASE if k != "x"}
            stand(c, "subahu", "hit", 840 + 60 * ss((t - hit) / .8), T, 1.06, -1, y0, weapon=False, mood="sad", **v)
            dust(c, 760, y0, t - hit - 1.0, 16, 420, (90, 70, 70), 8151)
        flash(c, t, hit, .6, (255, 190, 110)); vig(c); return
    q = t - cut; u = ss(q / (D - cut)); clear = ss((q - .8) / 1.6)
    z = 1.0 + .05 * u; cam(c, z, 540, hy(z, y0 - 1000, 520)); bg(c, "andhi", p_andhi, -20 * u, 10); fade_bg(c, clear, "vedi", p_vedi, -20 * u, 10)
    rel = .3; pull = ss(q / .25) if q < rel else 1 - ss((q - rel) / .08)
    for i, (who, x0, y) in enumerate((("rak1", 640, 620), ("rak2", 880, 760))):
        k = ss((q - .6 - i * .2) / 1.2); fade(c, 1 - ss((q - 1.4 - i * .2) / .5), lambda: soar(c, who, x0 + 900 * k, y - 200 * k, .55 - .15 * k, T, ph=i))
    bowman(c, "ram", 240, y0, 1.04, T, pull, 1, mood="angry" if q < 1.5 else "n", up=.4)
    astra(c, 460, y0 - 700, 1300, 500, (q - rel) / .4, "vayu")
    gust(c, T, ss((q - .4) / .3) * (1 - clear * .7)); petals(c, T, int(14 * clear), 8152); vig(c)
def s_safal(c, t, D, tk, T):
    """Morning light again: the sages praise Ram with joined palms; Vishvamitra, close and happy, blesses him."""
    u = ss(t / D); z = 1.04 + .06 * u; y0 = G + 10; cam(c, z, 520, hy(z, y0 - 900 * 1.04, 600)); bg(c, "vedi", p_vedi, -20 * u, 10)
    stand(c, "muni1", "namaste", 90, T + 1, .9, 1, y0, weapon=False, mood="happy", lean=10 + 6 * sin(T * 2 + 1))
    stand(c, "ram", "namaste", 380, T, 1.0, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.4), lean=8 + 6 * ss((t - D * .6) / .5))
    front(c, "vishvamitra", 850, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    petals(c, T, 24, 8161); vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 31): in Janak's lamp-lit hall in Mithila the great bow lies on its stand; the camera rises over it."""
    u = ss(t / D); z = 1.0 + .12 * u; cam(c, z, 540, 1000 - 60 * u); bg(c, "dhanush", p_dhanush, 20 * u, 10)
    glow(c, 540, 1060, 520 + 30 * sin(T * 2), (255, 210, 130), .4 * ss(t / .6))
    bow(c, 540, 1160, 1.1 + .03 * sin(T * 2))
    petals(c, T, 16, 8171); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+6Hz"), "क्या आप जानते हैं, राम के किस अस्त्र ने मारीच को समुद्र में फेंक दिया?", "Kya aap jaante hain, Ram ke *kis astra* ne Maarich ko *samudra* mein phenk diya?", pad=.1),
 L("pehra", "N", (S, "-4%", "+0Hz"), "विश्वामित्र मौन यज्ञ करते रहे, राम-लक्ष्मण छह दिन बिना सोए पहरा देते रहे।", "Vishwamitra *maun* yagya karte rahe, Ram-Lakshman *chhah din* bina soye pehra dete rahe.", pad=.15),
 L("taiyaar", "RM", (M, "+4%", "+2Hz"), "लक्ष्मण, आज छठा दिन है। आज तैयार रहना!", "Lakshman, aaj *chhatha din* hai. Aaj *taiyaar* rehna!", pad=.15),
 L("bhadak", "N", (S, "+12%", "+0Hz"), "तभी वेदी की आग अचानक भड़क उठी, और आकाश में भयानक गर्जना गूँजी!", "Tabhi *vedi ki aag* achaanak bhadak uthi, aur aakaash mein *bhayanak garjana* goonji!", pad=.15, pre=.3),
 L("maaya", "N", (S, "+10%", "-4Hz"), "मारीच और सुबाहु माया से बादल बनकर छा गए, और वेदी को अपवित्र करने लगे।", "*Maarich* aur *Subahu* maaya se baadal bankar chha gaye, aur vedi ko *apavitra* karne lage.", pad=.15),
 L("krodh", "RM", (M, "+8%", "-4Hz"), "लक्ष्मण, देखो! जैसे हवा बादल उड़ाती है, वैसे ही मैं इन्हें उड़ा दूँगा!", "Lakshman, dekho! Jaise *hawa baadal* udaati hai, waise hi main inhe *uda doonga*!", pad=.15),
 L("maanav", "N", (S, "-2%", "+4Hz"), "राम ने मानव अस्त्र चलाया! मारीच सौ मील दूर समुद्र में जा गिरा, बेहोश, पर ज़िंदा!", "Ram ne *Maanav astra* chalaaya! Maarich sau meel door *samudra* mein ja gira, behosh, par zinda!", pad=.3, pre=.5),
 L("subahu", "N", (S, "+12%", "-2Hz"), "आग्नेय अस्त्र से सुबाहु मारा गया, और वायव्य अस्त्र ने बाकी राक्षस उड़ा दिए।", "*Agneya astra* se Subahu mara gaya, aur *Vayavya astra* ne baaki rakshas uda diye.", pad=.2),
 L("safal", "VM", (M, "-6%", "-16Hz"), "राम, आज मेरा यज्ञ पूरा हुआ। तुमने सिद्धाश्रम का नाम सच कर दिया!", "Ram, aaj mera *yagya poora* hua. Tumne *Siddhashram* ka naam sach kar diya!", pad=.2),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: मिथिला का वो धनुष, जिसे कोई राजा उठा भी न सका!", "Agle bhaag mein: *Mithila* ka woh *dhanush*, jise koi raja utha bhi na saka!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, pehra=0, taiyaar=1, bhadak=2, maaya=2, krodh=1, maanav=2, subahu=2, safal=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .08), (110.0, .06)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(81)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .44 if k % 8 == 0 else .3)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .12)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.2), .4); wh(s + .1, .3, 1.2)
        if n == "bhadak": au.add(f, s + .5, boom(1.6), .45); wh(s + .6, .25, 1.0)
        if n == "maaya": au.add(f, s + .3, boom(1.0), .3)
        if n == "maanav":
            rel = D * .42 * .62; wh(s + rel, .35, .4); au.add(f, s + rel + .3, au.bell(880, 1.6), .14)
            au.add(f, s + D * .42 + 1.6, boom(1.2), .4); wh(s + D * .42 + 1.6, .3, .8)
        if n == "subahu":
            wh(s + .7, .3, .4); au.add(f, s + 1.0, boom(1.2), .4)
            wh(s + D * .5 + .3, .4, 1.6)
        if n == "safal": au.add(f, s + .3, au.bell(523, 3.0), .14)
        if n == "agle": au.add(f, s + .3, boom(1.0), .25); au.add(f, s + .5, au.bell(392, 2.4), .12)
if __name__ == "__main__": run("bhaag081", LINES, SH, ("RAMAYAN  |  BHAAG 81", "MAARICH-SUBAHU KA DAND"), mus, fx)
