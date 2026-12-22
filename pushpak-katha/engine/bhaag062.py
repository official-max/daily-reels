"""Ramayan bhaag 62 (Baal kaand, sarg 11): Sumantra finishes Sanatkumara's prophecy: Dasaratha will go to his friend
Lomapada of Anga and ask for Rishyasringa, husband of Shanta, to perform his sacrifice; Lomapada will let him go; as a
result of the sacrifice Dasaratha will have four sons of limitless valour. The king tells Vasishtha, who agrees. With his
queens, counsellors and priests he crosses forests and rivers to Lomapada's capital, where he sees the sage, shining like
fire, near Lomapada. Lomapada greets his friend, the sage approves; after seven days of hospitality Dasaratha asks that
Shanta and her lord come to his capital. Lomapada says "Be it so" and bids the sage go with his wife; the sage assents.
Messengers go ahead; Ayodhya rejoices as the sage enters, honoured by the king; the queens welcome Shanta and her lord in
the inner apartments, where they dwell honoured.
Script: scripts/062.md. Dashrath, Vasishtha, Lompad, Rishyashring, Shanta from the cast (unchanged). Queens as in
bhaag 59, the priest and the citizens nameless (factory / bhaag 56). 60 fps.
    python engine/bhaag062.py preview   -> out/preview_bhaag062.jpg
    python engine/bhaag062.py           -> out/sample_bhaag062.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, seated, p_sabha
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag046 import leaves
from bhaag051 import vedi
from bhaag056 import p_marg
from bhaag059 import p_ranivas, p_tat, dim
from bhaag060 import p_angsabha
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("vasishtha", "Vasishtha"), ("lompad", "Lompad"), ("rishyashring", "Rishyashring"), ("shanta", "Shanta")):
    rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("purohit", "rishi", 6201, cloth=(240, 200, 60), weapon="none", age="old")
def rani(key, **k):
    sp = dict(name=key, kind="human", sex="f", age="young", skin="wheat", hair="braid", hair_rgb=[26, 18, 24], beard="none", crown="tiara",
              tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[200, 40, 70], edge=[255, 210, 70], jewel=[60, 190, 230],
              weapon="none", pose="stand", size=.92); sp.update(k); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
rani("rani1", cloth=[214, 40, 60], skin=[240, 200, 160])
rani("rani2", cloth=[240, 150, 30], hair="long", skin=[226, 180, 140], jewel=[220, 50, 80])
def person(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", skin="wheat", hair="short", beard="moustache", crown="turban",
              tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[60, 140, 200], edge=[250, 200, 70], jewel=[220, 60, 80],
              weapon="none", pose="stand", size=1.0); sp.update(k); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
person("nagrik", cloth=[60, 140, 200])
person("nari", sex="f", age="young", hair="braid", beard="none", crown="none", tilak="dot", top="blouse", lower="saree", cloth=[230, 80, 120], skin="fair")
person("praja", age="old", beard="long", hair_rgb=[230, 226, 216], cloth=[240, 200, 60], skin="brown")

# ---------------- places, painted once
def p_yatra(c):
    """On the road to Anga: a wide river ford with stepping stones, forest on both banks, blue hills, morning sky."""
    r = random.Random(6211); wgrad(c, [(0, (110, 170, 230)), (.45, (240, 230, 200)), (1, (150, 170, 110))], -320, H + 320)
    mountains(c, r, 900, 200, (130, 160, 190), None)
    for i in range(26): c.drawCircle(r.uniform(-320, 1400), r.uniform(820, 960), r.uniform(70, 130), fill(mix((50, 100, 60), (90, 140, 80), r.random())))
    c.drawRect(R(-320, 960, W + 320, 1160), fill((80, 150, 200)))
    for i in range(22): y = 980 + r.uniform(0, 170); x = r.uniform(-300, 1380); c.drawLine(x, y, x + r.uniform(40, 140), y, line((210, 236, 250), 4, .7))
    c.drawPath(smooth([(-320, 1160), (300, 1140), (800, 1170), (W + 320, 1150), (W + 320, H + 320), (-320, H + 320)]), fill((200, 180, 120)))
    for x in (-200, 1260):
        c.drawLine(x, 1260, x, 600, line((80, 56, 40), 44))
        for q in range(7): c.drawCircle(x + r.uniform(-200, 200), r.uniform(460, 720), r.uniform(110, 170), fill(mix((40, 100, 50), (80, 140, 70), r.random())))
    for i in range(36):
        x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); k = .6 + (y - 1260) / 900
        for q in (-1, 0, 1): c.drawLine(x + q * 10 * k, y, x + q * 28 * k, y - 46 * k, line((90, 130, 60), 7 * k))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
G = GY + 40
def s_hook(c, t, D, tk, T):
    """Lompad's court: King Dashrath, big, facing us, stretches out his hands as he asks; petals drift."""
    u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 760, 700)); bg(c, "ang", p_angsabha, 30 * u, -20 * u)
    front(c, "dashrath", 540, y0, 1.1, T, sit=0, arms=("rest", "talk", ss((t - .2) / .5)), talk=.25 * abs(sin(T * 5)), mood="n", shadow=True)
    petals(c, T, 12, 6231); vig(c)
def s_anumati(c, t, D, tk, T):
    """Ayodhya court: Dashrath on the throne facing us; Vasishtha in front raises his hand and nods; the king folds his hands."""
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 520, hy(z, G - 720, 610)); bg(c, "sabha", p_sabha, -30 * u)
    seated(c, "dashrath", T, x=540, s=.94, arms="talk" if t < D * .45 else "namaste", talk=.25 * abs(sin(T * 5)) * (t < D * .4), mood="n" if t < D * .5 else "happy")
    b = ss((t - D * .4) / .5)
    stand(c, "vasishtha", "talk" if b > .2 else "stand", 210, T, 1.02, 1, G + 40, weapon=False, mood="happy", head=6 * b * abs(sin(T * 2.2)), a1u=30 + 60 * b, a1f=70 + 40 * b)
    petals(c, T, 10 * (b > .5), 6232); vig(c)
def s_yatra(c, t, D, tk, T):
    """The road to Anga: Dashrath leads, a queen and a priest follow across the river bank; the camera walks with them."""
    u = ss(t / D); z = 1.08; cam(c, z, 420 + 260 * u, hy(z, G - 720, 610)); bg(c, "yatra", p_yatra, 60 - 140 * u)
    walk(c, "purohit", -420, 420, t, .3, D, .96, 1, G + 20, A=44, mood="n")
    walk(c, "rani1", -200, 660, t, .15, D, .9, 1, G + 30, A=42, mood="happy")
    walk(c, "dashrath", 40, 920, t, 0, D, 1.02, 1, G + 40, A=48, mood="n")
    leaves(c, T, 6, 6233); vig(c)
def s_tej(c, t, D, tk, T):
    """Anga court: Lompad on his throne; in front, big, the young sage Rishyashring facing us, a golden glow behind him."""
    u = ss(t / D); z = 1.18 + .1 * u; y0 = G + 30; cam(c, z, 520, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, -20 * u)
    seated(c, "lompad", T, x=720, s=.94, arms="knees", mood="happy")
    g = ss(t / .8); glow(c, 380, y0 - 440, 380 + 40 * sin(T * 2.4), (255, 190, 90), .45 * g)
    front(c, "rishyashring", 380, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .6)), mood="n", shadow=True)
    vig(c)
def s_swagat(c, t, D, tk, T):
    """Court: Lompad and Dashrath bow to each other with folded hands; cut: Rishyashring, close, smiles and blesses."""
    cut = D * .6
    if t < cut:
        u = ss(t / cut); z = 1.12; cam(c, z, 540, hy(z, G - 720, 610)); bg(c, "ang", p_angsabha, 20 - 40 * u)
        b = ss((t - .3) / .6) * (1 - .6 * ss((t - cut + .6) / .4))
        stand(c, "dashrath", "namaste", 300, T, 1.02, 1, G + 40, weapon=False, mood="happy", head=12 * b, lean=8 * b)
        stand(c, "lompad", "namaste", 800, T + .5, 1.0, -1, G + 40, weapon=False, mood="happy", head=12 * b, lean=8 * b)
        petals(c, T, 10, 6234)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.4 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, -20 * u)
        front(c, "rishyashring", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t2 - .2) / .5)), mood="happy", shadow=True)
    vig(c)
def s_maang(c, t, D, tk, T):
    """Dashrath, close, facing us, asks his friend for Shanta and her husband."""
    u = ss(t / D); z = 1.42 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, 40 - 30 * u)
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .4)) if t < D * .7 else ("talk", "namaste", ss((t - D * .7) / .4)),
          talk=tk.get("DA", 0), mood="n", shadow=True)
    vig(c)
def s_haan(c, t, D, tk, T):
    """Lompad, close, says 'Be it so'; cut: Rishyashring and Shanta side by side fold their hands and agree."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.42 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, -30 * u)
        front(c, "lompad", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("LO", 0), mood="happy", shadow=True)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.22 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, 30 - 30 * u)
        front(c, "rishyashring", 340, y0, 1.0, T, sit=0, arms=("rest", "namaste", ss(t2 / .5)), mood="happy", shadow=True)
        front(c, "shanta", 750, y0, 1.04, T + .6, sit=0, arms=("rest", "namaste", ss((t2 - .2) / .5)), mood="happy", shadow=True)
    vig(c)
def s_ayodhya(c, t, D, tk, T):
    """Ayodhya's royal highway: citizens behind fold their hands; Dashrath, Rishyashring and Shanta walk in; petals rain."""
    u = ss(t / D); z = 1.06; cam(c, z, 480 + 120 * u, hy(z, G - 700, 610)); bg(c, "marg", p_marg, 40 - 80 * u)
    for who, x, ph in (("praja", 120, 0), ("nari", 960, .7), ("nagrik", 1130, 1.3)):
        stand(c, who, "namaste", x, T + ph, .66, -1 if x > 540 else 1, 1360, weapon=False, mood="happy", head=8 + 6 * abs(sin(T * 2 + ph)), shadow=False)
    walk(c, "shanta", -640, 180, t, .25, D * .8, .92, 1, G + 30, A=42, mood="happy")
    walk(c, "rishyashring", -360, 470, t, .12, D * .8, .98, 1, G + 40, A=46, mood="happy")
    walk(c, "dashrath", -80, 770, t, 0, D * .8, 1.02, 1, G + 50, A=48, mood="happy")
    petals(c, T, 28, 6235); vig(c)
def s_kyon(c, t, D, tk, T):
    """Payoff in the queens' apartments: two queens welcome Shanta and the sage with folded hands; a glow around the couple."""
    u = ss(t / D); z = 1.06 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "rani", p_ranivas, 20 - 30 * u)
    g = ss((t - .5) / .8); glow(c, 735, y0 - 420, 460 + 30 * sin(T * 2), (255, 220, 150), .4 * g)
    for i, (who, x) in enumerate((("rani2", 150), ("rani1", 330))):
        jj = ss((t - .3 - i * .2) / .5)
        stand(c, who, "namaste" if jj > .4 else "stand", x, T + i, .9, 1, G + 40, weapon=False, mood="happy", head=12 * jj + 4 * sin(T * 1.7 + i))
    front(c, "rishyashring", 610, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - D * .5) / .5)), mood="happy", shadow=True)
    front(c, "shanta", 860, y0, 1.02, T + .6, sit=0, arms="namaste", mood="happy", shadow=True)
    petals(c, T, 14 * (g > .5), 6236); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 12): on the Saryu bank by the yagya pavilion Dashrath folds his hands and asks; the sage listens."""
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 560, hy(z, G - 720, 620)); bg(c, "tat", p_tat, 20 - 30 * u)
    vedi(c, 560, G - 40, T, .9)
    b = ss((t - .4) / .6)
    stand(c, "dashrath", "namaste", 300, T, 1.02, 1, G + 40, weapon=False, mood="n", head=10 * b, lean=8 * b)
    stand(c, "rishyashring", "stand", 830, T, 1.0, -1, G + 40, weapon=False, mood="n", head=6 * sin(T * 1.4) * ss((t - 1.2) / .5), a1u=30, a1f=80)
    vig(c)

N = (S, "+2%", "+0Hz"); DV = (M, "+0%", "-10Hz"); LV = (M, "-4%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+8Hz"), "अयोध्या के राजा ने दूसरे राजा से उसका दामाद क्यों माँग लिया?", "Ayodhya ke raja ne doosre raja se uska *damaad* kyon maang liya?", pad=.12),
 L("anumati", "N", (S, "+8%", "+0Hz"), "मंत्री सुमंत्र की सलाह पर, राजा दशरथ ने गुरु वसिष्ठ से अनुमति ली।", "Mantri *Sumantra* ki salah par, Raja Dashrath ne guru *Vasishtha* se anumati li.", pad=.12),
 L("yatra", "N", (S, "+10%", "+2Hz"), "रानियों और पुरोहितों के साथ, जंगल और नदियाँ पार कर, वे अंग देश पहुँचे।", "*Raniyon* aur purohiton ke saath, jangal aur *nadiyan* paar kar, woh Ang desh pahunche.", pad=.12),
 L("tej", "N", (S, "-8%", "-2Hz"), "वहाँ राजा लोमपाद के साथ थे, अग्नि जैसे तेजस्वी ऋषि ऋष्यशृंग।", "Wahan Raja Lompad ke saath the, *agni* jaise tejasvi rishi *Rishyashring*.", pad=.12),
 L("swagat", "N", (S, "+4%", "+2Hz"), "मित्र लोमपाद ने आदर से स्वागत किया, और सात दिन तक सत्कार किया।", "Mitra *Lompad* ne aadar se swagat kiya, aur *saat din* tak satkaar kiya.", pad=.12),
 L("maang", "DA", (M, "+2%", "-10Hz"), "मित्र, एक बड़ा काम है। बेटी शांता और उनके पति को मेरे साथ भेजिए!", "Mitra, ek bada kaam hai. Beti *Shanta* aur unke pati ko mere saath *bhejiye*!", pad=.12),
 L("haan", "LO", (M, "-2%", "-16Hz"), "ऐसा ही हो! ऋषिवर, पत्नी के साथ दशरथ की नगरी पधारिए।", "*Aisa hi ho!* Rishivar, patni ke saath Dashrath ki *nagari* padhariye.", pad=.12),
 L("ayodhya", "N", (S, "+10%", "+4Hz"), "अयोध्या सजी, और लोग खुशी से झूम उठे, जब राजा ऋषि और शांता को लाए!", "*Ayodhya* saji, aur log *khushi* se jhoom uthe, jab raja rishi aur Shanta ko laaye!", pad=.15),
 L("kyon", "N", (S, "-8%", "-2Hz"), "क्यों? सनत्कुमार की भविष्यवाणी थी: इनके यज्ञ से दशरथ को चार वीर पुत्र होंगे!", "Kyon? *Sanatkumar* ki bhavishyavaani thi: inke yagya se Dashrath ko *chaar* veer *putra* honge!", pad=.2, pre=.5),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: क्या ऋष्यशृंग दशरथ का पुत्र-यज्ञ कराएँगे?", "Agle bhaag mein: kya Rishyashring Dashrath ka *putra-yagya* karayenge?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, anumati=1, yatra=1, tej=0, swagat=1, maang=1, haan=1, ayodhya=3, kyon=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .18), (110, .12), (146.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(62)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .7 if k % 8 == 0 else .5)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .25)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .3, thump(), .4); au.add(f, s + .5, au.bell(659, 2.0), .18)
        if n == "anumati": au.add(f, s + D * .45, au.bell(523, 1.8), .14)
        if n == "yatra": au.add(f, s + .2, au.band(au.noise(D * .9), 300, 2500) * np.hanning(int(D * .9 * SR)), .06)
        if n == "tej": au.add(f, s + .3, au.bell(988, 2.6), .16); wh(s + .2, .2, .8)
        if n == "swagat": au.add(f, s + .5, au.bell(587, 1.6), .12)
        if n == "maang": au.add(f, s + D * .7, au.bell(440, 1.6), .12)
        if n == "haan": au.add(f, s + D * .55, au.bell(784, 1.8), .16)
        if n == "ayodhya":
            for k in range(4): au.add(f, s + .2 + k * .45, au.bell((587, 740, 880, 1175)[k], 1.6), .1)
        if n == "kyon": au.add(f, s, boom(1.0), .35); au.add(f, s + .5, au.bell(988, 2.6), .2)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag062", LINES, SH, ("RAMAYAN  |  BHAAG 62", "RISHI AAYE AYODHYA"), mus, fx)
