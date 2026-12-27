"""Ramayan bhaag 85 (Baal kaand, sarg 34): after the wedding of his daughters Kushanabha performs a sacrifice for a son.
At its start King Kusha, son of Brahma, tells him: "you will obtain a son like thyself, name him Gadhi, he will bring
you immortal renown." In time Gadhi is born. Vishvamitra: "this Gadhi, O Rama, was my father; born in the family of
Kusha I am called Kaushika. My elder sister Satyavati was the faithful wife of Richika; when her lord died she went
to heaven and became the river Kaushiki, flowing near the Himalayas to bless the world. Through love of her I dwell on
its banks." The night is far spent; the munis praise him: "of the dynasty of Kusha you are the most illustrious".
Ram and Lakshman, full of wonder, bow to him and retire to sleep.
Script: scripts/085.md. Kush, Kushnabh, Vishvamitra, Ram, Lakshman from the cast (unchanged); Richik is new in the cast
(he comes back in sarg 61). Satyavati appears only here; the munis are nameless. Gadhi's birth is only told.
    python engine/bhaag085.py preview   -> out/preview_bhaag085.jpg
    python engine/bhaag085.py           -> out/sample_bhaag085.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag076 import fire
from bhaag082 import p_shona_raat, rock
from bhaag040 import hut
from bhaag084 import p_yagya, vedi
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Kush", "Kushnabh", "Richik"):
    rig.CAST[n.lower()] = fa.make(BY[n])
sp = dict(name="satyavati", kind="human", sex="f", age="young", build="normal", hair="braid", hair_rgb=[26, 16, 22], beard="none", crown="none",
          tilak="bindi", eyes="kind", top="blouse", lower="saree", weapon="none", pose="stand", size=1.0,
          skin=[234, 194, 152], cloth=[236, 244, 250], edge=[40, 130, 200], jewel=[250, 210, 90])
rig.CAST["satyavati"] = fa.make(sp)
for i in range(2): rig.CAST[f"muni{i + 1}"] = fa.make(fa.auto("rishi", 8501 + i, CASTF, f"Shona tat ke muni {i + 1}"))

# ---------------- places, painted once
G = GY + 40
def p_kaushiki(c):
    """The Kaushiki near the Himalayas, bright morning: clear blue sky, snow peaks, pine slopes, a pebbled bank (the
    water itself is made in the shot with look.water)."""
    r = random.Random(8511); wgrad(c, [(0, (60, 120, 200)), (.4, (170, 210, 240)), (.6, (210, 230, 236)), (1, (120, 140, 130))], -320, H + 320)
    cloudbank(c, r, 4, 250, 560, (255, 255, 255), .6, .7, 1.1)
    mountains(c, r, 1000, 420, (110, 130, 170), (246, 250, 255), 7)
    mountains(c, r, 1180, 220, (70, 110, 90), None, 9)
    for i in range(14):
        x = -260 + i * 120 + r.uniform(-30, 30); h = r.uniform(180, 300); y = 1300 - r.uniform(0, 60)
        c.drawPath(poly([(x - 50, y), (x, y - h), (x + 50, y)]), fill(mix((40, 90, 70), (20, 50, 40), r.random() * .5)))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((150, 146, 136)))
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1295, 1480); c.drawOval(R(x - 16, y - 8, x + 16, y + 8), fill(mix((190, 186, 176), (110, 106, 100), r.random())))
def p_richik(c):
    """Richik's hermitage in the afternoon: warm sky, flowering kadamba trees in orange, a thatched hut, a mud yard."""
    r = random.Random(8512); wgrad(c, [(0, (90, 150, 210)), (.45, (250, 220, 180)), (.62, (200, 190, 120)), (1, (150, 120, 80))], -320, H + 320)
    cloudbank(c, r, 3, 300, 620, (255, 240, 220), .55, .7, 1.1)
    for x, h, lf in ((-220, 1100, (220, 140, 50)), (1000, 900, (90, 140, 70)), (1300, 1120, (230, 150, 60))): tree(c, x, 1280, h, r, lf, (100, 70, 46))
    hut(c, 760, 1270, .95, False)
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((190, 150, 100)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + 24, y - 10, line((150, 160, 80), 4))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1280, 1330); c.drawCircle(x, y, r.uniform(6, 12), fill(r.choice([(250, 170, 60), (250, 240, 220)])))
def p_himgiri(c):
    """The high Himalaya at dawn: pink-gold sky, a ring of great snow peaks, a dark rocky ledge in front."""
    r = random.Random(8513); wgrad(c, [(0, (60, 60, 130)), (.35, (240, 160, 170)), (.55, (255, 220, 180)), (1, (90, 80, 100))], -320, H + 320)
    glow(c, 540, 760, 420, (255, 236, 200), .45)
    mountains(c, r, 900, 520, (130, 120, 170), (255, 246, 250), 5)
    mountains(c, r, 1150, 260, (80, 80, 120), (230, 230, 246), 8)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((70, 64, 80)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1310, 2200); c.drawOval(R(x - 30, y - 10, x + 30, y + 10), fill((90, 84, 100)))

# ---------------- things
def stream(c, T, pts, w, a=1., rgb=(150, 210, 250)):
    """A shining river coming down from the peaks: a band along pts with white streaks running down it."""
    if a <= 0: return
    p = smooth(pts, False); c.drawPath(p, line(mix(rgb, (40, 90, 160), .4), w * 1.3, .9 * a)); c.drawPath(p, line(rgb, w, a)); c.drawPath(p, line((240, 250, 255), w * .35, .7 * a))
    m = skia.PathMeasure(p, False); L_ = m.getLength()
    for i in range(18):
        u = ((T * .35 + i / 18) % 1); q = m.getPosTan(u * L_)
        if q: (x, y), _ = q; o = sin(i * 2.3) * w * .3; c.drawLine(x + o, y, x + o, y + 30 + 30 * u, line((255, 255, 255), 5, .8 * a))
def ganga(c, T, pts, w0, w1, a=1.):
    """A river coming down a mountain, narrow at the top and wide below, with white foam streaks running down."""
    p = smooth(pts, False); m = skia.PathMeasure(p, False); L_ = m.getLength(); n = 40; L2, R2, C = [], [], []
    for i in range(n + 1):
        q = m.getPosTan(L_ * i / n)
        if not q: continue
        (x, y), (tx, ty) = q; w = w0 + (w1 - w0) * (i / n) ** 1.3; L2.append((x - ty * w * .5, y + tx * w * .5)); R2.append((x + ty * w * .5, y - tx * w * .5)); C.append((x, y, tx, ty, w))
    c.drawPath(poly(L2 + R2[::-1]), fill((90, 160, 220), .95 * a)); c.drawPath(poly(L2 + R2[::-1]), line((230, 246, 255), 5, .8 * a))
    for j in range(26):
        u = (T * .22 + j / 26) % 1; i = int(u * (len(C) - 2)); x, y, tx, ty, w = C[i]; o = (sin(j * 2.7) * .35) * w
        x2, y2, *_ = C[i + 1]; c.drawLine(x - ty * o, y + tx * o, x2 - ty * o, y2 + tx * o, line((245, 252, 255), 4 + 6 * u, .8 * a))
    glow(c, pts[0][0], pts[0][1], 200, (220, 240, 255), .45 * a)
def faded(c, a, f):
    """Draw f() with opacity a."""
    if a <= 0: return
    if a >= 1: f(); return
    c.saveLayerAlpha(None, int(255 * a)); f(); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: on the bank of a Himalayan river Satyavati stands big, facing us, joining her palms; soft light behind her;
    the river at her feet mirrors her (how did she become a river?)."""
    u = ss(t / D); z = 1.0 + .08 * u; y0 = G - 100; cam(c, z, 540, y0 - 430 / z); bg(c, "kaushiki", p_kaushiki, -20 * u, 10)
    glow(c, 540, y0 - 380, 420 + 30 * sin(T * 2), (200, 230, 255), .4)
    front(c, "satyavati", 540, y0, 1.12, T, sit=0, arms=("rest", "namaste", ss((t - .4) / .7)), mood="n", shadow=False)
    look.water(c, y0 + 30, y0, (30, 90, 130))
    vig(c)
def s_yagya(c, t, D, tk, T):
    """Kushnabh, facing us, before the yagya fire with joined palms; he offers into the fire, sparks fly up."""
    look.mood("sandhya"); u = ss(t / D); z = 1.2 + .1 * u; y0 = G; cam(c, z, 600 + 20 * sin(t * .6), hy(z, y0 - 960, 560)); bg(c, "yagya", p_yagya, 20 * u, 10)
    vedi(c, 300, y0 + 30); fire(c, 300, y0 - 190, T, 1.9 + .3 * ss((t - 1.5) / .4)); look.light(c, 300, y0 - 320, (255, 150, 60), 560, 1.2)
    front(c, "kushnabh", 760, y0, 1.06, T, sit=0, arms=("rest", "namaste", ss((t - .2) / .5)), mood="n", shadow=False)
    look.particles(c, "ember", T, 16, (160, 700, 460, y0 - 300), 851)
    vig(c)
def s_kush(c, t, D, tk, T):
    """King Kush, close, facing us, raises his hand in blessing and speaks; Kushnabh at the left bows with joined palms."""
    look.mood("sandhya"); u = ss(t / D); z = 1.22 + .06 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 1000, 560)); bg(c, "yagya", p_yagya, -20 * u, 10)
    look.light(c, -80, y0 - 300, (255, 150, 60), 500, .9)
    b = ss((t - .3) / .6)
    stand(c, "kushnabh", "namaste", 250, T, .98, 1, y0 + 10, weapon=False, mood="happy" if t > D * .6 else "n", lean=6 + 14 * b, head=10 + 10 * b + 4 * sin(T * 1.6))
    front(c, "kush", 760, y0, 1.1, T, sit=0, arms=("rest", "abhay", ss((t - .1) / .5)), talk=tk.get("KU", 0), mood="happy", shadow=False)
    vig(c)
def s_pita(c, t, D, tk, T):
    """Night by the Shona: Vishvamitra on a rock, facing us, tells; the sacred fire burns; Ram at the left listens and
    nods in wonder."""
    look.mood("raat"); u = ss(t / D); z = 1.12 + .08 * u; y0 = G; cam(c, z, 600, hy(z, y0 - 860, 600)); bg(c, "shona_raat", p_shona_raat, 20 * u, 10)
    rock(c, 760, y0, 190, 150)
    front(c, "vishvamitra", 760, y0, 1.06, T, sit=1, arms=("knees", "talk", .5 + .5 * sin(T * 1.5)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    stand(c, "ram", "namaste", 230, T, .98, 1, y0 + 10, weapon=False, mood="happy" if t > D * .55 else "n", head=12 + 6 * sin(T * 1.3) + 6 * ss((t - D * .55) / .3))
    fire(c, 470, y0 + 120, T, 1.0); look.light(c, 470, y0 + 20, (255, 150, 60), 480, 1.2)
    vig(c)
def s_kaushik(c, t, D, tk, T):
    """Vishvamitra, close on face and chest, proud: born in the family of Kusha, I am called Kaushika."""
    look.mood("raat"); u = ss(t / D); z = 1.55 + .1 * u; y0 = G; cam(c, z, 560 + 20 * sin(t * .7), hy(z, y0 - 860, 620)); bg(c, "shona_raat", p_shona_raat, -30 * u, 10)
    rock(c, 560, y0, 200, 150)
    front(c, "vishvamitra", 560, y0, 1.08, T, sit=1, arms=("knees", "abhay", ss((t - .5) / .5)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    look.light(c, 250, y0 - 80, (255, 150, 60), 420, 1.0)
    vig(c)
def s_behen(c, t, D, tk, T):
    """Richik's hermitage by day: Satyavati walks in and joins her palms to her husband, the muni Richik, who smiles and
    nods."""
    u = ss(t / D); z = 1.14 + .08 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 960, 600)); bg(c, "richik", p_richik, -20 * u, 10)
    walk(c, "satyavati", -60, 330, t, .0, 1.6, 1.02, 1, y0 + 10, n="namaste", mood="happy")
    stand(c, "richik", "stand", 800, T, 1.06, -1, y0, weapon=False, mood="happy", head=2 + 8 * ss((t - 1.8) / .4) * (1 - ss((t - 2.6) / .4)) + 2 * sin(T * 1.4))
    vig(c)
def s_nadi(c, t, D, tk, T):
    """Payoff: on the Kaushiki bank Satyavati, facing us in a soft light, rises and fades into the river, which shines
    and flows on, to bless the world."""
    u = ss(t / D); z = 1.08 - .08 * u; y0 = G - 100; cam(c, z, 540, y0 - 430 / z); bg(c, "kaushiki", p_kaushiki, 20 * u, 10)
    k = ss((t - .9) / 2.4); d = ss((t - 3.2) / 1.4)
    gy = y0 - 380 - 260 * k + (260 + 380 + 10) * d
    glow(c, 540, gy, (400 + 40 * sin(T * 2)) * (1 - .25 * d) * (1 + .3 * k), (255, 232, 170), .55 + .35 * k)
    look.light(c, 540, gy, (255, 220, 150), 360 + 200 * d, .6 + .8 * k)
    faded(c, 1 - k, lambda: front(c, "satyavati", 540, y0 - 260 * k, 1.12, T, sit=0, arms="namaste", mood="happy", shadow=False))
    look.water(c, y0 + 30, y0, (30 + 40 * d, 100 + 60 * d, 140 + 60 * d))
    vig(c)
def s_kinare(c, t, D, tk, T):
    """Vishvamitra walks to the bank of the Kaushiki and joins his palms to the river, his sister; the water mirrors him."""
    u = ss(t / D); z = 1.06 + .06 * u; y0 = G - 100; cam(c, z, 560, y0 - 430 / z); bg(c, "kaushiki", p_kaushiki, -30 * u, 10)
    walk(c, "vishvamitra", 980, 640, t, .0, 1.6, 1.08, -1, y0, n="namaste", mood="happy")
    look.water(c, y0 + 30, y0, (30, 110, 150))
    vig(c)
def s_stuti(c, t, D, tk, T):
    """Night by the Shona: two munis praise Vishvamitra with joined palms; he sits in the middle, facing us; at the end
    Ram and Lakshman bow to him."""
    look.mood("raat"); u = ss(t / D); z = 1.04 + .06 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "shona_raat", p_shona_raat, 20 * u, 10)
    cut = D * .55
    if t < cut:
        rock(c, 540, y0, 190, 140)
        front(c, "vishvamitra", 540, y0, .96, T, sit=1, arms=("knees", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False)
        stand(c, "muni1", "namaste", 150, T, .96, 1, y0 + 10, weapon=False, mood="happy", talk=tk.get("MU", 0), head=8 + 6 * sin(T * 2.2))
        stand(c, "muni2", "namaste", 940, T + 1, .96, -1, y0 + 10, weapon=False, mood="happy", head=8 + 6 * sin(T * 2.0 + 1))
        fire(c, 540, y0 + 170, T, .9); look.light(c, 540, y0 + 80, (255, 150, 60), 440, 1.1)
    else:
        b = ss((t - cut - .2) / .6); b2 = ss((t - cut - .5) / .6)
        rock(c, 870, y0, 170, 150)
        front(c, "vishvamitra", 870, y0, .94, T, sit=1, arms=("knees", "abhay", 1.), mood="happy", shadow=False)
        stand(c, "lakshman", "namaste", 160, T + .5, .94, 1, y0 + 10, weapon=False, mood="happy", lean=6 + 22 * b2, head=10 + 14 * b2)
        stand(c, "ram", "namaste", 390, T, .98, 1, y0 + 10, weapon=False, mood="happy", lean=6 + 22 * b, head=10 + 14 * b)
        look.light(c, 560, y0 + 40, (255, 150, 60), 440, 1.0)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: high in the Himalaya a shining stream pours down from the snow peaks; Ram, big at the right, looks up in
    wonder with joined palms (next: the origin of the holy Ganga)."""
    u = ss(t / D); z = 1.06 + .1 * u; y0 = G; cam(c, z, 520, hy(z, y0 - 1000, 560)); bg(c, "himgiri", p_himgiri, 20 * u, 10)
    ganga(c, T, [(470, 640), (420, 860), (500, 1060), (360, 1300), (150, 1560), (-200, 1800)], 14, 210)
    stand(c, "ram", "namaste", 820, T, 1.04, -1, y0, weapon=False, mood="happy", head=-14 + 4 * sin(T * 1.2), lean=-4)
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "विश्वामित्र की अपनी बड़ी बहन, एक जीती-जागती स्त्री, नदी कैसे बन गई?", "Vishwamitra ki apni badi behen, ek jeeti-jaagti stree, *nadi* kaise ban gayi?", pad=.1),
 L("yagya", "N", (S, "+8%", "+2Hz"), "बेटियों के विवाह के बाद राजा कुशनाभ ने पुत्र के लिए यज्ञ किया।", "Betiyon ke vivah ke baad raja *Kushnabh* ne putra ke liye *yagya* kiya.", pad=.1),
 L("kush", "KU", (M, "-6%", "-14Hz"), "पुत्र, तुम्हें अपने जैसा पुत्र मिलेगा। उसका नाम गाधि रखना, वो तुम्हें अमर यश देगा!", "Putra, tumhe apne jaisa putra milega. Uska naam *Gadhi* rakhna, woh tumhe *amar yash* dega!", pad=.15),
 L("pita", "VM", (M, "-6%", "-18Hz"), "कुछ समय बाद गाधि का जन्म हुआ। राम, वही गाधि मेरे पिता थे!", "Kuchh samay baad *Gadhi* ka janm hua. Ram, wahi Gadhi mere *pita* the!", pad=.15),
 L("kaushik", "VM", (M, "-2%", "-16Hz"), "कुश के कुल में जन्मा, इसलिए मैं कौशिक कहलाया।", "Kush ke kul mein janma, isliye main *Kaushik* kahlaya.", pad=.15),
 L("behen", "VM", (M, "-8%", "-18Hz"), "मेरी बड़ी बहन सत्यवती थी, मुनि ऋचीक की पतिव्रता पत्नी।", "Meri badi behen *Satyavati* thi, muni *Richik* ki pativrata patni.", pad=.15),
 L("nadi", "N", (S, "-10%", "+0Hz"), "पति के देहांत के बाद वो स्वर्ग गई, और संसार के कल्याण के लिए कौशिकी नदी बन गई!", "Pati ke dehant ke baad woh *swarg* gayi, aur sansar ke kalyan ke liye *Kaushiki nadi* ban gayi!", pad=.25, pre=.4),
 L("kinare", "VM", (M, "-8%", "-18Hz"), "बहन के प्रेम में, मैं हिमालय के पास कौशिकी के किनारे रहता हूँ।", "Behen ke prem mein, main Himalaya ke paas *Kaushiki* ke kinare rehta hoon.", pad=.15),
 L("stuti", "MU", (M, "+4%", "-12Hz"), "साधु, साधु! कुश के वंश में आप सबसे महान हैं, विश्वामित्र!", "Sadhu, sadhu! Kush ke vansh mein aap sabse *mahaan* hain, Vishwamitra!", pad=.2),
 L("agle", "N", (S, "+4%", "+6Hz"), "अगले भाग में: पवित्र गंगा कहाँ से आई?", "Agle bhaag mein: pavitra *Ganga* kahan se aayi?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, yagya=1, kush=1, pita=0, kaushik=0, behen=0, nadi=2, kinare=0, stuti=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .11), (110.0, .07), (146.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(85)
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
    water = lambda t, d=2.0, g=.12: au.add(f, t, au.band(au.noise(d), 300, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3); water(s, 2.5, .14)
        if n == "kush": au.add(f, s + .2, au.bell(440, 2.4), .12)
        if n == "nadi": au.add(f, s + 1.0, au.bell(587, 3.0), .14); water(s + 1.5, 3.0, .16)
        if n == "kinare": water(s, 2.0, .1)
        if n == "agle": au.add(f, s + .4, au.bell(523, 3.0), .14); water(s, 3.0, .14)
if __name__ == "__main__": run("bhaag085", LINES, SH, ("RAMAYAN  |  BHAAG 85", "KAUSHIKI NADI KI KATHA"), mus, fx)
