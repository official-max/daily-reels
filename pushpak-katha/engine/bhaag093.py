"""Ramayan bhaag 93 (Baal kaand, sarg 42): after Sagara's death the ministers make Amshuman king. Amshuman leaves the
kingdom to his son Dilipa and does severe austerities on a Himalayan peak for thirty-two thousand years, but Ganga does
not come down; he gives up his life. Dilipa, grieving for his great-uncles, finds no means; a son, Bhagiratha, is born to
him; after thirty thousand years Dilipa dies and goes to Indra's region. Bhagiratha, who has no heir, gives the kingdom to
his ministers and goes to the holy place Gokarna: arms raised, senses controlled, amid five fires in the hottest season,
eating once a month, for a thousand years. Brahma, pleased, comes with the devas: "ask for a boon." Bhagiratha, palms
joined: "let me offer the sons of Sagara water from the sacred stream; and let the line of Ikshvaku go on: grant me an
heir." Brahma: "may it be so; let your wish for a son be fulfilled. But when Ganga falls, the earth cannot bear her
force; none but Shiva can." Brahma speaks to Ganga too and goes back with the gods.
Script: scripts/093.md. Amshuman, Bhagirath, Brahma, Indra, Agni, Shiva from the cast (unchanged). Dilip appears only
here (DILIP below, not in the cast); the ministers are nameless (fa.auto).
    python engine/bhaag093.py preview   -> out/preview_bhaag093.jpg
    python engine/bhaag093.py           -> out/sample_bhaag093.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
import front as frontmod
from front import front, turn
from bhaag001 import throne, p_sabha, seated, sit_ground
from bhaag006 import cloudbank
from bhaag034 import hy
from bhaag085 import ganga, faded
from bhaag087 import p_kailash, lotus
from bhaag092 import p_himgiri
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Amshuman", "Bhagirath", "Brahma", "Indra", "Agni", "Shiva"):
    rig.CAST[n.lower()] = fa.make(BY[n])
DILIP = dict(name="Dilip", kind="human", sex="m", age="old", build="normal", skin=[226, 180, 140], hair="long", hair_rgb=[200, 196, 190],
             beard="short", crown="tall", tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[40, 120, 90], edge=[255, 210, 90],
             jewel=[220, 60, 80], weapon="none", pose="stand", size=1.0)
rig.CAST["dilip"] = fa.make(DILIP)
for i, sd in enumerate((31, 47)):
    sp = fa.auto("sainik", sd, CASTF, f"Mantri {i}"); sp.update(crown="turban", weapon="none", top="uttariya", lower="dhoti", cloth=[(120, 60, 140), (60, 90, 160)][i])
    rig.CAST[f"mantri{i}"] = fa.make(sp)
frontmod.ARMS.setdefault("up", ((-62, -30), (-70, -170)))   # both arms raised (tapasya), mirrored by front()

# ---------------- places
G = GY + 40
def p_gokarn(c):
    """Gokarna in the hottest season: a pale burning sky, bare ochre hills, cracked dry ground, a few leafless trees."""
    r = random.Random(9301); vgrad(c, [(0, (150, 160, 190)), (.3, (236, 196, 150)), (.55, (252, 216, 160)), (1, (190, 130, 80))], -320, H + 320)
    for k, (yb, colr) in enumerate(((1180, (206, 150, 100)), (1290, (180, 120, 76)))):
        pts = [(-320, yb + 300)]; x = -320
        while x < W + 320: pts += [(x + 140, yb - r.uniform(120, 300)), (x + 280, yb - r.uniform(0, 80))]; x += 280
        pts += [(W + 320, yb + 300)]; c.drawPath(smooth(pts), fill(colr))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((206, 150, 92)))
    for i in range(26):   # cracks in the dry earth
        x, y = r.uniform(-300, 1380), r.uniform(1420, 2200)
        c.drawPath(smooth([(x, y), (x + 40, y + r.uniform(-10, 10)), (x + 80, y + r.uniform(-14, 14))], False), line((160, 100, 60), 4, .7))
    for x, k in ((-120, 1.), (1180, .9), (980, .6)):   # leafless trees
        y = 1390; c.drawLine(x, y, x + 10 * k, y - 300 * k, line((110, 70, 50), 18 * k))
        for a, l in ((-.7, 140), (.6, 120), (-.3, 100), (.9, 90)): c.drawLine(x + 6 * k, y - 220 * k, x + (6 + l * sin(a)) * k, y - (220 + l * cos(a)) * k, line((110, 70, 50), 8 * k))
def p_gokarn_sky(c):
    """The same place when Brahma comes: the sky opens in soft gold and rose clouds."""
    p_gokarn(c); r = random.Random(9302)
    c.drawRect(R(-320, -320, W + 320, 1000), fill((255, 230, 200), .5))
    cloudbank(c, r, 8, 250, 760, (255, 236, 226), .7, .9, 1.4)

# ---------------- things
def fire(c, x, y, k, T, i=0):
    """A fire burning in a small stone ring."""
    h = (110 + 22 * sin(T * 9 + i * 2.1) + 10 * sin(T * 15 + i)) * k; w = 70 * k
    shape(c, smooth([(x - w, y), (x - w * .55, y - h * .55), (x - w * .1, y - h), (x + w * .2, y - h * .7), (x + w * .5, y - h * .85), (x + w, y)]), (240, 110, 30), 0)
    shape(c, smooth([(x - w * .55, y), (x - w * .2, y - h * .5), (x + w * .05, y - h * .72), (x + w * .4, y - h * .4), (x + w * .55, y)]), (255, 200, 60), 0)
    shape(c, smooth([(x - w * .22, y), (x, y - h * .32), (x + w * .22, y)]), (255, 246, 200), 0)
    for j in range(5): c.drawOval(R(x - w * 1.1 + j * w * .45, y - 12 * k, x - w * .7 + j * w * .45, y + 14 * k), fill((110, 96, 90)))
FIRES = ((-200, -60, .9), (-360, 40, 1.05), (200, -60, .9), (360, 40, 1.05), (0, 140, .8))   # (dx, dy, size) around the tapasvi
def five_fires(c, x, y0, T, k=1., front_=False):
    for i, (dx, dy, s) in enumerate(FIRES):
        if (dy > 0) == front_: fire(c, x + dx * k, y0 + dy * k, s * k, T, i)
def rock_seat(c, x, y, w):
    shape(c, smooth([(x - w, y + 30), (x - w * .9, y - 50), (x - w * .3, y - 80), (x + w * .5, y - 74), (x + w, y - 30), (x + w * 1.05, y + 30)]), (140, 130, 140), 5)
def hot_sun(c, x, y, r=90):
    glow(c, x, y, r * 3, (255, 250, 220), .55); c.drawCircle(x, y, r, fill((255, 252, 236)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: King Bhagirath, big and facing us, both arms raised in tapasya, between burning fires under a white sun."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.24 - .06 * u; y0 = G; s = 1.06
    cam(c, z, 540 + 20 * sin(u * 2), hy(z, y0 - 670 * s, 610)); bg(c, "gokarn", p_gokarn, -30 * u, 0)
    hot_sun(c, 800 - 60 * u, 470)
    look.light(c, 540, y0 - 200, (255, 150, 60), 640, .55)
    five_fires(c, 540, y0 - 20, T, 1.5)
    front(c, "bhagirath", 540, y0, s, T, sit=0, arms="up", mood="n", shadow=False)
    five_fires(c, 540, y0 - 20, T, 1.5, True)
    look.particles(c, "ember", T, 26, (100, 900, 1000, 1500), 931, .8); vig(c)
def s_amsh(c, t, D, tk, T):
    """Himalayan peak: King Amshuman sits on a rock in tapasya, palms joined; the light of the day fades (no Ganga)."""
    look.mood("din" if t < D * .55 else "sandhya"); look.sun(a=0); u = ss(t / D); z = 1.5 + .1 * u; y0 = 1450; s = 1.04
    cam(c, z, 540, hy(z, y0 - 540 * s, 620)); bg(c, "himgiri", p_himgiri, 30 * u, -20 * u)
    rock_seat(c, 540, y0 - 20, 300)
    front(c, "amshuman", 540, y0 - 30, s, T, sit=1, arms=("knees", "namaste", ss((t - .2) / .6)), mood="n" if t < D * .6 else "sad", shadow=False)
    c.drawRect(R(-400, -400, 1500, 2400), fill((20, 20, 60), .3 * ss((t - D * .6) / (D * .4))))
    vig(c)
def s_dilip(c, t, D, tk, T):
    """Ayodhya court: King Dilip on the throne, facing us, sad and lost in thought; lamps flicker beside the throne."""
    look.sun(a=0); u = ss(t / D); z = 1.78 + .1 * u; s = .94
    cam(c, z, 540, hy(z, sit_ground(s) - 560 * s, 640)); bg(c, "sabha", p_sabha, 0, 0)
    for i, x in enumerate((300, 780)): look.diya(c, x, 1100, 1.2, T, 930 + i)
    w = .5 + .5 * sin(T * 1.1)
    seated(c, "dilip", T, 540, s, arms=("knees", "talk", .3 * w), mood="sad")
    vig(c)
def s_raj(c, t, D, tk, T):
    """Bhagirath, now king, rises from the throne and walks down towards us between two bowing ministers."""
    look.sun(a=0); up = ss((t - .8) / .8); wk = ss((t - 1.5) / (D - 2.)); g0 = sit_ground(.94)
    ry = g0 + (GY + 60 - g0) * wk; rs = .94 + .14 * wk
    z = 1.3 - .12 * wk; cam(c, z, 540, hy(z, ry - 640 * rs, 600)); bg(c, "sabha", p_sabha, 0, 0)
    bw = ss((t - .4) / .6)
    for i, (who, x, d) in enumerate((("mantri0", 150, 1), ("mantri1", 930, -1))):
        stand(c, who, "namaste" if bw > .5 else "stand", x, T + i, .8, d, GY + 20, weapon=False, mood="n", lean=10 * bw, head=10 * bw + 4 * sin(T * 1.4 + i))
    front(c, "bhagirath", 540, ry, rs, T, sit=1 - up, arms=("knees", "rest", up), step=(t - 1.5) * 7 if 0 < wk < 1 else 0, mood="n", shadow=wk > .3)
    vig(c)
def s_tap(c, t, D, tk, T):
    """Gokarna: the tapasya goes on; the sun races across the sky again and again (the years pass), fires burn."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.05 + .12 * u; y0 = G; s = 1.0
    cam(c, z, 540, hy(z, y0 - 670 * s, 700)); bg(c, "gokarn", p_gokarn, 40 * u, 0)
    ph = (t / 1.3) % 1; hot_sun(c, -100 + 1280 * ph, 640 - 300 * sin(ph * pi), 70)
    look.light(c, 540, y0 - 200, (255, 150, 60), 700, .5)
    five_fires(c, 540, y0 - 20, T, 1.4)
    front(c, "bhagirath", 540, y0, s, T, sit=0, arms="up", mood="n", shadow=False)
    five_fires(c, 540, y0 - 20, T, 1.4, True)
    look.particles(c, "ember", T, 20, (100, 800, 1000, 1500), 932, .7); vig(c)
def s_brahma(c, t, D, tk, T):
    """After a thousand years Brahma comes down on his lotus through opening clouds, Indra and Agni behind him;
    Bhagirath lowers his arms and joins his palms."""
    look.sun(a=0); u = ss(t / D); z = 1.06 + .06 * u; y0 = G
    cam(c, z, 600, hy(z, y0 - 760, 520)); bg(c, "gokarn2", p_gokarn_sky, -20 * u, 0)
    a = ss(t / (D * .6)); by = y0 - 220 - 700 * (1 - a)
    glow(c, 790, by - 360, 380, (255, 240, 200), .45 * a)
    def devas():
        for x, who, d, q in ((1040, "indra", -1, 0), (520, "agni", 1, .5)):
            shape(c, smooth([(x - 110, by - 250), (x - 60, by - 300), (x + 60, by - 300), (x + 110, by - 250)]), (255, 246, 240), 0)
            stand(c, who, "namaste", x, T + q, .42, d, by - 260, weapon=False, mood="n")
    faded(c, ss((t - D * .4) / .6), devas)
    lotus(c, 790, by, 200)
    front(c, "brahma", 790, by - 40, .86, T, sit=0, arms=("rest", "abhay", ss((t - D * .6) / .5)), mood="n", shadow=False)
    five_fires(c, 270, y0 + 40, T, .7)
    front(c, "bhagirath", 270, y0 + 40, .98, T, sit=0, arms=("up", "namaste", ss((t - D * .45) / .6)), mood="n" if t < D * .5 else "happy", shadow=False)
    five_fires(c, 270, y0 + 40, T, .7, True)
    vig(c)
def s_var(c, t, D, tk, T):
    """Close on Brahma, gentle and pleased: 'ask for a boon', his hand raised in blessing."""
    look.sun(a=0); u = ss(t / D); z = 1.5 + .08 * u; y0 = G - 120
    cam(c, z, 540, hy(z, y0 - 40 - 700 * .96, 600)); bg(c, "gokarn2", p_gokarn_sky, 20 * u, 0)
    glow(c, 540, y0 - 460, 420 + 20 * sin(T * 2), (255, 240, 200), .4)
    lotus(c, 540, y0, 230)
    front(c, "brahma", 540, y0 - 40, .96, T, sit=0, arms=("rest", "abhay", ss(t / .4)), talk=tk.get("BR", 0), mood="happy", shadow=False)
    vig(c)
def s_maang(c, t, D, tk, T):
    """Close: Bhagirath, palms joined, looks up to Brahma (right, partly in frame) and asks for Ganga and an heir."""
    look.sun(a=0); u = ss(t / D); z = 1.72 + .08 * u; y0 = G + 40
    cam(c, z, 500, hy(z, y0 - 700, 640)); bg(c, "gokarn2", p_gokarn_sky, -30 * u, 0)
    lotus(c, 1040, y0 - 300, 200); front(c, "brahma", 1040, y0 - 340, .86, T, sit=0, arms=("rest", "abhay", 1), mood="n", shadow=False)
    stand(c, "bhagirath", "namaste", 420, T, 1.1, 1, y0, weapon=False, talk=tk.get("BH", 0), mood="sad" if t < D * .5 else "n", head=-8 + 4 * sin(T * 1.3), lean=6)
    vig(c)
def s_shiv(c, t, D, tk, T):
    """Payoff of the warning: Brahma, serious: the earth cannot bear Ganga's fall; only Shiva can. A soft light around him."""
    cut = D * .55
    if t > cut:   # two-shot: Bhagirath, palms joined, takes in the warning; Brahma above on his lotus
        q = t - cut; u = ss(q / (D - cut)); z = 1.2 + .06 * u; y0 = G + 40
        cam(c, z, 540, hy(z, y0 - 760, 560)); bg(c, "gokarn2", p_gokarn_sky, 20 * u, 0)
        glow(c, 740, y0 - 760, 380, (220, 236, 255), .35)
        lotus(c, 740, y0 - 300, 200); front(c, "brahma", 740, y0 - 340, .82, T, sit=0, arms=("rest", "abhay", 1), talk=tk.get("BR", 0), mood="n", shadow=False)
        stand(c, "bhagirath", "namaste", 280, T, 1.0, 1, y0, weapon=False, mood="shock" if q < .8 else "n", head=-12 + 6 * ss(q / 1.), lean=4)
        vig(c); return
    look.sun(a=0); u = ss(t / D); z = 1.62 - .1 * u; y0 = G - 120
    cam(c, z, 540, hy(z, y0 - 40 - 700 * .96, 620)); bg(c, "gokarn2", p_gokarn_sky, -20 * u, 0)
    glow(c, 540, y0 - 460, 420 + 30 * sin(T * 2), (220, 236, 255), .3 + .2 * ss((t - D * .5) / .6))
    lotus(c, 540, y0, 230)
    front(c, "brahma", 540, y0 - 40, .96, T, sit=0, arms=("rest", ("abhay", "talk", ss((t - 1.) / .5)), 1), talk=tk.get("BR", 0), mood="n" if t < D * .3 else "sad", shadow=False)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 43): on Kailash Mahadev stands facing us; the great stream of Ganga pours down from the sky behind him
    onto his head (the jata)."""
    look.sun(a=0); u = ss(t / D); z = 1.28 + .08 * u; y0 = G
    cam(c, z, 540, hy(z, y0 - 700, 700)); bg(c, "kailash", p_kailash, 0, -20 * u)
    a = ss((t - .3) / .8)
    ganga(c, T, [(700, -400), (640, 0), (580, 400), (545, y0 - 700 * 1.05 + 40)], 60, 180, a)
    front(c, "shiva", 540, y0, 1.05, T, sit=0, arms=("rest", "abhay", ss((t - .8) / .6)), mood="n", shadow=False)
    vig(c)

N = (S, "+2%", "+0Hz"); BR = (M, "-6%", "-13Hz"); BH = (M, "+0%", "+7Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "-4%", "+4Hz"), "एक राजा हज़ार साल तक आग के बीच खड़ा रहा... आख़िर क्यों?", "Ek raja *hazaar saal* tak *aag* ke beech khada raha... aakhir kyon?", pad=.1),
 L("amsh", "N", (S, "+12%", "+2Hz"), "सगर के बाद अंशुमान ने हिमालय पर बत्तीस हज़ार साल तप किया, पर गंगा नहीं उतरी।", "Sagar ke baad *Amshuman* ne Himalay par battees hazaar saal tap kiya, par *Ganga* nahi utri.", pad=.1),
 L("dilip", "N", (S, "-8%", "-2Hz"), "उनके पुत्र दिलीप भी हर दिन यही सोचते रहे, पर कोई उपाय न मिला।", "Unke putra *Dilip* bhi har din yahi sochte rahe, par koi *upay* na mila.", pad=.1),
 L("raj", "N", (S, "+8%", "+2Hz"), "फिर राजा बने भगीरथ। राज मंत्रियों को सौंपकर, वो तप करने गोकर्ण चले।", "Phir raja bane *Bhagirath*. Raaj mantriyon ko saunpkar, woh tap karne *Gokarn* chale.", pad=.1),
 L("tap", "N", (S, "+10%", "+4Hz"), "भरी गर्मी में पाँच आगों के बीच, हाथ ऊपर, महीने में बस एक बार भोजन!", "Bhari garmi mein *paanch aagon* ke beech, haath upar, mahine mein bas *ek baar* bhojan!", pad=.12),
 L("brahma", "N", (S, "-6%", "+0Hz"), "हज़ार साल बाद, देवताओं के साथ स्वयं ब्रह्मा जी आए।", "Hazaar saal baad, devtaon ke saath swayam *Brahma ji* aaye.", pad=.1, pre=.2),
 L("var", "BR", BR, "भगीरथ, तुम्हारे तप से हम प्रसन्न हैं। वर माँगो!", "Bhagirath, tumhare tap se hum *prasann* hain. *Var* maango!", pad=.12),
 L("maang", "BH", BH, "प्रभु, गंगा जल से सगर के साठ हज़ार पुत्रों को मुक्ति मिले... और मेरा वंश चले!", "Prabhu, Ganga jal se Sagar ke saath hazaar putron ko *mukti* mile... aur mera *vansh* chale!", pad=.2, pre=.3),
 L("shiv", "BR", (M, "-10%", "-13Hz"), "तथास्तु! पर गंगा का वेग धरती नहीं सह पाएगी। उसे सिर्फ़ शिव थाम सकते हैं!", "Tathastu! Par Ganga ka *veg* dharti nahi seh paayegi. Use sirf *Shiv* thaam sakte hain!", pad=.25, pre=.3),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: स्वर्ग से गिरती गंगा, और महादेव की जटाएँ!", "Agle bhaag mein: swarg se girti *Ganga*, aur Mahadev ki *jataayein*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, amsh=0, dilip=0, raj=1, tap=2, brahma=1, var=1, maang=0, shiv=1, agle=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 392, 440]; r = random.Random(93)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .26
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .36 if k % 8 == 0 else .24)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .08)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    crackle = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 1500, 6000) * (np.random.RandomState(9).rand(int(d * SR)) > .995) * 6, g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n in ("hook", "tap"): au.add(f, s, au.band(au.noise(D), 80, 600) * .5, .18); crackle(s, D, .12)
        if n == "hook": au.add(f, s + .05, boom(1.0), .2)
        if n == "brahma": au.add(f, s + .3, au.bell(392, 3.0), .12); au.add(f, s + 1.4, au.bell(523, 3.0), .1)
        if n == "var": au.add(f, s + .2, au.bell(659, 2.0), .08)
        if n == "shiv": au.add(f, s + D * .55, boom(1.0), .2)
        if n == "agle":
            au.add(f, s, au.band(au.noise(D), 200, 2500) * np.minimum(1, np.arange(int(D * SR)) / SR / .8), .16); au.add(f, s + .2, au.bell(330, 3.0), .12)
if __name__ == "__main__": run("bhaag093", LINES, SH, ("RAMAYAN  |  BHAAG 93", "BHAGIRATH KA TAP"), mus, fx)
