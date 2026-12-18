"""Ramayan bhaag 48 (Uttar kaand, sarg 36, first half): seeing the Grandsire, Vayu took his child and fell at Brahma's
feet. Brahma touched the child as if in play and revived him "as seed that is watered". Vayu circulated in all beings
again and all creatures were happy. Brahma told the gods: this child will accomplish all you have to do, grant him
boons to gratify his sire. Indra: since my thunderbolt shattered his jaw (hanu) he shall be called Hanuman and be
invulnerable to the thunderbolt. Surya: a hundredth part of my effulgence, and eloquence. Varuna: my noose and waters
never against him. Yama: invulnerable, free of disease. Shankara: my shafts shall not wound him. Vishvakarma: my
weapons shall not harm him. Brahma: none of my weapons. Then Brahma to Vayu: your son will be the terror of his foes,
the support of his friends, invincible ... to destroy Ravana and gratify Rama he will do feats that make all tremble.
(Next, second half: Vayu tells Anjana; the child troubles the ashrams; the rishis' curse.)
Script: scripts/048.md. Brahma, Vayu, Indra, Surya, Yam, Shiva, Bal Hanuman from cast/ramayan.json (unchanged). 60 fps.
    python engine/bhaag048.py preview   -> out/preview_bhaag048.jpg
    python engine/bhaag048.py           -> out/sample_bhaag048.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag046 import sunball, clouds_by, leaves, winds
from bhaag047 import p_gufa
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Indra", "Brahma", "Vayu", "Surya", "Yam", "Shiva"): rig.CAST[n.lower()] = fa.make(BY[n])
BAL = fa.make(BY["Bal Hanuman"]); BAL["hs"] = 1.5; BAL["bulk"] = .84      # a child: big head on a small body (as in bhaag 46-47)
rig.CAST["bal"] = BAL
RISHI = fa.make(fa.auto("rishi", 4801, CASTF, "rishi48")); RISHI["weapon"] = None; rig.CAST["rishi"] = RISHI

# ---------------- places, painted once (new, except Vayu's cave of bhaag 47)
def p_swarna(c):
    """A golden morning sky high above the clouds (hook)."""
    r = random.Random(4801); wgrad(c, [(0, (70, 60, 140)), (.45, (240, 170, 110)), (.75, (255, 222, 160)), (1, (250, 236, 210))], -320, H + 320)
    cloudbank(c, r, 10, 250, 650, (255, 230, 200), .5, .9, 1.6); cloudbank(c, r, 18, 1380, 1600, (255, 246, 230), .95, 1.2, 2.1)
    c.drawRect(R(-320, 1520, W + 320, H + 320), fill((255, 248, 236)))
def p_ujala(c):
    """Vayu's cave, now lit: warm light from the mouth fills it."""
    r = random.Random(4802); wgrad(c, [(0, (50, 40, 50)), (.5, (130, 100, 90)), (1, (80, 64, 60))], -320, H + 320)
    glow(c, 560, 820, 700, (255, 220, 150), .55)
    c.drawPath(smooth([(280, 1300), (320, 720), (560, 560), (800, 720), (840, 1300)]), fill((255, 230, 170), .45))
    for i in range(16):
        x = r.uniform(-320, 1400); w = r.uniform(120, 260); h = r.uniform(200, 520)
        shape(c, poly([(x - w, -320), (x, h - 320 + r.uniform(200, 500)), (x + w, -320)]), mix((110, 86, 80), (70, 56, 56), r.random()), 5)
    for x in (-160, 1240): shape(c, poly([(x - 300, H + 320), (x - 160, 400), (x + 80, 300), (x + 300, H + 320)]), (96, 76, 70), 6)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((130, 108, 96)))
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1420, 2200), r.uniform(40, 110), r.uniform(16, 36)), (150, 126, 110), 4)
def p_taal(c):
    """A lotus lake by an ashram, alive again: green banks, pink lotuses, blue sky."""
    r = random.Random(4803); wgrad(c, [(0, (90, 160, 230)), (.6, (190, 225, 245)), (1, (210, 235, 240))], -320, H + 320)
    mountains(c, r, 1000, 260, (120, 170, 150), False)
    for x in (-140, 100, 980, 1230):
        c.drawLine(x, 1280, x, 760, line((110, 80, 56), 40))
        for q in range(5): c.drawCircle(x + (q - 2) * 70, 720 - (2 - abs(q - 2)) * 40, 110, fill((70, 150, 80)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((96, 170, 90)))
    shape(c, oval(540, 1720, 900, 260), (80, 150, 200), 6)
    for i in range(9):
        x, y = r.uniform(-100, 1180), r.uniform(1560, 1880); shape(c, oval(x, y, 70, 22), (60, 140, 80), 4)
        for q in (-1, 0, 1): shape(c, poly([(x + q * 22 - 14, y - 10), (x + q * 26, y - 60 + abs(q) * 14), (x + q * 22 + 14, y - 10)]), (246, 150, 180), 3)
def p_megh(c):
    """The gathering of the gods on the clouds outside the cave: soft gold and blue."""
    r = random.Random(4804); wgrad(c, [(0, (40, 70, 160)), (.5, (150, 180, 240)), (.85, (255, 226, 180)), (1, (250, 210, 170))], -320, H + 320)
    for x, h in ((-80, 300), (120, 400), (900, 360), (1120, 280)):
        c.drawPath(poly([(x - 40, 1250), (x - 40, 1250 - h), (x, 1150 - h), (x + 40, 1250 - h), (x + 40, 1250)]), fill((255, 240, 200), .4))
    cloudbank(c, r, 12, 300, 700, (255, 255, 255), .4, .9, 1.6); cloudbank(c, r, 16, 1280, 1440, (255, 250, 240), .95, 1.2, 2.0)
    c.drawRect(R(-320, 1460, W + 320, H + 320), fill((252, 246, 236)))
def p_aashram(c):
    """A rishis' ashram in the forest: a hut, a yagya altar, pots on the ground (teaser of bhaag 49)."""
    r = random.Random(4805); wgrad(c, [(0, (110, 170, 200)), (.6, (210, 220, 190)), (1, (170, 150, 110))], -320, H + 320)
    for x in (-120, 1200):
        c.drawLine(x, 1420, x, 700, line((100, 70, 50), 46))
        for q in range(5): c.drawCircle(x + (q - 2) * 80, 660 - (2 - abs(q - 2)) * 50, 130, fill((60, 130, 70)))
    shape(c, poly([(640, 1060), (860, 880), (1080, 1060)]), (190, 150, 80), 6); c.drawRect(R(670, 1060, 1050, 1420), fill((170, 130, 90)))
    c.drawRect(R(820, 1220, 920, 1420), fill((70, 50, 40)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((176, 150, 110)))

# ---------------- things
G = GY + 40
def B_(c, n, x, T, s, d, y, **k):
    """The child Hanuman (side view)."""
    k.setdefault("weapon", False); return stand(c, "bal", n, x, T, s, d, y, **k)
def lying(c, x, y, s, T, d=1):
    B_(c, "down", x, T, s, d, y, mood="sad", head=-6, shadow=False)
def kalash(c, x, y, rot=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    shape(c, oval(0, -50, 56, 50), (200, 120, 60), 5); c.drawRect(R(-22, -120, 22, -94), fill((190, 110, 56))); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """The child Hanuman big in front, Indra (vajra) and Surya behind him looking down at him: what will they make of him?"""
    u = ss(t / D); z = 1.02 + .08 * u; cam(c, z, 540, hy(z, G - 760, 640) + 40); bg(c, "swarna", p_swarna, -40 * u)
    front(c, "indra", 200, G - 40, .9, T, sit=0, arms=("rest", "abhay", .4 + .3 * sin(T * 1.2)), mood="n", shadow=False)
    front(c, "surya", 880, G - 40, .9, T, sit=0, arms=("rest", "abhay", .5 + .3 * sin(T * 1.4)), mood="happy", shadow=False)
    clouds_by(c, T, 300, 1500, 1700, 4881, 5, rgb=(255, 246, 230), a=.6)
    B_(c, "stand", 540, T, 1.35, 1 if (t % 2.4) < 1.2 else -1, G + 300, mood="n", head=-12 + 6 * sin(T * 3), a1u=30 + 20 * sin(T * 2.5), a1f=70, lean=-4)
    vig(c)
def s_charan(c, t, D, tk, T):
    """In the cave: Vayu bows down before Brahma, hands joined; the child lies still beside him."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 720, 560)); bg(c, "gufa", p_gufa, -30 * u)
    bow = .5 + .5 * sin(T * 2.2)
    front(c, "brahma", 880, G + 20, 1.05, T, sit=0, arms=("rest", "abhay", ss((t - 1) / .6)), mood="sad", shadow=False)
    stand(c, "vayu", "kneel", 190, T, 1.08, 1, G + 60, weapon=False, mood="sad", head=26 + 10 * bow, a1u=42, a1f=140, a2u=38, a2f=138, lean=20 + 12 * bow)
    lying(c, 720, G + 50, .85, T)
    vig(c)
def s_sparsh(c, t, D, tk, T):
    """Brahma bends and touches the child; golden light; the child opens his eyes, sits up and stands, smiling."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 560, hy(z, G - 640, 560)); bg(c, "ujala", p_ujala, 20 * u)
    reach = ss((t - .3) / .9); wake = ss((t - 1.6) / .6); up = ss((t - 2.8) / .6)
    glow(c, 790, G - 120, 240 + 80 * wake, (255, 220, 130), .55 * reach * (1 - .5 * up))
    stand(c, "brahma", "kneel", 210, T, 1.1, 1, G + 30, weapon=False, mood="happy" if wake > .3 else "n", head=20, a1u=40 + 45 * reach, a1f=80 + 20 * reach, lean=14 + 10 * reach * (1 - up))
    if wake < .05: lying(c, 930, G + 60, .9, T)
    elif up < .05: B_(c, "kneel", 780, T, .95, -1, G + 60, mood="happy", head=-10, a1u=30, a1f=70)
    else: B_(c, "stand", 780 + 6 * sin(T * 5), T, 1.0, -1, G + 60 - 30 * abs(sin(T * 4)) * up, mood="happy", head=-14, a1u=100 + 40 * up, a1f=140, a2u=80, a2f=120)
    vig(c)
def s_saans(c, t, D, tk, T):
    """The world breathes again: wind over the lotus lake, leaves fly, a rishi rises from his still pose and smiles."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 560, hy(z, G - 680, 600)); bg(c, "taal", p_taal, -40 * u)
    winds(c, T, 9, .5, (255, 255, 255), 500, 1.6); leaves(c, T, 14, 48)
    rise = ss((t - .8) / 1.2)
    if rise < .5: stand(c, "rishi", "kneel", 420, T * (.3 + rise), 1.15, 1, G + 20, mood="n" if rise < .2 else "happy", head=10 - 20 * rise, a1u=42, a1f=140, a2u=38, a2f=138, lean=10)
    else: stand(c, "rishi", "stand", 420, T, 1.15, 1, G + 20, mood="happy", head=-24 + 4 * sin(T * 2), a1u=60 + 60 * rise, a1f=110 + 30 * rise, lean=-6)
    vig(c)
def s_brahma(c, t, D, tk, T):
    """Close on Brahma before the gods on the clouds: 'Gods! Give this child boons!'"""
    u = ss(t / D); z = 1.5 + .08 * u; cam(c, z, 540, hy(z, G - 700, 620)); bg(c, "megh", p_megh, -30 * u)
    front(c, "brahma", 540 + 8 * sin(T * .8), G - 20, 1.1, T, sit=0, arms=("rest", "talk", .6 + .3 * sin(T * 1.6)), talk=tk.get("BR", 0), mood="happy", shadow=False)
    vig(c)
def s_indra(c, t, D, tk, T):
    """Indra, pleased, turns to the child and names him: Hanuman! The child looks up at him."""
    u = ss(t / D); z = 1.3 + .06 * u; cam(c, z, 560, hy(z, G - 740, 560)); bg(c, "megh", p_megh, -80 - 30 * u)
    tu = ss((t - .2) / .3)
    turn(c, 300, tu, lambda: front(c, "indra", 300, G + 20, 1.12, T, sit=0, arms="rest", mood="happy", shadow=False),
         lambda: stand(c, "indra", "talk", 300, T, 1.12, 1, G + 20, weapon=True, talk=tk.get("IN", 0), mood="happy", head=10, a1u=55, a1f=118))
    B_(c, "stand", 870, T, .95, -1, G + 40, mood="happy", head=-24 + 6 * sin(T * 2.4), a1u=30 + 10 * sin(T * 2), a1f=60)
    vig(c)
def s_vardaan(c, t, D, tk, T):
    """Boon after boon: Surya gives light (glow around the child), then Yam, then Shiv bless him (abhay)."""
    k = 3 * t / D; i = min(2, int(k)); tl = (k - i) * D / 3
    u = ss(tl / (D / 3)); z = 1.25 + .06 * u; cam(c, z, 560, hy(z, G - 740, 580)); bg(c, "megh", p_megh, -200 * i - 30 * u)
    who = ("surya", "yam", "shiva")[i]
    if i == 0: glow(c, 860, G - 220, 230, (255, 220, 120), .5 * ss(tl / .5))
    front(c, who, 340, G + 20, 1.12, T, sit=0, arms=("rest", "abhay", ss(tl / .4)), mood="happy", shadow=False)
    B_(c, "namaste" if i else "stand", 860, T, .95, -1, G + 40, mood="happy", head=(10 if i else -20) + 4 * sin(T * 2), **({} if i else dict(a1u=120, a1f=150)))
    vig(c)
def s_bhavishya(c, t, D, tk, T):
    """Brahma tells Vayu what his son will be (side view, facing him); then the child, small but fearless, in a hero pose."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.12 + .06 * u; cam(c, z, 570, hy(z, G - 720, 560)); bg(c, "megh", p_megh, -40 * u - 500)
        stand(c, "brahma", "talk", 290, T, 1.05, 1, G + 20, weapon=True, talk=tk.get("BR", 0), mood="happy", a1u=55, a1f=120)
        stand(c, "vayu", "stand", 860, T, 1.05, -1, G + 20, weapon=False, mood="happy", head=8 + 5 * sin(T * 1.8), a1u=30, a1f=60)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.2 + .12 * u; sx, sy = punchcam(t2, [(.1, .5)], 10); c.translate(sx, sy)
        cam(c, z, 600, hy(z, G - 760, 560)); bg(c, "swarna", p_swarna, -60 * u)
        glow(c, 560, G - 260, 300, (255, 210, 120), .45)
        stand(c, "vayu", "stand", 860, T, .95, -1, G - 60, weapon=False, mood="happy", head=-4, a1u=40, a1f=80, shadow=False)
        B_(c, "hero", 470, T, 1.15, 1, G + 60, mood="angry" if t2 > .6 else "happy", head=-8, a1u=150 + 10 * sin(T * 3), a1f=170)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: in an ashram the child knocks over a water pot; a rishi raises his hand in anger."""
    u = ss(t / D); z = 1.16 + .05 * u; cam(c, z, 600, hy(z, G - 700, 600)); bg(c, "aashram", p_aashram, -30 * u)
    kick = ss((t - .8) / .5)
    kalash(c, 600 + 140 * kick, G + 30 - 90 * sin(pi * kick), 100 * kick, 1.5)
    kalash(c, 500, G + 40, 0, 1.4)
    B_(c, "leap" if 0 < kick < 1 else "stand", 300 + 100 * kick, T, 1.0, 1, G + 40 - 80 * sin(pi * kick), j=60, mood="happy", head=-10, a1u=80, a1f=110)
    up = ss((t - 1.6) / .5)
    stand(c, "rishi", "point" if up > .5 else "stand", 950, T, 1.05, -1, G + 40, mood="angry" if up > .3 else "n", head=-4, a1u=40 + 120 * up, a1f=80 + 80 * up)
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+4Hz"), "जिस बच्चे पर इंद्र ने वज्र चलाया, देवताओं ने उसे क्या बना दिया?", "Jis bachche par Indra ne *vajra* chalaya, *devtaon* ne use kya bana diya?", pad=.12),
 L("charan", "N", (S, "-4%", "-2Hz"), "गुफा में वायु देव बेटे को लेकर ब्रह्मा जी के चरणों में गिर पड़े।", "Gufa mein *Vayu dev* bete ko lekar *Brahma ji* ke charnon mein gir pade.", pad=.12),
 L("sparsh", "N", (S, "-6%", "+2Hz"), "ब्रह्मा जी ने खेल-खेल में छुआ, और नन्हे हनुमान फिर जाग उठे!", "Brahma ji ne khel-khel mein *chhua*, aur nanhe Hanuman phir *jaag* uthe!", pad=.12, pre=.2),
 L("saans", "N", (S, "+8%", "+4Hz"), "वायु ने फिर साँस चलाई, और सारी सृष्टि खिल उठी।", "Vayu ne phir *saans* chalayi, aur saari srishti *khil* uthi.", pad=.12),
 L("brahma", "BR", (M, "-4%", "-13Hz"), "देवताओ! यह बालक तुम्हारा हर काम करेगा। इसे वरदान दो!", "Devtao! Yeh baalak tumhara har *kaam* karega. Ise *vardaan* do!", pad=.12),
 L("indra", "IN", (M, "+6%", "-6Hz"), "मेरे वज्र से इसकी हनु टूटी, तो इसका नाम होगा हनुमान! वज्र इसे कभी नहीं मारेगा!", "Mere vajra se iski *hanu* tooti, to iska naam hoga *Hanuman*! Vajra ise kabhi nahi maarega!", pad=.12, pre=.3),
 L("vardaan", "N", (S, "+10%", "+2Hz"), "सूर्य ने अपना तेज दिया; वरुण, यम, शिव और विश्वकर्मा ने कहा, हमारे अस्त्र इसे नहीं मारेंगे!", "*Surya* ne apna *tej* diya; Varun, Yam, Shiv aur Vishwakarma ne kaha, hamare *astra* ise nahi maarenge!", pad=.12),
 L("bhavishya", "BR", (M, "+0%", "-13Hz"), "वायु! तुम्हारा पुत्र अजेय होगा, और रावण के नाश के लिए ऐसा पराक्रम करेगा कि सब काँप उठेंगे!", "Vayu! Tumhara putra *ajay* hoga, aur Ravan ke naash ke liye aisa *parakram* karega ki sab kaanp uthenge!", pad=.2, pre=.4),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: नन्हे हनुमान ने ऋषियों को सताया, और मिला एक अनोखा श्राप!", "Agle bhaag mein: nanhe Hanuman ne *rishiyon* ko sataya, aur mila ek anokha *shrap*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, charan=0, sparsh=1, saans=2, brahma=1, indra=2, vardaan=2, bhavishya=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .2), (110, .14), (146.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(48)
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
        if n == "hook": au.add(f, s + .1, boom(.8), .5); au.add(f, s + .4, au.bell(660, 2.4), .2)
        if n == "sparsh": au.add(f, s + .3, au.bell(880, 3.0), .3); au.add(f, s + 1.6, au.bell(1175, 2.0), .2)
        if n == "saans": wh(s + .1, .45, 2.6); wh(s + 1.6, .35, 2.0)
        if n == "brahma": au.add(f, s + .1, au.bell(440, 2.4), .2)
        if n == "indra": au.add(f, s + .5, au.bell(587, 2.0), .2)
        if n == "vardaan":
            for i in range(3): au.add(f, s + i * D / 3 + .1, au.bell((660, 740, 880)[i], 1.8), .25)
        if n == "bhavishya": au.add(f, s + D * .5 + .1, boom(.9), .6)
        if n == "end": au.add(f, s + .8, boom(.4), .3); au.add(f, s + 1.6, au.bell(330, 2.4), .2)
if __name__ == "__main__": run("bhaag048", LINES, SH, ("RAMAYAN  |  BHAAG 48", "HANUMAN KE VARDAAN"), mus, fx)
