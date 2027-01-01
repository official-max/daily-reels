"""Ramayan bhaag 102 (Baal kaand, sarg 51): hearing Vishvamitra, Shatanand, the eldest son of Gautam, is filled with
wonder and looks at Ram. He asks the sage: was my mother shown to Ram, did my father take her back? Vishvamitra: as
Jamadagni with Renuka, so your father received your mother again. Shatanand thanks Ram for restoring his mother, praises
Vishvamitra and tells Ram his story: once he was a king, son of Gadhi, grandson of Kush; he ruled for thousands of
years, set out with his army across rivers, mountains and forests, and came to Vasishtha's hermitage, shining like the
abode of Brahma, and rejoiced to see it.
Left out: most of Shatanand's questions, his long praise of the sage, the many kinds of ascetics of the hermitage.
Script: scripts/102.md. All from the cast (unchanged); Raja Vishvamitra (the sage as a young king) new in the cast.
    python engine/bhaag102.py preview   -> out/preview_bhaag102.jpg
    python engine/bhaag102.py           -> out/sample_bhaag102.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import throne, seated, pillar
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag099 import p_gashram, vedi
from bhaag101 import p_mandap, smoke, agni, canopy
from bhaag056 import flag, birds
from bhaag079 import deer
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (set after the imports, so nothing imported can change them)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Vishvamitra", "Janak", "Shatanand", "Gautam", "Ahalya", "Vasishtha"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["raja"] = fa.make(BY["Raja Vishvamitra"])
for i, (seed, wpn, cl) in enumerate(((10201, "bow", (230, 150, 40)), (10202, "khadga", (150, 40, 50)), (10203, "bow", (60, 110, 170)))):
    sp = fa.auto("sainik", seed, CASTF, f"Vishvamitra sainik {i}"); sp.update(weapon=wpn, cloth=cl, crown="helmet"); rig.CAST[f"sainik{i}"] = fa.make(sp)
for i in range(3): rig.CAST[f"tapasvi{i}"] = fa.make(fa.auto("rishi", 10210 + i, CASTF, f"tapasvi{i}"))

# ---------------- places
G = GY + 40

def p_rajsabha(c):
    """King Vishvamitra's court long ago: a deep red hall with golden arches and pillars, banners, a golden throne."""
    r = random.Random(10211); wgrad(c, [(0, (70, 14, 24)), (.5, (150, 40, 40)), (1, (210, 120, 70))], -320, H + 320)
    glow(c, 540, 780, 640, (255, 200, 120), .45)
    for x in (-80, 250, 830, 1160):
        c.drawPath(smooth([(x - 120, 1200), (x - 120, 560), (x, 420), (x + 120, 560), (x + 120, 1200)]), fill((110, 24, 34)))
        c.drawPath(smooth([(x - 120, 1200), (x - 120, 560), (x, 420), (x + 120, 560), (x + 120, 1200)], False), line((240, 180, 60), 10))
    for x in (120, 960): pillar(c, x, 330, 1230, 50, (240, 200, 110), (250, 220, 120))
    for x in (30, 1050): c.drawPath(poly([(x - 50, 340), (x + 50, 340), (x + 50, 760), (x, 700), (x - 50, 760)]), fill((236, 150, 30)))
    throne(c, 540)
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((120, 40, 40)))
    c.drawPath(poly([(400, 1220), (680, 1220), (1040, H + 320), (40, H + 320)]), fill((200, 140, 40)))
    for y in (1300, 1420, 1580, 1800): c.drawLine(-320, y, W + 320, y, line((90, 26, 30), 3, .6))

def p_yatra(c):
    """The king's march: far blue mountains, a river winding through green land, forests at the sides, a dusty road."""
    r = random.Random(10212); wgrad(c, [(0, (80, 140, 220)), (.45, (200, 224, 240)), (.6, (240, 232, 200)), (1, (170, 150, 100))], -320, H + 320)
    cloudbank(c, r, 6, 200, 560, (255, 255, 255), .5, .8, 1.3)
    for k, (yb, rgb, hh) in enumerate(((1000, (120, 140, 190), 380), (1060, (90, 120, 150), 280))):
        pts = [(-320, yb)]; x = -320
        while x < W + 320: x += r.uniform(140, 260); pts.append((x, yb - r.uniform(.4, 1) * hh))
        pts.append((W + 320, yb)); c.drawPath(poly(pts), fill(rgb))
        if k == 0:
            for px, py in pts[1:-1]: c.drawPath(poly([(px - 40, py + 40), (px, py), (px + 40, py + 40)]), fill((245, 248, 255)))
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((120, 166, 90)))
    c.drawPath(smooth([(-320, 1110), (200, 1090), (560, 1130), (900, 1100), (1400, 1120), (1400, 1170), (900, 1150), (560, 1180), (200, 1140), (-320, 1165)]), fill((110, 170, 210)))
    for i in range(12): x = r.uniform(-300, 1380); c.drawLine(x, 1135 + r.uniform(-10, 10), x + 50, 1135, line((230, 244, 255), 3, .7))
    for x, h in ((-200, 1000), (-40, 820), (1120, 960), (1280, 800)): tree(c, x, 1260, h, r, (40, 110, 60), (80, 56, 40))
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((196, 164, 110)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); c.drawLine(x, y, x + 34, y, line((170, 136, 90), 4))

def hut(c, x, y, k=1.):
    shape(c, poly([(x - 150 * k, y), (x - 150 * k, y - 160 * k), (x + 150 * k, y - 160 * k), (x + 150 * k, y)]), (200, 160, 110), 5)
    shape(c, poly([(x - 190 * k, y - 150 * k), (x, y - 300 * k), (x + 190 * k, y - 150 * k)]), (170, 140, 70), 5)
    c.drawRect(R(x - 40 * k, y - 110 * k, x + 40 * k, y), fill((90, 60, 40)))

def p_vashram(c):
    """Vasishtha's hermitage: many-branched trees thick with leaves, huts, flowering bushes, a soft golden light as if
    the place shone like fire; the green yard."""
    r = random.Random(10213); wgrad(c, [(0, (90, 160, 220)), (.42, (236, 240, 220)), (.6, (255, 236, 180)), (1, (150, 170, 90))], -320, H + 320)
    glow(c, 540, 900, 700, (255, 236, 170), .55)
    c.drawPath(smooth([(-320, 1120), (100, 1060), (500, 1100), (900, 1050), (1400, 1100), (1400, 1250), (-320, 1250)]), fill((90, 150, 80)))
    for x in (120, 960): hut(c, x, 1200, .8)
    for x, h in ((-220, 1250), (-60, 1000), (1140, 1200), (1300, 980), (540, 760)): tree(c, x, 1240, h, r, r.choice([(40, 120, 60), (60, 140, 70)]), (86, 60, 42))
    for i in range(50): x = r.uniform(-300, 1380); y = r.uniform(250, 1000); c.drawCircle(x, y, r.uniform(7, 13), fill(r.choice([(250, 160, 190), (255, 230, 120), (255, 255, 255)]), .85)) if (x < 180 or x > 900) else None
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((130, 176, 90)))
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawLine(x, y, x + r.uniform(-8, 8), y - 28, line((90, 150, 66), 4))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the great sage Vishvamitra, big, facing us in Janak's pavilion, raises his hand in blessing; King Janak at
    the right bows low before him with folded hands."""
    look.mood("din"); look.sun(.4, .12, .3); u = ss(t / D); z = 1.3 + .1 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 700)); bg(c, "mandap", p_mandap, -40 * u, 0)
    smoke(c, 560, 1120, T, 1.0, .25)
    look.light(c, 350, y0 - 560, (255, 226, 160), 460, .35 + .15 * ss(t / .8))
    front(c, "vishvamitra", 350, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .5)), mood="n", shadow=True)
    b = ss((t - .3) / .6)
    stand(c, "janak", "namaste", 860, T, .98, -1, y0 + 10, weapon=False, mood="happy", head=8 + 20 * b, lean=6 + 16 * b)
    vig(c)
def s_chakit(c, t, D, tk, T):
    """Shatanand, big at the right, startled, stares at Ram, then his face fills with delight; Ram at the left calm."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.22 + .08 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "mandap", p_mandap, 30 * u, 0)
    k = ss((t - D * .55) / .4)
    stand(c, "ram", "stand", 230, T, 1.0, 1, y0, weapon=True, mood="n" if k < .5 else "happy", a1u=20, a1f=60, head=2 * sin(T * 1.2))
    stand(c, "shatanand", "stand", 880, T, 1.0, -1, y0 + 10, weapon=True, mood="shock" if k < .5 else "happy", lean=-6 + 8 * k, head=-6 + 10 * k, a1u=20 + 40 * (1 - k), a1f=60 + 40 * (1 - k))
    vig(c)
def s_prashna(c, t, D, tk, T):
    """Shatanand, close at the right, asks the sage about his mother and father; Vishvamitra at the left listens and
    nods."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.26 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "mandap", p_mandap, -30 + 20 * u, 0)
    nod = 8 * ss((t - D * .6) / .3) * (.5 + .5 * sin(T * 5))
    stand(c, "vishvamitra", "stand", 220, T, 1.04, 1, y0, weapon=False, mood="n", a1u=20, a1f=60, head=4 + nod)
    stand(c, "shatanand", "stand", 880, T, 1.0, -1, y0 + 10, weapon=True, mood="sad" if t < D * .5 else "n", talk=tk.get("SH", 0), a1u=40, a1f=100)
    vig(c)
def s_uttar(c, t, D, tk, T):
    """Vishvamitra, close, answers kindly; then the hermitage of Gautam: Gautam and Ahalya stand together again, they
    turn to each other and fold their hands."""
    cut = D * .42; look.sun(.4, .12, .3)
    if t < cut:
        u = ss(t / cut); z = 1.42 + .06 * u; y0 = G + 40
        cam(c, z, 540, hy(z, y0 - 920, 640)); bg(c, "mandap", p_mandap, 20 * u, 0)
        stand(c, "vishvamitra", "stand", 330, T, 1.04, 1, y0, weapon=False, mood="happy", talk=tk.get("VM", 0), a1u=40, a1f=100)
        stand(c, "shatanand", "stand", 900, T, 1.0, -1, y0 + 10, weapon=True, mood="n", a1u=20, a1f=60, head=4 + 4 * sin(T * 2))
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.2 + .08 * v; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "gashram", p_gashram, -20 * v, 0)
    n = ss((q - .6) / .5)
    look.light(c, 560, y0 - 500, (255, 236, 190), 480, .3 + .15 * n)
    stand(c, "gautam", "namaste" if n > .5 else "stand", 330, T, 1.02, 1, y0 + 6, weapon=False, mood="happy", head=4 + 8 * n, lean=4 * n, a1u=20, a1f=60)
    stand(c, "ahalya", "namaste" if n > .5 else "stand", 780, T, .94, -1, y0, weapon=False, mood="happy", head=6 + 10 * n, lean=6 * n, a1u=20, a1f=60)
    vig(c)
def s_dhanya(c, t, D, tk, T):
    """Shatanand turns to Ram and bows with folded hands, thanking him; Ram smiles and nods."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.24 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "mandap", p_mandap, -20 * u, 0)
    b = ss((t - .3) / .5) - .5 * ss((t - D * .6) / .5)
    nod = 8 * ss((t - D * .5) / .3) * (.5 + .5 * sin(T * 5))
    stand(c, "ram", "stand", 230, T, 1.0, 1, y0, weapon=False, mood="happy", a1u=20, a1f=60, head=2 + nod)
    stand(c, "shatanand", "namaste", 870, T, 1.0, -1, y0 + 10, weapon=False, mood="happy", talk=tk.get("SH", 0), head=6 + 14 * b, lean=6 + 10 * b)
    vig(c)
def s_katha(c, t, D, tk, T):
    """Shatanand, close, facing us, raises his hand: hear the true story of your guru!"""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.5 + .12 * u; y0 = G + 40; s = 1.0
    cam(c, z, 540, hy(z, y0 - 900 * s, 640)); bg(c, "mandap", p_mandap, 10 - 30 * u, 0)
    front(c, "shatanand", 540, y0, s, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), talk=tk.get("SH", 0), mood="n", shadow=True)
    vig(c)
def s_raja(c, t, D, tk, T):
    """Payoff: long ago, King Vishvamitra, son of Gadhi, on his golden throne facing us, crowned; lamps burn; the camera
    moves in to his proud face."""
    look.mood("sandhya"); look.sun(.4, .12, .2); u = ss(t / D); z = 1.1 + .26 * u
    cam(c, z, 540, 920 + 20 * u); bg(c, "rajsabha", p_rajsabha, 0, 0)
    for i, x in enumerate((200, 880)): look.diya(c, x, 1180, 1.0, T, 10220 + i)
    seated(c, "raja", T, 540, .96, arms=("knees", "abhay", ss((t - D * .45) / .5)), mood="happy")
    look.mood("din"); vig(c)
def s_sena(c, t, D, tk, T):
    """King Vishvamitra, big in front, marches with his army along a river through the mountains; soldiers and flags
    follow behind him."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.1 + .06 * u; y0 = G + 60
    cam(c, z, 560, hy(z, y0 - 940, 600)); bg(c, "yatra", p_yatra, -60 * u, 0)
    for i in range(4):
        x0 = -260 + i * 170; xs = x0 + 320 * min(1., t / D)
        flag(c, xs + 30, y0 - 420, T + i, .7, ((236, 150, 30), (200, 40, 50))[i % 2])
        walk(c, f"sainik{i % 3}", x0, x0 + 320, t, 0, D, .56, 1, y0 - 330, A=50, weapon=True, mood="n")
    walk(c, "raja", 280, 600, t, 0, D * .9, 1.04, 1, y0 + 10, weapon=True, mood="n", A=60)
    vig(c)
def s_ashram(c, t, D, tk, T):
    """Vasishtha's hermitage: sages pour offerings into small fires, deer graze, birds fly; the king walks in and looks
    around, full of joy."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.04 + .08 * u; y0 = G + 60
    cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "vashram", p_vashram, 30 * u, 0)
    birds(c, T, 6, 420, 10230)
    for i, x in enumerate((600, 900)):
        agni(c, x, y0 - 230, .55, T)
        stand(c, f"tapasvi{i}", "namaste", x + 110, T + i, .6, -1, y0 - 220, weapon=False, mood="n", head=10 + 4 * sin(T * 2 + i))
    deer(c, 1020, y0 - 60, .9, T, -1, 0.)
    deer(c, 790, y0 + 60, 1.0, T, -1, 2.)
    k = ss((t - D * .6) / .5)
    walk(c, "raja", -120, 300, t, 0, D * .55, 1.02, 1, y0 + 20, weapon=True, mood="happy", head=-10 * k + 4 * sin(T * 1.3) * k)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 52): the great sage Vasishtha, big, welcomes King Vishvamitra with folded hands; the king bows."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.3 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "vashram", p_vashram, -30 * u, 0)
    b = ss((t - .8) / .5)
    stand(c, "raja", "namaste" if b > .3 else "stand", 300, T, 1.0, 1, y0, weapon=False, mood="happy", head=4 + 14 * b, lean=8 * b, a1u=20, a1f=60)
    stand(c, "vasishtha", "namaste", 790, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", head=6 + 4 * sin(T * 1.5))
    vig(c)

N = (S, "+2%", "+0Hz"); VMV = (M, "-4%", "-18Hz"); SHV = (M, "-2%", "-2Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "जिस ऋषि के आगे राजा जनक भी झुके, वो पहले कौन थे?", "Jis *rishi* ke aage Raja Janak bhi jhuke, woh *pehle* kaun the?", pad=.1),
 L("chakit", "N", (S, "+6%", "+2Hz"), "ये सुनकर गौतम के बड़े बेटे शतानंद चकित होकर राम को देखने लगे।", "Yeh sunkar Gautam ke bade bete *Shatanand* chakit hokar *Ram* ko dekhne lage.", pad=.1),
 L("prashna", "SH", (M, "+4%", "+2Hz"), "मुनिवर! क्या राम ने मेरी माँ अहल्या को देखा? क्या पिता ने उन्हें फिर अपनाया?", "Munivar! Kya Ram ne meri *maa Ahalya* ko dekha? Kya *pita* ne unhe phir apnaaya?", pad=.1),
 L("uttar", "VM", VMV, "हाँ मुनि! जैसे जमदग्नि ने रेणुका को, वैसे ही गौतम ने अहल्या को फिर अपना लिया।", "Haan muni! Jaise Jamdagni ne *Renuka* ko, waise hi Gautam ne Ahalya ko phir *apna* liya.", pad=.1),
 L("dhanya", "SH", (M, "-6%", "-2Hz"), "राम, आप धन्य हैं! आपने मेरी माँ को उनका पुराना रूप लौटा दिया।", "Ram, aap *dhanya* hain! Aapne meri maa ko unka *purana roop* lauta diya.", pad=.1),
 L("katha", "SH", (M, "+2%", "+0Hz"), "और सुनिए, आपके गुरु विश्वामित्र की असली कथा!", "Aur suniye, aapke guru *Vishvamitra* ki asli *katha*!", pad=.1),
 L("raja", "SH", (M, "-4%", "-4Hz"), "ये पहले एक राजा थे! कुश के पोते, गाधि के पुत्र, राजा विश्वामित्र!", "Yeh pehle ek *raja* the! Kush ke pote, Gaadhi ke putra, *Raja Vishvamitra*!", pad=.15, pre=.4),
 L("sena", "N", (S, "+8%", "+2Hz"), "हज़ारों वर्ष राज करके, वो सेना लेकर पृथ्वी घूमने निकले।", "*Hazaaron varsh* raaj karke, woh *sena* lekar prithvi ghoomne nikle.", pad=.1),
 L("ashram", "N", (S, "-6%", "+0Hz"), "और पहुँचे वसिष्ठ के आश्रम, जो ब्रह्मलोक जैसा चमक रहा था!", "Aur pahunche *Vasishtha* ke ashram, jo *Brahma lok* jaisa chamak raha tha!", pad=.2),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: वसिष्ठ ने राजा विश्वामित्र का सत्कार कैसे किया?", "Agle bhaag mein: *Vasishtha* ne Raja Vishvamitra ka *satkaar* kaise kiya?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, chakit=1, prashna=1, uttar=0, dhanya=0, katha=1, raja=2, sena=2, ashram=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .11), (110.0, .07), (146.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(102)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); au.add(f, s + .4, au.bell(587, 3.0), .1)
        if n == "uttar": au.add(f, s + D * .42, au.bell(784, 2.5), .1)
        if n == "raja": au.add(f, s, boom(1.0), .18); au.add(f, s + .1, au.bell(440, 3.0), .12)
        if n == "sena":
            for k in range(int(D / .5)): au.add(f, s + k * .5, thump(), .12)
        if n == "ashram": au.add(f, s + .3, au.bell(880, 3.0), .08)
        if n == "agle": au.add(f, s + .2, boom(.9), .1)
if __name__ == "__main__": run("bhaag102", LINES, SH, ("RAMAYAN  |  BHAAG 102", "VISHVAMITRA KA RAAZ"), mus, fx)
