"""Ramayan bhaag 79 (Baal kaand, sarg 28): walking on with the new weapons, Ram asks Vishvamitra: "By your grace I have
weapons even devas and asuras cannot easily obtain. Tell me how I may withdraw them when they are discharged?" The
patient sage teaches him the method of withdrawing them and gives him more: Satyavana, Satyakirti, Dhrishta, Rabhasa,
Lakshya, Alakshya ... Kamarupa, Moha and more ("you are worthy of them"). The weapons shine like fire, like smoke,
like the sun and the moon; their deities, with joined palms: "O prince, we are at your service, what shall we do?"
Ram: "When called to mind in the time of need, grant me aid; now depart, all of you." "Be it so," and they go. Ram
then sees a grove like a dark cloud near the mountain, full of deer and birds, and asks whose hermitage it is.
Script: scripts/079.md. Ram, Vishvamitra from the cast (unchanged). The astra-devtas are nameless (fa.auto).
    python engine/bhaag079.py preview   -> out/preview_bhaag079.jpg
    python engine/bhaag079.py           -> out/sample_bhaag079.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag077 import fade, sparks
from bhaag078 import chakra, flame, wind, shaft, bow_lean
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, (wpn, sk, cl) in enumerate((("gada", (255, 214, 150), (230, 60, 40)), ("trishul", (200, 226, 250), (40, 110, 200)), ("khadga", (250, 196, 120), (250, 190, 40)))):
    sp = fa.auto("sainik", 780 + i, CASTF, f"Astra devta {i + 1}"); sp.update(weapon=wpn, skin=list(sk), cloth=list(cl), crown="tall", top="kavach", edge=[255, 220, 110], beard="none", eyes="calm")
    rig.CAST[f"astra{i + 1}"] = fa.make(sp)

# ---------------- places, painted once
def p_raah(c):
    """The forest road at noon: tall sal trees on both sides, a sandy path going into the distance, blue sky."""
    r = random.Random(7901); wgrad(c, [(0, (80, 140, 220)), (.45, (190, 220, 245)), (.62, (200, 220, 170)), (1, (150, 130, 90))], -320, H + 320)
    cloudbank(c, r, 5, 240, 560, (255, 255, 255), .6, .7, 1.2)
    for i in range(14): tree(c, -320 + i * 125 + r.uniform(-20, 20), 1290, r.uniform(460, 680), r, r.choice([(50, 110, 60), (70, 125, 66), (40, 96, 56)]))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((120, 150, 80)))
    c.drawPath(poly([(480, 1290), (600, 1290), (1100, H + 320), (-20, H + 320)]), fill((214, 184, 130)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1310, 2200); c.drawCircle(x, y, r.uniform(4, 8), fill(r.choice([(90, 130, 60), (230, 210, 160), (255, 240, 200)])))
def p_tej(c):
    """A clearing lit by the weapons: deep violet-gold sky, a ring of dark trees, a glowing round of grass."""
    r = random.Random(7902); wgrad(c, [(0, (40, 30, 90)), (.45, (150, 90, 150)), (.62, (250, 190, 120)), (1, (70, 90, 60))], -320, H + 320)
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 700), r.uniform(2, 4), fill((255, 240, 220), r.uniform(.3, .8)))
    for i in range(14): tree(c, -320 + i * 125 + r.uniform(-20, 20), 1300, r.uniform(380, 520), r, r.choice([(40, 70, 60), (50, 80, 64)]))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((80, 110, 70)))
    c.drawOval(R(0, 1300, 1080, 1700), fill((250, 220, 150), .25))
def p_upvan(c):
    """The grove near the mountain: a dark blue-green mass of trees like a rain cloud, a hill behind, deer meadow."""
    r = random.Random(7903); wgrad(c, [(0, (120, 170, 225)), (.5, (240, 226, 200)), (1, (130, 170, 90))], -320, H + 320)
    c.drawPath(smooth([(-320, 1260), (100, 760), (420, 560), (700, 700), (1000, 640), (1400, 1260)]), fill((120, 120, 150)))
    c.drawPath(smooth([(220, 640), (420, 560), (600, 650), (420, 620)]), fill((230, 236, 250), .8))
    for i in range(22):
        x = -300 + i * 80 + r.uniform(-20, 20); c.drawCircle(x, 1130 + r.uniform(-40, 40), r.uniform(110, 170), fill(r.choice([(40, 70, 80), (34, 60, 70), (50, 84, 86)])))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((120, 170, 90)))
    for i in range(70): x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); c.drawCircle(x, y, r.uniform(5, 10), fill(r.choice([(255, 220, 90), (255, 255, 255), (240, 140, 160)])))

# ---------------- things
G = GY + 40
def deer(c, x, y, s, T, d=1, ph=0.):
    """A spotted deer grazing / lifting its head (side view), feet at y."""
    c.save(); c.translate(x, y); c.scale(s * d, s); up = .5 + .5 * sin(T * .9 + ph); bob = 3 * sin(T * 3 + ph)
    body_ = (176, 110, 60); dark = (120, 70, 40)
    for lx in (-50, -30, 40, 60): c.drawLine(lx, -70, lx + 4, 0, line(dark, 9))
    c.drawOval(R(-80, -125 + bob * .3, 85, -60 + bob * .3), fill(body_)); c.drawOval(R(-80, -125, 85, -60), line(INK, 4))
    for sx, sy in ((-40, -100), (-10, -108), (20, -98), (50, -105), (0, -86), (-30, -80)): c.drawCircle(sx, sy, 5, fill((255, 240, 220)))
    hy_ = -180 * up - 40 * (1 - up); hx = 100 + 30 * (1 - up)
    c.drawLine(60, -100, hx - 10, hy_ + 20, line(body_, 26)); c.drawOval(R(hx - 26, hy_ - 14, hx + 34, hy_ + 22), fill(body_))
    c.drawCircle(hx + 4, hy_, 4, fill(INK)); c.drawLine(hx - 8, hy_ - 12, hx - 22, hy_ - 50, line(dark, 5)); c.drawLine(hx - 4, hy_ - 12, hx + 6, hy_ - 48, line(dark, 5))
    c.drawPath(poly([(-80, -110), (-96, -124), (-84, -96)]), fill(body_)); c.restore()
def bird(c, x, y, s, T, ph=0.):
    w = 20 * sin(T * 9 + ph); c.drawPath(smooth([(x - 26 * s, y - w * s), (x, y), (x + 26 * s, y - w * s)], False), line((40, 40, 50), 5 * s))
def globe(c, x, y, rad_, T, kind, a=1.):
    """A weapon as a light: fire, smoke, sun or moon coloured (the chapter: 'some shone like fire, others like smoke ...')."""
    if a <= 0: return
    if kind == "agni": flame(c, x, y + 40, rad_ / 60, T, a); return
    if kind == "dhuan":
        for k in range(5): c.drawCircle(x + 26 * sin(T * 1.3 + k * 1.3), y - k * 16 + 8 * sin(T * 2 + k), rad_ * (.55 + .1 * k), fill((150, 140, 150), .45 * a))
        return
    rgb = (255, 200, 80) if kind == "surya" else (220, 230, 255)
    glow(c, x, y, rad_ * 2.4, rgb, .45 * a); c.drawCircle(x, y, rad_, fill(rgb, a)); c.drawCircle(x, y, rad_, line(INK, 5, a * .6))
    if kind == "surya":
        for k in range(10): q = k * pi / 5 + T; c.drawLine(x + cos(q) * rad_ * 1.15, y + sin(q) * rad_ * 1.15, x + cos(q) * rad_ * 1.5, y + sin(q) * rad_ * 1.5, line(rgb, 7, a))
    else: c.drawCircle(x + rad_ * .35, y - rad_ * .2, rad_ * .8, fill((60, 50, 110), a * .9))   # crescent
def boomerang(c, T, t, x0, y0, far, t0, t1):
    """The withdrawal: a golden disc flies out from Ram's side and turns round back to his hand (never across a face)."""
    u = (t - t0) / (t1 - t0)
    if not 0 <= u <= 1: return
    q = sin(pi * u); x = x0 + far * sin(2 * pi * u) * .5 + 60 * q; y = y0 - 560 * q
    for k in range(1, 6):   # light trail
        uu = max(0, u - k * .025); qq = sin(pi * uu); c.drawCircle(x0 + far * sin(2 * pi * uu) * .5 + 60 * qq, y0 - 560 * qq, 30 - 4 * k, fill((255, 230, 150), .35 - .05 * k))
    chakra(c, x, y, 44, T * 2, (255, 210, 80), 1.)
def devta(c, i, x, y, s, T, d, a=1., lean=0., n="namaste", **k):
    fade(c, a, lambda: stand(c, f"astra{i}", n, x, T + i, s, d, y, weapon=False, mood="happy", lean=10 + lean, **k))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram, big, facing us; a blazing divine disc shoots off from his raised hand into the distance, and
    he looks after it, worried: will it ever come back?"""
    u = ss(t / D); z = 1.2 + .1 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "tej", p_tej, 20 * u, 10)
    glow(c, 540, y0 - 480, 520, (255, 210, 140), .4 + .1 * sin(T * 3))
    front(c, "ram", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss(t / .4)), mood="n" if t < 1.4 else "sad", shadow=False)
    q = (t - .3) / 2.4                                   # the disc flies away from his hand up to the right, getting small
    if q < 1.2:
        k = ss(q); x = 720 + 420 * k; y = y0 - 560 - 380 * k
        for j in range(1, 7): kk = ss(q - j * .04); c.drawCircle(720 + 420 * kk, y0 - 560 - 380 * kk, (60 - 34 * kk) * (1 - j * .12), fill((255, 230, 150), .3))
        chakra(c, x, y, 84 - 44 * k, T * 2.4, (255, 200, 70), 1 - ss((q - .9) / .3))
    sparks(c, T, 540, y0 - 420, 12, .7, 7901, (255, 236, 170), 340); vig(c)
def s_raah(c, t, D, tk, T):
    """Walking on along the forest road, Ram turns to the sage beside him to ask something."""
    u = ss(t / D); z = 1.18 + .06 * u; y0 = G + 20; cam(c, z, 560 + 60 * u, hy(z, y0 - 900, 620)); bg(c, "raah", p_raah, -40 * u, 10)
    walk(c, "vishvamitra", 720, 960, t, 0, D * .8, 1.04, 1, y0, mood="happy")
    walk(c, "ram", 160, 400, t, 0, D * .8, 1.0, 1, y0, mood="n", weapon=True, head=-6 * ss((t - D * .7) / .4))
    petals(c, T, 8, 7911); vig(c)
def s_kripa(c, t, D, tk, T):
    """Ram, close, side view, talking to the sage with joined then open hands: 'By your grace I got weapons ...'"""
    u = ss(t / D); z = 1.5 + .06 * u; y0 = G + 20; cam(c, z, 500, hy(z, y0 - 900, 640)); bg(c, "raah", p_raah, 20 * u, 10)
    stand(c, "vishvamitra", "stand", 790, T, 1.04, -1, y0, weapon=False, mood="happy", a1u=26, a1f=70, head=4 * sin(T * 1.2))
    stand(c, "ram", "talk", 330, T, 1.04, 1, y0, weapon=True, talk=tk.get("RM", 0), mood="happy", a1u=50, a1f=104)
    vig(c)
def s_sawaal(c, t, D, tk, T):
    """Ram facing us, close, serious: 'But how do I bring a weapon back once it is released?' A disc flies off behind."""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 650)); bg(c, "raah", p_raah, -20 * u, 10)
    q = (t - .4) / 2.2
    if 0 < q < 1: k = ss(q); chakra(c, 200 - 500 * k, y0 - 820 + 100 * k, 40 - 20 * k, T * 2, (255, 200, 70), 1 - k)
    front(c, "ram", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("RM", 0), mood="sad", shadow=False)
    vig(c)
def s_vidhi(c, t, D, tk, T):
    """The answer: Vishvamitra raises his hand and teaches the withdrawal; Ram sends a disc out, and it turns round
    and comes back to his hand."""
    u = ss(t / D); z = 1.14 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "tej", p_tej, -20 * u, 10)
    k = ss((t - .2) / .6)
    stand(c, "vishvamitra", "talk", 880, T, 1.04, -1, y0, weapon=False, mood="happy", talk=.3 * abs(sin(T * 5)) * (1 - ss((t - D * .4) / .3)), a1u=50 + 60 * k, a1f=110)
    back = ss((t - D * .78) / .3)
    stand(c, "ram", "stand", 220, T, 1.02, 1, y0, weapon=False, mood="happy" if t > D * .75 else "n", a1u=70 + 20 * ss((t - D * .25) / .3) - 30 * back, a1f=90, head=-6)
    boomerang(c, T, t, 360, y0 - 520, 300, D * .3, D * .82)
    if t > D * .8: glow(c, 360, y0 - 520, 160, (255, 230, 150), .6 * (1 - ss((t - D * .8) / .6)))
    vig(c)
def s_aur(c, t, D, tk, T):
    """Vishvamitra, close, facing us, gives still more weapons: 'Satyavan, Satyakirti ... take them, you are worthy!'
    The weapons appear one by one around him (never on his face)."""
    u = ss(t / D); z = 1.42 + .06 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "tej", p_tej, 20 * u, 10)
    front(c, "vishvamitra", 540 + 4 * sin(T * .8), y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    ic = [lambda x, y, a: shaft(c, x, y, .8, T, a, (120, 200, 255)), lambda x, y, a: chakra(c, x, y, 40, T, (250, 120, 60), a),
          lambda x, y, a: shaft(c, x, y, .8, T, a), lambda x, y, a: wind(c, x, y, .8, T, a), lambda x, y, a: chakra(c, x, y, 40, T, (140, 220, 140), a, -1.)]
    pos = [(270, y0 - 720), (810, y0 - 760), (260, y0 - 440), (820, y0 - 470), (300, y0 - 980)]
    for i, (f, (x, y)) in enumerate(zip(ic, pos)): f(x, y + 10 * sin(T * 2 + i), ss((t - .4 - i * .7) / .3))
    vig(c)
def s_chamak(c, t, D, tk, T):
    """Ram facing us, the weapons around him like fire, smoke, sun and moon; then the deities appear with joined palms."""
    hit = D * .62; sx, sy = punchcam(t, [(hit, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.34 - .2 * ss((t - hit) / .8); y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "tej", p_tej, 30 * u, 10)
    kinds = ("agni", "dhuan", "surya", "chandra"); pos = ((210, y0 - 640), (870, y0 - 660), (200, y0 - 980), (880, y0 - 990))
    gone = 1 - ss((t - hit) / .5)
    for i, (kd, (x, y)) in enumerate(zip(kinds, pos)): globe(c, x, y + 12 * sin(T * 1.6 + i), 54, T, kd, ss((t - .2 - i * .5) / .3) * gone)
    for i, (x, d) in enumerate(((180, 1), (900, -1))): devta(c, i + 1, x, y0 + 14, .92, T, d, a=ss((t - hit - i * .2) / .5), lean=bow_lean(t, hit + .4, 10))
    front(c, "ram", 540, y0, 1.02, T, sit=0, arms="namaste", mood="happy", shadow=False)
    flash(c, t, hit, .5, (255, 245, 220)); vig(c)
def s_seva(c, t, D, tk, T):
    """The astra-devta, close, bowing with joined palms: 'O prince, we are at your service; what shall we do?'"""
    u = ss(t / D); z = 1.14 + .05 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "tej", p_tej, -30 * u, 10)
    glow(c, 640, y0 - 500, 420, (255, 225, 160), .35)
    devta(c, 3, 1010, y0 - 30, .8, T, -1, lean=bow_lean(t, .3, 8))
    devta(c, 1, 720, y0 + 10, 1.0, T, -1, n="talk", talk=tk.get("AD", 0), a1u=50, a1f=118, lean=4 + 4 * sin(T * 1.2))
    stand(c, "ram", "stand", 190, T, 1.0, 1, y0 + 10, weapon=False, mood="happy", a1u=24, a1f=60, head=6 * sin(T * 1.3))
    vig(c)
def s_jaao(c, t, D, tk, T):
    """Ram, close, raises his hand: 'Help me when I remember you in need; now go, all of you.' They bow and fade into light."""
    u = ss(t / D); z = 1.18 + .05 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "tej", p_tej, 20 * u, 10)
    k = ss((t - D * .6) / .9)
    for i, x, yy, sc in ((2, 1010, -30, .8), (1, 780, 10, .94)): devta(c, i, x, y0 + yy, sc, T, -1, a=1 - k, lean=bow_lean(t, .2, 6) + 8 * ss((t - D * .45) / .4))
    if k > 0: sparks(c, T, 880, y0 - 470, 18, .9 * min(1, k * 2) * (1 - ss((t - D + .4) / .4)), 7971, (255, 236, 170), 300 - 120 * k)
    stand(c, "ram", "talk", 200, T, 1.04, 1, y0, weapon=False, talk=tk.get("RM", 0), mood="n", a1u=56 + 14 * ss((t - .3) / .4), a1f=100)
    vig(c)
def s_upvan(c, t, D, tk, T):
    """Teaser: walking on, Ram points at a grove like a dark cloud near the mountain, deer graze, birds fly: whose hermitage?"""
    u = ss(t / D); z = 1.12 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "upvan", p_upvan, -30 * u, 10)
    for i in range(5): bird(c, 300 + 120 * i + 60 * ((T * .4 + i * .2) % 1) * 3, 560 + 40 * sin(T + i), 1.0, T, i)
    deer(c, 640, y0 - 230, .7, T, 1, 2.); deer(c, 500, y0 - 110, 1.0, T, -1, 0.)
    stand(c, "vishvamitra", "stand", 890, T, 1.04, -1, y0, weapon=False, mood="happy", a1u=30, a1f=80, head=4 * sin(T))
    stand(c, "ram", "point", 190, T, 1.02, 1, y0, weapon=True, mood="happy", a1u=80 + 4 * sin(T * 2), head=-8)
    petals(c, T, 14, 7991); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz"); AD = (M, "-6%", "-8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "एक बार छोड़ा दिव्य अस्त्र, वापस कैसे लौटे?", "Ek baar chhoda *divya astra*, *waapas* kaise laute?", pad=.12),
 L("raah", "N", (S, "+8%", "+2Hz"), "आगे चलते हुए राम ने विश्वामित्र से पूछा,", "Aage chalte hue Ram ne *Vishwamitra* se poochha,", pad=.1),
 L("kripa", "RM", (M, "+2%", "+4Hz"), "गुरुदेव, आपकी कृपा से मुझे वे अस्त्र मिले, जो देव और असुर भी आसानी से नहीं पाते।", "Gurudev, aapki *kripa* se mujhe woh astra mile, jo *dev aur asur* bhi aasaani se nahi paate.", pad=.15),
 L("sawaal", "RM", (M, "-4%", "+8Hz"), "पर बताइए, छोड़े हुए अस्त्र को मैं वापस कैसे लौटाऊँ?", "Par bataiye, chhode hue astra ko main *waapas* kaise *lautaun*?", pad=.2),
 L("vidhi", "N", (S, "-6%", "+0Hz"), "धैर्यवान मुनि ने राम को अस्त्रों का संहार सिखाया: उन्हें वापस लौटाने की विधि!", "Dhairyavaan muni ne Ram ko astron ka *sanhaar* sikhaaya: unhe *waapas lautaane* ki vidhi!", pad=.2, pre=.5),
 L("aur", "VM", (M, "+4%", "-16Hz"), "राम, सत्यवान, सत्यकीर्ति, लक्ष्य, अलक्ष्य, मोह... ये भी लो। तुम योग्य हो!", "Ram, *Satyavan*, Satyakirti, Lakshya, Alakshya, Moh... ye bhi lo. Tum *yogya* ho!", pad=.15),
 L("chamak", "N", (S, "-8%", "-2Hz"), "कोई अस्त्र आग सा चमका, कोई सूर्य सा, कोई चंद्रमा सा। उनके देवता हाथ जोड़े आए।", "Koi astra *aag* sa chamka, koi *surya* sa, koi chandrama sa. Unke *devta* haath jode aaye.", pad=.2),
 L("seva", "AD", AD, "राजकुमार, हम आपकी सेवा में हैं। बताइए, हम क्या करें?", "Rajkumar, hum aapki *seva* mein hain. Bataiye, hum *kya karein*?", pad=.2),
 L("jaao", "RM", (M, "-6%", "+2Hz"), "ज़रूरत के समय याद करूँ, तब सहायता करना। अभी तुम सब जाओ।", "Zaroorat ke samay *yaad* karoon, tab sahaayata karna. Abhi tum sab *jaao*.", pad=.2),
 L("upvan", "N", (S, "+6%", "+6Hz"), "अगले भाग में: पर्वत के पास यह सुंदर आश्रम किसका है?", "Agle bhaag mein: parvat ke paas yeh sundar *ashram* kiska hai?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, raah=0, kripa=0, sawaal=1, vidhi=2, aur=1, chamak=2, seva=1, jaao=0, upvan=0)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((61.7, .12), (92.5, .08), (123.5, .06)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [247, 277, 311, 370, 415, 494]; r = random.Random(79)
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
        if n == "hook": wh(s + .3, .35, .8); au.add(f, s + .3, au.bell(523, 2.4), .14)
        if n == "sawaal": wh(s + .4, .2, .8)
        if n == "vidhi": wh(s + D * .3, .25, .6); wh(s + D * .6, .25, .6); au.add(f, s + D * .82, au.bell(784, 2.6), .18)
        if n == "aur":
            for i in range(5): au.add(f, s + .4 + i * .7, au.bell(392 * 2 ** (i / 6), 1.4), .12)
        if n == "chamak":
            for i in range(4): au.add(f, s + .2 + i * .5, au.bell(330 * 2 ** (i / 4), 1.6), .1)
            au.add(f, s + D * .62, boom(1.4), .4); au.add(f, s + D * .62 + .1, au.bell(784, 3.0), .14)
        if n == "seva": au.add(f, s + .3, au.bell(523, 2.6), .1)
        if n == "jaao": wh(s + D * .6, .18, .9); au.add(f, s + D * .6 + .2, au.bell(1046, 2.4), .1)
        if n == "upvan": au.add(f, s + .3, au.bell(659, 2.6), .14)
if __name__ == "__main__": run("bhaag079", LINES, SH, ("RAMAYAN  |  BHAAG 79", "ASTRA KI WAAPSI"), mus, fx)
