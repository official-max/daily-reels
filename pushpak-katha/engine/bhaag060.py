"""Ramayan bhaag 60 (Baal kaand, sarg 9): Sumantra, hearing of the preparations for the sacrifice, has a private audience
with the king: long ago the blessed Sanatkumara foretold to the sages that a son would be born to Dasaratha. Vibhandaka,
son of Kasyapa, would have a son Rishyasringa, living in the forest alone with his father, unknown to any other man or
woman, keeping the vow of brahmacarya, worshipping through the fire-sacrifice and serving his sire. In Anga, King
Lomapada's evil ways would cause a drought; the brahmins would tell him to bring the son of Vibhandaka with reverence and
give him his daughter Shanta. His ministers and priests, afraid of the rishi's power, would not go, but would find a way
to bring him; the rains would follow. And Rishyasringa, pouring oblations into the sacrificial fire, would obtain the
desired son for Dasaratha. The king, delighted, asks to hear more.
Script: scripts/060.md. Dashrath, Sumantra, Sanatkumar from the cast (unchanged); Rishyashring, Vibhandak and Lompad are
new cast designs. The brahmin of Anga, the two ministers and the listening sages are nameless (factory). 60 fps.
    python engine/bhaag060.py preview   -> out/preview_bhaag060.jpg
    python engine/bhaag060.py           -> out/sample_bhaag060.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, embers
import factory as fa
from front import front
from bhaag001 import petals, throne, seated, pillar, arch, lamp
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag046 import leaves
from bhaag030 import rain
from bhaag051 import p_ashram, sanat_seated, vedi, SEAT
from bhaag059 import p_mahal_raat, dust, dim, GOLDC
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("sumantra", "Sumantra"), ("sanatkumar", "Sanatkumar"), ("rishyashring", "Rishyashring"),
             ("vibhandak", "Vibhandak"), ("lompad", "Lompad")): rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("rishi1", "rishi", 6001, cloth=(240, 200, 60), weapon="none")
minor("rishi2", "rishi", 6002, cloth=(232, 120, 40), weapon="none")
minor("vipra", "rishi", 6003, cloth=(240, 236, 220), weapon="none", age="old", beard="long", hair_rgb=(236, 232, 222))
minor("mantri1", "sainik", 6004, crown="turban", top="robe", lower="long", cloth=(90, 140, 80), weapon="none")
minor("mantri2", "sainik", 6005, crown="turban", top="robe", lower="long", cloth=(230, 170, 50), weapon="none")

# ---------------- places, painted once
def p_tapovan(c):
    """Vibhandak's deep forest: dark green trees close together, shafts of light, a small leaf hut, mossy ground."""
    r = random.Random(6011); wgrad(c, [(0, (30, 70, 50)), (.5, (110, 160, 100)), (1, (60, 90, 50))], -320, H + 320)
    for i in range(9):
        a = pi / 2 + (i - 4) * .17; c.drawPath(poly([(620, -300), (620 + cos(a - .03) * 2600, -300 + sin(a - .03) * 2600), (620 + cos(a + .03) * 2600, -300 + sin(a + .03) * 2600)]), fill((250, 250, 200), .1))
    for i in range(9):
        x = -280 + i * 200 + r.uniform(-50, 50); c.drawLine(x, 1300, x, 200, line(mix((60, 44, 34), (90, 70, 50), r.random()), r.uniform(36, 60)))
    for i in range(40): c.drawCircle(r.uniform(-320, 1400), r.uniform(-200, 420), r.uniform(120, 200), fill(mix((30, 80, 40), (70, 130, 60), r.random())))
    shape(c, poly([(820, 1000), (960, 860), (1100, 1000)]), (150, 120, 60), 5); c.drawRect(R(850, 1000, 1070, 1260), fill((130, 100, 60)))
    for i in range(6): c.drawLine(860 + i * 40, 1005, 860 + i * 40, 1255, line((100, 76, 46), 4))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((80, 110, 60)))
    for i in range(30):
        x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); k = .6 + (y - 1260) / 900
        for q in (-1, 0, 1): c.drawLine(x + q * 10 * k, y, x + q * 28 * k, y - 46 * k, line((50, 110, 50), 7 * k))
def p_sookha(c):
    """Anga in the drought: a white-hot sky, a fierce sun, a dry riverbed, cracked earth, bare trees."""
    r = random.Random(6012); wgrad(c, [(0, (250, 200, 120)), (.45, (255, 236, 190)), (1, (200, 140, 80))], -320, H + 320)
    glow(c, 820, 360, 420, (255, 250, 220), .7); c.drawCircle(820, 360, 110, fill((255, 252, 236)))
    mountains(c, r, 1000, 160, (200, 150, 110), None)
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((196, 140, 86)))
    shape(c, smooth([(-320, 1160), (300, 1120), (800, 1180), (W + 320, 1140), (W + 320, 1240), (700, 1260), (-320, 1230)]), (170, 120, 80), 3)
    for x, h in ((80, 560), (1000, 620), (-160, 420)):
        c.drawLine(x, 1120, x, 1120 - h, line((90, 60, 40), 26))
        for q in range(5): a = -pi / 2 + (q - 2) * .5; c.drawLine(x, 1120 - h * (.5 + q * .1), x + cos(a) * 160, 1120 - h * (.5 + q * .1) + sin(a) * 140, line((90, 60, 40), 10))
    for i in range(46):
        x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); pts = [(x, y)]
        for q in range(4): x += r.uniform(-50, 50); y += r.uniform(20, 60); pts.append((x, y))
        c.drawPath(smooth(pts, False), line((120, 80, 50), 5))
def p_angsabha(c):
    """Lompad's court in Anga: teal walls, white pillars with gold bands, a lattice, a gold throne, a dark green floor."""
    wgrad(c, [(0, (20, 70, 80)), (.55, (90, 170, 160)), (1, (150, 210, 190))], -320, H + 320)
    for x in (300, 1140): arch(c, x, 1240, 160, 640, (240, 230, 200))
    for x in (40, 1400): arch(c, x - 400, 1240, 160, 640, (240, 230, 200))
    for x in (-60, 420, 1100): pillar(c, x, 300, 1250, 46, (244, 240, 230), GOLDC)
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((40, 90, 80)))
    for i in range(-6, 14):
        for j in range(8): x = i * 160 + (80 if j % 2 else 0); y = 1270 + j * 110; c.drawPath(poly([(x, y), (x + 80, y + 50), (x, y + 100), (x - 80, y + 50)]), line((70, 130, 110), 3))
    throne(c, 720)

# ---------------- things
G = GY + 40
def drops(c, T, a=1.):
    """Dark rain clouds rolling in over the dry land, with rain."""
    r = random.Random(6021)
    for i in range(9): x = r.uniform(-300, 1400) + 40 * sin(T * .5 + i); y = r.uniform(-100, 500); [c.drawCircle(x + q * 90, y - abs(q) * 20, 120, fill((70, 80, 110), .85 * a)) for q in range(-2, 3)]
    rain(c, T, -200, 1300, 300, 1900, 6022, 70, a)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Deep forest: the young rishi Rishyashring, big, facing us at his fire altar, folds his hands; leaves drift down."""
    u = ss(t / D); z = 1.1 + .1 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 760, 700)); bg(c, "tapo", p_tapovan, 30 - 50 * u)
    glow(c, 800, y0 - 60, 300 + 30 * sin(T * 3), (255, 170, 60), .4)
    front(c, "rishyashring", 470, y0, 1.12, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .6)), mood="n", shadow=True)
    vedi(c, 800, y0 - 10, T, 1.0)
    leaves(c, T, 12, 6031); vig(c)
def s_ekant(c, t, D, tk, T):
    """Lamplit chamber: Sumantra walks in and bows to the king; Dashrath turns his head to him and nods."""
    u = ss(t / D); z = 1.15; cam(c, z, 520 + 40 * u, hy(z, G - 700, 600)); bg(c, "raat", p_mahal_raat, -30 * u)
    stand(c, "dashrath", "stand", 850, T, 1.0, -1, G + 20, weapon=False, mood="n", head=6 * ss((t - D * .55) / .4) * abs(sin(T * 2)), a1u=20, a1f=60)
    w1 = D * .5
    if t < w1: walk(c, "sumantra", -200, 250, t, 0, w1, 1.0, 1, G + 30, A=50, mood="n")
    else: g = ss((t - w1) / .4); stand(c, "sumantra", "namaste", 250, T, 1.0, 1, G + 30, weapon=False, mood="n", head=14 * g, lean=8 * g)
    vig(c)
def s_sanat(c, t, D, tk, T):
    """Sumantra, close, begins; cut to long ago: Sanatkumar on his stone seat blesses and tells the sages."""
    cut = D * .32
    if t < cut:
        u = ss(t / cut); z = 1.42 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "raat", p_mahal_raat, 20)
        front(c, "sumantra", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("SU", 0), mood="n", shadow=True)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.18 + .06 * u; cam(c, z, 600, hy(z, SEAT - 520, 620)); bg(c, "ashram", p_ashram, 0, -30 * u)
        glow(c, 780, SEAT - 280, 380 + 20 * sin(T * 2), (255, 240, 190), .5)
        sanat_seated(c, T, 780, .92, arms=("knees", "abhay", ss((t2 - .3) / .5)), talk=tk.get("SU", 0), mood="happy")
        for who, x, s, ph in (("rishi1", 410, .9, 0), ("rishi2", 150, .86, 1.3)):
            stand(c, who, "kneel", x, T + ph, s, 1, G + 40, weapon=False, mood="happy", head=16 + 6 * abs(sin(T * 1.8 + ph)), a1u=42, a1f=140, a2u=38, a2f=138, lean=12)
    vig(c)
def s_van(c, t, D, tk, T):
    """The forest: old Vibhandak with his staff; his son Rishyashring bows to him and kneels to serve; no one else around."""
    u = ss(t / D); z = 1.12; cam(c, z, 480 + 120 * u, hy(z, G - 720, 610)); bg(c, "tapo", p_tapovan, 60 - 100 * u)
    stand(c, "vibhandak", "stand", 300, T, 1.04, 1, G + 20, weapon=True, mood="n", head=4 * sin(T * 1.2), a1u=30, a1f=80)
    k = ss((t - D * .45) / .5)
    if k < 1: stand(c, "rishyashring", "namaste", 760, T, .98, -1, G + 30, weapon=False, mood="happy", head=10 + 8 * k, lean=6 + 8 * k)
    else: stand(c, "rishyashring", "kneel", 720, T, .98, -1, G + 30, weapon=False, mood="happy", head=20 + 4 * sin(T * 1.6), a1u=42, a1f=140, a2u=38, a2f=138, lean=14)
    leaves(c, T, 10, 6032); vig(c)
def s_sookha(c, t, D, tk, T):
    """Anga in the drought: King Lompad, big, facing us, under the burning sun, sad; hot dust blows past."""
    u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 740, 620)); bg(c, "sookha", p_sookha, 40 * u, -20 * u)
    front(c, "lompad", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", .4 * ss((t - D * .5) / .6)), mood="sad", shadow=True)
    for i in range(3): dust(c, (T * 300 + i * 520) % 1700 - 300, y0 + 40, T + i, .9)
    vig(c)
def s_upay(c, t, D, tk, T):
    """Lompad's court: the king on his throne facing us; an old brahmin, big in front, advises him; the king nods."""
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 520, hy(z, G - 720, 610)); bg(c, "ang", p_angsabha, -30 * u)
    seated(c, "lompad", T, x=720, s=.94, arms="knees" if t < D * .55 else "namaste", mood="sad" if t < D * .4 else "n")
    stand(c, "vipra", "talk", 250, T, 1.04, 1, G + 30, weapon=False, talk=tk.get("B", 0), mood="n")
    vig(c)
def s_dar(c, t, D, tk, T):
    """Court: two ministers step back in fear before the king; then cut: dark clouds and rain over Anga, Lompad rejoices."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.12; cam(c, z, 600, hy(z, G - 720, 610)); bg(c, "ang", p_angsabha, -20 * u)
        seated(c, "lompad", T, x=720, s=.94, arms="talk", talk=.3 * abs(sin(T * 6)), mood="angry")
        b = ss((t - .3) / .7)
        for who, x, s, y in (("mantri2", 480, .9, G), ("mantri1", 200, 1.0, G + 30)):
            stand(c, who, "block" if b > .3 else "namaste", x - 90 * b, T, s, 1, y, weapon=False, mood="sad", lean=-10 * b, head=-6 * b)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 740, 620)); bg(c, "sookha", p_sookha, -30 * u)
        dim(c, .45 * ss(t2 / .5)); drops(c, T, ss(t2 / .5))
        front(c, "lompad", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((t2 - .3) / .5)), mood="happy", shadow=True)
    vig(c)
def s_aahuti(c, t, D, tk, T):
    """Payoff: Rishyashring, big, facing us, pours an offering into the sacred fire; the flames leap up and sparks rise."""
    u = ss(t / D); z = 1.18 + .14 * u; y0 = G + 20; cam(c, z, 580, hy(z, y0 - 760, 540)); bg(c, "tapo", p_tapovan, -20 * u)
    f = ss((t - D * .35) / .4)
    glow(c, 790, y0 - 80 - 80 * f, 280 + 220 * f, (255, 170, 60), .45)
    front(c, "rishyashring", 450, y0, 1.1, T, sit=0, arms=("namaste", "abhay", ss((t - .3) / .5)), mood="n", shadow=True)
    vedi(c, 790, y0 - 10, T, 1.0 + .5 * f)
    embers(c, T, int(10 + 30 * f)); vig(c)
def s_khushi(c, t, D, tk, T):
    """Lamplit chamber: Dashrath, big, facing us, his face lights up with joy; he raises his hand: tell me more."""
    u = ss(t / D); z = 1.3 + .1 * u; y0 = G + 30; cam(c, z, 500, hy(z, y0 - 720, 610)); bg(c, "raat", p_mahal_raat, -20 * u)
    stand(c, "sumantra", "namaste", 170, T, .92, 1, G + 40, weapon=False, mood="happy", head=8)
    k = ss((t - D * .5) / .4)
    front(c, "dashrath", 740, y0, 1.02, T, sit=0, arms=("namaste", "talk", k) if t > D * .3 else ("rest", "namaste", ss(t / .5)),
          talk=.3 * abs(sin(T * 6)) * (t > D * .6), mood="happy", shadow=True)
    petals(c, T, 16, 6041); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 10): Rishyashring walks into Lompad's court; the king on his throne rises his hands in greeting."""
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 560, hy(z, G - 720, 620)); bg(c, "ang", p_angsabha, 20 - 30 * u)
    seated(c, "lompad", T, x=720, s=.94, arms="namaste" if t > 1.8 else "knees", mood="happy")
    walk(c, "rishyashring", -220, 330, t, 0, 2.2, 1.0, 1, G + 40, A=46, mood="n")
    petals(c, T, 14 * (t > 1.8), 6042); vig(c)

N = (S, "+2%", "+0Hz"); SU = (M, "-2%", "-4Hz"); BV = (M, "-8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+6Hz"), "जंगल में छिपा एक ऋषि, जिसे कोई नहीं जानता, दशरथ को पुत्र कैसे देगा?", "Jangal mein chhupa ek *rishi*, jise koi nahi jaanta, Dashrath ko *putra* kaise dega?", pad=.12),
 L("ekant", "N", (S, "+8%", "+0Hz"), "यज्ञ की तैयारी सुनकर, मंत्री सुमंत्र राजा से अकेले में मिले।", "Yagya ki taiyaari sunkar, mantri *Sumantra* raja se *akele* mein mile.", pad=.12),
 L("sanat", "SU", (M, "-2%", "-4Hz"), "राजन, बहुत पहले सनत्कुमार ने ऋषियों से कहा था: आपको पुत्र होगा!", "Rajan, bahut pehle *Sanatkumar* ne rishiyon se kaha tha: aapko *putra* hoga!", pad=.12),
 L("van", "N", (S, "-6%", "-2Hz"), "ऋषि विभांडक का बेटा ऋष्यशृंग, जंगल में बस पिता के साथ रहेगा, दुनिया से अनजान।", "Rishi Vibhandak ka beta *Rishyashring*, jangal mein bas pita ke saath rahega, duniya se *anjaan*.", pad=.12),
 L("sookha", "N", (S, "+8%", "-4Hz"), "उधर अंग देश के राजा लोमपाद के बुरे कर्मों से, भयंकर सूखा पड़ेगा!", "Udhar *Ang* desh ke Raja *Lompad* ke bure karmon se, bhayankar *sookha* padega!", pad=.12),
 L("upay", "B", (M, "-6%", "-14Hz"), "राजन, विभांडक के पुत्र को आदर से लाइए, और अपनी बेटी शांता का विवाह उनसे कीजिए!", "Rajan, Vibhandak ke putra ko *aadar* se laaiye, aur apni beti *Shanta* ka vivah unse kijiye!", pad=.12),
 L("dar", "N", (S, "+10%", "+0Hz"), "मंत्री ऋषि की शक्ति से डरेंगे, पर एक युक्ति से ऋषि आएँगे, और बारिश होगी!", "Mantri rishi ki *shakti* se darenge, par ek *yukti* se rishi aayenge, aur *baarish* hogi!", pad=.12),
 L("aahuti", "SU", (M, "-6%", "-4Hz"), "और वही ऋष्यशृंग, यज्ञ में आहुति देकर, आपको पुत्र दिलाएँगे, राजन!", "Aur wahi *Rishyashring*, yagya mein *aahuti* dekar, aapko *putra* dilaayenge, Rajan!", pad=.15, pre=.5),
 L("khushi", "N", (S, "+4%", "+4Hz"), "यह सुनकर दशरथ खुशी से भर उठे, और बोले: आगे सुनाओ!", "Ye sunkar Dashrath *khushi* se bhar uthe, aur bole: *aage* sunao!", pad=.2),
 L("end", "N", (S, "+10%", "+2Hz"), "अगले भाग में: ऋष्यशृंग कैसे पहुँचे राजा लोमपाद के दरबार में?", "Agle bhaag mein: *Rishyashring* kaise pahunche Raja *Lompad* ke darbar mein?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, ekant=1, sanat=1, van=0, sookha=2, upay=1, dar=3, aahuti=2, khushi=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(60)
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
        if n == "hook": au.add(f, s + .4, au.bell(659, 2.0), .2)
        if n == "ekant": au.add(f, s + D * .5, au.bell(523, 1.6), .14)
        if n == "sanat": au.add(f, s + D * .32, au.bell(784, 2.6), .2); wh(s + D * .3, .25, .6)
        if n == "van": au.add(f, s + D * .45, au.bell(440, 2.0), .12)
        if n == "sookha": wh(s + .2, .3, 1.2); wh(s + D * .5, .25, 1.2)
        if n == "upay": au.add(f, s + D * .55, au.bell(587, 1.8), .14)
        if n == "dar":
            au.add(f, s + .3, thump(), .4); au.add(f, s + D * .45, boom(1.1), .45)
            au.add(f, s + D * .47, au.band(au.noise(D * .5), 800, 6000) * np.minimum(1, au.tarr(D * .5) / .4), .12)
        if n == "aahuti": au.add(f, s + D * .35, boom(.8), .3); au.add(f, s + D * .4, au.bell(988, 2.4), .2)
        if n == "khushi":
            for k in range(3): au.add(f, s + .2 + k * .4, au.bell((784, 988, 1175)[k], 1.8), .1)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag060", LINES, SH, ("RAMAYAN  |  BHAAG 60", "PUTRA KI BHAVISHYAVAANI"), mus, fx)
