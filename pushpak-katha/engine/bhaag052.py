"""Ramayan bhaag 52 (Uttar kaand, sarg 37d): Sanatkumar tells Ravan that what he has conceived will be accomplished in a
great encounter; Ravan asks for the Lord's distinguishing marks. Sanatkumar: He is all-pervading, in heaven, earth and the
nether region, mountains, forests, rivers; day and night, the moon, time. Cloud-coloured, in yellow raiment like lightning,
Lakshmi with him as lightning in the clouds. Neither Devas, Asuras nor Nagas can behold him, only one with whom he is
pleased. At the close of the Golden Age Narayana will take human form as Rama, son of Dasharatha; Lakshmi will be Sita,
daughter of Janaka, born of the earth; the two ever together like the sun and its rays. Ravan, pondering how to fight
Rama, wandered here and there. (Next, sarg 37e: Agastya says Narada told him this tale on Meru.)
Script: scripts/052.md. All characters from the cast (unchanged). 60 fps.
    python engine/bhaag052.py preview   -> out/preview_bhaag052.jpg
    python engine/bhaag052.py           -> out/sample_bhaag052.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, embers, GY, moon
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha, seated, throne
from bhaag006 import wgrad, cloudbank, chakra
from bhaag034 import hy
from bhaag046 import leaves
from bhaag051 import p_ashram, p_vaikunth, sanat_seated, vedi, SEAT, souls
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Vishnu", "Sanatkumar", "Lakshmi", "Ram", "Sita", "Agastya"): rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once (new: jagat, bhor, raat; ashram/vaikunth from bhaag 51, sabha from bhaag 1)
def p_jagat(c):
    """The whole world at once: day with the sun on the left, night with the moon on the right, mountains, a river, forest."""
    r = random.Random(5201)
    c.save(); c.clipRect(R(-400, -400, 540, H + 400)); wgrad(c, [(0, (120, 180, 240)), (.55, (250, 230, 170)), (1, (130, 170, 90))], -320, H + 320); c.restore()
    c.save(); c.clipRect(R(540, -400, W + 400, H + 400)); wgrad(c, [(0, (10, 14, 50)), (.55, (50, 60, 120)), (1, (40, 60, 50))], -320, H + 320)
    for i in range(80): c.drawCircle(r.uniform(560, 1380), r.uniform(-300, 900), r.uniform(1.5, 4), fill((255, 248, 220), r.uniform(.4, 1)))
    c.restore()
    glow(c, 140, 380, 300, (255, 230, 140), .7); c.drawCircle(140, 380, 110, fill((255, 220, 90)))
    moon(c, 900, 380, 90)
    mountains(c, r, 1100, 380, (110, 120, 150), (240, 244, 255)); mountains(c, r, 1260, 220, (70, 110, 80), False)
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((90, 140, 70)))
    c.drawPath(smooth([(380, 1360), (300, 1600), (620, 1850), (420, H + 320), (760, H + 320), (900, 1850), (560, 1600), (520, 1360)]), fill((120, 180, 230)))
    for i in range(16):
        x = r.choice([r.uniform(-300, 250), r.uniform(850, 1380)]); y = r.uniform(1380, 2100)
        c.drawLine(x, y, x, y - 90, line((90, 60, 40), 14)); c.drawCircle(x, y - 120, 60, fill(mix((40, 110, 60), (80, 150, 70), r.random())))
    c.drawRect(R(540, -400, W + 400, H + 400), fill((10, 20, 60), .25))
def p_bhor(c):
    """Golden dawn over Ayodhya: the rising sun, palace towers with domes, a stone terrace."""
    r = random.Random(5202); wgrad(c, [(0, (230, 120, 90)), (.45, (255, 200, 120)), (.75, (255, 236, 190)), (1, (220, 180, 130))], -320, H + 320)
    glow(c, 540, 900, 700, (255, 240, 180), .8); c.drawCircle(540, 900, 220, fill((255, 236, 150)))
    for i in range(16):
        a = pi * (i / 15); c.drawPath(poly([(540, 900), (540 + cos(a - .04) * 2600, 900 - sin(a - .04) * 2600), (540 + cos(a + .04) * 2600, 900 - sin(a + .04) * 2600)]), fill((255, 250, 220), .1))
    for x, h in ((-160, 620), (60, 460), (250, 380), (830, 380), (1020, 470), (1230, 600)):
        c.drawRect(R(x - 80, 1300 - h, x + 80, 1300), fill((230, 180, 130))); c.drawCircle(x, 1300 - h, 80, fill((240, 190, 110)))
        c.drawLine(x, 1300 - h - 80, x, 1300 - h - 170, line((150, 90, 40), 6)); c.drawPath(poly([(x, 1300 - h - 170), (x + 60, 1300 - h - 150), (x, 1300 - h - 130)]), fill((240, 110, 40)))
        for k in range(3): c.drawRect(R(x - 20, 1300 - h + 60 + k * 110, x + 20, 1300 - h + 120 + k * 110), fill((170, 100, 70)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((236, 214, 176)))
    for y in (1380, 1500, 1680, 1900): c.drawLine(-320, y, W + 320, y, line((200, 170, 130), 4, .6))
def p_raat(c):
    """Night among dark rocks: blue moonlight, jagged crags, a stony ground."""
    r = random.Random(5203); wgrad(c, [(0, (6, 8, 30)), (.6, (40, 40, 90)), (1, (30, 26, 50))], -320, H + 320)
    for i in range(120): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 1000), r.uniform(1.5, 3.5), fill((240, 240, 255), r.uniform(.3, .9)))
    moon(c, 820, 360, 100)
    for x, h in ((-100, 700), (150, 480), (420, 300), (700, 420), (980, 640), (1200, 520)):
        shape(c, poly([(x - 200, 1420), (x - 90, 1420 - h * .7), (x - 20, 1420 - h), (x + 60, 1420 - h * .8), (x + 200, 1420)]), mix((40, 36, 70), (70, 60, 100), r.random()), 4)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((50, 44, 64)))
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(40, 110), r.uniform(14, 30)), (70, 62, 86), 3)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
G = GY + 40
def s_hook(c, t, D, tk, T):
    """Vishnu big in the blue heavens, facing us, face below the hook text; the discus spins beside his raised hand."""
    u = ss(t / D); z = 1.0 + .1 * u; cam(c, z, 540, hy(z, G - 840, 660)); bg(c, "vaikunth", p_vaikunth, 0, -40 * u)
    g = ss((t - .2) / .8)
    glow(c, 540, G - 480, 520 + 30 * sin(T * 2), (255, 230, 160), .45)
    front(c, "vishnu", 540, G + 6 * sin(T * 1.6), 1.12, T, sit=0, arms=("rest", "abhay", .4 + .6 * g), mood="n", shadow=False)
    chakra(c, 880, G - 560 + 12 * sin(T * 2), .8, T, g)
    petals(c, T, 14, 5201)
    vig(c)
def s_vachan(c, t, D, tk, T):
    """Hermitage: Sanatkumar on his stone seat raises a blessing hand; kneeling Ravan lifts his head, eager."""
    u = ss(t / D); z = .94 + .06 * u; cam(c, z, 590 - 20 * u, hy(z, G - 720, 620)); bg(c, "ashram", p_ashram, 0, -30 * u)
    glow(c, 880, SEAT - 300, 380 + 20 * sin(T * 2), (255, 240, 190), .5)
    sanat_seated(c, T, 880, .9, arms=("knees", "abhay", ss((t - .3) / .5)), mood="happy")
    k = ss((t - .8) / .6)
    stand(c, "ravan", "kneel", 330, T, .88, 1, G + 20, weapon=False, mood="happy" if k > .5 else "n", head=16 - 22 * k + 3 * sin(T * 1.5), a1u=40 + 15 * k, a1f=120 - 20 * k, a2u=30, a2f=80, lean=12 - 8 * k)
    vedi(c, 640, G + 120, T, .7)
    vig(c)
def s_pehchaan(c, t, D, tk, T):
    """Close-up: Ravan, kneeling, asks with his hand: what does he look like?"""
    u = ss(t / D); z = 1.45 + .1 * u; cam(c, z, 500, hy(z, G - 600, 640)); bg(c, "ashram", p_ashram, -120, -30 * u)
    glow(c, 900, SEAT - 300, 360, (255, 240, 190), .4)
    stand(c, "ravan", "kneel", 480, T, 1.0, 1, G + 20, weapon=False, talk=tk.get("RV", 0), mood="n", head=4 + 3 * sin(T * 1.3), a1u=58, a1f=108, a2u=30, a2f=80, lean=8)
    vig(c)
def s_sarvatra(c, t, D, tk, T):
    """Sanatkumar close, speaking; then the whole world at once (day and night, mountains, river) under a slow pan."""
    cut = D * .32
    if t < cut:
        u = ss(t / cut); z = 1.6 + .08 * u; cam(c, z, 540, SEAT - 200); bg(c, "ashram", p_ashram, 60, -30 * u)
        glow(c, 540, SEAT - 300, 380, (255, 240, 190), .5)
        sanat_seated(c, T, 540, 1.0, arms="talk", talk=tk.get("SK", 0), mood="happy")
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.25 - .2 * u; cam(c, z, 420 + 200 * u, 1100 - 150 * u); bg(c, "jagat", p_jagat)
        r = random.Random(5204)
        for i in range(8):   # birds crossing the sky
            x = (r.uniform(-200, 1200) + T * 120) % 1500 - 200; y = r.uniform(500, 900) + 20 * sin(T * 3 + i); f = 14 * sin(T * 9 + i)
            c.drawPath(smooth([(x - 26, y - f), (x, y), (x + 26, y - f)], False), line((40, 40, 50), 5))
        leaves(c, T, 8, 5205)
    vig(c)
def s_roop(c, t, D, tk, T):
    """Close on Vishnu, cloud-dark, yellow-robed, facing us; Lakshmi beside him with folded hands; one soft glow."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 560, hy(z, G - 840, 520)); bg(c, "vaikunth", p_vaikunth, -40, -40 * u)
    glow(c, 420, G - 500, 480 + 20 * sin(T * 2), (255, 230, 160), .4)
    a = ss((t - .8) / .7)
    c.saveLayer(None, skia.Paint(Alphaf=a)); front(c, "lakshmi", 800, G + 4 * sin(T * 1.4 + 1), .9, T, sit=0, arms="namaste", mood="happy", shadow=False); c.restore()
    front(c, "vishnu", 400 - 40 * a, G + 6 * sin(T * 1.6), 1.1, T, sit=0, arms=("rest", "abhay", .6 + .3 * sin(T * 1.2)), mood="happy", shadow=False)
    petals(c, T, 18, 5206)
    vig(c)
def s_darshan(c, t, D, tk, T):
    """Sanatkumar close: none can see Him; then Ravan close, frowning, listening hard."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.55 + .1 * u; cam(c, z, 540, SEAT - 190); bg(c, "ashram", p_ashram, -60, -30 * u)
        glow(c, 540, SEAT - 300, 380, (255, 240, 190), .5)
        sanat_seated(c, T, 540, 1.0, arms="talk", talk=tk.get("SK", 0), mood="n")
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.5 + .12 * u; cam(c, z, 480, hy(z, G - 600, 640)); bg(c, "ashram", p_ashram, -140, -30 * u)
        stand(c, "ravan", "kneel", 480, T, 1.0, 1, G + 20, weapon=False, mood="angry", head=-6 + 6 * ss(t2 / .6) + 2 * sin(T * 2), a1u=30, a1f=90, a2u=26, a2f=80, lean=4)
    vig(c)
def s_ram(c, t, D, tk, T):
    """The prophecy: golden dawn over Ayodhya, Ram big, facing us, raising a blessing hand; the sun glows behind him."""
    u = ss(t / D); z = 1.05 + .12 * u; cam(c, z, 540, hy(z, G - 800, 560)); bg(c, "bhor", p_bhor, 0, -30 * u)
    up = ss(t / 1.2)
    c.saveLayer(None, skia.Paint(Alphaf=up))
    front(c, "ram", 540, G + 40 * (1 - up), 1.12, T, sit=0, arms=("rest", "abhay", ss((t - 1.6) / .6)), mood="happy", shadow=False)
    c.restore()
    petals(c, T, 22, 5207)
    vig(c)
def s_sita(c, t, D, tk, T):
    """Ram and Sita face each other in the dawn light, Sita with folded hands, together like the sun and its rays."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540, hy(z, G - 800, 560)); bg(c, "bhor", p_bhor, 40, -30 * u)
    a = ss(t / .8)
    stand(c, "ram", "stand", 330, T, 1.0, 1, G + 20, weapon=False, mood="happy", head=2 + 3 * sin(T * 1.2), a1u=40, a1f=96)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    stand(c, "sita", "namaste", 780 + 60 * (1 - a), T, .94, -1, G + 20, weapon=False, mood="happy", head=4 + 3 * sin(T * 1.4))
    c.restore()
    petals(c, T, 30, 5208)
    vig(c)
def s_bhatak(c, t, D, tk, T):
    """Night among the rocks: Ravan walks, stops, thinks; his face turns grim with resolve; embers drift."""
    u = ss(t / D); z = 1.02 + .08 * u; cam(c, z, 560, hy(z, G - 800, 600)); bg(c, "raat", p_raat, -40 * u, -30 * u)
    if t < D * .55: walk(c, "ravan", 400, 660, t, .05, D * .55, 1.0, 1, G + 20, weapon=False, mood="n", head=8 + 3 * sin(T * 1.3))
    else:
        k = ss((t - D * .55) / .5)
        stand(c, "ravan", "stand", 660, T, 1.0, -1 if k > .5 else 1, G + 20, weapon=False, mood="angry", head=10 - 18 * k, a1u=30 + 30 * k, a1f=90 + 20 * k)
    embers(c, T, 22)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Ayodhya court, Ram on the throne facing us; Agastya beside him tells the tale."""
    u = ss(t / D); z = 1.05 + .06 * u; cam(c, z, 560, 1000 + 20 * u); bg(c, "sabha", p_sabha)
    seated(c, "ram", T, x=540, s=.94, arms=("knees", "abhay", ss((t - 1.2) / .5)), mood="happy")
    stand(c, "agastya", "stand", 900, T, .95, -1, GY + 40, weapon=False, talk=.5 + .5 * sin(T * 4), mood="happy", head=2 + 3 * sin(T * 1.3), a1u=50, a1f=110)
    petals(c, T, 24, 5209)
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "जिन्हें देवता भी नहीं देख पाते, वो विष्णु रावण से किस रूप में मिलेंगे?", "Jinhe devta bhi nahi dekh paate, woh *Vishnu* Ravan se *kis roop* mein milenge?", pad=.12),
 L("vachan", "N", (S, "+6%", "+0Hz"), "ऋषि सनत्कुमार ने रावण से कहा: तुम्हारा वो महायुद्ध ज़रूर होगा, थोड़ा रुको!", "Rishi *Sanatkumar* ne Ravan se kaha: tumhara woh *mahayuddh* zaroor hoga, thoda ruko!", pad=.12),
 L("pehchaan", "RV", (M, "+6%", "-20Hz"), "ऋषिवर, उनकी पहचान बताओ! वो दिखते कैसे हैं?", "Rishivar, unki *pehchaan* batao! Woh dikhte *kaise* hain?", pad=.12),
 L("sarvatra", "SK", (M, "-6%", "+6Hz"), "वो हर जगह हैं: धरती, आकाश, पर्वत, नदियाँ, दिन-रात और काल में!", "Woh *har jagah* hain: dharti, aakaash, parvat, nadiyan, din-raat aur *kaal* mein!", pad=.12, pre=.3),
 L("roop", "SK", (M, "-8%", "+6Hz"), "मेघ जैसा श्याम रंग, बिजली जैसे पीले वस्त्र, और साथ सदा लक्ष्मी!", "*Megh* jaisa shyam rang, *bijli* jaise peele vastra, aur saath sada *Lakshmi*!", pad=.12),
 L("darshan", "SK", (M, "-4%", "+4Hz"), "पर उन्हें न देवता देख पाते, न असुर। सिर्फ़ वो, जिस पर वो प्रसन्न हों!", "Par unhe na *devta* dekh paate, na asur. Sirf woh, jis par woh *prasann* hon!", pad=.12),
 L("ram", "SK", (M, "-10%", "+6Hz"), "सतयुग के अंत में, नारायण मनुष्य बनेंगे: राजा दशरथ के पुत्र, राम!", "Satyug ke ant mein, Narayan *manushya* banenge: Raja Dashrath ke putra, *Ram!*", pad=.15, pre=.5),
 L("sita", "SK", (M, "-8%", "+6Hz"), "और लक्ष्मी, जनक की बेटी सीता बनेंगी। सूरज और किरण की तरह, दोनों सदा साथ!", "Aur Lakshmi, Janak ki beti *Sita* banengi. Suraj aur kiran ki tarah, dono *sada saath!*", pad=.12),
 L("bhatak", "N", (S, "-4%", "-2Hz"), "यह सुनकर रावण, राम से युद्ध के उपाय सोचता, इधर-उधर भटकने लगा।", "Yeh sunkar Ravan, *Ram se yuddh* ke upaay sochta, idhar-udhar *bhatakne* laga.", pad=.2, pre=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: अगस्त्य ने राम को बताया, यह कथा उन्हें किसने सुनाई!", "Agle bhaag mein: Agastya ne Ram ko bataya, yeh *katha* unhe kisne sunayi!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, vachan=2, pehchaan=1, sarvatra=2, roop=1, darshan=1, ram=3, sita=2, bhatak=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(52)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 400 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .15, boom(.8), .5); au.add(f, s + .3, au.bell(880, 2.6), .18)
        if n == "vachan": au.add(f, s + .4, au.bell(660, 2.4), .16)
        if n == "sarvatra": wh(s + D * .32, .25, .6)
        if n == "roop": au.add(f, s + .8, au.bell(784, 2.6), .2)
        if n == "darshan": au.add(f, s + D * .55, boom(.5), .3)
        if n == "ram": au.add(f, s + .1, boom(.9), .45); au.add(f, s + .3, au.bell(988, 3.0), .22)
        if n == "sita": au.add(f, s + .3, au.bell(1175, 2.4), .16)
        if n == "bhatak": au.add(f, s + D * .55, boom(.7), .4)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag052", LINES, SH, ("RAMAYAN  |  BHAAG 52", "VISHNU KA ROOP"), mus, fx)
