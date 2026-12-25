"""Ramayan bhaag 74 (Baal kaand, sarg 23): before dawn Vishvamitra wakes Ram; the princes bathe, offer water to the
rising sun and repeat the Gayatri. They reach the confluence of the Ganga and the Sarayu, a peaceful hermitage of
ascetics. Ram asks whose hermitage it is. The sage: here Kama (Kandarpa) once took form and worshipped Shiva. When
Shiva passed with his newly-wedded bride, Kama tried to agitate his mind; in wrath Shiva opened his third eye and
Kama's body was consumed. Since then he is Ananga (bodiless), and the land where his limbs fell is Anga. The hermitage
is Shiva's; its sinless ascetics knew by yoga that the guests were coming, offered arghya and hospitality.
Script: scripts/074.md. Vishvamitra, Ram, Lakshman, Shiva, Parvati from the cast (unchanged); Kaamdev new in the cast.
    python engine/bhaag074.py preview   -> out/preview_bhaag074.jpg
    python engine/bhaag074.py           -> out/sample_bhaag074.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars, tree, live
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import sparks
from bhaag073 import drops, asleep, flash, stream
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Shiva", "Parvati", "Kaamdev"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["rishi1"] = fa.make(fa.auto("rishi", 741, CASTF, "Sangam rishi 1"))

# ---------------- places, painted once
def p_bhor(c):
    """The Sarayu at dawn: pink-orange sky, the sun just rising over the far shore, calm water, the sandy bank."""
    r = random.Random(7411); wgrad(c, [(0, (70, 80, 150)), (.4, (240, 150, 140)), (.62, (255, 200, 140)), (1, (255, 220, 170))], -320, H + 320)
    glow(c, 540, 1000, 520, (255, 220, 150), .6); c.drawCircle(540, 1010, 110, fill((255, 236, 170)))
    cloudbank(c, r, 5, 350, 700, (255, 210, 200), .45, .7, 1.2)
    for i in range(14): tree(c, -300 + i * 120, 1010, r.uniform(140, 230), r, (90, 80, 100))
    c.drawRect(R(-320, 1000, W + 320, 1260), fill((200, 140, 150)))
    for y in range(1016, 1256, 18): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((255, 220, 190), 3, .45))
    c.drawLine(540, 1020, 540, 1250, line((255, 236, 180), 50, .35))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((216, 180, 140)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawCircle(x, y, r.uniform(3, 7), fill((180, 150, 110)))
def p_sangam(c):
    """The confluence: pale Ganga from the left, blue Sarayu from the right, meeting in front; huts of the hermitage."""
    r = random.Random(7412); wgrad(c, [(0, (110, 160, 220)), (.5, (240, 220, 180)), (1, (250, 210, 150))], -320, H + 320)
    cloudbank(c, r, 5, 260, 650, (255, 250, 240), .55, .7, 1.3)
    for i in range(14): tree(c, -300 + i * 120, 990, r.uniform(150, 240), r, (80, 130, 90))
    c.drawPath(poly([(-320, 980), (540, 980), (540, 1240), (-320, 1240)]), fill((196, 216, 226)))
    c.drawPath(poly([(540, 980), (W + 320, 980), (W + 320, 1240), (540, 1240)]), fill((70, 130, 190)))
    c.drawPath(poly([(380, 1240), (540, 990), (700, 1240)]), fill((134, 172, 208)))
    for y in range(996, 1236, 18): c.drawLine(r.uniform(-300, 400), y, r.uniform(500, 1380), y, line((255, 255, 255), 3, .4))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((186, 170, 110)))
    for x in (40, 1040):
        c.drawRect(R(x - 120, 1120, x + 120, 1270), fill((180, 130, 80))); c.drawPath(poly([(x - 160, 1130), (x, 990), (x + 160, 1130)]), fill((200, 170, 90)))
        c.drawRect(R(x - 30, 1180, x + 30, 1270), fill((80, 50, 40)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); c.drawLine(x, y, x + r.uniform(-10, 10), y - 26, line((120, 150, 70), 4))
def p_smriti(c):
    """The old story (as the sage tells it): the same holy place long ago, a golden, hazy sky like a memory."""
    r = random.Random(7413); wgrad(c, [(0, (150, 90, 60)), (.5, (250, 190, 110)), (1, (240, 160, 90))], -320, H + 320)
    cloudbank(c, r, 7, 250, 800, (255, 230, 190), .45, .8, 1.5)
    from rig import mountains
    mountains(c, r, 1080, 360, (190, 130, 110), (255, 240, 220))
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((200, 150, 90)))
    for x, h in ((-120, 560), (1180, 620)): tree(c, x, 1250, h, r, (120, 120, 70))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1260, 2200), r.uniform(4, 9), fill((230, 180, 110)))
def p_ang(c):
    """A wide land seen from above at dusk: fields, rivers and hills, where the limbs fell: the country of Anga."""
    r = random.Random(7414); wgrad(c, [(0, (50, 40, 90)), (.4, (200, 110, 110)), (.55, (240, 170, 120)), (1, (90, 110, 70))], -320, H + 320)
    from rig import mountains
    mountains(c, r, 960, 220, (120, 90, 120), (230, 190, 200))
    c.drawRect(R(-320, 950, W + 320, H + 320), fill((96, 124, 70)))
    for i in range(60):
        x, y = r.uniform(-300, 1380), r.uniform(980, 2200); w = r.uniform(80, 220) * (y / 1400)
        c.drawRect(R(x, y, x + w, y + w * .35), fill(r.choice([(120, 150, 80), (150, 160, 80), (90, 120, 60), (170, 150, 90)])))
    c.drawPath(smooth([(-320, 1300), (200, 1200), (600, 1400), (1000, 1250), (1400, 1450)], False), line((120, 170, 210), 26))
def p_van(c):
    """Teaser: the dreadful dark forest across the Ganga: twisted bare trees, a grey-green sky, mist on the ground."""
    r = random.Random(7415); wgrad(c, [(0, (20, 26, 30)), (.6, (60, 74, 66)), (1, (40, 44, 40))], -320, H + 320)
    for i in range(16):
        x = -300 + i * 110 + r.uniform(-30, 30); h = r.uniform(600, 1100); k = (30, 34, 34) if i % 2 else (44, 48, 46)
        c.drawPath(poly([(x - 26, 1300), (x - 10, 1300 - h), (x + 10, 1300 - h), (x + 26, 1300)]), fill(k))
        for j in range(4):
            y = 1300 - h * r.uniform(.4, .95); d = r.choice([-1, 1]); c.drawPath(smooth([(x, y), (x + d * 80, y - 60), (x + d * 150, y - 40)], False), line(k, 12))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((36, 42, 36)))
    for i in range(14): c.drawOval(R(-400 + i * 120, 1220 + 20 * (i % 3), -400 + i * 120 + 400, 1300 + 20 * (i % 3)), fill((150, 170, 160), .14))

# ---------------- things
G = GY + 40
def flames(c, T, x, y0, w, h, a, seed, n=26):
    """Tongues of fire rising around a person (sides and feet), never over the face."""
    r = random.Random(seed)
    for i in range(n):
        side = r.choice([-1, 1]); px = x + side * r.uniform(w * .45, w) ; q = (T * r.uniform(.9, 1.5) + r.random()) % 1
        hh = r.uniform(.25, 1.) * h * (1 - .4 * q); y = y0 - q * h * .25; ww = r.uniform(30, 60)
        f = smooth([(px - ww, y), (px - ww * .5, y - hh * .5), (px + 6 * sin(T * 6 + i), y - hh), (px + ww * .5, y - hh * .5), (px + ww, y)])
        c.drawPath(f, fill((255, 120 + 80 * (1 - q), 40), a * (1 - q) * .85))
    for i in range(n // 2):
        px = x + r.uniform(-w * .6, w * .6); hh = r.uniform(.1, .22) * h; ww = r.uniform(40, 70); y = y0 + 10
        c.drawPath(smooth([(px - ww, y), (px, y - hh - 30 * sin(T * 5 + i)), (px + ww, y)]), fill((255, 180, 60), a * .8))
def ash(c, T, t, x, y, w, n, a, seed):
    """Grey ash and a few embers drifting upwards and away."""
    r = random.Random(seed)
    for i in range(n):
        k = (t * .35 + r.random()) % 1; px = x + r.uniform(-w, w) + 120 * k * r.uniform(-1, 1); py = y - k * 900 - r.uniform(0, 300)
        c.drawCircle(px, py, r.uniform(4, 9) * (1 - .5 * k), fill((255, 150, 60) if i % 4 == 0 else (170, 160, 160), a * (1 - k)))
def lovewind(c, T, x0, y0, x1, y1, n, a, seed):
    """A swirl of pink flower petals flowing from Kaamdev towards Shiva (his attempt to stir Shiva's mind)."""
    r = random.Random(seed)
    for i in range(n):
        q = (T * .45 + r.random()) % 1; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q + 70 * sin(q * 9 + i) - 80 * sin(pi * q)
        c.save(); c.translate(x, y); c.rotate(T * 90 + i * 40); c.drawOval(R(-12, -7, 12, 7), fill((255, 120, 170), a * sin(pi * q))); c.restore()
def faded(c, a, draw):
    """Draw a person half transparent (Kaamdev becoming bodiless)."""
    c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()
def seat(c, x, y, w=210):
    """A low flat stone seat for an ascetic."""
    c.drawRoundRect(R(x - w, y - 70, x + w, y + 6), 30, 30, fill((140, 130, 120))); c.drawRoundRect(R(x - w, y - 70, x + w, y - 50), 20, 20, fill((170, 160, 150)))
def boat(c, x, y, T):
    """A wooden boat (drawn over the legs of the people standing in it)."""
    c.drawPath(smooth([(x - 520, y - 120), (x - 400, y + 40), (x + 400, y + 40), (x + 520, y - 120), (x, y - 60)]), fill((120, 70, 40)))
    c.drawLine(x - 500, y - 110, x + 500, y - 110, line((170, 110, 60), 14))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Kaamdev, big, facing us, smiling with pink petals; then the light turns to fire-red and embers rise."""
    sx, sy = punchcam(t, [(D * .7, .4)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 650)); bg(c, "smriti", p_smriti, 30 * u, -20 * u)
    hot = ss((t - D * .3) / .6)
    glow(c, 540, y0 - 420, 440 + 40 * sin(T * 3), mix((255, 150, 200), (255, 90, 40), hot), .3 + .15 * hot)
    front(c, "kaamdev", 540 + 4 * sin(T * 1.2), y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), mood="happy" if hot < .5 else "sad", shadow=False)
    petals(c, T, int(20 * (1 - hot)), 7401)
    flames(c, T, 540, y0, 360, 520, .8 * hot, 7403, 18)
    ash(c, T, t, 540, y0 - 100, 300, int(30 * hot), hot, 7402); vig(c)
def s_bhor(c, t, D, tk, T):
    """Before dawn the sage wakes the brothers; cut: Ram and Lakshman in the river offer water to the rising sun."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.12 + .06 * u; y0 = G - 40; cam(c, z, 540, hy(z, y0 - 860, 760)); bg(c, "bhor", p_bhor, -20 * u)
        c.drawRoundRect(R(40, y0 - 70, 700, y0 + 10), 30, 30, fill((90, 130, 60)))
        asleep(c, "ram", 200, y0 - 30, .62, T); asleep(c, "lakshman", 520, y0 - 10, .62, T + .7 + .5 * ss((t - cut * .6) / .3))
        stand(c, "vishvamitra", "talk", 800, T, 1.04, -1, y0 + 20, weapon=True, mood="happy", lean=10, head=14, a1u=50 + 18 * sin(T * 3), a1f=110)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.34 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "bhor", p_bhor, 20 * u, -10 * u)
        flash(c, q, .03, .3, (255, 230, 200))
        for x, who, k in ((330, "ram", 0), (760, "lakshman", .4)):
            front(c, who, x, y0, .96, T + k, sit=0, arms=("rest", "namaste", ss((q - .2 - k) / .5)), mood="happy", shadow=False)
        c.drawRect(R(-200, y0 - 190, 1300, y0 + 200), fill((200, 150, 160), .85))
        for y in range(int(y0 - 180), int(y0 + 190), 22): c.drawLine(-200, y, 1300, y, line((255, 220, 200), 3, .4))
        drops(c, T, 290, 370, y0 - 560, y0 - 200, 10, .9 * ss((q - .7) / .4), 7421); drops(c, T, 720, 800, y0 - 540, y0 - 200, 10, .9 * ss((q - 1.) / .4), 7422)
    vig(c)
def s_sangam(c, t, D, tk, T):
    """The confluence of Ganga and Sarayu: the three walk into the quiet hermitage; an ascetic sits in yoga."""
    u = ss(t / D); z = 1.04 + .06 * u; y0 = G + 60; cam(c, z, 520 + 60 * u, hy(z, y0 - 860, 820)); bg(c, "sangam", p_sangam, -50 * u)
    seat(c, 960, y0 - 40, 170); front(c, "rishi1", 960, y0 - 60, .76, T, sit=1, arms="knees", mood="n", shadow=False)
    walk(c, "lakshman", -380, 110, t, 0., D * .9, .96, 1, y0 + 10, A=48, mood="happy", weapon=True)
    walk(c, "ram", -150, 330, t, 0., D * .9, 1.0, 1, y0 + 20, A=48, mood="happy", weapon=True)
    walk(c, "vishvamitra", 60, 560, t, 0., D * .85, 1.0, 1, y0, A=46, mood="happy", weapon=True)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Ram, close, facing us, delighted and curious: 'Whose holy hermitage is this? Who lives here?'"""
    u = ss(t / D); z = 1.46 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "sangam", p_sangam, 20 * u, 10)
    front(c, "ram", 540 + 3 * sin(T * .9), y0, 1.04, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), talk=tk.get("RM", 0), mood="happy", shadow=False)
    petals(c, T, 6, 7441); vig(c)
def s_katha(c, t, D, tk, T):
    """Vishvamitra smiles and tells; cut to the old story: Kaamdev kneels with joined hands and worships Shiva."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.46 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "sangam", p_sangam, -20 * u, 10)
        front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.1 + .08 * u; y0 = G + 60; cam(c, z, 560, hy(z, y0 - 900, 800)); bg(c, "smriti", p_smriti, 30 * u)
        flash(c, q, .03, .35, (255, 230, 180))
        glow(c, 820, y0 - 420, 400, (255, 240, 200), .3)
        seat(c, 820, y0 - 20, 240); front(c, "shiva", 820, y0 - 50, .92, T, sit=1, arms="knees", mood="n", shadow=False)
        stand(c, "kaamdev", "kneel", 280, T, 1.0, 1, y0 + 10, weapon=False, mood="happy", head=16 + 4 * sin(T * 1.6), a1u=42, a1f=140, a2u=38, a2f=138, lean=12)
    vig(c)
def s_dulhan(c, t, D, tk, T):
    """Shiva walks by with his newly-wedded bride; Kaamdev, in front, sends a swirl of petals to stir his mind."""
    u = ss(t / D); z = 1.06 + .06 * u; y0 = G + 60; cam(c, z, 560, hy(z, y0 - 900, 800)); bg(c, "smriti", p_smriti, -30 * u)
    walk(c, "parvati", 1100, 960, t, 0., D * .6, .92, -1, y0 - 10, A=40, mood="happy", weapon=False)
    walk(c, "shiva", 940, 770, t, 0., D * .6, 1.04, -1, y0, A=48, mood="n", weapon=True)
    a = ss((t - D * .3) / .5)
    stand(c, "kaamdev", "point", 170, T, 1.0, 1, y0 + 20, weapon=False, mood="happy", a1u=82 + 10 * sin(T * 2.5), a1f=92, lean=8)
    lovewind(c, T, 330, y0 - 520, 680, y0 - 440, 24, a, 7461); vig(c)
def s_krodh(c, t, D, tk, T):
    """The payoff: Shiva, close and angry, a fiery light behind him; cut: fire rises around Kaamdev and he fades to ash."""
    cut = D * .42
    if t < cut:
        sx, sy = punchcam(t, [(.35, .5)], amp=14); c.translate(sx, sy)
        u = ss(t / cut); z = 1.44 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 960, 640)); bg(c, "smriti", p_smriti, 20 * u, -10)
        c.drawPaint(fill((120, 20, 10), .35 * ss(t / .4)))
        glow(c, 540, y0 - 500, 520 + 60 * sin(T * 6), (255, 100, 40), .5 * ss((t - .2) / .3))
        front(c, "shiva", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .3)), mood="angry", shadow=False)
        flash(c, t, .35, .55, (255, 200, 150))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.36 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "smriti", p_smriti, -10 * u)
        c.drawPaint(fill((90, 20, 10), .45))
        fa_ = 1 - ss((q - .6) / (D - cut - .9))
        flames(c, T, 540, y0, 340, 900, .8, 7471)
        faded(c, fa_, lambda: front(c, "kaamdev", 540, y0, 1.04, T, sit=0, arms="rest", mood="sad", shadow=False))
        flames(c, T + .5, 540, y0 + 20, 300, 420, .9, 7472, 14)
        ash(c, T, q, 540, y0 - 200, 300, 50, .9, 7473)
    vig(c)
def s_anang(c, t, D, tk, T):
    """Kaamdev, now bodiless, only a faint shape of light; below, the wide land where his limbs fell: Anga."""
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G + 20; cam(c, z, 540 + 40 * sin(u * pi), hy(z, y0 - 900, 640)); bg(c, "ang", p_ang, -60 * u, -30 * u)
    r = random.Random(7481)
    for i in range(14):
        x = r.uniform(80, 1000); y = r.uniform(1300, 1800); k = ss((t - .4 - i * .12) / .4)
        glow(c, x, y, 60, (255, 170, 80), .6 * k) if i < 1 else c.drawCircle(x, y, 10 * k + 2, fill((255, 190, 90), .8 * k))
    for i in range(26):
        k = (T * .18 + r.random()) % 1; c.drawCircle(r.uniform(0, 1080) + 60 * sin(T + i), 300 + 1400 * k, 6, fill((255, 180, 90), .7 * sin(pi * k)))
    faded(c, .32 + .06 * sin(T * 2), lambda: front(c, "kaamdev", 540, y0 - 140 + 14 * sin(T * 1.3), 1.0, T, sit=0, arms="rest", mood="sad", shadow=False))
    vig(c)
def s_swagat(c, t, D, tk, T):
    """The hermitage of Shiva: two ascetics come forward with joined hands and offer arghya to Vishvamitra and the princes."""
    u = ss(t / D); z = 1.04 + .06 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 880, 820)); bg(c, "sangam", p_sangam, 30 * u, -10)
    walk(c, "rishi1", -80, 170, t, 0., D * .4, 1.0, 1, y0, A=40, n="namaste", mood="happy", weapon=False)
    stand(c, "vishvamitra", "namaste", 610, T, 1.02, -1, y0, weapon=False, mood="happy", head=10 + 4 * sin(T * 1.5), lean=10 + 6 * ss((t - D * .4) / .4))
    stand(c, "lakshman", "namaste", 960, T + .8, .96, -1, y0 - 10, weapon=False, mood="happy", head=12 + 3 * sin(T * 1.4))
    stand(c, "ram", "namaste", 800, T + .4, 1.0, -1, y0 + 10, weapon=False, mood="happy", head=12 + 3 * sin(T * 1.7))
    petals(c, T, 14, 7491); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 24): the three cross the Ganga in a boat; then the dark, dreadful forest of Tadka ahead."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.08; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 860, 640)); bg(c, "sangam", p_sangam, -60 * u)
        bob = 8 * sin(T * 2); bx = 400 + 220 * u
        for x, who, s in ((bx - 300, "lakshman", .94), (bx, "ram", .98), (bx + 300, "vishvamitra", 1.0)):
            stand(c, who, "stand", x, T, s, 1, y0 + bob, weapon=True, mood="happy" if who != "lakshman" else "n")
        boat(c, bx, y0 - 60 + bob, T)
        c.drawRect(R(-300, y0 - 20 + bob, 1400, y0 + 400), fill((150, 190, 210), .8))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.12 + .1 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 860, 820)); bg(c, "van", p_van, 30 * u)
        flash(c, q, .03, .3, (40, 60, 50))
        walk(c, "ram", -100, 380, q, 0., (D - cut) * .7, 1.0, 1, y0 + 10, A=40, mood="n", weapon=True)
        walk(c, "lakshman", -380, 120, q, 0., (D - cut) * .7, .96, 1, y0, A=40, mood="n", weapon=True)
        for i in range(10): c.drawOval(R(-300 + i * 160 + 40 * sin(T * .4 + i), y0 - 80, -300 + i * 160 + 340, y0 + 40), fill((160, 180, 170), .12))
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "कामदेव ने ऐसी क्या गलती की, कि उनका शरीर ही राख हो गया?", "Kaamdev ne aisi kya *galti* ki, ki unka sharir hi *raakh* ho gaya?", pad=.12),
 L("bhor", "N", (S, "+6%", "+0Hz"), "भोर से पहले ऋषि ने राम को जगाया, और दोनों भाइयों ने सूर्य को जल चढ़ाया।", "Bhor se pehle rishi ne Ram ko *jagaya*, aur dono bhaiyon ne *Surya* ko jal chadhaya.", pad=.12),
 L("sangam", "N", (S, "+0%", "+0Hz"), "फिर वे गंगा-सरयू के संगम पर, एक शांत आश्रम में पहुँचे।", "Phir woh *Ganga-Sarayu* ke sangam par, ek shaant *ashram* mein pahunche.", pad=.12),
 L("prashn", "RM", (M, "+4%", "+8Hz"), "हे भगवन, यह पवित्र आश्रम किसका है? यहाँ कौन रहता है?", "He Bhagwan, yeh pavitra *ashram* kiska hai? Yahan *kaun* rehta hai?", pad=.15),
 L("katha", "VM", VM, "सुनो राम! यहाँ कभी कामदेव ने देह धारण कर, भगवान शिव की पूजा की थी।", "Suno Ram! Yahan kabhi *Kaamdev* ne deh dhaaran kar, Bhagwan *Shiv* ki pooja ki thi.", pad=.15),
 L("dulhan", "VM", (M, "+2%", "-18Hz"), "एक दिन शिव अपनी नई दुल्हन के साथ जा रहे थे। तब कामदेव ने उनका मन डिगाना चाहा।", "Ek din Shiv apni nayi *dulhan* ke saath ja rahe the. Tab Kaamdev ne unka *mann* digaana chaaha.", pad=.15),
 L("krodh", "N", (S, "+10%", "-4Hz"), "क्रोध में शिव ने तीसरी आँख खोली, और कामदेव का शरीर जलकर राख हो गया!", "Krodh mein Shiv ne *teesri aankh* kholi, aur Kaamdev ka sharir jalkar *raakh* ho gaya!", pad=.2, pre=.45),
 L("anang", "N", (S, "-8%", "+0Hz"), "तब से वे अनंग कहलाए, यानी बिना शरीर के। जहाँ उनके अंग बिखरे, वह देश बना अंग!", "Tab se woh *Anang* kehlaaye, yaani bina sharir ke. Jahan unke ang bikhre, woh desh bana *Ang*!", pad=.2),
 L("swagat", "N", (S, "+2%", "+2Hz"), "शिव के इस आश्रम के ऋषियों ने अर्घ्य देकर उनका स्वागत किया।", "*Shiv* ke is ashram ke rishiyon ne *arghya* dekar unka swagat kiya.", pad=.25),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: गंगा के पार, ताड़का का भयानक वन!", "Agle bhaag mein: Ganga ke paar, *Tadka* ka bhayanak *van*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, bhor=1, sangam=0, prashn=1, katha=1, dulhan=1, krodh=2, anang=1, swagat=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .12), (82.4, .09), (110, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 370, 440]; r = random.Random(74)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .5 if k % 8 == 0 else .38)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .16)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .3, au.bell(440, 2.4), .16); au.add(f, s + D * .7, boom(1.0), .26)
        if n == "bhor": au.add(f, s + D * .42, au.bell(523, 2.6), .14); wh(s + D * .6, .2, .8)
        if n == "sangam": wh(s + .2, .15, 1.2)
        if n == "katha": au.add(f, s + D * .5, au.bell(330, 2.6), .14)
        if n == "dulhan": wh(s + D * .3, .25, 1.4)
        if n == "krodh": au.add(f, s + .35, boom(1.2), .36); au.add(f, s + D * .42, au.band(au.noise(2.0), 80, 1600) * np.exp(-au.tarr(2.0) * 1.5), .3)
        if n == "anang": au.add(f, s + .3, au.bell(392, 3.0), .14)
        if n == "swagat": au.add(f, s + .3, au.bell(294, 2.4), .12)
        if n == "end": au.add(f, s + D * .4, boom(1.0), .28)
if __name__ == "__main__": run("bhaag074", LINES, SH, ("RAMAYAN  |  BHAAG 74", "KAAMDEV KA ASHRAM"), mus, fx)
