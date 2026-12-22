"""Ramayan bhaag 64 (Baal kaand, sarg 13): The next spring Dasaratha bows to Vasishtha and asks his guru to complete the
sacrifice so that no interference takes place. Vasishtha agrees, has bricks brought in thousands and dwellings built
for the guests, and tells Sumantra to invite all the righteous kings, first Janaka of Mithila (then Kashi, Kaikeya,
Lomapada of Anga, Magadha and others). He warns the workers: let nothing be presented without due respect, even in
jest; gifts given with contempt destroy the giver. The kings arrive with gems; at an auspicious hour the king goes to
the sacrificial ground, Rishyasringa is elected chief priest and the king with his queens takes the first initiations.
Script: scripts/064.md. Dashrath, Vasishtha, Sumantra, Rishyashring, Lompad from the cast (unchanged). The second king,
the workers and the queens are nameless (factory). 60 fps.
    python engine/bhaag064.py preview   -> out/preview_bhaag064.jpg
    python engine/bhaag064.py           -> out/sample_bhaag064.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, pillar, lamp, arch, gate_arc
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag035 import blossoms
from bhaag056 import tower, flag, GOLDC
from bhaag057 import kund, house
from bhaag059 import mandap, ashva, rani
from bhaag063 import p_yagyaraat
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("vasishtha", "Vasishtha"), ("sumantra", "Sumantra"), ("rishyashring", "Rishyashring"), ("lompad", "Lompad")):
    rig.CAST[k] = fa.make(BY[n])
def person(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", skin="wheat", hair="short", beard="moustache", crown="turban",
              tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[60, 140, 200], edge=[250, 200, 70], jewel=[220, 60, 80],
              weapon="none", pose="stand", size=1.0); sp.update(k); rig.CAST[key] = fa.make(sp); rig.CAST[key]["weapon"] = None
person("raja2", age="old", beard="short", hair_rgb=[210, 206, 200], crown="tall", top="robe", lower="long", cloth=[40, 120, 90], edge=GOLDC, jewel=[230, 60, 60], skin="brown")
person("karigar1", crown="none", hair="short", beard="stubble", top="uttariya", cloth=[230, 150, 60], edge=[240, 230, 210], skin="brown", build="strong")
person("karigar2", crown="turban", beard="moustache", cloth=[80, 130, 190], edge=[240, 230, 210], skin="wheat")

# ---------------- places, painted once
def p_bhoomi(c):
    """The yagya ground on the Saryu by day: blue river, a row of saffron pavilions, new guest houses, flags, swept sand."""
    r = random.Random(6411); wgrad(c, [(0, (110, 170, 240)), (.4, (250, 236, 200)), (1, (236, 206, 150))], -320, H + 320)
    c.drawRect(R(-320, 860, W + 320, 960), fill((90, 150, 200)))
    for i in range(12): y = 875 + r.uniform(0, 70); x = r.uniform(-300, 1380); c.drawLine(x, y, x + r.uniform(40, 120), y, line((210, 235, 250), 4, .7))
    c.drawRect(R(-320, 960, W + 320, H + 320), fill((232, 204, 150)))
    for x, w, h, wall in ((-140, 120, 230, (240, 220, 190)), (1220, 120, 230, (236, 210, 180))): house(c, x, 1150, w, h, wall)
    mandap(c, 180, 1120, .62); mandap(c, 540, 1080, .5, (240, 190, 40)); mandap(c, 900, 1120, .62)
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(1180, 2200), r.uniform(4, 9), fill((210, 180, 120), .7))
def p_kaksh(c):
    """The guru's hall in the palace: cool teal walls, a carved wooden doorway, a hanging brass bell, lamps on stands."""
    wgrad(c, [(0, (30, 70, 80)), (.55, (90, 150, 140)), (1, (170, 190, 160))], -320, H + 320)
    c.drawRect(R(300, 420, 780, 1240), fill((120, 70, 40))); arch(c, 540, 1240, 200, 760, (210, 150, 80))
    c.save(); c.clipRect(R(360, 520, 720, 1240)); wgrad(c, [(0, (250, 230, 190)), (1, (200, 220, 160))], 520, 1240); c.restore()
    for x in (-120, 1200): pillar(c, x, 300, 1260, 50, (120, 160, 150), GOLDC)
    c.drawLine(540, 200, 540, 380, line((150, 110, 50), 5)); shape(c, smooth([(500, 470), (510, 390), (540, 370), (570, 390), (580, 470)]), (220, 170, 60), 4)
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((150, 120, 90)))
    for i in range(8): c.drawLine(-320, 1280 + i * 100, W + 320, 1280 + i * 100, line((130, 100, 76), 3))
    for x in (130, 950): lamp(c, x, 560)
def p_nirmaan(c):
    """The building site: piles of red bricks, bamboo scaffolds round half-built walls, the river glinting far behind."""
    r = random.Random(6412); wgrad(c, [(0, (140, 190, 240)), (.45, (250, 226, 190)), (1, (210, 170, 120))], -320, H + 320)
    c.drawRect(R(-320, 900, W + 320, 960), fill((100, 160, 200)))
    c.drawRect(R(-320, 960, W + 320, H + 320), fill((206, 170, 120)))
    for x0, w, h in ((-240, 300, 260), (720, 300, 200)):
        for j in range(int(h / 30)):
            for i in range(int(w / 60)): c.drawRect(R(x0 + i * 60 + (30 if j % 2 else 0), 1150 - (j + 1) * 30, x0 + i * 60 + 56 + (30 if j % 2 else 0), 1150 - j * 30 - 4), fill((176, 80, 56)))
        for i in range(4): c.drawLine(x0 + i * w / 3, 1150, x0 + i * w / 3, 1150 - h - 120, line((170, 140, 80), 8))
        for j in range(3): c.drawLine(x0 - 20, 1150 - j * 110 - 60, x0 + w + 20, 1150 - j * 110 - 60, line((170, 140, 80), 6))
    for px, n in ((360, 5), (1180, 4)):
        for j in range(n):
            for i in range(n - j): c.drawRect(R(px + i * 64 + j * 32, 1240 - (j + 1) * 34, px + i * 64 + j * 32 + 60, 1240 - j * 34 - 4), fill(mix((170, 70, 50), (200, 100, 70), r.random())))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1260, 2200), r.uniform(4, 9), fill((180, 140, 100), .7))
def p_nagardwar(c):
    """The east gate of Ayodhya: a tall golden arch on red-stone walls, towers, a broad road strewn with flowers."""
    r = random.Random(6413); wgrad(c, [(0, (120, 170, 230)), (.45, (250, 220, 180)), (1, (220, 180, 130))], -320, H + 320)
    for x, h, w in ((-160, 640, 140), (1240, 640, 140)): tower(c, x, 1180, h, w, (210, 110, 80))
    c.drawRect(R(-320, 640, W + 320, 1180), fill((196, 96, 70)))
    shape(c, poly(gate_arc(300, 360, 540, 700, 1180)), (250, 200, 80), 6)
    c.drawPath(poly(gate_arc(240, 430, 540, 740, 1180)), fill((250, 236, 210)))
    for i in range(16): xx = 240 + i * 40; c.drawCircle(xx, 400 + abs(i - 7.5) * 14, 12, fill((255, 140, 30) if i % 2 else (230, 50, 60)))
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((226, 196, 150)))
    c.drawPath(poly([(300, 1180), (780, 1180), (1100, H + 320), (-20, H + 320)]), fill((236, 214, 176)))
    for i in range(70): c.drawCircle(r.uniform(-300, 1380), r.uniform(1200, 2300), r.uniform(5, 9), fill((255, 120, 60) if i % 3 else (255, 220, 60), .85))

# ---------------- things
G = GY + 40
def gems(c, x, y, T, k=1.):
    """A gold plate heaped with gems that twinkle."""
    shape(c, oval(x, y, 90 * k, 22 * k), GOLDC, 4)
    for i, (dx, dy, rgb) in enumerate(((-40, -14, (220, 40, 60)), (0, -24, (60, 180, 230)), (36, -12, (60, 200, 110)), (-14, -36, (250, 250, 255)), (18, -40, (220, 40, 60)))):
        cx, cy = x + dx * k, y + dy * k; c.drawPath(poly([(cx, cy - 16 * k), (cx + 14 * k, cy), (cx, cy + 12 * k), (cx - 14 * k, cy)]), fill(rgb))
        tw = max(0., sin(T * 3 + i * 1.7)); c.drawCircle(cx + 4 * k, cy - 6 * k, 4 * k * (1 + tw), fill((255, 255, 255), .9))
def wall_rise(c, x0, base, u, w=420, rows=8):
    """A wall laid brick by brick as u goes 0..1."""
    n = int(u * rows * (w // 60) + .5); k = 0
    for j in range(rows):
        for i in range(w // 60):
            if k >= n: return
            ox = 30 if j % 2 else 0; c.drawRect(R(x0 + i * 60 + ox, base - (j + 1) * 34, x0 + i * 60 + ox + 56, base - j * 34 - 4), fill((186, 84, 58))); k += 1
def yupa(c, x, base, k=1.):
    """The carved sacrificial post with gold bands."""
    c.drawRect(R(x - 18 * k, base - 520 * k, x + 18 * k, base), fill((150, 96, 50)))
    for i in range(5): c.drawRect(R(x - 22 * k, base - (110 + i * 90) * k, x + 22 * k, base - (96 + i * 90) * k), fill(GOLDC))
    shape(c, poly([(x - 30 * k, base - 520 * k), (x, base - 580 * k), (x + 30 * k, base - 520 * k)]), GOLDC, 3)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Yagya ground: Vasishtha, big, facing us, grave, lifts his hand in warning; a plate of gems glitters before him."""
    u = ss(t / D); z = 1.52 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 640)); bg(c, "bhoomi", p_bhoomi, 30 * u, -20 * u)
    glow(c, 540, y0 - 560, 300 + 20 * sin(T * 2), (255, 230, 170), .25)
    front(c, "vasishtha", 540, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="angry", shadow=True)
    c.drawRect(R(790, y0 - 300, 870, y0 + 40), fill((150, 96, 50))); shape(c, poly([(760, y0 - 300), (900, y0 - 300), (880, y0 - 330), (780, y0 - 330)]), GOLDC, 4)
    gems(c, 830, y0 - 340, T, 1.1); vig(c)
def s_basant(c, t, D, tk, T):
    """The guru's hall: Dashrath bows low with folded hands before Vasishtha; the guru listens and nods."""
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 550, hy(z, G + 40 - 850, 420)); bg(c, "kaksh", p_kaksh, 20 - 40 * u)
    b = ss((t - .8) / .7)
    stand(c, "dashrath", "namaste", 300, T, 1.02, 1, G + 40, weapon=False, mood="sad", head=22 * b, lean=20 * b)
    n = ss((t - D * .55) / .4)
    stand(c, "vasishtha", "stand", 800, T, 1.04, -1, G + 40, weapon=False, mood="n", head=3 + 8 * abs(sin(T * 2.3)) * n, a1u=24, a1f=70)
    blossoms(c, T, 14, 6431); vig(c)
def s_vinti(c, t, D, tk, T):
    """Dashrath, close, facing us, pleads with his guru, then folds his hands."""
    u = ss(t / D); z = 1.66 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 580)); bg(c, "kaksh", p_kaksh, 30 - 50 * u)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .7 else ("talk", "namaste", ss((t - D * .7) / .4))
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=arms, talk=tk.get("DA", 0), mood="sad", shadow=True)
    vig(c)
def s_nirmaan(c, t, D, tk, T):
    """Building site: Vasishtha points the way; a new wall rises brick by brick, workers walk and hammer behind him."""
    u = ss(t / D); z = 1.0; cam(c, z, 540 - 60 * u, hy(z, G + 40 - 850, 430)); bg(c, "nirmaan", p_nirmaan, 40 - 80 * u)
    wall_rise(c, 600, G - 120, ss((t - .4) / (D - .8)), 420, 7)
    walk(c, "karigar2", 1300, 760, t, .2, D * .8, .8, -1, G - 110, A=50, mood="happy")
    hm = abs(sin(T * 5))
    stand(c, "karigar1", "stand", 1000, T, .82, -1, G - 60, weapon=False, mood="n", a1u=60 + 60 * hm, a1f=100 + 30 * hm, head=8)
    a = ss((t - .2) / .5)
    stand(c, "vasishtha", "talk", 260, T, 1.06, 1, G + 60, weapon=False, talk=tk.get("VA", 0), mood="happy", a1u=30 + 40 * a, a1f=80 + 40 * a)
    vig(c)
def s_nyota(c, t, D, tk, T):
    """The city gate: Vasishtha tells Sumantra to invite the kings; Sumantra bows, then hurries off through the gate."""
    u = ss(t / D); z = 1.04; cam(c, z, 540 + 40 * u, hy(z, G + 40 - 850, 420)); bg(c, "dwar", p_nagardwar, 20 - 40 * u)
    stand(c, "vasishtha", "talk", 280, T, 1.06, 1, G + 50, weapon=False, talk=tk.get("VA", 0), mood="n", a1u=34, a1f=90)
    go = D * .78
    if t < go:
        b = ss((t - .6) / .5) * (1 - ss((t - go + .4) / .3))
        stand(c, "sumantra", "namaste" if b > .3 else "stand", 790, T, 1.0, -1, G + 50, weapon=False, mood="n", head=4 + 14 * b + 5 * abs(sin(T * 2.1)), lean=8 * b)
    else:
        walk(c, "sumantra", 790, 1500, t, go, D + .6, 1.0, 1, G + 50, A=60, mood="happy")
    vig(c)
def s_chetavni(c, t, D, tk, T):
    """Payoff on the yagya ground: Vasishtha, close, facing us, grave, raises his hand in warning; a soft light behind."""
    u = ss(t / D); z = 1.68 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "bhoomi", p_bhoomi, -30 * u)
    glow(c, 540, y0 - 560, 340 * ss(t / .8) + 20 * sin(T * 2), (255, 220, 150), .3)
    arms = ("rest", "abhay", ss(t / .4)) if t < D * .4 else ("abhay", "talk", ss((t - D * .4) / .4)) if t < D * .75 else ("talk", "abhay", ss((t - D * .75) / .4))
    front(c, "vasishtha", 540, y0, 1.02, T, sit=0, arms=arms, talk=tk.get("VA", 0), mood="angry", shadow=True)
    vig(c)
def s_raja(c, t, D, tk, T):
    """The gate: King Lompad and another king walk in with plates of gems; flags flutter, petals fall."""
    u = ss(t / D); z = 1.0; cam(c, z, 600 - 80 * u, hy(z, G + 40 - 850, 420)); bg(c, "dwar", p_nagardwar, -20 + 40 * u)
    flag(c, 120, 700, T, 1.0); flag(c, 960, 700, T + 1, 1.0, (230, 50, 60))
    walk(c, "raja2", 1300, 760, t, 0, D * .9, .94, -1, G + 20, A=40, mood="happy")
    for i, gx in enumerate((300, 560)): gems(c, gx, G + 150, T + i, 1.4 * ss((t - .5 - i * .6) / .4))
    walk(c, "lompad", 1000, 380, t, .2, D * .85, 1.04, -1, G + 70, A=44, mood="happy")
    petals(c, T, 18, 6432); vig(c)
def s_diksha(c, t, D, tk, T):
    """Dusk at the yagya-shala: the fire leaps; Rishyashring, big, facing us, folds his hands; Dashrath and a queen bow."""
    u = ss(t / D); z = 1.04 + .05 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 470)); bg(c, "yagyaraat", p_yagyaraat, 20 - 30 * u)
    kund(c, 170, G + 40, T, .85, .3 + .5 * ss((t - 1.0) / .8))
    stand(c, "rani1", "namaste", 720, T, .84, -1, G - 30, weapon=False, mood="happy", head=6 + 4 * sin(T * 1.6))
    stand(c, "dashrath", "namaste", 900, T + .7, .96, -1, G + 10, weapon=False, mood="happy", head=8 + 6 * ss((t - .8) / .6))
    front(c, "rishyashring", 440, y0 + 40, 1.0, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .5)), mood="happy", shadow=True)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 14): the yagya ground by day, the decorated horse beside the sacrificial post, the fire leaping."""
    u = ss(t / D); z = 1.02 + .08 * u; cam(c, z, 560, hy(z, G - 640, 460)); bg(c, "bhoomi", p_bhoomi, 20 - 40 * u)
    yupa(c, 300, G + 10, 1.0)
    kund(c, 820, G + 60, T, .9, .5 + .5 * sin(T * 1.7) ** 2)
    ashva(c, 520, G + 20, 1.04, T, 1, False)
    petals(c, T, 14, 6433); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+8Hz"), "कैसा दान देने वाले को ही बर्बाद कर देता है? गुरु वसिष्ठ जानते थे!", "Kaisa *daan* dene wale ko hi barbaad kar deta hai? Guru *Vasishtha* jaante the!", pad=.12),
 L("basant", "N", (S, "-4%", "+0Hz"), "अगले साल फिर बसंत आया। पुत्र की आस में राजा दशरथ गुरु वसिष्ठ के आगे झुके।", "Agle saal phir *basant* aaya. Putra ki aas mein Raja *Dashrath* guru Vasishtha ke aage jhuke.", pad=.12),
 L("vinti", "DA", (M, "-6%", "-10Hz"), "गुरुदेव, आप ही मेरे गुरु हैं। यज्ञ पूरा कराइए, कोई विघ्न न आए!", "Gurudev, aap hi mere *guru* hain. Yagya poora karaiye, koi *vighn* na aaye!", pad=.12),
 L("nirmaan", "VA", (M, "+6%", "-16Hz"), "ऐसा ही होगा! हज़ारों ईंटें लाओ, मेहमानों के लिए सुंदर घर बनाओ!", "Aisa hi hoga! *Hazaaron eetein* laao, mehmaanon ke liye sundar *ghar* banao!", pad=.12),
 L("nyota", "VA", (M, "+4%", "-16Hz"), "सुमंत्र, सब धर्मी राजाओं को न्योता दो। सबसे पहले मिथिला के राजा जनक को!", "Sumantra, sab dharmi *rajaon* ko nyota do. Sabse pehle Mithila ke Raja *Janak* ko!", pad=.15),
 L("chetavni", "VA", (M, "-10%", "-18Hz"), "ध्यान रहे! किसी को कुछ भी अपमान से मत देना, हँसी में भी नहीं। ऐसा दान देने वाले का ही नाश करता है!", "Dhyaan rahe! Kisi ko kuch bhi *apmaan* se mat dena, hansi mein bhi nahi. Aisa daan dene wale ka hi *naash* karta hai!", pad=.2, pre=.5),
 L("raja", "N", (S, "+8%", "+2Hz"), "दूर-दूर से राजा रत्न लेकर आए, अंग के राजा लोमपाद भी।", "Door-door se *raja* ratn lekar aaye, Ang ke Raja *Lompad* bhi.", pad=.12),
 L("diksha", "N", (S, "-8%", "+0Hz"), "शुभ नक्षत्र में ऋष्यशृंग मुख्य पुरोहित बने, और रानियों संग दशरथ ने यज्ञ की दीक्षा ली।", "Shubh *nakshatra* mein Rishyashring *mukhya purohit* bane, aur raaniyon sang Dashrath ne yagya ki *diksha* li.", pad=.15),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: अश्वमेध यज्ञ की अद्भुत विधि!", "Agle bhaag mein: *ashvamedh* yagya ki adbhut vidhi!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, basant=0, vinti=1, nirmaan=2, nyota=2, chetavni=3, raja=2, diksha=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(64)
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
        if n == "hook": au.add(f, s + .3, boom(1.0), .3); au.add(f, s + .5, au.bell(659, 2.0), .18)
        if n == "basant": au.add(f, s + .8, au.bell(523, 1.8), .12)
        if n == "vinti": au.add(f, s + D * .7, au.bell(440, 1.8), .12)
        if n == "nirmaan":
            for k in range(int(D / .4)): au.add(f, s + .4 + k * .4, au.band(au.noise(.06), 1200, 4000) * np.hanning(int(.06 * SR)), .22)
        if n == "nyota": wh(s + D * .78, .2, .6)
        if n == "chetavni": au.add(f, s, boom(1.0), .35); au.add(f, s + .5, au.bell(392, 2.6), .18)
        if n == "raja":
            for k in range(4): au.add(f, s + .3 + k * .5, au.bell(880 + k * 110, 1.2), .08)
        if n == "diksha": au.add(f, s + 1.0, au.band(au.noise(1.5), 200, 2000) * np.hanning(int(1.5 * SR)), .14); au.add(f, s + .5, au.bell(784, 2.4), .14)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag064", LINES, SH, ("RAMAYAN  |  BHAAG 64", "YAGYA KI SHURUAAT"), mus, fx)
