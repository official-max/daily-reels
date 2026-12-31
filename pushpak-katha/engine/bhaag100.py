"""Ramayan bhaag 100 (Baal kaand, sarg 49): Vishvamitra tells Ram: "Now let us enter his hermitage; O Rama, liberate the
unfortunate Ahalya." Ram enters, Vishvamitra in front. They behold Ahalya, unseen till then by devas, asuras or men,
"like the full moon veiled in mist, the reflection of the sun in water, a bright fire wreathed in smoke": by Gautam's
curse she was to stay invisible till she beheld Ram. Ram and Lakshman touch her feet with reverence; she, remembering
Gautam's words, falls down before them and receives them with hospitality. Flowers rain from the sky, gandharvas sing,
apsaras dance. Gautam, knowing it by his powers, comes back, rejoices, and with Ahalya worships Ram; then they resume
their spiritual life. Ram leaves for Mithila.
Left out (family-safe): the opening part about Indra's punishment and the gods' remedy (the ram of the pitris).
Script: scripts/100.md. Ram, Lakshman, Vishvamitra, Gautam, Ahalya from the cast (unchanged).
    python engine/bhaag100.py preview   -> out/preview_bhaag100.jpg
    python engine/bhaag100.py           -> out/sample_bhaag100.mp4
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
from bhaag099 import p_soona, p_gashram, leaves, vedi
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Vishvamitra", "Gautam", "Ahalya"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places
G = GY + 40

def p_kohra(c):
    """The moment she appears: the hermitage yard in a soft silver-white morning mist, the hut faint behind, pale
    flowering trees; like the full moon veiled in mist."""
    r = random.Random(10001); wgrad(c, [(0, (150, 170, 210)), (.45, (226, 230, 240)), (.62, (240, 236, 226)), (1, (170, 166, 140))], -320, H + 320)
    for x, h in ((-150, 1080), (1210, 1040)): tree(c, x, 1300, h, r, (120, 150, 130), (110, 96, 86))
    hut(c, 860, 1290, .9, lit=False)
    for i in range(16): x = r.uniform(620, 1100); y = r.uniform(940, 1180); c.drawCircle(x, y, r.uniform(8, 13), fill((240, 180, 200), .6))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((196, 190, 160)))
    for i in range(7): y = 700 + i * 150; c.drawRect(R(-320, y, W + 320, y + 120), fill((255, 255, 255), .16, 40))
def p_aakaash(c):
    """Flower rain: the restored hermitage under a bright golden sky with soft clouds where the gods are (no figures)."""
    r = random.Random(10002); wgrad(c, [(0, (250, 190, 110)), (.35, (255, 226, 170)), (.6, (250, 240, 210)), (1, (190, 170, 110))], -320, H + 320)
    cloudbank(c, r, 8, 120, 520, (255, 246, 230), .7, .9, 1.6)
    glow(c, 540, 260, 520, (255, 240, 200), .5)
    c.drawPath(smooth([(-320, 1150), (0, 1060), (400, 1100), (800, 1040), (1400, 1090), (1400, 1250), (-320, 1250)]), fill((110, 170, 100)))
    for x, h in ((-150, 1100), (1210, 1080)): tree(c, x, 1300, h, r, (60, 130, 70), (90, 64, 44))
    hut(c, 880, 1290, 1.0)
    vedi(c, 240, 1300, .9, lit=True)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((214, 184, 130)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 36, y, line((190, 160, 110), 4))
def p_mithila(c):
    """Teaser: the gate of Mithila, white walls and golden domes, smoke of the great sacrifice rising behind."""
    r = random.Random(10003); wgrad(c, [(0, (90, 150, 220)), (.45, (210, 226, 240)), (.62, (255, 236, 200)), (1, (190, 170, 120))], -320, H + 320)
    for i in range(4):
        x = 300 + i * 180; c.drawPath(smooth([(x, 960), (x - 60, 700), (x + 30, 480), (x - 20, 260)]), line((230, 226, 220), 60 - i * 6, .35))
    for i in range(9):
        x = 20 + i * 120; h = 220 + 120 * (i in (3, 4, 5)) + r.uniform(-20, 20)
        c.drawRect(R(x, 1180 - h, x + 90, 1180), fill((248, 236, 214))); c.drawRect(R(x, 1180 - h, x + 90, 1180), line((150, 110, 80), 4))
        c.drawPath(smooth([(x - 6, 1180 - h), (x + 45, 1180 - h - 90), (x + 96, 1180 - h)]), fill((236, 176, 60)))
    c.drawRect(R(340, 820, 740, 1300), fill((248, 236, 214))); c.drawRect(R(340, 820, 740, 1300), line((150, 110, 80), 5))
    c.drawPath(poly([(320, 820), (540, 700), (760, 820)]), fill((236, 176, 60))); c.drawPath(poly([(320, 820), (540, 700), (760, 820)]), line((150, 110, 80), 5))
    c.drawPath(poly([(430, 1300), (430, 960), (540, 890), (650, 960), (650, 1300)]), fill((255, 230, 170)))
    c.drawPath(poly([(430, 1300), (430, 960), (540, 890), (650, 960), (650, 1300)]), line((200, 140, 60), 8))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((210, 186, 136)))
    c.drawPath(poly([(400, 1290), (680, 1290), (1300, H + 320), (-220, H + 320)]), fill((228, 206, 160)))

# ---------------- things
def mist(c, T, a=.25, y0=900, y1=1500, seed=10004):
    """Slow drifting bands of mist."""
    r = random.Random(seed)
    for i in range(6):
        y = r.uniform(y0, y1); x = (r.uniform(-400, 1200) + T * r.uniform(20, 40)) % 1800 - 500
        c.drawOval(R(x - 360, y - 50, x + 360, y + 50), fill((255, 255, 255), a, 40))
def shimmer(c, x, y, T, k=1.):
    """A soft golden light hanging above the ground where the unseen Ahalya is (one glow only)."""
    look.light(c, x, y, (255, 226, 160), 380 * k, .55 * k)
    glow(c, x, y, 220 * k * (1 + .06 * sin(T * 2.2)), (255, 240, 200), .45 * k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram, big, in the deserted hermitage, stops, amazed: ahead of him a golden light glows over the empty yard;
    dry leaves drift; the camera pushes in."""
    look.sun(.3, .1, .3); u = ss(t / D); z = 1.36 + .1 * u; y0 = G + 60; s = 1.1
    cam(c, z, 520, hy(z, y0 - 900 * s, 650)); bg(c, "soona", p_soona, -30 * u, 0)
    g = ss(t / 1.2); shimmer(c, 800, y0 - 430, T, .9 + .7 * g)
    fade(c, .16 + .06 * sin(T * 2), lambda: stand(c, "ahalya", "namaste", 800, T, 1.0, -1, y0 - 20, weapon=False, mood="n", head=10, shadow=False))
    look.particles(c, "dust", T, 16, (620, 900, 900, 1300), 10010, .8)
    walk(c, "ram", 300, 420, t, 0, .9, s, 1, y0, weapon=True, mood="shock", a1u=20 + 40 * ss((t - .9) / .5), a1f=50 + 40 * ss((t - .9) / .5),
         head=-8 * ss((t - .8) / .5))
    leaves(c, T, 10)
    vig(c)
def s_adrishya(c, t, D, tk, T):
    """Context: in the same empty yard Ahalya kneels, head bowed, almost transparent (invisible to all for thousands
    of years); leaves fall through her."""
    u = ss(t / D); z = 1.42 + .08 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 560, 760)); bg(c, "soona", p_soona, 20 * u, 0)
    a = .42 + .1 * sin(T * 1.5)
    dr = lambda: stand(c, "ahalya", "kneel", 540, T, 1.15, 1, y0, weapon=False, mood="sad", head=18 + 3 * sin(T * 1.2), a1u=60, a1f=120)
    fade(c, a, lambda: (dr(), ghost(c, dr, (230, 230, 255), .3)))
    leaves(c, T, 12, 10011)
    vig(c)
def s_aagya(c, t, D, tk, T):
    """Vishvamitra, close at the left, tells Ram to enter and free Ahalya, pointing to the hut; Ram at the right
    listens, then nods firmly."""
    u = ss(t / D); z = 1.36 + .06 * u; y0 = G + 40
    cam(c, z, 590, hy(z, y0 - 920, 640)); bg(c, "soona", p_soona, -20 * u, 0)
    p = ss((t - D * .45) / .4) - ss((t - D * .8) / .3)
    stand(c, "vishvamitra", "stand", 420, T, 1.04, 1, y0, weapon=False, mood="n", talk=tk.get("VM", 0), a1u=40, a1f=100, a2u=10 + 40 * p, a2f=40 + 30 * p)
    nod = 8 * ss((t - D * .7) / .3) * (1 + sin(T * 7)) * .5
    stand(c, "ram", "stand", 850, T, 1.02, -1, y0, weapon=True, mood="n", a1u=20, a1f=60, head=4 + nod)
    vig(c)
def s_pravesh(c, t, D, tk, T):
    """They enter, Vishvamitra in front, Ram and Lakshman behind; at the right a golden light rises from the ground
    and Ahalya appears in it, standing with joined hands; Ram stops, amazed."""
    u = ss(t / D); z = .88 + .05 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "soona", p_soona, -30 * u, 0)
    g = ss((t - D * .45) / (D * .35))
    if g > 0:
        shimmer(c, 960, y0 - 420, T, g)
        fade(c, g, lambda: stand(c, "ahalya", "namaste", 960, T, .92, -1, y0, weapon=False, mood="n", head=10))
    walk(c, "vishvamitra", 460, 650, t, 0, D * .45, .96, 1, y0 - 10, mood="n")
    walk(c, "lakshman", 20, 150, t, .15, D * .5, .92, 1, y0 + 10, weapon=True, mood="shock" if g > .3 else "n")
    walk(c, "ram", 230, 390, t, .05, D * .45, 1.0, 1, y0 + 20, weapon=True, mood="shock" if g > .3 else "n",
         a1u=20 + 40 * g, a1f=50 + 40 * g, head=-6 * g)
    vig(c)
def s_roop(c, t, D, tk, T):
    """Ahalya, close, facing us, in the silver mist: like the full moon in mist, a fire wreathed in smoke; a soft light
    behind her, mist drifting past."""
    look.sun(.2, .1, .15); u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 40; s = .96
    cam(c, z, 540, hy(z, y0 - 860 * s, 660)); bg(c, "kohra", p_kohra, -20 * u, 0)
    look.light(c, 540, y0 - 640, (240, 236, 255), 460, .5 + .08 * sin(T * 1.6))
    front(c, "ahalya", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .6)), mood="n" if t < D * .5 else "happy", shadow=True)
    mist(c, T, .22, 1100, 1500)
    vig(c)
def s_charan(c, t, D, tk, T):
    """Ram and Lakshman kneel and touch Ahalya's feet with reverence; then she, remembering Gautam's words, bows before
    them with joined hands."""
    u = ss(t / D); z = 1.14 + .05 * u; y0 = G + 40
    cam(c, z, 600, hy(z, y0 - 830, 640)); bg(c, "kohra", p_kohra, 20 * u, 0)
    k = ss((t - .3) / .5); kl = ss((t - .7) / .5); b = ss((t - D * .55) / .5)
    stand(c, "ahalya", "namaste" if b > .3 else "stand", 920, T, .92, -1, y0, weapon=False, mood="happy",
          head=6 + 14 * b, lean=10 * b, a1u=20, a1f=60)
    stand(c, "lakshman", "kneel" if kl > .5 else "stand", 290, T, .92, 1, y0 + 10, weapon=False, mood="n", lean=20 * kl, head=10 + 14 * kl)
    stand(c, "ram", "kneel" if k > .5 else "stand", 570, T, 1.0, 1, y0 + 20, weapon=False, mood="happy",
          lean=28 * k - 18 * b, head=10 + 18 * k - 10 * b, a1u=30 + 40 * k, a1f=80 + 30 * k)
    mist(c, T, .14, 1200, 1500, 10012)
    vig(c)
def s_pushp(c, t, D, tk, T):
    """The gods rain flowers from the golden sky; heavenly music; Ahalya, Ram and Lakshman look up, joyful; the hermitage
    is alive again."""
    look.sun(.3, .12, .3); u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640) - 40 * u); bg(c, "aakaash", p_aakaash, -20 * u, 0)
    up = -18 * ss((t - .3) / .6)
    stand(c, "lakshman", "stand", 180, T, .92, 1, y0, weapon=True, mood="happy", head=up + 3 * sin(T * 1.3))
    stand(c, "ram", "namaste", 440, T, 1.0, 1, y0 + 10, weapon=False, mood="happy", head=up * .7 + 2 * sin(T * 1.1))
    stand(c, "ahalya", "namaste", 920, T, .92, -1, y0, weapon=False, mood="happy", head=up + 3 * sin(T * 1.5))
    look.particles(c, "petal", T, 60, (-100, -200, 1180, 1500), 10013)
    vig(c)
def s_gautam(c, t, D, tk, T):
    """Gautam, knowing it by his powers, walks back into his hermitage, joyful; he stands beside Ahalya and both fold
    their hands before Ram."""
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "aakaash", p_aakaash, 20 * u, 0)
    n = ss((t - D * .55) / .4)
    stand(c, "ram", "stand", 220, T, 1.0, 1, y0 + 10, weapon=False, mood="happy", a1u=20 + 20 * n, a1f=60 + 40 * n, head=4 + 3 * sin(T * 1.2))
    stand(c, "ahalya", "namaste" if n > .4 else "stand", 620, T, .92, -1, y0, weapon=False, mood="happy", head=6 + 10 * n, lean=6 * n, a1u=20, a1f=60)
    if n < .5: walk(c, "gautam", 1240, 920, t, 0, D * .55, 1.02, -1, y0 + 6, weapon=True, mood="happy")
    else: stand(c, "gautam", "namaste", 920, T, 1.02, -1, y0 + 6, weapon=False, mood="happy", head=10 + 6 * n, lean=8 * n)
    look.particles(c, "petal", T, 20, (-100, -200, 1180, 900), 10014, .6)
    vig(c)
def s_uttar(c, t, D, tk, T):
    """Payoff: Ram, close, facing us, raises his hand in blessing; then Ahalya, close, freed, smiling, the soft light
    round her."""
    cut = D * .5; y0 = G + 40
    if t < cut:
        u = ss(t / cut); z = 1.56 + .08 * u; s = 1.02
        cam(c, z, 540, hy(z, y0 - 900 * s, 640)); bg(c, "aakaash", p_aakaash, -20 * u, 0)
        look.light(c, 540, y0 - 620, (255, 230, 170), 420, .35 + .2 * ss(t / 1.0))
        front(c, "ram", 540, y0, s, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="happy", shadow=True)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.56 + .08 * v; s = .96
    cam(c, z, 540, hy(z, y0 - 860 * s, 640)); bg(c, "aakaash", p_aakaash, 20 * v, 0)
    look.light(c, 540, y0 - 620, (255, 236, 190), 440, .5 + .1 * sin(T * 2))
    front(c, "ahalya", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss(q / .5)), mood="happy", shadow=True)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 50): Ram, Lakshman and Vishvamitra walk towards the gate of Mithila, smoke of Janak's great yagya
    rising behind the walls."""
    u = ss(t / D); z = 1.02 + .08 * u; y0 = G + 60
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "mithila", p_mithila, -20 * u, 0)
    walk(c, "vishvamitra", 780, 900, t, 0, 2.2, .96, 1, y0 - 20, mood="n")
    walk(c, "lakshman", 100, 220, t, .2, 2.4, .9, 1, y0, weapon=True, mood="happy")
    walk(c, "ram", 420, 560, t, .1, 2.3, 1.0, 1, y0 + 20, weapon=True, mood="happy")
    vig(c)

N = (S, "+2%", "+0Hz"); VMV = (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "तीनों लोकों में जो किसी को नहीं दिखती थी, वह राम को कैसे दिखी?", "Teenon lok mein jo *kisi ko nahi* dikhti thi, woh Ram ko *kaise* dikhi?", pad=.1),
 L("adrishya", "N", (S, "+4%", "-2Hz"), "गौतम ऋषि के श्राप से, अहल्या हज़ारों वर्ष से अदृश्य थी।", "Gautam rishi ke *shrap* se, Ahalya hazaaron varsh se *adrishya* thi.", pad=.1),
 L("aagya", "VM", VMV, "राम, आश्रम में चलो। दुखी अहल्या को श्राप से मुक्त करो!", "Ram, ashram mein chalo. Dukhi Ahalya ko *shrap* se *mukt* karo!", pad=.1),
 L("pravesh", "N", (S, "+10%", "+2Hz"), "विश्वामित्र आगे, राम-लक्ष्मण पीछे... और सामने प्रकट हुई अहल्या!", "Vishvamitra aage, Ram-Lakshman peeche... aur saamne *prakat* hui *Ahalya*!", pad=.1),
 L("roop", "N", (S, "-10%", "-2Hz"), "जैसे कोहरे में ढका पूरा चाँद, जैसे धुएँ में लिपटी अग्नि!", "Jaise *kohre* mein dhaka poora chaand, jaise dhuen mein lipti *agni*!", pad=.15, pre=.3),
 L("charan", "N", (S, "-4%", "+0Hz"), "राम और लक्ष्मण ने आदर से उनके चरण छुए, और अहल्या ने उनका सत्कार किया।", "Ram aur Lakshman ne aadar se unke *charan* chhue, aur Ahalya ne unka *satkaar* kiya.", pad=.1),
 L("pushp", "N", (S, "+8%", "+4Hz"), "आकाश से देवताओं ने फूल बरसाए, गंधर्व गाने लगे!", "Aakaash se devtaon ne *phool barsaaye*, gandharv gaane lage!", pad=.1),
 L("gautam", "N", (S, "+2%", "+0Hz"), "गौतम ऋषि भी लौट आए, और दोनों ने मिलकर राम को प्रणाम किया।", "*Gautam rishi* bhi laut aaye, aur dono ne milkar Ram ko *pranaam* kiya.", pad=.1),
 L("uttar", "N", (S, "-6%", "-2Hz"), "क्योंकि श्राप यही था: राम के दर्शन तक अहल्या कोई न देख पाए। राम आए, श्राप टूट गया!", "Kyunki shrap yahi tha: Ram ke *darshan* tak Ahalya koi na dekh paaye. Ram aaye, shrap *toot* gaya!", pad=.2, pre=.4),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: राम पहुँचते हैं मिथिला, राजा जनक के यज्ञ में!", "Agle bhaag mein: Ram pahunchte hain *Mithila*, Raja *Janak* ke yagya mein!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, adrishya=0, aagya=0, pravesh=2, roop=0, charan=0, pushp=1, gautam=1, uttar=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(100)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .27
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .28 if k % 8 == 0 else .18)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 500 * x) * np.exp(-x * 50), .06)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    wind = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 300, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); au.add(f, s + .4, au.bell(659, 3.0), .1)
        if n == "adrishya": wind(s, D, .08)
        if n == "pravesh": au.add(f, s + D * .45, au.bell(523, 3.0), .14); au.add(f, s + D * .45, boom(.8), .1)
        if n == "roop": au.add(f, s + .2, au.bell(784, 3.0), .08)
        if n == "pushp":
            for i in range(4): au.add(f, s + .2 + i * .5, au.bell((523, 659, 784, 1047)[i], 2.5), .08)
        if n == "uttar": au.add(f, s + D * .5, au.bell(440, 3.0), .1)
        if n == "agle": au.add(f, s + .2, boom(.9), .1)
if __name__ == "__main__": run("bhaag100", LINES, SH, ("RAMAYAN  |  BHAAG 100", "AHALYA KA UDDHAAR"), mus, fx)
