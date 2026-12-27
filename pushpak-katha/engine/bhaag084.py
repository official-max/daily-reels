"""Ramayan bhaag 84 (Baal kaand, sarg 33): the hundred princesses bow at their father's feet and tell him: the wind god
took the evil path; we said we are not free while our father lives, and he twisted our bodies. Kushanabha praises them:
"you practised forbearance (kshama) towards the deity ... forbearance is truth, sacrifice, dharma". He consults his
ministers about their marriage. The muni Chuli does tapas; the nymph Somada serves him a long time; pleased, he offers a
boon; she asks (she wants no husband, she is a brahmacharini) for a son devoted to dharma by the power of his yoga. He
grants Brahmadatta, born of his mind, who becomes king of Kampila. Kushanabha gives his daughters to Brahmadatta; as
Brahmadatta takes their hands one by one, his touch frees them of their deformity; Kushanabha is filled with joy.
Script: scripts/084.md. Kushnabh from the cast (unchanged); the princesses as in bhaag 83. Chuli, Somada and Brahmadatta
appear only here (not added to the cast); ministers nameless.
    python engine/bhaag084.py preview   -> out/preview_bhaag084.jpg
    python engine/bhaag084.py           -> out/sample_bhaag084.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import throne, seated, pillar, arch
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag076 import fire
from bhaag082 import rock
from bhaag040 import hut
from bhaag083 import p_mahal, winds, bent, arch_pts   # also builds the princesses kanya1..5 and Kushnabh in rig.CAST
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["kushnabh"] = fa.make(BY["Kushnabh"])
def mk(key, **k):
    sp = dict(name=key, kind="human", age="adult", build="normal", beard="none", crown="none", tilak="u", eyes="kind", top="uttariya",
              lower="dhoti", weapon="none", pose="stand", size=1.0); sp.update(k); rig.CAST[key] = fa.make(sp); return sp
mk("chuli", age="old", build="thin", skin=[214, 170, 126], hair="jata", hair_rgb=[240, 238, 232], beard="long", tilak="tripund", eyes="wise",
   top="bark", lower="bark", cloth=[150, 112, 70], edge=[230, 220, 200], jewel=[120, 70, 40])
mk("somada", sex="f", age="young", hair="braid", hair_rgb=[30, 18, 30], crown="tiara", tilak="bindi", top="blouse", lower="saree",
   skin=[246, 214, 184], cloth=[250, 236, 244], edge=[230, 90, 150], jewel=[120, 190, 240])
mk("brahmadatta", age="young", build="strong", skin=[200, 146, 100], hair="crown", hair_rgb=[22, 16, 18], beard="moustache", crown="tall",
   tilak="u", eyes="calm", cloth=[236, 120, 30], edge=[140, 20, 60], jewel=[40, 170, 110])
for i, (cl, sd) in enumerate((((60, 110, 150), 8401), ((150, 110, 50), 8402))):
    sp = fa.auto("sainik", sd, CASTF, f"mantri {i + 1}")
    sp.update(crown="turban", top="uttariya", lower="dhoti", cloth=list(cl), weapon="none", beard="short", age="adult")
    rig.CAST[f"mantri{i + 1}"] = fa.make(sp)

# ---------------- places, painted once
G = GY + 40
def p_ashram(c):
    """Chuli's forest hermitage in the morning: golden-blue sky, tall trees, a thatched hut, an earthen yard."""
    r = random.Random(8401); wgrad(c, [(0, (120, 170, 220)), (.42, (250, 226, 170)), (.6, (190, 200, 130)), (1, (130, 110, 70))], -320, H + 320)
    cloudbank(c, r, 4, 300, 650, (255, 248, 230), .6, .7, 1.1)
    for i in range(5): c.drawPath(poly([(200 + i * 160, -300), (260 + i * 160, -300), (60 + i * 220, 1300), (-40 + i * 220, 1300)]), fill((255, 240, 190), .08))
    for x, h, lf in ((-240, 1150, (60, 120, 60)), (60, 900, (80, 140, 70)), (1000, 940, (70, 130, 60)), (1320, 1150, (60, 120, 60))): tree(c, x, 1260, h, r, lf, (90, 64, 44))
    hut(c, 360, 1250, .9, False)
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((170, 140, 90)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawLine(x, y, x + 26, y - 12, line((120, 140, 70), 4))
    for x in (-200, 1250): c.drawOval(R(x - 140, 1200, x + 140, 1300), fill((70, 120, 60)))
def p_kampila(c):
    """Brahmadatta's court at Kampila: deep red walls, gold arches, orange pillars, a gold throne, a red-gold floor."""
    wgrad(c, [(0, (60, 10, 20)), (.45, (150, 40, 40)), (.7, (210, 120, 70)), (1, (110, 40, 30))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, (250, 200, 90))
    glow(c, 540, 800, 620, (255, 220, 160), .4)
    throne(c)
    for x in (-40, 210, 870, 1120): pillar(c, x, 360, 1320, 46, (240, 150, 60), (250, 210, 90))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((130, 50, 40))); c.drawPath(poly([(380, 1260), (700, 1260), (1150, H + 320), (-70, H + 320)]), fill((200, 60, 60)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((100, 36, 30), 3, .5))
    for i in range(14): x = -60 + i * 90; c.drawPath(smooth([(x, 300), (x + 45, 360), (x + 90, 300)], False), line((250, 200, 80), 18)); c.drawCircle(x + 45, 372, 10, fill((250, 120, 150)))
def p_yagya(c):
    """A yagyashala at dusk: wooden posts, a saffron canopy with garlands, a square altar on a stone floor."""
    wgrad(c, [(0, (40, 20, 40)), (.45, (190, 90, 60)), (.65, (240, 170, 90)), (1, (90, 60, 50))], -320, H + 320)
    for x in (-80, 240, 840, 1160): c.drawRect(R(x - 26, 420, x + 26, 1300), fill((120, 70, 40)))
    c.drawPath(poly([(-320, 300), (W + 320, 300), (W + 320, 440), (-320, 440)]), fill((240, 140, 40)))
    for i in range(16): x = -100 + i * 90; c.drawPath(smooth([(x, 440), (x + 45, 500), (x + 90, 440)], False), line((250, 220, 90), 14)); c.drawCircle(x + 45, 510, 9, fill((240, 80, 60)))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((150, 120, 100)))
    for i in range(9): c.drawLine(-320 + i * 220, 1270, -1200 + i * 420, H + 320, line((130, 100, 84), 4))

# ---------------- things
def kneelbow(c, who, x, T, s, d, y, b=1., talk=0, mood="sad"):
    """A daughter kneeling at her father's feet: b=1 head bowed low, b=0 head raised to speak."""
    stand(c, who, "kneel", x, T, s, d, y, weapon=False, mood=mood, talk=talk, lean=14 + 30 * b, head=6 + 26 * b,
          a1u=30 + 20 * (1 - b), a1f=80 + 40 * (1 - b), a2u=30, a2f=80)
def reach(c, who, x, T, s, d, y, k=1., arm=1., mood="sad"):
    """A princess still twisted (k=1) or healed (k=0), her front arm held out (arm=1) to take a hand."""
    stand(c, who, "stand", x, T, s, d, y, weapon=False, mood=mood, h=282 - 70 * k, lean=4 + 40 * k, head=10 + 20 * k - 14 * (1 - k),
          a1u=(20 + 30 * k) * (1 - arm) + 70 * arm, a1f=(50 + 80 * k) * (1 - arm) + 84 * arm, a2u=-12 + 40 * k, a2f=14 + 110 * k, f1x=48 + 20 * k, f2x=-52 - 10 * k)

def vedi(c, x, y):
    """A stepped square fire altar of brick, three steps up."""
    for k, (w, h) in enumerate(((210, 80), (170, 70), (130, 70))):
        yy = y - sum(q for _, q in ((210, 80), (170, 70), (130, 70))[:k]); shape(c, poly([(x - w, yy), (x - w, yy - h), (x + w, yy - h), (x + w, yy)]), mix((190, 110, 70), (230, 170, 110), k * .3), 5)
        c.drawLine(x - w, yy - h * .5, x + w, yy - h * .5, line((150, 80, 50), 3, .5))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: in her father's palace a princess stands big, twisted and bent by the wind, sad; her sister behind her;
    the last wind streaks die away."""
    u = ss(t / D); z = 1.18 + .12 * u; y0 = G; cam(c, z, 580 - 30 * u, hy(z, y0 - 760, 720)); bg(c, "mahal", p_mahal, -20 * u, 10)
    winds(c, T, 10, .4 * (1 - .6 * u), 8411, -1)
    bent(c, "kanya2", 840, T + .6, .86, -1, y0 - 40, .85 + .1 * sin(T * 2.4))
    bent(c, "kanya1", 470, T, 1.15, 1, y0 + 10, .9 + .1 * sin(T * 2.0))
    vig(c)
def s_vinti(c, t, D, tk, T):
    """The daughters kneel with heads bowed at the feet of Kushnabh (facing us, grieved); one raises her head and tells."""
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 960, 600)); bg(c, "mahal", p_mahal, 20 * u, 10)
    front(c, "kushnabh", 880, y0, 1.06, T, sit=0, arms=("rest", "namaste", .3 * ss((t - D * .6) / .5)), mood="sad", shadow=False)
    up = ss((t - .7) / .5)
    kneelbow(c, "kanya2", 90, T + .5, .92, 1, y0 + 10, 1 - .3 * up)
    kneelbow(c, "kanya1", 400, T, 1.0, 1, y0 + 20, 1 - up, talk=tk.get("KN", 0))
    vig(c)
def s_kshama(c, t, D, tk, T):
    """Kushnabh, close, facing us, proud of his daughters: forbearance is truth, forbearance is dharma."""
    u = ss(t / D); z = 1.5 + .12 * u; y0 = G; cam(c, z, 540 + 20 * sin(t * .8), hy(z, y0 - 1000, 560)); bg(c, "mahal", p_mahal, -30 * u, 10)
    front(c, "kushnabh", 540, y0, 1.1, T, sit=0, arms=("rest", "talk", .5 + .5 * sin(T * 1.3)), talk=tk.get("KB", 0), mood="happy", shadow=False)
    vig(c)
def s_mantri(c, t, D, tk, T):
    """Kushnabh (right, facing us) asks his two ministers; they bow and nod."""
    u = ss(t / D); z = 1.08 + .1 * u; y0 = G; cam(c, z, 540 - 20 * u, hy(z, y0 - 960, 620)); bg(c, "mahal", p_mahal, 30 * u, 10)
    front(c, "kushnabh", 880, y0, 1.04, T, sit=0, arms=("rest", "talk", .25 + .2 * sin(T * 1.7)), mood="n", shadow=False)
    for i, x in enumerate((100, 380)):
        b = ss((t - .4 - .3 * i) / .5)
        stand(c, f"mantri{i + 1}", "namaste", x, T + i * .8, .96, 1, y0 + 10 * i, weapon=False, mood="n", lean=6 + 10 * b, head=8 + 8 * b + 6 * sin(T * 2.6 + i))
    vig(c)
def s_ashram(c, t, D, tk, T):
    """Morning in the forest hermitage: Chuli sits on a rock in meditation, facing us; Somada walks in with joined
    palms and stops before him."""
    u = ss(t / D); z = 1.1 + .1 * u; y0 = G; cam(c, z, 600, hy(z, y0 - 900, 640)); bg(c, "ashram", p_ashram, -20 * u, 10)
    rock(c, 800, y0, 200, 150)
    front(c, "chuli", 800, y0, 1.02, T, sit=1, arms="knees", mood="n", shadow=False)
    walk(c, "somada", -120, 400, t, .1, 2.6, .98, 1, y0 + 20, n="namaste", mood="happy")
    vig(c)
def s_var(c, t, D, tk, T):
    """Chuli, close, facing us, raises his hand in blessing: I am pleased, what do you wish?"""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 760, 600)); bg(c, "ashram", p_ashram, 30 * u, 10)
    rock(c, 560, y0, 200, 150)
    front(c, "chuli", 560, y0, 1.08, T, sit=1, arms=("knees", "abhay", ss((t - .2) / .5)), talk=tk.get("CH", 0), mood="happy", shadow=False)
    vig(c)
def s_maang(c, t, D, tk, T):
    """Somada, close, with joined palms then a hand out, asks for a son by the power of his tapas; Chuli listens."""
    u = ss(t / D); z = 1.3 + .08 * u; y0 = G; cam(c, z, 500, hy(z, y0 - 960, 600)); bg(c, "ashram", p_ashram, -30 * u, 10)
    k = ss((t - D * .45) / .5)
    stand(c, "somada", "namaste", 500 + 20 * sin(t * .7), T, 1.12, 1, y0 + 10, weapon=False, mood="n", talk=tk.get("SM", 0),
          a1u=42 + 8 * k, a1f=140 - 20 * k, head=6 - 6 * k + 4 * sin(T * 1.4), lean=8 - 4 * k)
    vig(c)
def s_putra(c, t, D, tk, T):
    """Brahmadatta, king of Kampila, on his gold throne, facing us; a soft light fades as the camera moves in."""
    u = ss(t / D); z = 1.0 + .4 * ss((t - .3) / (D * .8)); cam(c, z, 540, 960 - 80 * ss((t - .3) / (D * .8))); bg(c, "kampila", p_kampila, 0, 10)
    glow(c, 540, 860, 420 + 40 * sin(T * 2), (255, 230, 170), .45 * (1 - ss((t - .4) / 1.4)))
    seated(c, "brahmadatta", T, x=540, s=.94, arms=("knees", "abhay", ss((t - D * .4) / .6)), mood="happy")
    vig(c)
def s_vivah(c, t, D, tk, T):
    """Payoff: Brahmadatta takes the princess's hand; at his touch she straightens, healed and smiling; her sister
    behind heals next; flowers rain; Kushnabh in the back, joyful."""
    u = ss(t / D); z = 1.14 + .08 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 960, 600)); bg(c, "kampila", p_kampila, -20 * u, 10)
    k1 = 1 - ss((t - 1.4) / 1.2); k2 = 1 - ss((t - 2.8) / 1.0); arm = ss((t - .3) / .7)
    reach(c, "kanya2", 70, T + .5, .84, 1, y0 - 40, k2, 0, mood="happy" if k2 < .5 else "sad")
    reach(c, "kanya1", 330, T, 1.02, 1, y0 + 10, k1, arm, mood="happy" if k1 < .5 else "sad")
    stand(c, "brahmadatta", "stand", 800, T, 1.08, -1, y0 + 10, weapon=False, mood="happy", a1u=70 * arm, a1f=84 * arm + 22 * (1 - arm), lean=4 * arm)
    g = ss((t - 1.0) / .4) * (1 - ss((t - 2.8) / .6))
    if g > 0: glow(c, 565, y0 - 470 + 50 * k1, 170, (255, 240, 190), .55 * g)
    look.particles(c, "petal", T, 26, (-200, -100, 1280, 1500), 841, ss((t - 1.6) / .8))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: a yagya fire burns at dusk; Kushnabh stands before it with joined palms (next: the birth of Gadhi)."""
    look.mood("sandhya"); u = ss(t / D); z = 1.15 + .1 * u; y0 = G; cam(c, z, 560 + 30 * sin(t * .5), hy(z, y0 - 960, 470)); bg(c, "yagya", p_yagya, 20 * u, 10)
    front(c, "kushnabh", 740, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .6)), mood="n", shadow=False)
    vedi(c, 330, y0 + 20); fire(c, 330, y0 - 200, T, 1.8); look.light(c, 330, y0 - 320, (255, 150, 60), 560, 1.2)
    look.particles(c, "ember", T, 18, (180, 700, 480, y0 - 300), 842)
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "क्या आप जानते हैं, वायु की सताई सौ राजकुमारियों को किसने ठीक किया?", "Kya aap jaante hain, Vayu ki sataayi *sau rajkumariyon* ko kisne *theek* kiya?", pad=.1),
 L("vinti", "KN", (S, "+4%", "+8Hz"), "पिताजी, पवन देव ने हमें अधर्म की राह दिखाई। मना किया, तो हमें टेढ़ा कर दिया!", "Pitaji, *Pawan Dev* ne humein adharm ki raah dikhayi. Mana kiya, to humein *tedha* kar diya!", pad=.15),
 L("kshama", "KB", (M, "-6%", "-8Hz"), "तुमने देवता पर भी क्षमा रखी! क्षमा ही सत्य है, क्षमा ही धर्म है!", "Tumne devta par bhi *kshama* rakhi! Kshama hi satya hai, kshama hi *dharm* hai!", pad=.15),
 L("mantri", "N", (S, "+4%", "+2Hz"), "फिर राजा ने मंत्रियों से पूछा, बेटियों का विवाह कहाँ हो?", "Phir raja ne *mantriyon* se poocha, betiyon ka *vivah* kahan ho?", pad=.1),
 L("ashram", "VM", (M, "-6%", "-18Hz"), "उसी समय मुनि चूली तप कर रहे थे, और सोमदा बरसों उनकी सेवा करती रही।", "Usi samay *muni Chuli* tap kar rahe the, aur *Somada* barson unki seva karti rahi.", pad=.1),
 L("var", "CH", (M, "-8%", "-14Hz"), "मैं प्रसन्न हूँ, सोमदा! बोलो, तुम्हारी क्या इच्छा है?", "Main prasann hoon, Somada! Bolo, tumhari kya *ichchha* hai?", pad=.15),
 L("maang", "SM", (S, "-4%", "+2Hz"), "मुनिवर, मैं किसी की पत्नी नहीं बनूँगी। तप के बल से मुझे एक धर्मात्मा पुत्र दीजिए!", "Munivar, main kisi ki patni nahi banungi. *Tap ke bal* se mujhe ek *dharmatma putra* dijiye!", pad=.15),
 L("putra", "N", (S, "-6%", "+0Hz"), "मुनि ने मन की शक्ति से पुत्र दिया: ब्रह्मदत्त, जो कांपिला के राजा बने!", "Muni ne man ki shakti se putra diya: *Brahmadatta*, jo *Kampila* ke raja bane!", pad=.15, pre=.3),
 L("vivah", "N", (S, "+0%", "+4Hz"), "कुशनाभ ने बेटियाँ ब्रह्मदत्त को दीं। उनके हाथ के स्पर्श से सब फिर सुंदर हो गईं!", "Kushnabh ne betiyan Brahmadatta ko di. Unke *haath ke sparsh* se sab phir *sundar* ho gayi!", pad=.2, pre=.4),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: विश्वामित्र के पिता गाधि का जन्म कैसे हुआ?", "Agle bhaag mein: Vishwamitra ke pita *Gadhi* ka janm kaise hua?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vinti=0, kshama=1, mantri=0, ashram=0, var=1, maang=0, putra=1, vivah=2, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .11), (110.0, .07), (146.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(84)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .4 if k % 8 == 0 else .26)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .1)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3); wh(s + .1, .25, 2.0)
        if n == "var": au.add(f, s + .3, au.bell(440, 2.4), .12)
        if n == "putra": au.add(f, s + .3, au.bell(587, 2.8), .14)
        if n == "vivah":
            for i in range(3): au.add(f, s + 1.2 + .5 * i, au.bell(659 + 80 * i, 2.0), .1)
        if n == "agle": au.add(f, s + .5, au.bell(523, 3.0), .14)
if __name__ == "__main__": run("bhaag084", LINES, SH, ("RAMAYAN  |  BHAAG 84", "SAU BETIYON KA VIVAH"), mus, fx)
