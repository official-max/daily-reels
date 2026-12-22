"""Ramayan bhaag 63 (Baal kaand, sarg 12): Spring comes again while Rishyasringa lives at Dasaratha's court. On a good day
the king bows low to the sage and invites him to assist in the sacrifice that will preserve the dynasty; the sage agrees
and asks for the materials to be gathered and the horse loosed. Sumantra brings in haste Vamadeva, Javali, Kasyapa,
Vasishtha and other learned brahmins. The king tells them: in spite of his longing for an heir he has none, so he will
perform the horse sacrifice, through the grace of Rishyasringa. The sages: "Righteous is your desire; you shall surely
obtain four illustrious sons of limitless valour." The king orders four high priests, the horse loosed under four
hundred warriors, a pavilion on the Sarayu bank and protective rites so that no obstruction arises.
Script: scripts/063.md. Dashrath, Vasishtha, Vamadev, Sumantra, Rishyashring from the cast (unchanged). Warriors are
nameless (factory). 60 fps.
    python engine/bhaag063.py preview   -> out/preview_bhaag063.jpg
    python engine/bhaag063.py           -> out/sample_bhaag063.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha, pillar, lamp
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag035 import blossoms
from bhaag056 import tower, flag, GOLDC
from bhaag057 import kund
from bhaag059 import p_tat, p_galiyara, ashva, dust, mandap
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("vasishtha", "Vasishtha"), ("vamadev", "Vamadev"), ("sumantra", "Sumantra"), ("rishyashring", "Rishyashring")):
    rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("veer1", "sainik", 6301, cloth=(200, 60, 50), crown="helmet", weapon="none")
minor("veer2", "sainik", 6302, cloth=(60, 110, 180), crown="helmet", weapon="none")

# ---------------- places, painted once
def p_basant(c):
    """The palace garden in spring: white palace towers behind, trees in pink and white bloom, a green lawn, a stone path."""
    r = random.Random(6311); wgrad(c, [(0, (130, 190, 245)), (.42, (250, 236, 220)), (1, (150, 190, 110))], -320, H + 320)
    for x, h, w in ((-60, 560, 120), (300, 700, 140), (780, 700, 140), (1140, 560, 120)): tower(c, x, 1120, h, w, (250, 236, 214), gems=False)
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((120, 176, 90)))
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(1100, 2300), r.uniform(10, 26), fill(mix((90, 150, 70), (150, 200, 110), r.random()), .8))
    c.drawPath(poly([(440, 1060), (640, 1060), (1000, H + 320), (80, H + 320)]), fill((226, 210, 180)))
    for x, h in ((-140, 520), (130, 440), (950, 440), (1220, 520)):
        c.drawPath(smooth([(x - 26, 1150), (x - 12, 1150 - h * .5), (x - 10, 1150 - h), (x + 10, 1150 - h), (x + 14, 1150 - h * .5), (x + 30, 1150)]), fill((96, 60, 50)))
        for q in range(9):
            col = mix((255, 170, 200), (255, 240, 246), r.random())
            c.drawCircle(x + r.uniform(-170, 170), 1150 - h + r.uniform(-120, 90), r.uniform(60, 100), fill(col, .95))
    for i in range(60): c.drawCircle(r.uniform(-300, 1380), r.uniform(1080, 1500), r.uniform(4, 8), fill((255, 200, 220), .9))
def p_yagyaraat(c):
    """Dusk at the Saryu yagya-shala: an orange-violet sky, the river far behind, carved posts with saffron banners."""
    r = random.Random(6312); wgrad(c, [(0, (70, 50, 120)), (.4, (240, 140, 90)), (.62, (250, 190, 120)), (1, (130, 80, 60))], -320, H + 320)
    c.drawRect(R(-320, 900, W + 320, 1000), fill((110, 100, 150)))
    for i in range(10): y = 915 + r.uniform(0, 70); x = r.uniform(-300, 1380); c.drawLine(x, y, x + r.uniform(40, 120), y, line((250, 190, 150), 4, .7))
    c.drawRect(R(-320, 1000, W + 320, H + 320), fill((176, 120, 80)))
    for x in (-160, 140, 940, 1240):
        pillar(c, x, 260, 1180, 46, (170, 100, 60), GOLDC)
    for x in (-10, 1090):
        c.drawLine(x, 300, x, 700, line((120, 70, 30), 6)); c.drawPath(poly([(x - 60, 320), (x + 60, 320), (x + 60, 640), (x, 600), (x - 60, 640)]), fill((255, 140, 30)))
    c.drawRect(R(-320, 240, W + 320, 290), fill((160, 50, 40)))
    for i in range(14): xx = -300 + i * 120; c.drawPath(smooth([(xx, 290), (xx + 60, 340), (xx + 120, 290)], False), line((255, 200, 40), 9))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
G = GY + 40
def s_hook(c, t, D, tk, T):
    """Spring garden: King Dashrath, big, facing us, sad and longing; then he folds his hands in hope; blossoms fall."""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 650)); bg(c, "basant", p_basant, 30 * u, -20 * u)
    front(c, "dashrath", 540, y0, 1.06, T, sit=0, arms=("rest", "namaste", ss((t - .6) / .6)), mood="sad", shadow=True)
    blossoms(c, T, 26, 6331); vig(c)
def s_vinti(c, t, D, tk, T):
    """Garden: Dashrath bows low with folded hands before Rishyashring; the young sage listens and nods."""
    u = ss(t / D); z = .98 + .04 * u; cam(c, z, 550, hy(z, G + 40 - 850, 420)); bg(c, "basant", p_basant, 20 - 40 * u)
    b = ss((t - .4) / .7)
    stand(c, "dashrath", "namaste", 300, T, 1.02, 1, G + 40, weapon=False, mood="n", head=16 * b, lean=12 * b)
    n = ss((t - D * .5) / .4)
    stand(c, "rishyashring", "stand", 800, T, 1.0, -1, G + 40, weapon=False, mood="happy" if n > .5 else "n", head=3 + 8 * abs(sin(T * 2.3)) * n, a1u=24, a1f=70)
    blossoms(c, T, 18, 6332); vig(c)
def s_haan(c, t, D, tk, T):
    """Rishyashring, close, facing us, agrees and speaks; at the end he lifts his hand in blessing."""
    u = ss(t / D); z = 1.66 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "basant", p_basant, -30 * u)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .72 else ("talk", "abhay", ss((t - D * .72) / .4))
    front(c, "rishyashring", 540, y0, 1.0, T, sit=0, arms=arms, talk=tk.get("RI", 0), mood="happy", shadow=True)
    blossoms(c, T, 10, 6333); vig(c)
def s_bulawa(c, t, D, tk, T):
    """Palace corridor: Sumantra hurries ahead, Vasishtha and Vamadev follow; the camera walks with them."""
    u = ss(t / D); z = 1.0; cam(c, z, 420 + 220 * u, hy(z, G + 30 - 850, 430)); bg(c, "gali", p_galiyara, 80 - 120 * u)
    walk(c, "vamadev", -560, 300, t, .2, D, .94, 1, G + 10, A=42, mood="happy")
    walk(c, "vasishtha", -260, 620, t, .1, D, 1.0, 1, G + 20, A=44, mood="n")
    walk(c, "sumantra", 80, 1060, t, 0, D * .95, 1.0, 1, G + 30, A=54, mood="n")
    vig(c)
def s_chaah(c, t, D, tk, T):
    """Ayodhya court: Dashrath, close, facing us, tells the sages of his longing (sad), then speaks his resolve."""
    u = ss(t / D); z = 1.66 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "sabha", p_sabha, 30 - 40 * u)
    k = t > D * .55
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("DA", 0), mood="n" if k else "sad", shadow=True)
    petals(c, T, 8 * k, 6334); vig(c)
def s_vachan(c, t, D, tk, T):
    """Payoff in the court: Vasishtha, big, facing us, blesses and promises four sons; Vamadev behind folds his hands."""
    u = ss(t / D); z = 1.5 + .06 * u; y0 = G + 30; cam(c, z, 560, hy(z, y0 - 850, 560)); bg(c, "sabha", p_sabha, -30 * u)
    glow(c, 440, y0 - 560, 380 * ss(t / .8) + 20 * sin(T * 2), (255, 220, 150), .32)
    front(c, "vamadev", 790, y0 - 40, .86, T + 1, sit=0, arms=("rest", "namaste", ss((t - .8) / .5)), mood="happy", shadow=True)
    front(c, "vasishtha", 440, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)) if t < D * .6 else ("talk", "abhay", ss((t - D * .6) / .4)),
          talk=tk.get("VA", 0), mood="happy", shadow=True)
    petals(c, T, 16 * (t > D * .5), 6335); vig(c)
def s_aadesh(c, t, D, tk, T):
    """Saryu bank: Dashrath raises his hand and commands; the decorated horse gallops out, two warriors run beside it."""
    u = ss(t / D); z = .98; cam(c, z, 560 + 60 * u, hy(z, G + 50 - 850, 430)); bg(c, "tat", p_tat, 30 - 60 * u)
    flag(c, 1000, 640, T, 1.1)
    r = ss((t - 1.2) / (D - 1.2)); hx = 860 + 900 * r
    walk(c, "veer2", 1080, 2000, t, 1.2, D + 1.2, .84, 1, G - 60, A=70, mood="n")
    if r > 0: dust(c, hx - 160, G - 30, T, min(1., r * 4))
    ashva(c, hx, G - 30, .96, T, 1, r > 0)
    walk(c, "veer1", 580, 1700, t, 1.6, D + 1.4, .9, 1, G - 10, A=70, mood="n")
    a = ss((t - .3) / .5)
    stand(c, "dashrath", "talk", 250, T, 1.04, 1, G + 50, weapon=False, talk=tk.get("DA", 0), mood="angry" if t > D * .7 else "n", a1u=40 + 30 * a, a1f=90 + 30 * a)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 13): dusk at the yagya-shala, the fire leaps in the kund; Rishyashring, facing us, folds his hands."""
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 30; cam(c, z, 560, hy(z, y0 - 850, 420)); bg(c, "yagya", p_yagyaraat, 20 - 30 * u)
    kund(c, 330, G + 20, T, 1.0, .5 + .5 * sin(T * 1.7) ** 2)
    front(c, "rishyashring", 760, y0, 1.0, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .5)), mood="n", shadow=True)
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+8Hz"), "क्या आप जानते हैं, एक निःसंतान राजा को चार पुत्रों का वचन किसने दिया?", "Kya aap jaante hain, ek nisantaan raja ko *chaar putron* ka vachan kisne diya?", pad=.12),
 L("vinti", "N", (S, "+4%", "+0Hz"), "बसंत आया। राजा दशरथ ने ऋषि ऋष्यशृंग के आगे झुककर यज्ञ की विनती की।", "*Basant* aaya. Raja Dashrath ne rishi *Rishyashring* ke aage jhukkar yagya ki vinti ki.", pad=.12),
 L("haan", "RI", (M, "+4%", "+8Hz"), "मैं यज्ञ कराऊँगा, राजन! सामग्री जुटाइए, और यज्ञ का घोड़ा छोड़िए।", "Main yagya karaunga, Rajan! *Saamagri* jutaiye, aur yagya ka *ghoda* chhodiye.", pad=.12),
 L("bulawa", "N", (S, "+12%", "+2Hz"), "मंत्री सुमंत्र दौड़े, और गुरु वसिष्ठ, वामदेव जैसे ज्ञानी ऋषियों को बुला लाए।", "Mantri *Sumantra* daude, aur guru *Vasishtha*, *Vamadev* jaise gyani rishiyon ko bula laaye.", pad=.12),
 L("chaah", "DA", (M, "-6%", "-10Hz"), "ऋषियो, मुझे पुत्र की बड़ी चाह है, पर कोई संतान नहीं। मैं अश्वमेध यज्ञ करूँगा!", "Rishiyon, mujhe *putra* ki badi chaah hai, par koi santaan nahi. Main *ashvamedh* yagya karunga!", pad=.15),
 L("vachan", "VA", (M, "-8%", "-16Hz"), "राजन, आपकी इच्छा धर्म की है। आपको चार वीर पुत्र ज़रूर मिलेंगे!", "Rajan, aapki ichchha *dharm* ki hai. Aapko *chaar* veer *putra* zaroor milenge!", pad=.2, pre=.5),
 L("aadesh", "DA", (M, "+10%", "-8Hz"), "सरयू तट पर यज्ञ-मंडप बनाओ! चार सौ योद्धा घोड़े के साथ जाएँ, कोई विघ्न न आए!", "Saryu tat par *yagya-mandap* banao! Chaar sau yoddha ghode ke saath jaayein, koi *vighn* na aaye!", pad=.15),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: सरयू के तट पर यज्ञ की शुरुआत!", "Agle bhaag mein: Saryu ke tat par *yagya* ki shuruaat!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vinti=1, haan=1, bulawa=2, chaah=0, vachan=3, aadesh=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(63)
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
        if n == "hook": au.add(f, s + .3, thump(), .4); au.add(f, s + .6, au.bell(659, 2.0), .18)
        if n == "vinti": au.add(f, s + .5, au.bell(523, 1.8), .12)
        if n == "haan": au.add(f, s + D * .72, au.bell(784, 1.8), .16)
        if n == "bulawa": wh(s + .2, .2, .6)
        if n == "chaah": au.add(f, s + D * .55, au.bell(392, 2.0), .12)
        if n == "vachan": au.add(f, s, boom(1.0), .35); au.add(f, s + .5, au.bell(988, 2.6), .2); au.add(f, s + D * .6, au.bell(1175, 2.4), .14)
        if n == "aadesh":
            au.add(f, s + 1.2, au.band(au.noise(2.0), 80, 900) * np.hanning(int(2.0 * SR)), .25)
            for k in range(6): au.add(f, s + 1.3 + k * .22, thump(), .3)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2); au.add(f, s + .4, au.band(au.noise(1.5), 200, 2000) * np.hanning(int(1.5 * SR)), .12)
if __name__ == "__main__": run("bhaag063", LINES, SH, ("RAMAYAN  |  BHAAG 63", "YAGYA KA VACHAN"), mus, fx)
