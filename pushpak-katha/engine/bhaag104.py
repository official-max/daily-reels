"""Ramayan bhaag 104 (Baal kaand, sarg 53): Shabala feeds the whole army (sugar cane, sweets, honey, rice in heaps as
high as mountains, milk, dishes of the six tastes); the king, his priests, ministers and army are fully satisfied. The
king asks Vasishtha: give me Shabala for a hundred thousand cows, a jewel belongs to a king. Vasishtha: not for ten
million cows, not for mountains of silver; the devas, the pitris, my fire sacrifice and my learning depend on her.
The king's desire grows: 14,000 elephants with golden trappings, 108 golden chariots with four white horses each,
11,000 horses, ten million cows, as much gold as you wish. Vasishtha: under no condition; she is my jewel, my wealth,
my very life, my all.
Left out: the wine among the drinks (family-safe), the list of the king's priests and ministers.
Script: scripts/104.md. Vasishtha and Raja Vishvamitra from the cast (unchanged); Shabala by shabala() of bhaag103.
    python engine/bhaag104.py preview   -> out/preview_bhaag104.jpg
    python engine/bhaag104.py           -> out/sample_bhaag104.mp4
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
from bhaag101 import agni, smoke, tent
from bhaag103 import shabala, leafplate, p_tapovan, p_shivir
from bhaag021 import haathi, chariot
from bhaag059 import ashva
from bhaag056 import flag, birds
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (set after the imports, so nothing imported can change them)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["vasishtha"] = fa.make(BY["Vasishtha"])
rig.CAST["raja"] = fa.make(BY["Raja Vishvamitra"])
for i, (seed, wpn, cl) in enumerate(((10401, "bow", (230, 150, 40)), (10402, "khadga", (150, 40, 50)), (10403, "danda", (60, 110, 170)))):
    sp = fa.auto("sainik", seed, CASTF, f"Vishvamitra sainik {i}"); sp.update(weapon=wpn, cloth=cl, crown="helmet"); rig.CAST[f"sainik{i}"] = fa.make(sp)

G = GY + 40

# ---------------- props
def steam(c, x, y, T, k=1., a=.35, seed=0):
    """Thin steam rising from hot food."""
    for i in range(4):
        u = ((T * .45 + i / 4 + seed * .13) % 1); xx = x + sin(T * 1.3 + i + seed) * 18 * k; yy = y - 220 * u * k
        c.drawCircle(xx, yy, (14 + 40 * u) * k, fill((255, 255, 255), a * (1 - u)))

def bhojan(c, x, y, k, T, kind, seed=0):
    """One dish of Shabala's feast on a banana leaf: rice heap, sweets, sugar cane, milk pot, honey pot."""
    shape(c, smooth([(x - 170 * k, y), (x - 110 * k, y - 34 * k), (x + 110 * k, y - 34 * k), (x + 170 * k, y), (x, y + 26 * k)]), (70, 150, 70), 4)
    if kind == "rice":
        shape(c, smooth([(x - 140 * k, y - 20 * k), (x - 60 * k, y - 190 * k), (x, y - 230 * k), (x + 60 * k, y - 190 * k), (x + 140 * k, y - 20 * k)]), (252, 250, 240), 5)
        for i in range(5): c.drawCircle(x + (i - 2) * 36 * k, y - (60 + (i % 2) * 50) * k, 10 * k, fill((236, 232, 220)))
        steam(c, x, y - 230 * k, T, k, .35, seed)
    elif kind == "laddoo":
        for row, n in enumerate((5, 4, 3, 2)):
            for i in range(n): c.drawCircle(x + (i - (n - 1) / 2) * 52 * k, y - (40 + row * 46) * k, 26 * k, fill((250, 160, 40))); c.drawCircle(x + (i - (n - 1) / 2) * 52 * k, y - (40 + row * 46) * k, 26 * k, line(INK, 3))
    elif kind == "ganna":
        for i in range(7):
            a = (i - 3) * .09; x0 = x + (i - 3) * 14 * k
            c.drawLine(x0, y - 20 * k, x0 + sin(a) * 340 * k, y - 340 * k, line(INK, 17 * k)); c.drawLine(x0, y - 20 * k, x0 + sin(a) * 340 * k, y - 340 * k, line((150, 170, 70), 12 * k))
            for j in range(1, 5): q = j / 5; c.drawCircle(x0 + sin(a) * 340 * k * q, y - (20 + 320 * q) * k, 7 * k, fill((110, 120, 50)))
        for s_ in (-1, 1): c.drawPath(smooth([(x, y - 340 * k), (x + s_ * 80 * k, y - 420 * k), (x + s_ * 150 * k, y - 400 * k)], False), line((60, 140, 60), 10 * k))
    else:                                   # milk or honey pot
        col = (252, 252, 246) if kind == "doodh" else (236, 170, 40)
        shape(c, smooth([(x - 80 * k, y - 20 * k), (x - 96 * k, y - 110 * k), (x - 50 * k, y - 170 * k), (x + 50 * k, y - 170 * k), (x + 96 * k, y - 110 * k), (x + 80 * k, y - 20 * k)]), (190, 110, 60), 5)
        shape(c, oval(x, y - 172 * k, 56 * k, 16 * k), col, 4)
        if kind == "doodh": steam(c, x, y - 180 * k, T, .7 * k, .3, seed)

# ---------------- places
def p_bhoj(c):
    """The feast ground between the hermitage and the camp: a huge open meadow at midday, long rows of banana leaves
    under shady trees, the tents of the army far behind, the hermitage huts at the side."""
    r = random.Random(10411); wgrad(c, [(0, (96, 160, 226)), (.42, (226, 238, 236)), (.58, (248, 236, 196)), (1, (160, 150, 90))], -320, H + 320)
    cloudbank(c, r, 4, 160, 420, (255, 255, 255), .5, .8, 1.1)
    for i in range(14): tree(c, -320 + i * 130 + r.uniform(-30, 30), 1040, r.uniform(420, 620), r, (46, 116, 60), (86, 60, 42))
    for i in range(10): tent(c, -260 + i * 170, 1060, 60, 110, ((236, 150, 30), (200, 50, 50), (240, 220, 180))[i % 3])
    c.drawRect(R(-320, 1050, W + 320, H + 320), fill((150, 170, 96)))
    hut(c, 1240, 1150, .7); hut(c, -180, 1160, .6)
    for row, (y, k) in enumerate(((1100, .35), (1150, .45))):
        for i in range(14):
            x = -280 + i * 120 + row * 60
            c.drawOval(R(x - 50 * k * 2, y - 12 * k, x + 50 * k * 2, y + 12 * k), fill((60, 140, 60)))
            c.drawCircle(x, y - 14 * k, 24 * k, fill((250, 248, 236)))
    for i in range(80): x, y = r.uniform(-300, 1380), r.uniform(1180, 2200); c.drawLine(x, y, x + r.uniform(-8, 8), y - 24, line((110, 150, 70), 4))

def p_yagya(c):
    """Vasishtha's fire altar under an open thatched roof on four wooden posts, the banyan behind, sacred grass mats,
    brass vessels, a tulsi stand and the forest of the hermitage."""
    r = random.Random(10412); wgrad(c, [(0, (120, 176, 220)), (.45, (236, 238, 220)), (.6, (240, 222, 180)), (1, (150, 130, 90))], -320, H + 320)
    for i in range(9): tree(c, -320 + i * 210 + r.uniform(-40, 40), 1120, r.uniform(700, 900), r, (40, 112, 62), (86, 60, 42))
    c.drawRect(R(-320, 1100, W + 320, H + 320), fill((176, 150, 100)))
    for x in (-60, 1140): c.drawRect(R(x - 22, 420, x + 22, 1180), fill((120, 80, 50))); c.drawRect(R(x - 22, 420, x + 22, 1180), line(INK, 5))
    shape(c, poly([(-200, 470), (540, 250), (1280, 470), (1200, 520), (-120, 520)]), (200, 170, 100), 6)
    for i in range(24): x = -150 + i * 58; c.drawLine(x, 500, x + 10, 540, line((150, 120, 70), 6))
    shape(c, poly([(250, 1170), (830, 1170), (870, 1230), (210, 1230)]), (200, 180, 130), 5)
    for i in range(12): x = 240 + i * 52; c.drawLine(x, 1172, x + 14, 1228, line((170, 150, 96), 4))
    for x in (120, 960): shape(c, smooth([(x - 40, 1200), (x - 50, 1150), (x, 1120), (x + 50, 1150), (x + 40, 1200)]), (220, 170, 60), 4)
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawLine(x, y, x + 30, y, line((150, 126, 84), 4))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: King Vishvamitra, big, at the left, stares at the glowing spotted cow Shabala and stretches his hand out
    to her; the camera pushes in on the two of them."""
    look.mood("din"); look.sun(.4, .12, .3); u = ss(t / D); z = .84 + .08 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 940, 640)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
    shabala(c, 960, y0 + 10, 1.1, T, -1, halo=.35 + .1 * sin(T * 2))
    k = ss((t - .4) / .8)
    stand(c, "raja", "stand", 170, T, 1.08, 1, y0, weapon=False, mood="shock" if t < 1.2 else "happy", a1u=20 + 56 * k, a1f=60 + 30 * k, head=-4 - 4 * k, lean=3 + 8 * k)
    vig(c)
def s_bhoj(c, t, D, tk, T):
    """Shabala's feast: dishes on banana leaves in front (mountains of hot rice, sweets, sugar cane, milk, honey); the
    king's soldiers walk up happily to eat; the camera tracks along the food."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.02 + .06 * u; y0 = G + 40
    cam(c, z, 520 + 40 * u, hy(z, y0 - 860, 640)); bg(c, "bhoj", p_bhoj, -50 * u, 0)
    for i in range(3):
        x0 = (-160, 380, 820)[i]
        walk(c, f"sainik{i}", x0 - 120, x0 + 60, t, .15 * i, 1.8 + .2 * i, .82, 1, y0 - 60, weapon=False, mood="happy", head=8)
    grow = ss(t / .9)
    for i, (x, kind) in enumerate(((80, "rice"), (330, "laddoo"), (560, "ganna"), (790, "rice"), (1010, "doodh"))):
        g = ss((t - i * .25) / .6)
        if g > 0: bhojan(c, x, y0 + 110, (.72 + .08 * (kind == "rice")) * g, T, kind, i)
    vig(c)
def s_tript(c, t, D, tk, T):
    """The king, satisfied, smiles over the leaf of fruits; then he turns to Vasishtha at the right."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.0 + .05 * u; y0 = G + 30
    cam(c, z, 560, hy(z, y0 - 940, 620)); bg(c, "tapovan", p_tapovan, -30 + 20 * u, 0)
    leafplate(c, 520, y0 + 70, .9)
    nod = 8 * ss((t - .4) / .3) * (.5 + .5 * sin(T * 5)) * (1 - ss((t - D * .6) / .3))
    stand(c, "raja", "stand", 220, T, 1.04, 1, y0, weapon=False, mood="happy", a1u=20 + 20 * ss((t - D * .6) / .4), a1f=60, head=6 + nod)
    stand(c, "vasishtha", "stand", 890, T, 1.04, -1, y0 + 10, weapon=False, mood="happy", a1u=20, a1f=60, head=4 + 3 * sin(T * 1.6))
    vig(c)
def s_maang(c, t, D, tk, T):
    """The king, close, eager, asks: a hundred thousand cows for Shabala; Shabala behind him at the right, softly lit."""
    look.sun(.4, .12, .2); u = ss(t / D); z = .95 + .06 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 960, 640)); bg(c, "tapovan", p_tapovan, 30 - 30 * u, 0)
    shabala(c, 880, y0 - 30, .85, T, -1, halo=.25)
    stand(c, "raja", "stand", 270, T, 1.08, 1, y0, weapon=False, mood="happy", talk=tk.get("RV", 0), a1u=45, a1f=95, lean=6)
    vig(c)
def s_inkaar(c, t, D, tk, T):
    """Vasishtha, close, facing us, calm and firm: not for ten million cows, not for mountains of silver."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.5 + .12 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "yagya", p_yagya, 30 - 40 * u, 0)
    front(c, "vasishtha", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), talk=tk.get("VS", 0), mood="n", shadow=True)
    vig(c)
def s_yagya(c, t, D, tk, T):
    """Vasishtha at his fire altar, Shabala beside him: the devas, the pitris, the sacrifice and his learning all
    depend on her; the fire is the only light."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.02 + .06 * u; y0 = G + 30
    cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "yagya", p_yagya, -30 * u, 0)
    smoke(c, 600, y0 - 200, T, .8, .28)
    agni(c, 600, y0 - 60, 1.4, T)
    stand(c, "vasishtha", "stand", 270, T, 1.0, 1, y0, weapon=False, mood="n", talk=tk.get("VS", 0), a1u=40, a1f=100)
    shabala(c, 950, y0 + 10, .85, T, -1, halo=0, bow=.2 + .2 * sin(T * 1.3))
    vig(c)
def s_ichchha(c, t, D, tk, T):
    """The king, close on face and chest: the refusal only makes his desire burn; his smile turns tense, he leans in."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.5 + .22 * u; y0 = G + 40
    cam(c, z, 480, hy(z, y0 - 960, 660)); bg(c, "tapovan", p_tapovan, -40 * u, 0)
    k = ss((t - .6) / .8)
    stand(c, "raja", "stand", 470, T, 1.08, 1, y0, weapon=False, mood="shock" if k < .5 else "angry", a1u=20 + 30 * k, a1f=60 + 40 * k, head=-6 * k, lean=4 + 8 * k)
    vig(c)
def s_lobh(c, t, D, tk, T):
    """The king's offer as a procession past the camp: elephants with golden trappings, a golden chariot with white
    horses, more horses; then the king, close, pleading with both hands."""
    cut = D * .55; y0 = G + 60
    if t < cut:
        look.sun(.4, .12, .3); u = ss(t / cut); z = .92 + .05 * u
        cam(c, z, 540, hy(z, y0 - 800, 700)); bg(c, "shivir", p_shivir, -40 * u, 0)
        for i, x in enumerate((180, 480, 800)): flag(c, x, y0 - 520, T + i, .7, ((236, 150, 30), (200, 40, 50))[i % 2])
        m = 640 * u
        haathi(c, -260 + m, y0 - 20, .9, T, 1, (200, 40, 50))
        haathi(c, -900 + m, y0 - 20, .9, T + 1.3, 1, (230, 150, 30))
        chariot(c, 480 + m * .8, y0 + 40, .9, T)
        ashva(c, 860 + m * .8, y0 + 40, .85, T * .5, 1)
        coins_n = int(min(1., t / .8) * 14); r = random.Random(1040)
        for i in range(coins_n):
            cx = r.uniform(80, 1000); cy = y0 + 160 + r.uniform(0, 60); c.drawCircle(cx, cy, 20, fill((246, 196, 60))); c.drawCircle(cx, cy, 20, line((150, 100, 20), 4))
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.0 + .06 * v; y0 = G + 40
    look.sun(.4, .12, .2); cam(c, z, 560, hy(z, y0 - 960, 640)); bg(c, "tapovan", p_tapovan, 20 * v, 0)
    stand(c, "raja", "namaste", 300, T, 1.08, 1, y0, weapon=False, mood="n", talk=tk.get("RV", 0), head=6 + 4 * sin(T * 3), lean=10)
    stand(c, "vasishtha", "stand", 850, T, 1.04, -1, y0 + 10, weapon=False, mood="n", a1u=20, a1f=60, head=4 + 8 * sin(T * 6) * ss((q - .6) / .4))
    vig(c)
def s_praan(c, t, D, tk, T):
    """Payoff: Vasishtha stands beside Shabala and lays his hand on her; she turns her head to him; he says she is his
    jewel, his wealth, his very life. Camera slowly in."""
    look.sun(.4, .12, .3); u = ss(t / D); z = .98 + .08 * u; y0 = G + 30
    cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "tapovan", p_tapovan, -20 * u, 0)
    shabala(c, 830, y0 + 10, 1.0, T, -1, bow=.25 + .15 * ss((t - D * .5) / .6), halo=.3 + .15 * u)
    stand(c, "vasishtha", "stand", 290, T, 1.06, 1, y0, weapon=False, mood="sad" if t < D * .4 else "n", talk=tk.get("VS", 0), a1u=55, a1f=70)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 54): evening; the king, refused, turns away angry and points; his soldiers march in towards
    Shabala, who stands frightened at the right beside the sage."""
    look.mood("sandhya"); look.sun(.5, .14, .3); u = ss(t / D); z = .86 + .05 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
    shabala(c, 1110, y0 - 110, .72, T, -1, halo=.2, bow=-.3)
    for i in range(2): walk(c, f"sainik{i}", 520 + 180 * i, 620 + 180 * i, t, .8 + .3 * i, 2.6 + .3 * i, .72, 1, y0 - 130, weapon=True, mood="angry")
    k = ss((t - .3) / .5)
    stand(c, "raja", "point" if k > .5 else "stand", 170, T, 1.08, 1, y0 + 10, weapon=False, mood="angry", head=-6 * k, lean=8 * k)
    vig(c)

N = (S, "+2%", "+0Hz"); VS = (M, "-6%", "-14Hz"); RV = (M, "+0%", "-6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+6Hz"), "सोचो, एक गाय के बदले लाख गायें मिलें, आप मना करोगे?", "Socho, ek gaay ke badle *lakh gaayein* milein, aap mana karoge?", pad=.1),
 L("bhoj", "N", (S, "+8%", "+2Hz"), "कामधेनु शबला ने, राजा विश्वामित्र की पूरी सेना को छह रस का भोजन खिलाया।", "Kaamdhenu *Shabala* ne, Raja Vishvamitra ki poori sena ko *chhah ras* ka bhojan khilaaya.", pad=.1),
 L("tript", "N", (S, "+4%", "+0Hz"), "पहाड़ जैसे चावल के ढेर, गन्ना, मिठाई, दूध! सब तृप्त हो गए।", "*Pahaad* jaise chaawal ke dher, ganna, mithaai, doodh! Sab *tript* ho gaye.", pad=.1),
 L("maang", "RV", (M, "+4%", "-4Hz"), "भगवन, एक लाख गायें ले लीजिए, और शबला मुझे दे दीजिए! रत्न तो राजा का होता है।", "Bhagvan, ek *lakh gaayein* le lijiye, aur Shabala mujhe de dijiye! *Ratna* to raja ka hota hai.", pad=.1),
 L("inkaar", "VS", (M, "-4%", "-16Hz"), "राजन, एक करोड़ गायें, चाँदी के पहाड़ भी दो, तब भी शबला नहीं दूँगा!", "Rajan, ek *karod* gaayein, chaandi ke pahaad bhi do, tab bhi Shabala *nahi* doonga!", pad=.1),
 L("yagya", "VS", (M, "-8%", "-14Hz"), "देवता, पितर, मेरा यज्ञ, मेरी विद्या, सब शबला से ही चलते हैं।", "Devta, pitar, mera *yagya*, meri vidya, sab Shabala se hi chalte hain.", pad=.1),
 L("ichchha", "N", (S, "+6%", "-2Hz"), "पर मना सुनकर, राजा की इच्छा और भड़क उठी!", "Par mana sunkar, raja ki *ichchha* aur bhadak uthi!", pad=.1, pre=.3),
 L("lobh", "RV", (M, "+12%", "-2Hz"), "चौदह हज़ार हाथी, सोने के एक सौ आठ रथ, ग्यारह हज़ार घोड़े, करोड़ गायें! बस शबला दे दीजिए!", "Chaudah hazaar *haathi*, sone ke 108 rath, gyaarah hazaar ghode, karod gaayein! Bas *Shabala* de dijiye!", pad=.1),
 L("praan", "VS", (M, "-10%", "-14Hz"), "किसी भी हाल में नहीं, राजन! शबला मेरा रत्न है, मेरा धन है, मेरे प्राण हैं।", "Kisi bhi haal mein nahi, Rajan! Shabala mera *ratna* hai, mera dhan, mere *praan* hain.", pad=.15, pre=.4),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: क्या राजा विश्वामित्र शबला को ज़बरदस्ती ले जाएँगे?", "Agle bhaag mein: kya Raja Vishvamitra Shabala ko *zabardasti* le jaayenge?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, bhoj=1, tript=0, maang=1, inkaar=1, yagya=0, ichchha=2, lobh=2, praan=1, agle=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(104)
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
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); au.add(f, s + .5, au.bell(659, 3.0), .1)
        if n == "bhoj":
            for k in range(5): au.add(f, s + k * .25, au.bell(880 + 110 * k, 1.2), .05)
        if n == "inkaar": au.add(f, s + .1, boom(.8), .12)
        if n == "ichchha": au.add(f, s, boom(1.0), .16)
        if n == "lobh":
            for k in range(int(D * .55 / .5)): au.add(f, s + k * .5, thump(), .12)
        if n == "praan": au.add(f, s, boom(1.0), .14); au.add(f, s + D * .4, au.bell(784, 3.0), .1)
        if n == "agle": au.add(f, s + .2, boom(.9), .12)
if __name__ == "__main__": run("bhaag104", LINES, SH, ("RAMAYAN  |  BHAAG 104", "SHABALA KA MOL"), mus, fx)
