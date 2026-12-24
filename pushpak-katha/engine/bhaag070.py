"""Ramayan bhaag 70 (Baal kaand, sarg 19): in Dashrath's court the great sage Vishvamitra asks the king to make his
promise true. Whenever his sacrifice nears its end, two rakshasas skilled in maaya, Marich and Subahu, defile the
altar; during a sacrifice he may not show wrath, so he cannot curse them. He asks for Ram: under his protection Ram
will destroy them and become famous in the three worlds; a father's love should not hold him back; ask Vasishtha and
the counsellors; give Ram for ten days. Hearing this the king trembles and falls senseless from his seat.
Script: scripts/070.md. Vishvamitra, Dashrath, Ram, Marich from the cast (unchanged); Subahu is a new design in
cast/ramayan.json. 60 fps.
    python engine/bhaag070.py preview   -> out/preview_bhaag070.jpg
    python engine/bhaag070.py           -> out/sample_bhaag070.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front, turn
from bhaag001 import petals, throne, seated, sit_ground, p_sabha, lamp
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag038 import smoke_ring
from bhaag049 import fire, sparks
from bhaag056 import bowman, baan, birds
from bhaag067 import held
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Dashrath", "Ram", "Marich", "Subahu"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["dashrath"]["weapon"] = None

# ---------------- places, painted once
def p_ashram(c):
    """Vishvamitra's hermitage at dusk: violet sky, dark trees, a thatched hut, a swept clearing with a brick altar."""
    r = random.Random(7011); wgrad(c, [(0, (40, 30, 80)), (.45, (150, 80, 120)), (.75, (240, 150, 100)), (1, (250, 200, 140))], -320, H + 320)
    cloudbank(c, r, 6, 300, 700, (230, 160, 170), .35, .7, 1.5)
    for x, h in ((-160, 1100), (100, 860), (980, 900), (1240, 1100)): tree(c, x, 1330, h, r, (40, 70, 60), (60, 40, 40))
    c.drawPath(poly([(640, 1250), (640, 1060), (980, 1060), (980, 1250)]), fill((150, 100, 70)))
    c.drawPath(poly([(600, 1080), (810, 900), (1020, 1080)]), fill((190, 150, 80)))
    for i in range(9): c.drawLine(620 + i * 46, 1076, 810, 910, line((150, 110, 60), 3))
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((140, 100, 70)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); c.drawLine(x, y, x + 34, y, line((120, 84, 60), 4))
def p_aakaash(c):
    """The sky over the hermitage gone dark: smoky purple-red clouds, the tree line black below."""
    r = random.Random(7012); wgrad(c, [(0, (14, 6, 20)), (.5, (70, 20, 40)), (.8, (160, 50, 40)), (1, (60, 20, 30))], -320, H + 320)
    for i in range(22):
        x, y, k = r.uniform(-250, W + 250), r.uniform(-100, 1500), r.uniform(.8, 1.7)
        for q in range(-2, 3): c.drawCircle(x + q * 80 * k, y - (2 - abs(q)) * 28 * k, 110 * k, fill(mix((40, 16, 40), (110, 40, 60), r.random()), .7))
    for x, h in ((-160, 700), (120, 560), (420, 640), (760, 600), (1100, 720), (1300, 560)): tree(c, x, 1900, h, r, (16, 10, 20), (16, 10, 20))
    c.drawRect(R(-320, 1880, W + 320, H + 320), fill((16, 10, 20)))
def p_bhor(c):
    """The same hermitage at dawn, clean and bright: gold sky, green trees, the altar standing pure."""
    r = random.Random(7013); wgrad(c, [(0, (110, 170, 230)), (.5, (255, 210, 150)), (1, (255, 236, 200))], -320, H + 320)
    glow(c, 860, 760, 360, (255, 250, 210), .7)
    for x, h in ((-160, 1100), (100, 860), (1000, 900), (1260, 1100)): tree(c, x, 1330, h, r, (60, 130, 70), (90, 60, 40))
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((200, 160, 110)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); c.drawLine(x, y, x + 34, y, line((180, 140, 90), 4))

# ---------------- things
G = GY + 40
def altar(c, x, y, k, T, lit=1., smoke=0.):
    """The yagya altar (brick, three steps) with its fire; lit 0..1, smoke 0..1 turns it grey and dark."""
    for i in range(3): w = (170 - i * 30) * k; c.drawRect(R(x - w, y - (i + 1) * 40 * k, x + w, y - i * 40 * k), fill(mix((190, 110, 70), (90, 70, 70), smoke * .6)))
    if lit > 0: fire(c, x, y - 120 * k, T, k * (.4 + .6 * lit), lit)
    if lit > .3: glow(c, x, y - 240 * k, 300 * k * lit, (255, 150, 60), .35 * lit)
    for i in range(int(10 * smoke)):
        u = (T * .4 + i / 10) % 1; c.drawCircle(x + 40 * sin(T + i * 2) + 80 * u * (1 if i % 2 else -1), y - 160 * k - 700 * u * k, (40 + 120 * u) * k, fill((50, 46, 56), .55 * smoke * (1 - u)))
def soar(c, who, x, y, s, T, mood="angry", ph=0.):
    """A rakshas high in the sky, facing us, hanging in a dark smoke cloud (the cloud is under the legs, not on the face)."""
    b = 18 * sin(T * 2.2 + ph)
    for q in range(-3, 4): c.drawCircle(x + q * 70 * s, y - 80 * s + b - (3 - abs(q)) * 14 * s, 110 * s, fill((30, 16, 36), .85))
    front(c, who, x, y + b, s, T + ph, sit=0, arms=("rest", "talk", .6 + .4 * sin(T * 3 + ph)), talk=.3 * abs(sin(T * 7 + ph)), mood=mood, shadow=False)
    for q in range(-3, 4): c.drawCircle(x + q * 64 * s, y - 40 * s + b - (3 - abs(q)) * 10 * s, 90 * s, fill((24, 12, 30), .9))
def flash(c, t, at, a=.6, rgb=(255, 240, 220)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def shake(t, k): return (14 * k * sin(t * 47), 6 * k * sin(t * 31 + 1))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the great sage Vishvamitra, big and stern in Dashrath's court, raises his hand (face under the hook text)."""
    u = ss(t / D); z = 1.4 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "sabha", p_sabha, 30 * u, -20 * u)
    glow(c, 540, y0 - 520, 360 + 30 * sin(T * 2), (255, 200, 120), .3)
    front(c, "vishvamitra", 540 + 8 * sin(T * .9), y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="angry", shadow=False)
    petals(c, T, 8, 7021); vig(c)
def s_vachan(c, t, D, tk, T):
    """Court: Dashrath on his throne facing us, hands folded; Vishvamitra in front (side view) speaks to him."""
    u = ss(t / D); z = 1.06 + .05 * u; cam(c, z, 470, hy(z, G - 760, 620)); bg(c, "sabha", p_sabha, -30 * u)
    nod = ss((t - D * .6) / .4)
    seated(c, "dashrath", T, x=540, s=.94, arms="namaste" if t < D * .55 else "abhay", mood="happy")
    stand(c, "vishvamitra", "talk", 110, T, 1.0, 1, G + 60, weapon=False, mood="n", talk=tk.get("VM", 0), a1u=40, a1f=90, head=-4)
    petals(c, T, 10, 7022); vig(c)
def s_yagya(c, t, D, tk, T):
    """The hermitage: Vishvamitra at the altar offers into the fire; at the end dark shapes sweep the sky and it dims."""
    u = ss(t / D); z = 1.28 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "ashram", p_ashram, -30 * u)
    cm = ss((t - D * .6) / .6)
    c.drawPaint(fill((10, 4, 20), .45 * cm))
    for i, ph in enumerate((0., .5)):                    # two dark winged shadows crossing the sky
        q = ss((t - D * .55 - ph * .4) / 1.2); x = -300 + 1700 * q if i == 0 else 1380 - 1700 * q
        if 0 < q < 1: c.drawPath(smooth([(x - 160, 380 + i * 120), (x - 60, 330 + i * 120 + 30 * sin(T * 9)), (x, 360 + i * 120), (x + 60, 330 + i * 120 + 30 * sin(T * 9)), (x + 160, 380 + i * 120), (x, 420 + i * 120)]), fill((14, 6, 20), .9))
    front(c, "vishvamitra", 330, y0, 1.0, T, sit=0, arms=("namaste", "abhay", ss((t - .4) / .5)) if cm < .5 else ("abhay", "rest", ss((cm - .5) * 2)), talk=tk.get("VM", 0), mood="n" if cm < .5 else "sad", shadow=False)
    altar(c, 800, y0 + 30, 1.0, T, 1 - .7 * cm, cm)
    sparks(c, 800, y0 - 200, T, t, 14, 1 - cm); vig(c)
def s_rakshas(c, t, D, tk, T):
    """Marich and Subahu, big, laughing in the dark sky over the hermitage; the altar below is smothered in smoke."""
    sx, sy = punchcam(t, [(.3, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .1 * u; cam(c, z, 540, hy(z, 1380 - 900, 520)); bg(c, "aakaash", p_aakaash, 40 * u)
    a = ss(t / .5)
    soar(c, "subahu", 790, 1380 + 300 * (1 - a), 1.0, T, ph=1.)
    soar(c, "marich", 300, 1420 + 300 * (1 - a), .96, T)
    altar(c, 540, 2000, .8, T, .1, 1.); vig(c)
def s_shraap(c, t, D, tk, T):
    """Vishvamitra, close, sad: in a sacrifice anger is not allowed, so he cannot curse. Smoke drifts round him."""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "ashram", p_ashram, 20 - 30 * u)
    c.drawPaint(fill((10, 4, 20), .35)); smoke_ring(c, T, 540, y0 - 560, 380, .5, rgb=(40, 34, 50))
    front(c, "vishvamitra", 540, y0, 1.02, T, sit=0, arms=("rest", "namaste", ss((t - D * .45) / .5)), talk=tk.get("VM", 0), mood="sad", shadow=False)
    vig(c)
def s_pyaara(c, t, D, tk, T):
    """Dashrath, close on his throne, waiting; the camera pushes in slowly, a lamp flickers."""
    u = ss(t / D); z = 1.36 + .2 * u; cam(c, z, 540, hy(z, sit_ground(.94) - 640, 640)); bg(c, "sabha", p_sabha, 0, -30 * u)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees" if t < D * .5 else ("knees", "namaste", ss((t - D * .5) / .5)), mood="n" if t < D * .6 else "sad")
    petals(c, T, 6, 7023); vig(c)
def s_maang(c, t, D, tk, T):
    """Vishvamitra, very close, asks for Ram; a hit of the camera on the name."""
    sx, sy = punchcam(t, [(D * .45, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "sabha", p_sabha, -20 * u)
    glow(c, 540, y0 - 520, 380 + 30 * sin(T * 2), (255, 190, 100), .3 * ss((t - D * .4) / .4))
    front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="angry", shadow=False)
    vig(c)
def s_naash(c, t, D, tk, T):
    """Promise: Ram, big, at the hermitage at dawn draws his bow; the arrow breaks the dark cloud over the altar."""
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 520, hy(z, G - 1000, 440)); bg(c, "bhor", p_bhor, -30 * u)
    rel = D * .45; pull = ss((t - .3) / 1.0)
    if t > rel: pull = 1 - ss((t - rel) / .08)
    gone = ss((t - rel - .45) / .5)
    if gone < 1:
        for q in range(-3, 4): c.drawCircle(860 + q * 70, 620 - (3 - abs(q)) * 16 + 10 * sin(T * 2), 100 * (1 - gone * .6), fill((40, 20, 40), .85 * (1 - gone)))
    altar(c, 860, G + 30, .8, T, ss((t - rel - .5) / .6), 0.)
    bowman(c, "ram", 300, G + 60, 1.14, T, pull, 1, mood="angry" if t < rel else "n", up=.5)
    if rel < t < rel + .45: baan(c, 520, G - 700, 860, 640, (t - rel) / .45)
    birds(c, T, 4 if gone > .5 else 0, 420); petals(c, T, int(12 * gone), 7024); vig(c)
def s_behosh(c, t, D, tk, T):
    """Dashrath trembles on the throne; flash; he falls senseless on the steps before it."""
    fall = D * .62
    if t < fall:
        k = ss(t / (fall * .8)); sx, sy = shake(T, .3 + .7 * k); c.translate(sx, sy)
        u = ss(t / fall); z = 1.3 + .14 * u; cam(c, z, 540, hy(z, sit_ground(.94) - 640, 640)); bg(c, "sabha", p_sabha, 0, -20 * u)
        seated(c, "dashrath", T, x=540 + 6 * sin(T * 40) * k, s=.94, arms=("knees", "namaste", k), mood="sad")
    else:
        q = t - fall; sx, sy = punchcam(q, [(.05, 1.)], amp=16); c.translate(sx, sy)
        z = 1.16 + .06 * ss(q / (D - fall)); cam(c, z, 560, hy(z, G - 760, 560)); bg(c, "sabha", p_sabha, -20, -20)
        c.drawPaint(fill((20, 6, 16), .25 * ss(q / 1.)))
        stand(c, "dashrath", "stagger" if q < .3 else "down", 600 + 60 * ss(q / .4), T if q < .3 else 0., 1.0, 1, G - 120, weapon=False, mood="sad")
        flash(c, q, .05, .6)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 20): Dashrath, close and pale, folds his hands in plea: will he give Ram?"""
    u = ss(t / D); z = 1.4 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "sabha", p_sabha, 20 - 40 * u)
    c.drawPaint(fill((30, 10, 30), .2))
    front(c, "dashrath", 540, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), talk=.2 * abs(sin(T * 5)) * (t < 2.5), mood="sad", shadow=False)
    petals(c, T, 6, 7025); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "एक ऋषि की माँग सुनकर राजा दशरथ बेहोश क्यों हो गए?", "Ek rishi ki *maang* sunkar Raja Dashrath *behosh* kyon ho gaye?", pad=.12),
 L("vachan", "VM", (M, "+0%", "-18Hz"), "राजन, आपने वचन दिया है। अब उसे सच कर दिखाइए!", "Rajan, aapne *vachan* diya hai. Ab use *sach* kar dikhaiye!", pad=.12),
 L("yagya", "VM", (M, "+4%", "-18Hz"), "जब भी मेरा यज्ञ पूरा होने को आता है, दो मायावी राक्षस आ जाते हैं।", "Jab bhi mera *yagya* poora hone ko aata hai, do *maayavi rakshas* aa jaate hain.", pad=.12),
 L("rakshas", "N", (S, "+12%", "-2Hz"), "मारीच और सुबाहु! वो यज्ञ की वेदी को अपवित्र कर देते हैं।", "*Marich* aur *Subahu*! Woh yagya ki vedi ko *apavitra* kar dete hain.", pad=.12),
 L("shraap", "VM", (M, "-10%", "-18Hz"), "यज्ञ में क्रोध करना मना है। इसलिए मैं उन्हें शाप भी नहीं दे सकता।", "Yagya mein *krodh* karna mana hai. Isliye main unhe *shaap* bhi nahi de sakta.", pad=.15),
 L("pyaara", "N", (S, "-10%", "+0Hz"), "फिर ऋषि ने वो माँगा, जो राजा को प्राणों से भी प्यारा था...", "Phir rishi ne woh maanga, jo raja ko *praanon* se bhi pyaara tha...", pad=.12, pre=.3),
 L("maang", "VM", (M, "+6%", "-16Hz"), "राजन, मुझे अपने पुत्र राम को दे दीजिए! सिर्फ दस दिन के लिए।", "Rajan, mujhe apne putra *Ram* ko de dijiye! Sirf *das din* ke liye.", pad=.15, pre=.5),
 L("naash", "VM", (M, "+4%", "-18Hz"), "मेरी रक्षा में राम उन राक्षसों का नाश करेंगे, और तीनों लोकों में यश पाएँगे। पिता का मोह मत कीजिए!", "Meri raksha mein Ram un rakshason ka *naash* karenge, aur teenon lokon mein *yash* paayenge. Pita ka *moh* mat kijiye!", pad=.15),
 L("behosh", "N", (S, "+6%", "-2Hz"), "ये सुनते ही दशरथ काँप उठे... और दुख से बेहोश होकर सिंहासन से गिर पड़े!", "Ye sunte hi Dashrath *kaanp* uthe... aur dukh se *behosh* hokar singhasan se gir pade!", pad=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: क्या दशरथ अपने राम को ऋषि के साथ भेजेंगे?", "Agle bhaag mein: kya Dashrath apne *Ram* ko rishi ke saath *bhejenge*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vachan=1, yagya=1, rakshas=3, shraap=0, pyaara=0, maang=2, naash=3, behosh=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .14), (73.4, .1), (110, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 262, 294, 330, 392, 440]; r = random.Random(70)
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
        if n == "hook": au.add(f, s + .2, boom(1.0), .22); au.add(f, s + .3, au.bell(440, 2.4), .14)
        if n == "vachan": au.add(f, s + .2, au.bell(587, 2.0), .12)
        if n == "yagya": au.add(f, s + .3, au.bell(523, 2.0), .12); wh(s + D * .55, .35, .8)
        if n == "rakshas": au.add(f, s + .3, boom(1.2), .35); wh(s + .2, .3, .6)
        if n == "shraap": au.add(f, s + .3, au.bell(330, 3.0), .12)
        if n == "maang": au.add(f, s + D * .45, boom(1.0), .35); au.add(f, s + D * .45, au.bell(392, 2.6), .16)
        if n == "naash": wh(s + D * .45, .35, .4); au.add(f, s + D * .45 + .45, thump(90, .3, 20), .5); au.add(f, s + D * .45 + .6, au.bell(659, 2.4), .14)
        if n == "behosh": au.add(f, s + D * .62, boom(1.2), .45)
        if n == "end": au.add(f, s + .3, au.bell(392, 3.0), .18)
if __name__ == "__main__": run("bhaag070", LINES, SH, ("RAMAYAN  |  BHAAG 70", "VISHWAMITRA KI MAANG"), mus, fx)
