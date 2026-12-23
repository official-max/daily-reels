"""Ramayan bhaag 66 (Baal kaand, sarg 15): Rishyasringa performs the putra-yagya and pours the oblations; the gods,
gandharvas, siddhas and sages come for their share. After it they go to Brahma with joined palms: "By your boons Ravan
troubles us ... he has humbled Indra, he controls the sun's rays and the wind, even the ocean is still before him".
Brahma: "He asked that no gandharva, yaksha or deva could slay him, but thought man of no account; none but man can
destroy him." Then Vishnu, with conch, disc and mace, in a yellow robe, appears there; the gods beg him to be born as
the four sons of Dasaratha, as a man, and slay Ravan. Vishnu: "Fear no more. I will destroy Ravana with his sons,
counsellors and relatives, and rule in the world of mortals for eleven thousand years." He resolves to be born as the
four sons of Dasaratha.
(The killing of nymphs and gandharvas in Indra's garden is left out: family-safe.)
Script: scripts/066.md. Ravan, Indra, Rishyashring, Dashrath, Brahma, Vishnu from the cast (unchanged). The speaking
devta and the other devtas are nameless (factory). 60 fps.
    python engine/bhaag066.py preview   -> out/preview_bhaag066.jpg
    python engine/bhaag066.py           -> out/sample_bhaag066.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, bolt
from bhaag006 import wgrad, cloudbank
from bhaag024 import fade
from bhaag034 import hy
from bhaag057 import kund
from bhaag050 import lotus_seat
from bhaag065 import p_vedi
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Indra", "Rishyashring", "Dashrath", "Brahma", "Vishnu"): rig.CAST[n.lower()] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
minor("devta", "sainik", 6601, crown="low", top="uttariya", cloth=(240, 240, 250), edge=(250, 200, 60), beard="none", age="young", skin="fair")
minor("devta2", "sainik", 6602, crown="low", top="uttariya", cloth=(240, 130, 60), edge=(250, 220, 120), beard="moustache")
minor("devta3", "sainik", 6603, crown="low", top="uttariya", cloth=(90, 170, 120), edge=(250, 220, 120), beard="none")

# ---------------- places, painted once
def p_aandhi(c):
    """Ravan's terror: a dark violet storm sky, a dim pale sun, a flat dead-still sea, a black rock in front."""
    r = random.Random(6611); wgrad(c, [(0, (20, 12, 36)), (.45, (80, 30, 60)), (.62, (150, 70, 70)), (1, (30, 20, 40))], -320, H + 320)
    cloudbank(c, r, 10, 200, 700, (50, 26, 56), .8, 1.0, 2.0)
    c.drawCircle(820, 960, 90, fill((230, 200, 170), .35))
    c.drawRect(R(-320, 1080, W + 320, 1500), fill((40, 40, 70)))
    for i in range(10): y = 1100 + i * 38; c.drawLine(-320, y, W + 320, y, line((90, 90, 120), 3, .4))
    c.drawPath(smooth([(-320, 1500), (100, 1400), (500, 1390), (900, 1420), (1400, 1470), (1400, H + 320), (-320, H + 320)]), fill((30, 24, 34)))
    for i in range(10): x = r.uniform(-300, 1300); shape(c, oval(x, r.uniform(1600, 2100), r.uniform(60, 130), r.uniform(30, 60)), (44, 34, 48), 4)
def p_brahmalok(c):
    """Brahma's world: pink-gold clouds, soft light from above, a lotus lake, white cloud floor."""
    r = random.Random(6612); wgrad(c, [(0, (120, 70, 150)), (.4, (250, 170, 170)), (.62, (255, 220, 170)), (1, (250, 236, 230))], -320, H + 320)
    for i in range(12): q = -pi / 2 + (i - 5.5) * .17; c.drawPath(poly([(540, 300), (540 + cos(q - .03) * 1600, 300 + sin(q - .03) * 1600), (540 + cos(q + .03) * 1600, 300 + sin(q + .03) * 1600)]), fill((255, 240, 200), .07))
    cloudbank(c, r, 10, 500, 1000, (255, 230, 230), .55, .8, 1.6)
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((150, 190, 220)))
    for i in range(14):
        x, y = r.uniform(-280, W + 280), r.uniform(1250, 1450); c.drawOval(R(x - 70, y - 18, x + 70, y + 18), fill((60, 140, 90)))
        for q in range(-1, 2): c.drawPath(poly([(x + q * 16, y - 8), (x + q * 26, y - 54 + abs(q) * 14), (x + q * 16 + 18, y - 10)]), fill((250, 160, 200)))
    cloudbank(c, r, 16, 1400, 1600, (255, 250, 250), .95, 1.0, 1.8)
    c.drawRect(R(-320, 1560, W + 320, H + 320), fill((252, 246, 248)))

# ---------------- things
G = GY + 40
def flash(c, t, at, seed):
    """Lightning far behind (on the sky only) with a brief pale flash of the whole picture."""
    q = t - at
    if 0 <= q < .35:
        bolt(c, q, seed, 200 + (seed % 7) * 100, 120, 900, 1 - q / .35)
        c.save(); c.resetMatrix(); c.drawPaint(fill((255, 230, 255), .18 * (1 - q / .35))); c.restore()
def winds(c, T, still, n=10):
    """Wind streaks that slow down and fade as everything goes still before Ravan."""
    for i in range(n):
        q = (T * 1.2 * (1 - still) + i * .1) % 1; yy = 500 + i * 80; xx = 1400 - 2100 * q
        c.drawLine(xx, yy, xx + 260, yy, line((200, 180, 230), 8, .4 * (1 - still) * sin(pi * q)))
def devta_fly(c, who, x, y, T, s, a):
    """A devta coming down out of the sky on a small white cloud."""
    def d():
        for q in range(-2, 3): c.drawCircle(x + q * 60 * s, y + 20 * s - (2 - abs(q)) * 16 * s, 64 * s, fill((255, 255, 255), .92))
        stand(c, who, "namaste", x, T, s, 1 if x < 540 else -1, y, weapon=False, mood="happy", shadow=False)
    fade(c, a, d)
def paatra(c, x, y, k=1.):
    """A golden vessel with a lid (the teaser)."""
    shape(c, smooth([(x - 60 * k, y), (x - 90 * k, y - 60 * k), (x - 70 * k, y - 120 * k), (x - 40 * k, y - 136 * k), (x + 40 * k, y - 136 * k), (x + 70 * k, y - 120 * k), (x + 90 * k, y - 60 * k), (x + 60 * k, y)]), (250, 196, 60), 5)
    c.drawLine(x - 80 * k, y - 70 * k, x + 80 * k, y - 70 * k, line((200, 120, 40), 6 * k))
    shape(c, smooth([(x - 54 * k, y - 136 * k), (x - 30 * k, y - 176 * k), (x + 30 * k, y - 176 * k), (x + 54 * k, y - 136 * k)]), (255, 214, 90), 4)
    c.drawCircle(x, y - 186 * k, 14 * k, fill((255, 226, 120)))
    for i in range(3): c.drawCircle(x + (i - 1) * 40 * k, y - 100 * k, 7 * k, fill(((220, 30, 60), (40, 160, 230), (40, 190, 100))[i]))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """The storm: Ravan, big, facing us, angry, raising his hand; lightning behind him on the sky."""
    sx, sy = punchcam(t, [(.5, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .12 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 860, 640)); bg(c, "aandhi", p_aandhi, 30 * u, -20 * u)
    flash(c, t, .45, 6621); flash(c, t, 2.1, 6624)
    front(c, "ravan", 540, y0, 1.02, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="angry", shadow=False)
    vig(c)
def s_yagya(c, t, D, tk, T):
    """The yagya ground: Rishyashring pours an oblation, the fire leaps; devtas come down from the sky for their share."""
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 560, hy(z, G - 840, 420)); bg(c, "vedi", p_vedi, 20 - 40 * u)
    pour = .5 + .5 * sin(T * 3.2)
    kund(c, 760, G + 80, T, .8, .3 + .5 * pour)
    stand(c, "rishyashring", "stand", 300, T, 1.08, 1, G + 60, weapon=False, mood="happy", a1u=60 + 40 * pour, a1f=110 + 20 * pour, head=6)
    for i, (who, x) in enumerate((("devta2", 640), ("devta3", 930))):
        a = ss((t - .5 - i * .5) / .8); devta_fly(c, who, x, G - 900 + 420 * ss((t - .5 - i * .5) / 2.2), T + i, .62, a)
    petals(c, T, 8, 6631); vig(c)
def s_brahmalok(c, t, D, tk, T):
    """Brahmalok: Brahma on his lotus, facing us; the devtas walk in and join their palms."""
    u = ss(t / D); z = 1.06 + .05 * u; SEAT = 1080; cam(c, z, 560, hy(z, G - 840, 440)); bg(c, "brahmalok", p_brahmalok, -30 * u)
    lotus_seat(c, 760, SEAT, .8)
    front(c, "brahma", 760, SEAT + 150 * .86, .86, T, sit=1, arms=("knees", "abhay", ss((t - D * .6) / .5)), mood="n", shadow=False)
    for i, (who, x0, x1) in enumerate((("devta", -60, 380), ("devta2", -240, 170))):
        t1 = 2.0 + i * .2; walk(c, who, x0, x1, t, .1 + i * .15, t1, .92 - i * .06, 1, G + 40 + i * 40, A=50, mood="sad")
    vig(c)
def s_vinti(c, t, D, tk, T):
    """The devta, close, facing us, afraid: 'By your boons Ravan troubles the three worlds!'"""
    u = ss(t / D); z = 1.62 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "brahmalok", p_brahmalok, 60 - 40 * u)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .65 else ("talk", "namaste", ss((t - D * .65) / .4))
    front(c, "devta", 540, y0, 1.0, T, sit=0, arms=arms, talk=tk.get("DV", 0), mood="sad", shadow=False)
    vig(c)
def s_ravan(c, t, D, tk, T):
    """Ravan roars on a black rock; Indra kneels before him, head bowed; the wind stops, the sea lies still."""
    u = ss(t / D); z = 1.1 + .08 * u; cam(c, z, 560, hy(z, G - 860, 420)); bg(c, "aandhi", p_aandhi, -30 * u)
    still = ss((t - 1.0) / 1.6); winds(c, T, still)
    shape(c, smooth([(420, G + 80), (480, G - 20), (780, G - 40), (900, G + 80)]), (40, 30, 44), 5)
    roar = ss((t - .3) / .4)
    stand(c, "ravan", "roar" if roar > .5 else "guard", 680, T, 1.06, -1, G - 20, weapon=True, mood="angry", talk=.5 * roar * (1 + sin(T * 8)) / 2)
    stand(c, "indra", "kneel", 230, T, .98, 1, G + 70, weapon=False, mood="sad", head=26 + 4 * sin(T * 1.5), a1u=42, a1f=140, a2u=38, a2f=138, lean=18)
    flash(c, t, 1.2, 6625); vig(c)
def s_brahma(c, t, D, tk, T):
    """Brahma, close on his lotus, thinks, then speaks: 'none but a man can kill him'."""
    u = ss(t / D); z = 1.5 + .1 * u; SEAT = 1150; cam(c, z, 540, hy(z, SEAT - 560, 640)); bg(c, "brahmalok", p_brahmalok, 0, -30 * u)
    lotus_seat(c, 540, SEAT)
    arms = ("knees", "talk", .5 + .4 * ss((t - .6) / .5) + .1 * sin(T * 1.4))
    front(c, "brahma", 540 + 6 * sin(T * .8), SEAT + 150 * 1.02, 1.02, T, sit=1, arms=arms, talk=tk.get("BR", 0), mood="n", shadow=False)
    vig(c)
def s_prakat(c, t, D, tk, T):
    """Vishnu appears in a golden light, rising, facing us; two devtas at the sides bow down."""
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 540, hy(z, G - 900, 520)); bg(c, "brahmalok", p_brahmalok, 30 * u, -20 * u)
    up = ss(t / 1.4)
    glow(c, 540, G - 520, 520 * up + 20 * sin(T * 2), (255, 236, 170), .55)
    c.save(); c.clipRect(R(-400, -400, 1500, G + 60))
    front(c, "vishnu", 540, G + 30 + 260 * (1 - up), 1.04, T, sit=0, arms=("rest", "abhay", ss((t - 1.2) / .5)), mood="happy", shadow=False)
    c.restore()
    bow = ss((t - 1.0) / .6)
    stand(c, "devta2", "namaste" if bow < .5 else "kneel", 190, T, .8, 1, G + 120, weapon=False, mood="happy", head=10 + 16 * bow, lean=8 + 10 * bow)
    stand(c, "devta3", "namaste" if bow < .5 else "kneel", 890, T + .5, .8, -1, G + 120, weapon=False, mood="happy", head=10 + 16 * bow, lean=8 + 10 * bow)
    petals(c, T, 10, 6632); vig(c)
def s_prarthana(c, t, D, tk, T):
    """The devta, hands joined, begs Vishnu to be born as Dashrath's four sons; Vishnu listens and nods."""
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 560, hy(z, G + 30 - 880, 420)); bg(c, "brahmalok", p_brahmalok, 60 - 40 * u)
    stand(c, "devta", "namaste", 290, T, 1.0, 1, G + 40, weapon=False, talk=tk.get("DV", 0), mood="sad", head=8 + 3 * sin(T * 1.8), lean=8)
    stand(c, "vishnu", "hero", 820, T, 1.08, -1, G + 30, weapon=True, mood="n", head=-2 + 6 * abs(sin(T * 1.6)), shadow=False, a2u=40, a2f=60)
    vig(c)
def s_abhay(c, t, D, tk, T):
    """Payoff: Vishnu, close, facing us, blessing hand: 'Fear no more, I will destroy Ravan'."""
    u = ss(t / D); z = 1.6 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 870, 560)); bg(c, "brahmalok", p_brahmalok, -20 * u)
    glow(c, 540, y0 - 560, 360 * ss(t / .8) + 20 * sin(T * 2), (255, 226, 160), .34)
    arms = ("rest", "abhay", ss(t / .4)) if t < D * .55 else ("abhay", "talk", ss((t - D * .55) / .4))
    front(c, "vishnu", 540, y0, 1.02, T, sit=0, arms=arms, talk=tk.get("VI", 0), mood="happy", shadow=False)
    petals(c, T, 16, 6633); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 16): the yagya fire leaps high and a golden vessel rises out of it; Dashrath looks on in wonder."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 860, 440)); bg(c, "vedi", p_vedi, -30 * u)
    up = ss((t - .4) / 1.6)
    kund(c, 640, G + 80, T, 1.0, .4 + .6 * up)
    paatra(c, 640, G - 120 - 380 * up, .9 + .3 * up)
    stand(c, "dashrath", "stand", 290, T, 1.04, 1, G + 70, weapon=False, mood="happy", a1u=40 + 60 * up, a1f=90 + 40 * up, head=-6 - 8 * up, lean=-4 * up)
    vig(c)

N = (S, "+2%", "+0Hz"); DV = (M, "+6%", "+6Hz"); BR = (M, "-10%", "-12Hz"); VI = (M, "-6%", "+2Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "जिस रावण से देवता भी हार गए, उसे अब कौन मारेगा?", "Jis *Ravan* se devta bhi haar gaye, use ab *kaun* maarega?", pad=.12),
 L("yagya", "N", (S, "+8%", "+2Hz"), "दशरथ के पुत्र-यज्ञ में आहुति पड़ी, और देवता अपना भाग लेने आए।", "Dashrath ke *putra-yagya* mein aahuti padi, aur devta apna *bhaag* lene aaye.", pad=.12),
 L("brahmalok", "N", (S, "+0%", "+0Hz"), "यज्ञ के बाद सब देवता हाथ जोड़कर ब्रह्मा जी के पास पहुँचे।", "Yagya ke baad sab devta haath jodkar *Brahma ji* ke paas pahunche.", pad=.12),
 L("vinti", "DV", (M, "+8%", "+6Hz"), "प्रभु, आपके वरदान से रावण तीनों लोकों को सता रहा है!", "Prabhu, aapke *vardaan* se Ravan teeno lok ko *sata* raha hai!", pad=.12),
 L("ravan", "N", (S, "+10%", "-2Hz"), "उसने इंद्र को भी झुका दिया। सूर्य, हवा और सागर भी उसके सामने थम जाते!", "Usne *Indra* ko bhi jhuka diya. Surya, hawa aur *saagar* bhi uske saamne tham jaate!", pad=.15),
 L("brahma", "BR", BR, "रावण ने देवता, यक्ष, गंधर्व से अमर होने का वर लिया, पर मनुष्य को तुच्छ समझा। उसे सिर्फ़ मनुष्य मार सकता है!", "Ravan ne devta, yaksh, gandharv se *amar* hone ka var liya, par manushya ko tuchh samjha. Use sirf *manushya* maar sakta hai!", pad=.15, pre=.4),
 L("prakat", "N", (S, "-8%", "+0Hz"), "तभी शंख, चक्र, गदा लिए भगवान विष्णु वहाँ प्रकट हुए।", "Tabhi *shankh, chakra, gada* liye *Bhagwan Vishnu* wahan prakat hue.", pad=.12),
 L("prarthana", "DV", (M, "+0%", "+6Hz"), "प्रभु, मनुष्य बनकर राजा दशरथ के चार पुत्रों के रूप में जन्म लीजिए!", "Prabhu, *manushya* bankar Raja Dashrath ke *chaar putron* ke roop mein janm lijiye!", pad=.15),
 L("abhay", "VI", VI, "देवताओं, डरो मत! मैं रावण को उसके परिवार समेत मारूँगा, और ग्यारह हज़ार वर्ष धरती पर राज करूँगा।", "Devtaon, daro mat! Main Ravan ko uske *parivaar* samet maarunga, aur *gyarah hazaar* varsh dharti par raaj karunga.", pad=.2, pre=.5),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: यज्ञ की आग से निकला एक दिव्य पात्र!", "Agle bhaag mein: yagya ki *aag* se nikla ek *divya paatra*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, yagya=1, brahmalok=1, vinti=2, ravan=3, brahma=1, prakat=2, prarthana=1, abhay=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .18), (82.4, .12), (110, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 262, 294, 330, 392, 440]; r = random.Random(66)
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
    thunder = lambda t, g=.4: (au.add(f, t, boom(1.2), g), au.add(f, t, au.band(au.noise(1.0), 60, 600) * np.hanning(int(1.0 * SR)), g * .6))
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": thunder(s + .45, .4); thunder(s + 2.1, .3)
        if n == "yagya": au.add(f, s + .4, au.bell(523, 2.0), .12); au.add(f, s + .2, au.band(au.noise(1.5), 200, 1500) * np.hanning(int(1.5 * SR)), .1)
        if n == "brahmalok": au.add(f, s + .3, au.bell(660, 2.4), .14)
        if n == "ravan": thunder(s + 1.2, .35)
        if n == "brahma": au.add(f, s + .2, au.bell(660, 2.5), .2)
        if n == "prakat":
            au.add(f, s, boom(1.0), .3)
            for k in range(6): au.add(f, s + .3 + k * .22, au.bell(1046 + k * 110, .8), .07)
        if n == "abhay": au.add(f, s, boom(1.0), .3); au.add(f, s + .5, au.bell(784, 2.8), .18)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2); au.add(f, s + .4, boom(1.0), .25)
if __name__ == "__main__": run("bhaag066", LINES, SH, ("RAMAYAN  |  BHAAG 66", "VISHNU KA NISHCHAY"), mus, fx)
