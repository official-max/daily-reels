"""Ramayan bhaag 53 (Uttar kaand, sarg 37e): Agastya says to Ram "Do you hear me!" and tells what he had heard: "It is on
this account that the vicious-souled Ravana stole Sita, the daughter of Janaka. Narada recounted this tale to me on the
summit of the Meru Mountain, in the presence of the Devas, Gandharvas, Siddhas, Ascetics and other great Beings."
Listening to it, the Rishis and Devas, with delighted hearts, their eyes shining like lotus flowers, said to Narada: "He
who listens to or relates this story with faith shall be blessed with sons and grandsons and be honoured in the Celestial
Region." (Next, sarg 37f: Ravan meets Narad.)
Script: scripts/053.md. Ravan, Agastya, Ram, Sita, Narad from the cast (unchanged); the listeners on Meru are nameless
(factory). 60 fps.
    python engine/bhaag053.py preview   -> out/preview_bhaag053.jpg
    python engine/bhaag053.py           -> out/sample_bhaag053.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, embers, GY, clouds
import factory as fa
from front import front, turn
import bhaag021                      # registers Narad's veena (fa.WEAPONS["veena"])
from bhaag001 import petals, p_sabha, seated, throne
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Agastya", "Ram", "Sita", "Narad"): rig.CAST[n.lower()] = fa.make(BY[n])
def _minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
_minor("deva", "sainik", 5301, crown="tall", top="uttariya", cloth=[250, 236, 210], edge=[255, 200, 60], beard="none")
_minor("gandharv", "sainik", 5302, crown="turban", top="uttariya", cloth=[120, 70, 190], edge=[255, 220, 120], beard="none")
_minor("siddh", "rishi", 5303, cloth=[250, 250, 245])
_minor("tapasvi", "rishi", 5304, cloth=[200, 110, 50])

# ---------------- places, painted once (new: lanka dusk, Meru summit, cloud sky; sabha from bhaag 1)
def p_lsham(c):
    """Lanka at a blood-red dusk: dark palace towers against a burning sky, a black stone terrace."""
    r = random.Random(5301); wgrad(c, [(0, (40, 6, 30)), (.45, (160, 30, 40)), (.7, (240, 110, 50)), (1, (60, 20, 30))], -320, H + 320)
    glow(c, 540, 1050, 600, (255, 140, 60), .5)
    for x, h in ((-200, 760), (20, 560), (200, 440), (380, 340), (700, 360), (880, 470), (1060, 600), (1260, 780)):
        c.drawRect(R(x - 70, 1360 - h, x + 70, 1360), fill((30, 8, 24)))
        c.drawPath(poly([(x - 80, 1360 - h), (x, 1360 - h - 160), (x + 80, 1360 - h)]), fill((30, 8, 24)))
        for k in range(3): c.drawRect(R(x - 14, 1360 - h + 60 + k * 120, x + 14, 1360 - h + 110 + k * 120), fill((255, 170, 70), .7))
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((40, 14, 30)))
    for y in (1420, 1540, 1720, 1960): c.drawLine(-320, y, W + 320, y, line((80, 30, 50), 4, .6))
def p_shikhar(c):
    """The summit of Meru above the clouds: a golden peak top, a white-gold sky, a sea of clouds below."""
    r = random.Random(5302); wgrad(c, [(0, (120, 150, 230)), (.45, (250, 226, 190)), (.75, (255, 244, 220)), (1, (240, 210, 150))], -320, H + 320)
    glow(c, 540, 700, 700, (255, 246, 210), .6)
    cloudbank(c, r, 10, 1000, 1240, (255, 255, 255), .8, .9, 1.6)
    mountains(c, r, 1300, 180, (236, 180, 80), False)
    c.drawPath(smooth([(-320, 1440), (100, 1380), (540, 1360), (980, 1380), (1400, 1440), (1400, H + 320), (-320, H + 320)]), fill((226, 168, 70)))
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(1480, 2200), r.uniform(40, 110), r.uniform(14, 30)), (206, 148, 60), 3)
    cloudbank(c, r, 8, 1700, 2000, (255, 255, 255), .7, .8, 1.4)
def p_akash(c):
    """Open sky of the next part: blue heights, big white clouds, a rocky earth far below."""
    r = random.Random(5303); wgrad(c, [(0, (60, 110, 200)), (.6, (170, 210, 240)), (1, (150, 140, 110))], -320, H + 320)
    cloudbank(c, r, 9, 300, 900, (255, 255, 255), .7, .8, 1.5)
    mountains(c, r, 1400, 260, (120, 110, 100), False)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((130, 116, 90)))
    for i in range(12): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(40, 110), r.uniform(14, 30)), (110, 98, 76), 3)

def notes(c, T, x, y, n=5, a=1.):
    """Little music notes rising from Narad's veena (beside him, never on his face)."""
    for i in range(n):
        k = (T * .5 + i / n) % 1; nx = x + 70 * sin(T * 1.6 + i * 2) + i * 18; ny = y - 380 * k
        al = a * sin(pi * k) * .9; c.drawCircle(nx, ny, 14, fill((120, 60, 140), al)); c.drawLine(nx + 12, ny, nx + 12, ny - 50, line((120, 60, 140), 5, al))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
G = GY + 40
def s_hook(c, t, D, tk, T):
    """Ravan big at a red Lanka dusk, facing us, face below the hook text; he lifts a hand, a secret on his mind."""
    u = ss(t / D); z = 1.04 + .12 * u; cam(c, z, 540, hy(z, G - 840, 660)); bg(c, "lsham", p_lsham, 0, -40 * u)
    g = ss((t - .3) / .8)
    glow(c, 540, G - 460, 520 + 30 * sin(T * 2), (255, 110, 50), .4)
    front(c, "ravan", 540, G + 6 * sin(T * 1.5), 1.12, T, sit=0, arms=("rest", "talk", g), mood="angry", shadow=False)
    embers(c, T, 26)
    vig(c)
def s_suno(c, t, D, tk, T):
    """Ayodhya court: Ram on the throne facing us; Agastya beside him, big, turns to him and speaks."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 680 + 30 * u, hy(z, GY - 760, 420)); bg(c, "sabha", p_sabha)
    seated(c, "ram", T, x=540, s=.94, arms=("knees", "namaste", ss((t - 1.4) / .5)), mood="happy")
    stand(c, "agastya", "stand", 960, T, 1.0, -1, GY + 40, weapon=False, talk=tk.get("AG", 0), mood="happy", head=2 + 3 * sin(T * 1.3), a1u=40, a1f=100)
    petals(c, T, 16, 5301)
    vig(c)
def s_narad(c, t, D, tk, T):
    """Agastya close (remembering); then Narad big on the golden summit of Meru, playing his veena, notes rising."""
    cut = D * .3
    if t < cut:
        u = ss(t / cut); z = 1.55 + .06 * u; cam(c, z, 760, hy(z, GY - 760, 470)); bg(c, "sabha", p_sabha, -60)
        stand(c, "agastya", "stand", 820, T, 1.05, -1, GY + 40, weapon=False, talk=tk.get("AG", 0), mood="n", head=-6 + 3 * sin(T * 1.3), a1u=40, a1f=100)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.2 + .1 * u; cam(c, z, 540, hy(z, G - 800, 520)); bg(c, "shikhar", p_shikhar, 0, -30 * u)
        glow(c, 540, G - 450, 460 + 20 * sin(T * 2), (255, 240, 190), .45)
        stand(c, "narad", "talk", 520, T, 1.1, 1, G, weapon=True, mood="happy", head=4 + 4 * sin(T * 1.7), a1u=50 + 8 * sin(T * 5), a1f=100 + 10 * sin(T * 5))
        notes(c, T, 760, G - 420, 5, ss(t2 / .5))
        clouds(c, T * 2, 300, 3, 5301, (255, 255, 255), .5, 1500, 1750)
    vig(c)
LISTEN = (("deva", 20, -1), ("gandharv", 230, -1), ("siddh", 860, 1), ("tapasvi", 1060, 1))
def listeners(c, T, t, y, s, mood="happy", nod=1., spread=None):
    for i, (who, x, sd) in enumerate(spread or LISTEN):
        d = 1 if x < 540 else -1
        stand(c, who, "namaste" if i % 2 else "stand", x, T + i, s, d, y, weapon=False, mood=mood, head=8 + 7 * nod * sin(T * 2.2 + i * 1.7), lean=4 + 3 * sin(T * 1.5 + i))
def s_sabha(c, t, D, tk, T):
    """Wide on the summit: Narad in the middle sings the tale; devas, a gandharva, a siddha and an ascetic listen and nod."""
    u = ss(t / D); z = .88 + .08 * u; cam(c, z, 540, hy(z, G - 640, 560)); bg(c, "shikhar", p_shikhar, 20, -30 * u)
    listeners(c, T, t, G + 30, .82)
    stand(c, "narad", "talk", 500, T, .92, 1, G + 10, weapon=True, mood="happy", head=4 + 4 * sin(T * 1.7), a1u=50 + 8 * sin(T * 5), a1f=100 + 10 * sin(T * 5))
    notes(c, T, 660, G - 420, 4, .8)
    vig(c)
def s_khil(c, t, D, tk, T):
    """Close on the listeners: delighted faces, a nod, lotus petals drift down; the camera slides across them (Narad off frame)."""
    u = ss(t / D); z = 1.3; cam(c, z, 200 + 680 * u, hy(z, G - 640, 460)); bg(c, "shikhar", p_shikhar, 0, -30)
    listeners(c, T, t, G + 30, .9, "happy", 1.4, (("deva", -20, 0), ("gandharv", 270, 0), ("siddh", 810, 0), ("tapasvi", 1100, 0)))
    petals(c, T, 30, 5302)
    vig(c)
def s_vardan(c, t, D, tk, T):
    """The deva, close, raises his hand and speaks the blessing; Narad, beside him, smiles and nods."""
    u = ss(t / D); z = 1.4 + .08 * u; cam(c, z, 520, hy(z, G - 720, 470)); bg(c, "shikhar", p_shikhar, -40, -30 * u)
    stand(c, "narad", "stand", 850, T, .98, -1, G + 20, weapon=True, mood="happy", head=8 + 6 * sin(T * 2.0))
    stand(c, "deva", "stand", 300, T, 1.08, 1, G + 20, weapon=False, talk=tk.get("DV", 0), mood="happy", head=2 + 3 * sin(T * 1.4), a1u=50, a1f=110)
    petals(c, T, 18, 5303)
    vig(c)
def s_raaz(c, t, D, tk, T):
    """Dark Lanka: Ravan listens, then turns grim; before him, in golden light, Ram with Sita rise like a vision."""
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, hy(z, G - 780, 520)); bg(c, "lsham", p_lsham, -30 * u, -30 * u)
    a = ss((t - .6) / 1.2); k = ss((t - D * .6) / .5)
    stand(c, "ravan", "stand", 220, T, 1.05, 1, G + 20, weapon=False, mood="angry" if k > .5 else "n", head=6 - 14 * k + 3 * sin(T * 1.3), a1u=30 + 25 * k, a1f=90 + 20 * k, lean=-4 * a)
    glow(c, 850, G - 420, 420 + 20 * sin(T * 2), (255, 220, 140), .55 * a)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    stand(c, "ram", "stand", 790, T, .95, -1, G + 20 - 30 * a, weapon=False, mood="happy", head=2 + 3 * sin(T * 1.2), a1u=40, a1f=96, shadow=False)
    c.restore()
    a2 = ss((t - 1.6) / 1.0)
    c.saveLayer(None, skia.Paint(Alphaf=a2))
    stand(c, "sita", "namaste", 960, T, .88, -1, G + 20 - 30 * a2, weapon=False, mood="happy", head=4 + 3 * sin(T * 1.4), shadow=False)
    c.restore()
    embers(c, T, 18)
    vig(c)
def s_kaaran(c, t, D, tk, T):
    """Payoff: Agastya, close, raises his hand and names the reason; then Ram on the throne, close, grave, bows his head."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.5 + .08 * u; cam(c, z, 760, hy(z, GY - 760, 470)); bg(c, "sabha", p_sabha, -60)
        stand(c, "agastya", "stand", 820, T, 1.05, -1, GY + 40, weapon=False, talk=tk.get("AG", 0), mood="angry", head=3 * sin(T * 1.3), a1u=60, a1f=120)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.6 + .1 * u; cam(c, z, 540, 640 + 20 * u); bg(c, "sabha", p_sabha)
        seated(c, "ram", T, x=540, s=.94, arms=("knees", "abhay", .2 + .3 * u), mood="sad")
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Narad comes down on a cloud with his veena; Ravan on the ground below looks up at him."""
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 560, 1000 + 20 * u); bg(c, "akash", p_akash, -30 * u)
    y = GY - 500 + 300 * ss(t / 2.5) + 14 * sin(T * 1.4)
    for i in range(5): c.drawCircle(60 + i * 70, y + 30 - abs(i - 2) * 16, 90, fill((255, 255, 255), .95))
    stand(c, "narad", "talk", 200, T, .9, 1, y, weapon=True, mood="happy", a1u=50 + 8 * sin(T * 5), a1f=100 + 10 * sin(T * 5), shadow=False)
    k = ss((t - 1.0) / .6)
    stand(c, "ravan", "stand", 870, T, 1.0, -1, GY + 40, weapon=False, mood="n", head=4 - 24 * k + 3 * sin(T * 1.3), a1u=30 + 20 * k, a1f=90)
    vig(c)

N = (S, "+2%", "+0Hz"); AG = (M, "-8%", "-14Hz"); DV = (M, "+2%", "+6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "क्या आप जानते हैं, रावण ने सीता को असल में क्यों चुराया था?", "Kya aap jaante hain, Ravan ne *Sita* ko asal mein *kyon* churaya tha?", pad=.12),
 L("suno", "AG", (M, "-4%", "-14Hz"), "राम, ध्यान से सुनिए! अब मैं वो कथा सुनाता हूँ, जो मैंने ख़ुद सुनी।", "Ram, *dhyaan* se suniye! Ab main woh katha sunata hoon, jo maine *khud* suni.", pad=.12),
 L("narad", "AG", (M, "-6%", "-14Hz"), "यह कथा मुझे देवर्षि नारद ने, मेरु पर्वत के शिखर पर सुनाई थी।", "Yeh katha mujhe Devarshi *Narad* ne, *Meru* parvat ke shikhar par sunayi thi.", pad=.12),
 L("sabha", "AG", (M, "-8%", "-14Hz"), "वहाँ देवता, गंधर्व, सिद्ध और तपस्वी, सब बैठे सुन रहे थे।", "Wahan *devta*, gandharv, siddh aur *tapasvi*, sab baithe sun rahe the.", pad=.12),
 L("khil", "N", (S, "-8%", "+2Hz"), "कथा सुनकर सबके मन खिल उठे, आँखें कमल जैसी चमकने लगीं।", "Katha sunkar sabke man *khil* uthe, aankhen *kamal* jaisi chamakne lagi.", pad=.12),
 L("vardan", "DV", DV, "जो यह कथा श्रद्धा से सुने या सुनाए, उसे पुत्र-पौत्र और स्वर्ग मिलेगा!", "Jo yeh katha *shraddha* se sune ya sunaye, use putra-pautra aur *swarg* milega!", pad=.15),
 L("raaz", "AG", (M, "-10%", "-14Hz"), "रावण ने सुना था: विष्णु, दशरथ के पुत्र राम बनेंगे, और लक्ष्मी, जनक की बेटी सीता!", "Ravan ne suna tha: Vishnu, Dashrath ke putra *Ram* banenge, aur Lakshmi, Janak ki beti *Sita*!", pad=.12, pre=.5),
 L("kaaran", "AG", (M, "-6%", "-18Hz"), "वो विष्णु से युद्ध चाहता था। इसी कारण, राम, उस दुष्ट रावण ने सीता को चुराया!", "Woh Vishnu se *yuddh* chahta tha. Isi kaaran, Ram, us dusht Ravan ne *Sita* ko churaya!", pad=.2, pre=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: जब रावण की भेंट हुई देवर्षि नारद से!", "Agle bhaag mein: jab Ravan ki *bhent* hui Devarshi *Narad* se!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, suno=1, narad=2, sabha=1, khil=1, vardan=2, raaz=2, kaaran=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(53)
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
        if n == "hook": au.add(f, s + .15, boom(.8), .5); au.add(f, s + .3, au.bell(660, 2.6), .16)
        if n == "suno": au.add(f, s + .3, au.bell(880, 2.2), .14)
        if n == "narad": wh(s + D * .3, .25, .6); au.add(f, s + D * .3 + .2, au.bell(1175, 2.4), .18)
        if n == "khil": au.add(f, s + .4, au.bell(988, 2.6), .16)
        if n == "vardan": au.add(f, s + .3, au.bell(784, 2.4), .16)
        if n == "raaz": au.add(f, s + .6, boom(.6), .35); au.add(f, s + .8, au.bell(988, 3.0), .2)
        if n == "kaaran": au.add(f, s + .1, boom(.9), .45); au.add(f, s + D * .55, boom(.5), .3)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag053", LINES, SH, ("RAMAYAN  |  BHAAG 53", "SITA HARAN KA KAARAN"), mus, fx)
