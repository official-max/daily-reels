"""Ramayan bhaag 71 (Baal kaand, sarg 20): Dashrath wakes and pleads: lotus-eyed Ram is only fifteen, untried in
war; he himself will lead his great army with bow in hand to his last breath; he is nine thousand years old, got his
sons with great difficulty and cannot live a moment without Ram. He asks who these rakshasas are and who backs them.
Vishvamitra: Ravan of Pulastya's line, made mighty by Brahma's boon, oppresses the three worlds; at his bidding Marich
and Subahu break the sacrifices. Dashrath: neither gods nor danavas can kill Ravan, how can a man? I will not give
my son. At these words the sage's anger blazes, like a flame when an oblation is poured into it.
Script: scripts/071.md. Dashrath, Vishvamitra, Ram, Ravan, Marich, Subahu from the cast (unchanged). 60 fps.
    python engine/bhaag071.py preview   -> out/preview_bhaag071.jpg
    python engine/bhaag071.py           -> out/sample_bhaag071.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha, bolt
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import fire, sparks
from bhaag056 import bowman, flag, tower
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Dashrath", "Ram", "Ravan", "Marich", "Subahu"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["dashrath"]["weapon"] = None
rig.CAST["ram"]["weapon"] = None
rig.CAST["dashrathd"] = fa.make(dict(BY["Dashrath"], weapon="bow"))      # same design, bow in hand (army shot)
for i, (seed, wpn, cl) in enumerate(((7101, "bow", (230, 170, 50)), (7102, "khadga", (200, 60, 50)), (7103, "bow", (60, 120, 200)))):
    sp = fa.auto("sainik", seed, CASTF, f"Ayodhya sainik {i}"); sp.update(weapon=wpn, cloth=cl, crown="helmet"); rig.CAST[f"sainik{i}"] = fa.make(sp)

# ---------------- places, painted once
def p_sena(c):
    """Ayodhya's army ground in the morning: blue-gold sky, the golden city walls and towers far behind, dusty field."""
    r = random.Random(7111); wgrad(c, [(0, (90, 150, 220)), (.5, (250, 210, 160)), (1, (255, 230, 190))], -320, H + 320)
    cloudbank(c, r, 6, 250, 600, (255, 245, 235), .5, .7, 1.4)
    c.drawRect(R(-320, 1000, W + 320, 1150), fill((210, 160, 100)))
    for x in range(-300, 1400, 60): c.drawRect(R(x, 980, x + 34, 1010), fill((210, 160, 100)))
    for x, h in ((-60, 260), (250, 330), (560, 400), (870, 320), (1160, 280)): tower(c, x, 1150, h, 60, (230, 190, 130))
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((196, 160, 110)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1170, 2200); c.drawLine(x, y, x + 30, y, line((170, 130, 90), 4))
def p_lanka71(c):
    """Lanka at night as told by the sage: blood-red horizon, black-violet sky, dark golden-tipped towers, stone floor."""
    r = random.Random(7112); wgrad(c, [(0, (12, 6, 24)), (.45, (60, 16, 50)), (.7, (190, 60, 40)), (1, (40, 12, 24))], -320, H + 320); stars(c, r, 50, 700)
    for x, h in ((-100, 700), (90, 480), (280, 820), (800, 860), (990, 520), (1180, 720)):
        c.drawPath(poly([(x - 80, 1300), (x - 80, 1300 - h), (x - 40, 1300 - h - 90), (x, 1300 - h - 220), (x + 40, 1300 - h - 90), (x + 80, 1300 - h), (x + 80, 1300)]), fill((36, 10, 28)))
        c.drawCircle(x, 1300 - h - 220, 12, fill((250, 190, 60)))
        for k in range(4): c.drawRect(R(x - 18, 1300 - h + 50 + k * 120, x + 18, 1300 - h + 96 + k * 120), fill((255, 150, 50), .75))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((50, 20, 30)))
    for y in (1380, 1500, 1660, 1860): c.drawLine(-320, y, W + 320, y, line((80, 34, 40), 4, .7))
def p_vedi(c):
    """Dark warm backdrop for the close view of the sacrificial fire."""
    r = random.Random(7113); wgrad(c, [(0, (24, 8, 10)), (.6, (90, 30, 20)), (1, (40, 14, 12))], -320, H + 320)
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(200, 1400); c.drawCircle(x, y, r.uniform(3, 7), fill((255, 160, 60), .3))
    c.drawRect(R(-320, 1500, W + 320, H + 320), fill((60, 26, 20)))

# ---------------- things
G = GY + 40
def flash(c, t, at, a=.5, rgb=(255, 230, 255)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def altar(c, x, y, k, T, flare=0.):
    """The yagya altar (three brick steps) with its fire; flare 0..1 makes the flames leap high."""
    for i in range(3): w = (170 - i * 30) * k; c.drawRect(R(x - w, y - (i + 1) * 40 * k, x + w, y - i * 40 * k), fill((190, 110, 70)))
    fire(c, x, y - 120 * k, T, k * (.7 + 1.3 * flare), 1.)
def ghee(c, x, y, T, pour):
    """A long wooden ladle tipping over the fire; a golden stream of ghee falls from it."""
    a = -.2 - .9 * pour; L = 360
    hx, hy_ = x - L * cos(a), y - L * sin(a) * .2 - 40
    c.drawLine(hx - 300, hy_ - 120, hx, hy_, line((140, 90, 50), 16))
    shape(c, oval(hx + 10, hy_ + 10, 50, 30), (220, 160, 60), 5)
    if pour > .4:
        for i in range(10):
            q = (T * 3 + i / 10) % 1; c.drawCircle(hx + 40 + 30 * q, hy_ + 30 + 300 * q * q, 9 * (1 - q * .4), fill((255, 210, 80), .95 * (1 - q * .5)))
def troop(c, T, t, y, s):
    """A row of Ayodhya soldiers behind the king; two march in from the right."""
    for i, x in enumerate((880, 980, 1080, 1180)):
        stand(c, f"sainik{i % 3}", "guard", x, T + i * .7, s, -1, y, weapon=True, mood="n", head=3 * sin(T * 1.5 + i))
    for i in range(2):
        walk(c, f"sainik{(i + 1) % 3}", 1450 + i * 140, 1240 + i * 100, t, .2 + i * .3, 2.2 + i * .3, s, -1, y + 40, A=50, weapon=True, mood="n")

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the great sage Vishvamitra, big and stern in Dashrath's court, a warm angry light behind him."""
    sx, sy = punchcam(t, [(.6, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "sabha", p_sabha, 30 * u, -20 * u)
    c.drawPaint(fill((60, 10, 10), .18 + .08 * sin(T * 3)))
    glow(c, 540, y0 - 520, 380 + 40 * sin(T * 2.4), (255, 120, 50), .38)
    front(c, "vishvamitra", 540 + 8 * sin(T * .9), y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="angry", shadow=False)
    petals(c, T, 8, 7121); vig(c)
def s_hosh(c, t, D, tk, T):
    """Dashrath, just come to his senses, close, facing us (the sage's view): 'Ram is only fifteen!'"""
    u = ss(t / D); z = 1.45 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 880, 600)); bg(c, "sabha", p_sabha, -30 * u, 10)
    c.drawPaint(fill((30, 10, 30), .2 * (1 - ss(t / .6))))
    arms = ("rest", "talk", ss((t - .3) / .4)) if t < D * .6 else ("talk", "namaste", ss((t - D * .6) / .4))
    front(c, "dashrath", 540 + 6 * sin(T * .7), y0, 1.02, T, sit=0, arms=arms, talk=tk.get("DA", 0), mood="sad", shadow=False)
    petals(c, T, 5, 7122); vig(c)
def s_sena(c, t, D, tk, T):
    """Army ground: Dashrath, big, draws his bow; behind him his soldiers stand ready, two more march in, flags fly."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 640, hy(z, G - 980, 460)); bg(c, "sena", p_sena, -30 * u)
    for x in (860, 1040, 1220): flag(c, x, G - 320, T + x, .7)
    troop(c, T, t, G - 300, .5)
    pull = ss((t - .4) / 1.0) * (1 - .25 * ss((t - D * .8) / .4))
    bowman(c, "dashrathd", 500, G + 60, 1.12, T, pull, 1, mood="angry", up=.25, talk=tk.get("DA", 0))
    vig(c)
def s_umar(c, t, D, tk, T):
    """Dashrath, hands folded, head bowed, pleads before Vishvamitra; the sage stands stern and listens."""
    u = ss(t / D); z = 1.04 + .06 * u; cam(c, z, 560, hy(z, G - 780, 600)); bg(c, "sabha", p_sabha, -20 + 30 * u, -20)
    c.drawPaint(fill((30, 10, 30), .15))
    bow = 10 + 8 * ss((t - D * .5) / .6)
    stand(c, "dashrath", "namaste", 270, T, 1.04, 1, G + 60, weapon=False, mood="sad", talk=tk.get("DA", 0), head=bow, lean=10 + bow * .4)
    stand(c, "vishvamitra", "stand", 850, T, 1.06, -1, G + 60, weapon=False, mood="n", head=-4 + 5 * sin(T * 1.1), a1u=30, a1f=60)
    petals(c, T, 5, 7123); vig(c)
def s_ravan(c, t, D, tk, T):
    """Lanka by night: Ravan, big, facing us, angry; lightning behind; at the end Marich and Subahu step up on both sides."""
    two = ss((t - D * .5) / .6); u = ss(t / D); z = 1.24 + .06 * u - .24 * two; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 900, 560)); bg(c, "lanka71", p_lanka71, 30 * u, -20 * u)
    for at, seed in ((.5, 7131), (D * .45, 7132)):
        q = t - at
        if 0 <= q < .35: bolt(c, q, seed, 200 + seed % 5 * 160, 100, 800, 1 - q / .35); flash(c, q, .02, .25)
    two = ss((t - D * .5) / .6)
    if two > 0:
        for who, x, ph in (("marich", 120, 0.), ("subahu", 960, 1.)):
            front(c, who, x, y0 + 40 + 80 * (1 - two), .64, T + ph, sit=0, arms=("rest", "talk", .5 + .3 * sin(T * 3 + ph)), mood="angry", shadow=False)
    front(c, "ravan", 540, y0 - 40 * two, .86 - .16 * two, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .5)), mood="angry", shadow=False)
    vig(c)
def s_dar(c, t, D, tk, T):
    """Dashrath, very close, trembling with fear of Ravan; at the end he raises his hand: 'I will not give my son!'"""
    no = D * .62; k = ss((t - no) / .3)
    if t > no: sx, sy = punchcam(t - no, [(.05, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.55 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 880, 600)); bg(c, "sabha", p_sabha, 20 - 30 * u, 10)
    c.drawPaint(fill((20, 6, 26), .25))
    shk = 5 * sin(T * 34) * (1 - k)
    arms = ("rest", "namaste", ss(t / .5)) if t < no else ("namaste", "abhay", k)
    front(c, "dashrath", 540 + shk, y0, 1.04, T, sit=0, arms=arms, talk=tk.get("DA", 0), mood="sad" if t < no else "angry", shadow=False)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """The answer: ghee poured on the sacrificial fire makes it leap; cut to Vishvamitra, close, blazing with anger."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.3 + .1 * u; cam(c, z, 540, hy(z, G - 700, 700)); bg(c, "vedi", p_vedi, 20 * u)
        pour = ss((t - .2) / .5); fl = ss((t - .6) / .4)
        altar(c, 540, G + 40, 1.3, T, fl)
        ghee(c, 560, G - 420, T, pour); sparks(c, 540, G - 260, T, t, 18, fl)
    else:
        q = t - cut; sx, sy = punchcam(q, [(.05, .7)], amp=14); c.translate(sx, sy)
        u = ss(q / (D - cut)); z = 1.5 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "vedi", p_vedi, -20 * u)
        glow(c, 540, y0 - 520, 420 + 40 * sin(T * 3), (255, 110, 40), .45)
        for x in (250, 830): fire(c, x, y0 - 60, T + x, 1.3, 1.)
        front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss(q / .3)), mood="angry", shadow=False)
        flash(c, q, .05, .4, (255, 200, 120))
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 21): bright court; Ram, big, facing us, folds his hands; Vishvamitra beside him raises a blessing hand."""
    u = ss(t / D); z = 1.1 + .05 * u; y0 = G + 40; cam(c, z, 560, hy(z, y0 - 900, 560)); bg(c, "sabha", p_sabha, 20 - 40 * u)
    stand(c, "vishvamitra", "stand", 860, T, .98, -1, y0 + 20, weapon=False, mood="happy", a1u=60 * ss((t - .8) / .5), a1f=60 + 60 * ss((t - .8) / .5), head=-4)
    front(c, "ram", 330, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), mood="happy", shadow=False)
    petals(c, T, 14, 7125); vig(c)

N = (S, "+2%", "+0Hz"); DA = (M, "-6%", "-10Hz"); VM = (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "राजा दशरथ की किस बात पर विश्वामित्र क्रोध से जल उठे?", "Raja Dashrath ki kis *baat* par Vishwamitra *krodh* se jal uthe?", pad=.12),
 L("hosh", "DA", (M, "-2%", "-10Hz"), "मेरा कमल-नयन राम अभी सिर्फ पंद्रह बरस का है! वो राक्षसों से कैसे लड़ेगा?", "Mera kamal-nayan *Ram* abhi sirf *pandrah* baras ka hai! Woh rakshason se kaise ladega?", pad=.12),
 L("sena", "DA", (M, "+10%", "-12Hz"), "मेरी विशाल सेना है! मैं खुद धनुष लेकर लड़ूँगा, आखिरी साँस तक!", "Meri *vishaal sena* hai! Main khud *dhanush* lekar ladoonga, aakhri saans tak!", pad=.12),
 L("umar", "DA", (M, "-10%", "-10Hz"), "मैं नौ हज़ार वर्ष का हूँ। राम के बिना मैं एक पल भी नहीं जी सकता!", "Main *nau hazaar* varsh ka hoon. *Ram* ke bina main ek pal bhi nahi jee sakta!", pad=.12),
 L("ravan", "VM", (M, "+4%", "-20Hz"), "राजन, उन राक्षसों के पीछे पुलस्त्य कुल का रावण है! ब्रह्मा के वरदान से वो तीनों लोकों को सता रहा है।", "Rajan, un rakshason ke peeche Pulastya kul ka *Ravan* hai! Brahma ke *vardaan* se woh teenon lokon ko sata raha hai.", pad=.15, pre=.4),
 L("dar", "DA", (M, "-4%", "-12Hz"), "जिसे देवता, दानव, गंधर्व भी नहीं मार सकते, उसे मनुष्य कैसे हराएगा? मैं अपना बेटा नहीं दूँगा!", "Jise devta, daanav, gandharv bhi nahi maar sakte, use *manushya* kaise harayega? Main apna *beta* nahi doonga!", pad=.15),
 L("krodh", "N", (S, "+6%", "-4Hz"), "ये इनकार सुनते ही विश्वामित्र क्रोध से ऐसे भड़के, जैसे यज्ञ की आग में घी पड़ गया हो!", "Ye *inkaar* sunte hi Vishwamitra *krodh* se aise bhadke, jaise yagya ki aag mein *ghee* pad gaya ho!", pad=.3, pre=.4),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: क्या राम ऋषि के साथ राक्षसों से लड़ने जाएँगे?", "Agle bhaag mein: kya *Ram* rishi ke saath rakshason se *ladne* jaayenge?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, hosh=0, sena=3, umar=0, ravan=3, dar=2, krodh=3, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .14), (73.4, .1), (110, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 262, 294, 330, 392, 440]; r = random.Random(71)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .6 if k % 8 == 0 else .45)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .2)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .6, boom(1.0), .25); au.add(f, s + .3, au.bell(440, 2.4), .14)
        if n == "hosh": au.add(f, s + .2, au.bell(330, 2.4), .12)
        if n == "sena": au.add(f, s + .3, boom(.8), .25); au.add(f, s + .4, thump(90, .3, 20), .4)
        if n == "umar": au.add(f, s + .3, au.bell(294, 3.0), .12)
        if n == "ravan": au.add(f, s + .5, boom(1.2), .4); au.add(f, s + D * .45, boom(1.0), .3)
        if n == "dar": au.add(f, s + D * .62, boom(.9), .35)
        if n == "krodh": wh(s + .3, .3, .8); au.add(f, s + D * .4, boom(1.2), .45); au.add(f, s + D * .4, au.bell(392, 2.6), .16)
        if n == "end": au.add(f, s + .3, au.bell(523, 3.0), .18)
if __name__ == "__main__": run("bhaag071", LINES, SH, ("RAMAYAN  |  BHAAG 71", "DASHRATH KA SANKOCH"), mus, fx)
