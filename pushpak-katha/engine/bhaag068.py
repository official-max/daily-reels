"""Ramayan bhaag 68 (Baal kaand, sarg 17): Vishnu having become Dasaratha's sons, Brahma tells the gods to support him
by taking birth as great beings of the monkey tribe: skilled in magic, swift as the wind, wise, equal in might to the
Lord, invincible. Indra creates Bali (Vali), the Sun Sugriva, Brihaspati Tara, Kuvera Gandhamadana, Vishvakarma Nala,
Agni Nila, the Ashvins Mainda and Dvivida, Varuna Sushena, Megha Sharabha, and Pavana Hanuman, whose body was hard as
a diamond, whose speed equalled an eagle's, and who excelled all in wisdom and power. Thousands of warriors are born
who can shake peaks, uproot trees and seize the clouds. Sugriva and Bali become the leaders of all the monkeys; these
heroes, born to assist Shri Rama, fill the earth.
(Jambavan from Brahma's yawn and the long list of names are left out: one event, short.)
Script: scripts/068.md. Hanuman, Vali, Sugriv, Brahma, Indra, Surya, Vayu, Dashrath, Kaushalya from the cast
(unchanged); the leaping vanar warriors are nameless (factory). 60 fps.
    python engine/bhaag068.py preview   -> out/preview_bhaag068.jpg
    python engine/bhaag068.py           -> out/sample_bhaag068.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, fly, speed, clouds, tree
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag024 import fade
from bhaag034 import hy
from bhaag046 import sunball
from bhaag050 import lotus_seat
from bhaag056 import hand
from bhaag066 import p_brahmalok
from bhaag067 import p_vanbhoomi, p_antah
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Hanuman", "Vali", "Sugriv", "Brahma", "Indra", "Surya", "Vayu", "Dashrath", "Kaushalya"): rig.CAST[n.lower()] = fa.make(BY[n])
for n in ("vali", "sugriv", "indra", "surya", "vayu", "dashrath", "kaushalya"): rig.CAST[n]["weapon"] = None
def minor(key, seed, **upd):
    sp = fa.auto("vanar", seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
minor("veer1", 6801, cloth=(200, 60, 50)); minor("veer2", 6802, cloth=(230, 160, 50)); minor("veer3", 6803, cloth=(60, 130, 120))

# ---------------- places, painted once
def p_shikhar(c):
    """A high mountain peak at dawn in a strong wind: blue-gold sky, torn clouds, a rocky crest in front."""
    from hanuman import sky
    r = random.Random(6811); sky(c, (40, 70, 140), (250, 200, 140), H); glow(c, 540, 900, 700, (255, 220, 160), .4)
    cloudbank(c, r, 10, 300, 900, (230, 220, 240), .45, .8, 1.8)
    mountains(c, r, 1150, 380, (90, 100, 150), (240, 244, 255)); mountains(c, r, 1300, 220, (70, 80, 120), None)
    shape(c, smooth([(-320, 1420), (100, 1330), (540, 1300), (980, 1340), (1400, 1420), (1400, H + 320), (-320, H + 320)]), (110, 90, 90), 6)
    for i in range(12): shape(c, oval(r.uniform(-300, 1380), r.uniform(1480, 2200), r.uniform(50, 120), r.uniform(20, 40)), (90, 72, 74), 3)
def p_aakash(c):
    """High in the sky: deep blue above, warm light below, banks of white cloud."""
    r = random.Random(6812); wgrad(c, [(0, (30, 70, 160)), (.5, (110, 170, 230)), (1, (255, 226, 190))], -320, H + 320)
    cloudbank(c, r, 14, 500, 1900, (255, 255, 255), .6, .8, 2.0)
def p_swarg(c):
    """Swarg: violet-gold sky, rays from above, a floor of shining clouds."""
    r = random.Random(6813); wgrad(c, [(0, (70, 40, 120)), (.45, (210, 130, 170)), (.7, (255, 210, 150)), (1, (255, 240, 220))], -320, H + 320)
    for i in range(12): q = -pi / 2 + (i - 5.5) * .18; c.drawPath(poly([(540, 200), (540 + cos(q - .03) * 1800, 200 + sin(q - .03) * 1800), (540 + cos(q + .03) * 1800, 200 + sin(q + .03) * 1800)]), fill((255, 240, 200), .08))
    for x in (-60, 1140):      # two golden gateway pillars of the gods
        c.drawRect(R(x - 50, 300, x + 50, 1400), fill((240, 190, 80))); c.drawRect(R(x - 64, 280, x + 64, 330), fill((255, 220, 120)))
    cloudbank(c, r, 18, 1350, 1600, (255, 248, 250), .95, 1.0, 1.8)
def p_parvat(c):
    """A wild mountain forest: steep green slopes, a grey cliff, tall trees, the morning haze."""
    from hanuman import sky
    r = random.Random(6814); sky(c, (150, 200, 230), (240, 240, 210), H); glow(c, 760, 500, 400, (255, 250, 220), .5)
    mountains(c, r, 900, 420, (150, 170, 180), (250, 252, 255)); mountains(c, r, 1100, 300, (100, 140, 100), None)
    shape(c, poly([(820, 1320), (900, 600), (1060, 520), (1400, 560), (1400, 1320)]), (130, 120, 120), 6)
    for x, h in ((-160, 700), (60, 520)): tree(c, x, 1320, h, r, (60, 120, 60))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((110, 140, 70)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawPath(poly([(x, y), (x + 8, y - 40), (x + 16, y)]), fill((80, 110, 50)))

# ---------------- things
G = GY + 40
def winds(c, T, n=14, seed=1, a=.5):
    """White wind streaks rushing past from left to right."""
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(200, 1800); l = r.uniform(160, 420); k = r.uniform(900, 1600); x = (r.uniform(0, 2200) + T * k) % 2200 - 500
        c.drawPath(smooth([(x, y), (x + l * .5, y - 14 * sin(T * 3 + i)), (x + l, y)], False), line((255, 255, 255), 5, a))
def leaves(c, T, n=12, seed=2):
    r = random.Random(seed)
    for i in range(n):
        k = r.uniform(500, 900); x = (r.uniform(0, 2000) + T * k) % 2000 - 400; y = r.uniform(300, 1700) + 60 * sin(T * 2 + i)
        c.save(); c.translate(x, y); c.rotate(T * 200 + i * 40); c.drawOval(R(-16, -7, 16, 7), fill((90, 160, 60))); c.restore()
def swirl(c, x, y, T, a=1., rr=300):
    """A whirl of wind around a person (Vayu's power): curved white strokes turning around x, y."""
    for i in range(6):
        q = T * 2.4 + i * pi / 3; r0 = rr * (.8 + .2 * sin(T * 2 + i))
        pts = [(x + cos(q + k * .12) * r0 * (1 + k * .02), y + sin(q + k * .12) * r0 * .55) for k in range(9)]
        c.drawPath(smooth(pts, False), line((240, 250, 255), 9, .7 * a))
def rock(c, x, y, k=1.):
    shape(c, smooth([(x - 120 * k, y + 40 * k), (x - 140 * k, y - 50 * k), (x - 60 * k, y - 120 * k), (x + 70 * k, y - 110 * k), (x + 140 * k, y - 30 * k), (x + 110 * k, y + 50 * k)]), (130, 120, 120), 6)
    c.drawPath(smooth([(x - 60 * k, y - 60 * k), (x + 10 * k, y - 30 * k), (x + 70 * k, y - 70 * k)], False), line((100, 90, 94), 5))
def dust(c, x, y, t, a=1.):
    r = random.Random(68)
    for i in range(10): q = (t * .8 + r.random()) % 1; c.drawCircle(x + r.uniform(-200, 200) * (.5 + q), y - 80 * q, 20 + 40 * q, fill((200, 180, 150), .4 * (1 - q) * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hanuman, big, facing us, on a mountain peak in a strong wind (face under the hook)."""
    u = ss(t / D); z = 1.42 + .12 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "shikhar", p_shikhar, 40 * u, -20 * u)
    winds(c, T, 10, 6821, .35)
    front(c, "hanuman", 540, y0, 1.02, T, sit=0, arms=("rest", "namaste", ss((t - .8) / .5)), mood="n", shadow=False)
    winds(c, T + 3, 6, 6822, .5); leaves(c, T, 10, 6823); vig(c)
def s_brahma(c, t, D, tk, T):
    """Brahma, close on his lotus, raises his hand and speaks to the gods."""
    u = ss(t / D); z = 1.5 + .1 * u; SEAT = 1150; cam(c, z, 540, hy(z, SEAT - 560, 640)); bg(c, "brahmalok", p_brahmalok, 0, -30 * u)
    lotus_seat(c, 540, SEAT)
    arms = ("knees", "talk", .5 + .4 * ss((t - .3) / .5) + .1 * sin(T * 1.4))
    front(c, "brahma", 540 + 6 * sin(T * .8), SEAT + 150 * 1.02, 1.02, T, sit=1, arms=arms, talk=tk.get("BR", 0), mood="n", shadow=False)
    petals(c, T, 8, 6831); vig(c)
def s_guna(c, t, D, tk, T):
    """Three vanar warriors leap through the sky, one after another, swift as the wind."""
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 1000); bg(c, "aakash", p_aakash, -60 * u)
    clouds(c, T, 260, 6, 6841, a=.35, y0=300, y1=1200); speed(c, T, 12, 6842)
    for i, (who, y, s) in enumerate((("veer2", 1380, 1.0), ("veer3", 1460, 1.08), ("veer1", 1400, 1.04))):
        q = (t - i * D * .3) / (D * .5)
        if not 0 < q < 1: continue
        x = -160 + 1400 * q; yy = y - 200 * sin(pi * q)
        stand(c, who, "leap", x, T, s, 1, yy, weapon=False, mood="angry", shadow=False, j=0, rot=-8 + 16 * q)
    clouds(c, T, 900, 3, 6843, a=.5, y0=1500, y1=1800); vig(c)
def s_janm(c, t, D, tk, T):
    """Indra appears (abhay); in golden light Vali stands beside him. Then Surya, and beside him Sugriv."""
    h = D * .5; i = 0 if t < h else 1; tl = t - i * h
    u = ss(tl / h); z = 1.2 + .06 * u; cam(c, z, 560, hy(z, G - 880 * 1.05, 520)); bg(c, "swarg", p_swarg, -80 * i - 30 * u)
    god, son = (("indra", "vali"), ("surya", "sugriv"))[i]
    if i: sunball(c, 900, 420, 90, T, .8)
    app = ss((tl - .4) / .7)
    front(c, god, 320, G + 20, 1.05, T, sit=0, arms=("rest", "abhay", ss(tl / .5)), mood="happy", shadow=False)
    if app < 1: glow(c, 800, G - 420, 120 + 260 * app, (255, 230, 160), .6 * sin(pi * min(1, app * 1.4)))
    fade(c, app, lambda: front(c, son, 800, G + 40, .92, T, sit=0, arms=("rest", "abhay" if i == 0 else "namaste", ss((tl - 1.0) / .5)), mood="happy", shadow=False))
    vig(c)
def s_hazaron(c, t, D, tk, T):
    """Mountain forest: one vanar lifts a great rock over his head, another tears a tree out; the ground shakes."""
    sx, sy = punchcam(t, [(1.0, .5), (D * .6, .4)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.04 + .06 * u; cam(c, z, 590, hy(z, G - 900, 420)); bg(c, "parvat", p_parvat, -40 * u)
    up = ss((t - .3) / .9)
    k1 = dict(a1u=40 + 135 * up, a1f=60 + 120 * up, a2u=30 + 140 * up, a2f=60 + 115 * up, head=-6 - 10 * up)
    stand(c, "veer1", "stand", 280, T, 1.1, 1, G + 70, weapon=False, mood="angry", **k1)
    hx, hy_ = hand("veer1", "stand", 280, G + 70, 1.1, 1, T, **k1)
    rock(c, hx + 20, hy_ - 60 + 30 * (1 - up), 1.3)
    pull = ss((t - D * .4) / 1.0)
    lift = 170 * pull; tx = 900
    if pull > 0: dust(c, tx, G + 60, t, pull)
    c.save(); c.translate(tx, G + 60 - lift); c.rotate(10 * pull + 3 * sin(T * 6) * (1 - pull)); c.translate(-tx, -(G + 60))
    for q in (-1, 0, 1): c.drawPath(smooth([(tx + q * 10, G + 50), (tx + q * 40, G + 90), (tx + q * 70, G + 120)], False), line((64, 44, 44), 12))   # roots
    tree(c, tx, G + 60, 400, random.Random(6851), (70, 150, 60)); c.restore()
    stand(c, "veer3", "stand", 660, T, 1.04, 1, G + 90, weapon=False, mood="angry", a1u=95 + 25 * pull, a1f=110, a2u=85 + 25 * pull, a2f=110, lean=-8 * pull, head=-6 - 6 * pull)
    dust(c, 280, G + 70, t, up * .6); vig(c)
def s_pavan(c, t, D, tk, T):
    """Payoff: Vayu, the wind god, raises his hand; a whirl of wind, and Hanuman appears; then close on Hanuman."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.18 + .06 * u; cam(c, z, 560, hy(z, G - 880 * 1.05, 520)); bg(c, "swarg", p_swarg, 60 - 30 * u)
        app = ss((t - .7) / .8)
        front(c, "vayu", 320, G + 20, 1.05, T, sit=0, arms=("rest", "abhay", ss(t / .5)), mood="happy", shadow=False)
        swirl(c, 800, G - 420, T, max(.2, sin(pi * min(1, app * 1.2))), 260 + 60 * app)
        fade(c, app, lambda: front(c, "hanuman", 800, G + 40, .95, T, sit=0, arms="namaste", mood="happy", shadow=False))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.55 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 560)); bg(c, "swarg", p_swarg, -40 * u)
        glow(c, 540, y0 - 500, 360 + 20 * sin(T * 2), (255, 236, 170), .35)
        front(c, "hanuman", 540, y0, 1.02, T, sit=0, arms=("namaste", "abhay", ss((q - .4) / .5)), mood="happy", shadow=False)
        petals(c, T, 14, 6861)
    vig(c)
def s_vajra(c, t, D, tk, T):
    """Hanuman flies fast and big through the clouds: a body hard as diamond, the speed of an eagle."""
    bg(c, "aakash", p_aakash, 60 - t * 40); clouds(c, T, 500, 7, 6871, a=.3); speed(c, T, 18, 6872)
    fly(c, T, 380 + 200 * ss(t / D), 1300, 1.3)
    clouds(c, T, 1300, 4, 6873, a=.45, y0=1400, y1=1800); vig(c)
def s_raja(c, t, D, tk, T):
    """Vali and Sugriv, kings of the vanars, facing us; the vanar host behind them; then close on the two brothers."""
    u = ss(t / D); z = 1.08 + .2 * u; cam(c, z, 540, hy(z, G - 900, 440 + 60 * u)); bg(c, "vanbhoomi", p_vanbhoomi, -30 * u)
    for i, (who, x) in enumerate((("veer1", 120), ("veer2", 540), ("veer3", 960), ("hanuman", 330), ("veer2", 760))):
        s = .56 if i < 3 else .62; yy = G - 160 if i < 3 else G - 100
        stand(c, who, "namaste" if (i + int(T)) % 3 else "hero", x, T + i, s, 1 if x < 540 else -1, yy, weapon=False, mood="happy", head=6 + 4 * sin(T * 2 + i))
    for who, x, ph in (("vali", 300, 0.), ("sugriv", 780, .6)):
        front(c, who, x, G + 60, .9, T + ph, sit=0, arms=("rest", "abhay", ss((t - .4 - ph) / .5)), mood="happy", shadow=False)
    petals(c, T, 14, 6881); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 18): in the moonlit palace, Kaushalya and Dashrath in a golden light; petals fall."""
    u = ss(t / D); z = 1.14 + .08 * u; cam(c, z, 540, hy(z, G - 900, 460)); bg(c, "antah", p_antah, -30 * u)
    glow(c, 540, G - 480, 300 + 260 * ss(t / 1.2) + 20 * sin(T * 2), (255, 236, 180), .45)
    front(c, "dashrath", 280, G + 40, .9, T, sit=0, arms=("rest", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False)
    front(c, "kaushalya", 790, G + 40, .92, T + .5, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), mood="happy", shadow=False)
    petals(c, T, 22, 6891); vig(c)

N = (S, "+2%", "+0Hz"); BR = (M, "-10%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "क्या आप जानते हैं, हनुमान के पिता कौन से देवता थे?", "Kya aap jaante hain, *Hanuman* ke pita kaun se *devta* the?", pad=.12),
 L("brahma", "BR", BR, "देवताओ! विष्णु की सहायता के लिए, वानर रूप में वीर पुत्र जन्मो!", "Devtao! Vishnu ki sahayata ke liye, *vanar roop* mein veer putra janmo!", pad=.12),
 L("guna", "N", (S, "+12%", "+2Hz"), "ऐसे वीर, जो हवा जैसे तेज़ हों, माया जानते हों, और अजेय हों!", "Aise veer, jo hawa jaise *tez* hon, maaya jaante hon, aur *ajey* hon!", pad=.12),
 L("janm", "N", (S, "+0%", "+2Hz"), "देवराज इंद्र से जन्मा वाली, और सूर्य देव से सुग्रीव।", "Devraj *Indra* se janma *Vali*, aur Surya dev se *Sugriv*.", pad=.15),
 L("hazaron", "N", (S, "+12%", "+0Hz"), "हज़ारों वानर जन्मे, जो पर्वत हिला दें, पेड़ उखाड़ दें, और बादल पकड़ लें!", "Hazaron vanar janme, jo *parvat* hila dein, ped ukhaad dein, aur *baadal* pakad lein!", pad=.12),
 L("pavan", "N", (S, "-8%", "+2Hz"), "पर सबसे बुद्धिमान और बलवान था... पवन देव का पुत्र, हनुमान!", "Par sabse *buddhimaan* aur balwaan tha... *Pavan dev* ka putra, Hanuman!", pad=.15, pre=.5),
 L("vajra", "N", (S, "+10%", "+4Hz"), "शरीर हीरे जैसा कठोर, और गति बाज़ जैसी!", "Sharir *heere* jaisa kathor, aur gati *baaz* jaisi!", pad=.12),
 L("raja", "N", (S, "-4%", "+0Hz"), "वाली और सुग्रीव बने सब वानरों के राजा। ये सब वीर जन्मे थे, श्री राम की सहायता के लिए।", "*Vali* aur *Sugriv* bane sab vanaron ke raja. Yeh sab veer janme the, *Shri Ram* ki sahayata ke liye.", pad=.2),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: अयोध्या में जन्मे राम, लक्ष्मण, भरत और शत्रुघ्न!", "Agle bhaag mein: Ayodhya mein janme *Ram*, Lakshman, Bharat aur Shatrughna!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, brahma=1, guna=3, janm=2, hazaron=3, pavan=2, vajra=3, raja=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .16), (82.4, .12), (110, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 370, 440]; r = random.Random(68)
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
    wind = lambda t, g=.14, d=2.0: au.add(f, t, au.band(au.noise(d), 300, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": wind(s, .16, 3.0); au.add(f, s + .2, au.bell(784, 2.4), .16)
        if n == "brahma": au.add(f, s + .2, au.bell(660, 2.5), .18)
        if n == "guna":
            for k in range(3): wh(s + .2 + k * D * .22, .3, .5)
        if n == "janm": au.add(f, s + .5, au.bell(587, 1.8), .14); au.add(f, s + D * .5 + .5, au.bell(784, 1.8), .14)
        if n == "hazaron": au.add(f, s + 1.0, boom(1.0), .3); au.add(f, s + D * .6, boom(1.0), .3)
        if n == "pavan": wind(s + .5, .2, 2.0); au.add(f, s + D * .55, boom(1.0), .2); au.add(f, s + D * .55 + .1, au.bell(880, 2.6), .18)
        if n == "vajra": wind(s, .22, D)
        if n == "raja": au.add(f, s + .4, au.bell(523, 2.4), .14)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2); au.add(f, s + .4, boom(1.0), .25)
if __name__ == "__main__": run("bhaag068", LINES, SH, ("RAMAYAN  |  BHAAG 68", "VANAR VEERON KA JANM"), mus, fx)
