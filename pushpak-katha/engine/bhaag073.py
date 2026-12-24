"""Ramayan bhaag 73 (Baal kaand, sarg 22): told by Vasishtha, Dashrath gladly sends for Ram and Lakshman, smells their
heads and gives them into the sage's care. A fragrant breeze blows, the gods shower flowers, drums and conches sound.
Vishvamitra leads, Ram follows with his bow, then Lakshman. On the bank of the Sarayu the sage gently calls Ram: purify
yourself with water, I will teach you Bala and Atibala, the daughters of Brahma: no fatigue, no disease, mastery over
hunger and thirst. Ram pours the water over himself: "I am your servant, teach me." He shines like the autumn sun.
The brothers sleep on a bed of grass on the bank of the Sarayu.
Script: scripts/073.md. Dashrath, Vishvamitra, Vasishtha, Ram, Lakshman, Shiva from the cast (unchanged). 60 fps.
    python engine/bhaag073.py preview   -> out/preview_bhaag073.jpg
    python engine/bhaag073.py           -> out/sample_bhaag073.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars, tree, moon, live
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Dashrath", "Vasishtha", "Ram", "Lakshman", "Shiva"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["dashrath"]["weapon"] = None

# ---------------- places, painted once
def p_marg(c):
    """The royal road out of Ayodhya at morning: the city gate far behind, green fields, flowering trees, a red path."""
    r = random.Random(7311); wgrad(c, [(0, (90, 150, 230)), (.55, (190, 220, 245)), (1, (255, 236, 210))], -320, H + 320)
    cloudbank(c, r, 6, 250, 700, (255, 255, 255), .55, .7, 1.3)
    for x, h in ((80, 300), (170, 380), (260, 300)): c.drawRect(R(x - 40, 1120 - h, x + 40, 1120), fill((236, 196, 120))); c.drawCircle(x, 1120 - h, 42, fill((250, 210, 90)))
    c.drawRect(R(30, 980, 310, 1120), fill((220, 176, 100)))
    c.drawRect(R(-320, 1120, W + 320, H + 320), fill((110, 170, 80)))
    for x, h in ((520, 420), (760, 500), (1240, 620), (-160, 560)): tree(c, x, 1200, h, r, (70, 140, 70))
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(700, 1150), r.uniform(6, 12), fill((255, 150, 190), .7))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((200, 140, 100)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1310, 2200); c.drawLine(x, y, x + 34, y, line((170, 110, 76), 4))
def p_sarayu(c):
    """The bank of the Sarayu in the late afternoon: wide blue river, far shore with trees, sandy bank and reeds."""
    r = random.Random(7312); wgrad(c, [(0, (120, 170, 230)), (.5, (250, 210, 170)), (1, (255, 190, 140))], -320, H + 320)
    cloudbank(c, r, 5, 300, 650, (255, 240, 230), .5, .7, 1.3)
    for i in range(14): tree(c, -300 + i * 120, 1010, r.uniform(160, 260), r, (80, 130, 90))
    c.drawRect(R(-320, 1000, W + 320, 1240), fill((70, 140, 190)))
    for y in range(1016, 1236, 18): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((210, 240, 255), 3, .45))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((226, 196, 140)))
    for i in range(30): x = r.uniform(-300, 1380); c.drawLine(x, 1250, x + r.uniform(-14, 14), 1180, line((110, 140, 70), 5))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); c.drawCircle(x, y, r.uniform(3, 7), fill((190, 160, 110)))
def p_raat(c):
    """The Sarayu bank at night: dark blue sky, stars, the moon over the river, a bed of grass on the sand."""
    r = random.Random(7313); wgrad(c, [(0, (8, 12, 40)), (.6, (30, 44, 90)), (1, (50, 60, 100))], -320, H + 320); stars(c, r, 140, 950)
    moon(c, 820, 420, 90)
    for i in range(14): tree(c, -300 + i * 120, 1010, r.uniform(160, 260), r, (24, 40, 50))
    c.drawRect(R(-320, 1000, W + 320, 1240), fill((24, 44, 80)))
    for y in range(1016, 1236, 18): c.drawLine(760, y, 880, y, line((230, 236, 200), 4, .35))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((70, 66, 80)))
    c.drawRoundRect(R(60, 1380, 1020, 1480), 40, 40, fill((80, 120, 60)))
    for i in range(80): x = r.uniform(70, 1010); c.drawLine(x, 1470, x + r.uniform(-20, 20), 1380, line((120, 160, 80), 4))
def p_kaam(c):
    """Teaser: the holy hermitage at the meeting of Ganga and Sarayu at dusk: huts, a calm river, a flat rock."""
    r = random.Random(7314); wgrad(c, [(0, (60, 50, 120)), (.55, (230, 140, 120)), (1, (255, 200, 140))], -320, H + 320)
    c.drawRect(R(-320, 1050, W + 320, 1250), fill((110, 130, 180)))
    for y in range(1060, 1246, 20): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((255, 230, 210), 3, .4))
    for x in (-60, 1120): c.drawPath(poly([(x - 180, 1260), (x, 1020), (x + 180, 1260)]), fill((150, 100, 60))); c.drawRect(R(x - 140, 1180, x + 140, 1300), fill((170, 120, 70)))
    for x, h in ((140, 560), (960, 600)): tree(c, x, 1260, h, r, (60, 110, 70))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((150, 130, 90)))

# ---------------- things
G = GY + 40
def flash(c, t, at, a=.5, rgb=(255, 240, 210)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def drops(c, T, x0, x1, y0, y1, n, a, seed):
    """Drops of river water falling and shining around a person (never on the face)."""
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(x0, x1); q = (T * r.uniform(.6, 1.1) + r.random()) % 1
        c.drawOval(R(x - 5, y0 + (y1 - y0) * q - 9, x + 5, y0 + (y1 - y0) * q + 9), fill((200, 235, 255), a * (1 - q * .5)))
def stream(c, T, x0, y0, x1, y1, n, a):
    """A stream of golden sparks flowing through the air from the sage towards Ram (the vidya being given)."""
    for i in range(n):
        q = (T * .5 + i / n) % 1; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q - 60 * sin(pi * q) + 14 * sin(T * 4 + i)
        c.drawCircle(x, y, 9 * (1 - .5 * q) + 3, fill((255, 226, 120), a * (.4 + .6 * sin(pi * q))))
def wind(c, T, n, a, seed):
    """Fragrant breeze: soft white streaks drifting across."""
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(200, 1700); q = (T * r.uniform(.25, .4) + r.random()) % 1; x = -400 + 1900 * q
        c.drawLine(x, y, x + 220, y - 20, line((255, 255, 255), 5, a * sin(pi * q)))
def asleep(c, who, x, y, s, T):
    """A brother lying asleep on the grass bed, eyes closed, breathing slowly."""
    v = live(pose("down", x=x, rot=-90, h=58, a1u=10, a1f=10, a2u=0, a2f=5, f1x=20, f2x=0, f1y=0, f2y=-10), T, .25)
    body(c, dict(rig.CAST[who], lid=1), dict(v, h=70), y, s, 1, T, weapon=False, mood="n")

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram, big, facing us on the bank of the Sarayu; golden sparks of a hidden power rise around him."""
    sx, sy = punchcam(t, [(.4, .4)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 650)); bg(c, "sarayu", p_sarayu, 30 * u, -20 * u)
    glow(c, 540, y0 - 420, 420 + 40 * sin(T * 2.4), (255, 210, 110), .3 + .1 * ss(t / .8))
    front(c, "ram", 540 + 4 * sin(T * 1.1), y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .2) / .5)), mood="n", shadow=False)
    sparks(c, 540, y0 - 300, T, t, 16, ss(t / .5)); vig(c)
def s_vidai(c, t, D, tk, T):
    """Ayodhya court: Ram and Lakshman bow before Dashrath; he leans down to smell their heads."""
    u = ss(t / D); z = .98 + .06 * u; cam(c, z, 560, hy(z, G - 800, 640)); bg(c, "sabha", p_sabha, -30 * u, -10)
    lean = ss((t - D * .35) / .5) * (1 - ss((t - D * .8) / .3))
    stand(c, "dashrath", "stand", 220, T, 1.04, 1, G + 60, weapon=False, mood="happy", lean=4 + 16 * lean, head=6 + 20 * lean, a1u=40 + 30 * lean, a1f=80 + 30 * lean)
    stand(c, "ram", "kneel", 690, T, 1.0, -1, G + 60, weapon=False, mood="happy", head=20 + 4 * sin(T * 1.5), a1u=42, a1f=140, a2u=38, a2f=138, lean=14)
    stand(c, "lakshman", "kneel", 950, T + .5, .98, -1, G + 60, weapon=False, mood="happy", head=20 + 4 * sin(T * 1.4), a1u=42, a1f=140, a2u=38, a2f=138, lean=14)
    petals(c, T, 6, 7321); vig(c)
def s_phool(c, t, D, tk, T):
    """The brothers set out: a fragrant wind blows, the gods shower flowers; both look up, hands joined."""
    u = ss(t / D); z = 1.28 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "marg", p_marg, 40 * u, -20 * u)
    wind(c, T, 10, .5, 7331)
    front(c, "lakshman", 760, y0 + 10, .94, T + .4, sit=0, arms=("rest", "namaste", ss((t - .5) / .5)), mood="happy", shadow=False)
    front(c, "ram", 330, y0, .98, T, sit=0, arms=("rest", "namaste", ss((t - .2) / .5)), mood="happy", shadow=False)
    petals(c, T, 26 + int(14 * ss(t / 1.)), 7332); flash(c, t, .1, .25); vig(c)
def s_raah(c, t, D, tk, T):
    """The road: Vishvamitra leads, Ram follows with his bow, then Lakshman with his bow; the camera travels along."""
    u = ss(t / D); z = 1.06; y0 = G + 60; cam(c, z, 520 + 80 * u, hy(z, y0 - 860, 640)); bg(c, "marg", p_marg, -60 * u)
    walk(c, "lakshman", -360, 160, t, 0., D, .96, 1, y0 - 10, A=48, mood="n", weapon=True)
    walk(c, "ram", -80, 470, t, 0., D, 1.0, 1, y0 + 10, A=48, mood="happy", weapon=True)
    walk(c, "vishvamitra", 300, 860, t, 0., D, 1.0, 1, y0, A=46, mood="happy", weapon=True)
    petals(c, T, 8, 7341); vig(c)
def s_sarayu(c, t, D, tk, T):
    """At the Sarayu the sage stops, turns and calls Ram gently; Ram steps up to him."""
    u = ss(t / D); z = 1.08 + .08 * u; y0 = G + 60; cam(c, z, 560, hy(z, y0 - 860, 640)); bg(c, "sarayu", p_sarayu, 20 - 30 * u)
    walk(c, "lakshman", -200, 110, t, 0., D * .5, .96, 1, y0 - 10, A=48, mood="n", weapon=True)
    walk(c, "ram", -60, 290, t, 0., D * .55, 1.0, 1, y0 + 10, A=48, mood="happy", weapon=True, n="namaste")
    tr = ss((t - D * .3) / .3)
    if tr < 1:
        turn(c, 850, tr, lambda: front(c, "vishvamitra", 850, y0, 1.02, T, sit=0, arms="rest", mood="happy"),
             lambda: stand(c, "vishvamitra", "talk", 850, T, 1.02, -1, y0, weapon=True, mood="happy", a1u=40, a1f=100))
    else: stand(c, "vishvamitra", "talk", 850, T, 1.02, -1, y0, weapon=True, mood="happy", talk=.3 * abs(sin(T * 6)), a1u=40 + 10 * sin(T * 2), a1f=100)
    vig(c)
def s_jal(c, t, D, tk, T):
    """Vishvamitra, close, facing us, kind: 'Purify yourself with water; I will give you two shining vidyas of Brahma.'"""
    u = ss(t / D); z = 1.46 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "sarayu", p_sarayu, -20 * u, 10)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .55 else ("talk", "abhay", ss((t - D * .55) / .3))
    glow(c, 540, y0 - 460, 400, (255, 230, 170), .22 * ss((t - D * .55) / .4))
    front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=arms, talk=tk.get("VM", 0), mood="happy", shadow=False)
    vig(c)
def s_sevak(c, t, D, tk, T):
    """Ram has poured the river water over himself; drops shine around him; hands joined: 'I am your servant, teach me.'"""
    u = ss(t / D); z = 1.44 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "sarayu", p_sarayu, 20 * u, 0)
    flash(c, t, .05, .3, (220, 240, 255))
    drops(c, T, 220, 860, 300, 1500, 40, .8 * (1 - ss((t - 1.4) / 1.)), 7361)
    front(c, "ram", 540 + 3 * sin(T * .9), y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), talk=tk.get("RM", 0), mood="happy", shadow=False)
    drops(c, T, 160, 920, 300, 1500, 14, .6 * (1 - ss((t - 1.4) / 1.)), 7362); vig(c)
def s_bala(c, t, D, tk, T):
    """The answer: Bala and Atibala. The sage raises his hand; a golden stream flows through the air to the kneeling Ram."""
    u = ss(t / D); z = 1.14 + .08 * u; y0 = G + 50; cam(c, z, 540, hy(z, y0 - 860, 640)); bg(c, "sarayu", p_sarayu, -30 * u)
    a = ss((t - .3) / .6)
    stand(c, "vishvamitra", "stand", 830, T, 1.04, -1, y0, weapon=False, mood="happy", a1u=40 + 110 * a, a1f=70 + 80 * a, head=-6 + 3 * sin(T * 1.3))
    stand(c, "ram", "kneel", 280, T, 1.02, 1, y0 + 10, weapon=False, mood="happy", head=16 + 4 * sin(T * 1.6), a1u=42, a1f=140, a2u=38, a2f=138, lean=12)
    stream(c, T, 720, y0 - 760, 380, y0 - 520, 22, a)
    glow(c, 280, y0 - 260, 300 + 30 * sin(T * 3), (255, 210, 110), .3 * ss((t - D * .5) / .6)); vig(c)
def s_chamak(c, t, D, tk, T):
    """Ram shines like the autumn sun (rays behind him); cut: night on the Sarayu, both brothers asleep on the grass."""
    cut = D * .48
    if t < cut:
        u = ss(t / cut); z = 1.36 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "sarayu", p_sarayu, 10 * u)
        a = ss(t / .5)
        for i in range(14):
            q = T * .2 + i * pi / 7; c.drawLine(540, y0 - 480, 540 + cos(q) * 1400, y0 - 480 + sin(q) * 1400, line((255, 230, 150), 40, .12 * a))
        front(c, "ram", 540, y0, 1.04, T, sit=0, arms=("namaste", "abhay", ss((t - .4) / .5)), mood="happy", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.0 + .06 * u; cam(c, z, 540, 1180); bg(c, "raat", p_raat, -20 * u)
        flash(c, q, .03, .25, (40, 60, 120))
        asleep(c, "ram", 290, 1420, .58, T); asleep(c, "lakshman", 790, 1450, .58, T + .7)
        for i in range(12): c.drawCircle(540 + 500 * sin(T * .3 + i), 900 + 300 * sin(T * .5 + i * 2), 4, fill((220, 255, 160), .5 + .4 * sin(T * 3 + i)))
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 23): the hermitage at the meeting of Ganga and Sarayu; Shiva, the lord of the place, in meditation."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.04; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 860, 640)); bg(c, "kaam", p_kaam, -40 * u)
        walk(c, "vishvamitra", 760, 300, t, 0., cut, .96, -1, y0 - 20, A=44, mood="happy", weapon=True)
        walk(c, "ram", 1060, 600, t, 0., cut, .98, -1, y0, A=48, mood="happy", weapon=True)
        walk(c, "lakshman", 1340, 880, t, 0., cut, .96, -1, y0 + 10, A=48, mood="n", weapon=True)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.16 + .1 * u; y0 = 1400; cam(c, z, 540, hy(z, y0 - 760, 640)); bg(c, "kaam", p_kaam, 20 * u)
        flash(c, q, .03, .3)
        glow(c, 540, y0 - 420, 460 + 30 * sin(T * 1.5), (255, 200, 140), .3)
        c.drawRoundRect(R(330, y0 - 150, 750, y0), 50, 50, fill((120, 110, 110)))
        front(c, "shiva", 540, y0, 1.02, T, sit=1, arms="knees", mood="n", shadow=False)
    petals(c, T, 8, 7391); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "क्या आप जानते हैं, राम को कौन सी विद्या मिली, जो भूख-प्यास जीत ले?", "Kya aap jaante hain, Ram ko kaun si *vidya* mili, jo *bhookh-pyaas* jeet le?", pad=.12),
 L("vidai", "N", (S, "-4%", "+0Hz"), "राजा दशरथ ने राम और लक्ष्मण का सिर सूँघकर, उन्हें विश्वामित्र को सौंप दिया।", "Raja Dashrath ne Ram aur Lakshman ka sir soonghkar, unhe *Vishwamitra* ko *saunp* diya.", pad=.12),
 L("phool", "N", (S, "+8%", "+4Hz"), "तभी सुगंधित हवा चली, देवताओं ने फूल बरसाए, और शंख-नगाड़े बज उठे!", "Tabhi sugandhit hawa chali, *devtaon* ne *phool* barsaaye, aur shankh-nagaade baj uthe!", pad=.12),
 L("raah", "N", (S, "+4%", "+0Hz"), "आगे विश्वामित्र, पीछे धनुष लिए राम, और उनके पीछे लक्ष्मण चल पड़े।", "Aage *Vishwamitra*, peeche *dhanush* liye Ram, aur unke peeche Lakshman chal pade.", pad=.12),
 L("sarayu", "N", (S, "+0%", "+0Hz"), "सरयू नदी के किनारे पहुँचकर, ऋषि ने राम को प्यार से बुलाया।", "*Sarayu* nadi ke kinare pahunchkar, rishi ne Ram ko *pyaar* se bulaya.", pad=.12),
 L("jal", "VM", VM, "वत्स, जल से शुद्ध हो जाओ। मैं तुम्हें ब्रह्मा की दो विद्याएँ दूँगा।", "Vatsa, *jal* se shuddh ho jao. Main tumhe *Brahma* ki do vidyaayein doonga.", pad=.15),
 L("sevak", "RM", RM, "हे महर्षि, मैं आपका सेवक हूँ। मुझे ये विद्याएँ सिखाइए।", "He maharishi, main aapka *sevak* hoon. Mujhe ye vidyaayein *sikhaiye*.", pad=.15),
 L("bala", "N", (S, "-8%", "+0Hz"), "वो थीं बला और अतिबला! न थकान, न रोग, और भूख-प्यास भी वश में!", "Woh thi *Bala aur Atibala*! Na thakaan, na rog, aur *bhookh-pyaas* bhi vash mein!", pad=.2, pre=.45),
 L("chamak", "N", (S, "-6%", "+2Hz"), "विद्या पाकर राम शरद के सूरज जैसे चमक उठे, और रात घास पर सोकर बीती।", "Vidya paakar Ram *sharad ke suraj* jaise chamak uthe, aur raat *ghaas* par sokar beeti.", pad=.25),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: वो आश्रम, जहाँ शिव ने कामदेव को भस्म किया था!", "Agle bhaag mein: woh *ashram*, jahan Shiv ne *Kaamdev* ko bhasm kiya tha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vidai=0, phool=2, raah=1, sarayu=1, jal=1, sevak=1, bala=2, chamak=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .12), (82.4, .09), (110, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 370, 440]; r = random.Random(73)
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
        if n == "hook": au.add(f, s + .4, boom(1.0), .22); au.add(f, s + .3, au.bell(440, 2.4), .16)
        if n == "vidai": au.add(f, s + D * .45, au.bell(330, 2.6), .14)
        if n == "phool": wh(s + .1, .3, 1.2); au.add(f, s + D * .6, boom(.8), .3); au.add(f, s + D * .62, au.bell(392, 2.4), .16)
        if n == "raah": au.add(f, s + .2, au.bell(294, 2.0), .1)
        if n == "sarayu": wh(s + .3, .15, 1.0)
        if n == "jal": au.add(f, s + D * .55, au.bell(523, 2.4), .12)
        if n == "sevak": wh(s, .25, .6)
        if n == "bala": wh(s + .3, .25, .9); au.add(f, s + .2, boom(1.0), .3); au.add(f, s + .4, au.bell(660, 3.0), .16)
        if n == "chamak": au.add(f, s + .2, au.bell(523, 2.6), .14)
        if n == "end": au.add(f, s + D * .4, boom(1.0), .28); au.add(f, s + D * .42, au.bell(330, 3.0), .16)
if __name__ == "__main__": run("bhaag073", LINES, SH, ("RAMAYAN  |  BHAAG 73", "RAM KO MILI VIDYA"), mus, fx)
