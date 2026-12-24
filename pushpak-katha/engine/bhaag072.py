"""Ramayan bhaag 72 (Baal kaand, sarg 21): Vishvamitra, angry: "You are born of Raghu's line, how can you break your
promise? If so, I will go; live at ease with your kin, O breaker of your word!" At his wrath the earth shakes and the
gods tremble. Vasishtha steps in: "You are of Ikshvaku's line, dharma itself; one who breaks a promise loses the merit
of all his good deeds. Ram is under Vishvamitra's protection: who can steal nectar surrounded by fire? The sage knows
all the divine weapons (Jaya's and Suprabha's); he asks for Ram for Ram's own good." The king gladly agrees.
Script: scripts/072.md. Dashrath, Vishvamitra, Vasishtha, Ram, Lakshman, Indra from the cast (unchanged). 60 fps.
    python engine/bhaag072.py preview   -> out/preview_bhaag072.jpg
    python engine/bhaag072.py           -> out/sample_bhaag072.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars, tree
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha, throne, seated, sit_ground
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag049 import fire, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Dashrath", "Vasishtha", "Ram", "Lakshman", "Indra"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["dashrath"]["weapon"] = None

# ---------------- places, painted once
def p_swarg(c):
    """Swarg among the clouds: deep blue-violet sky, golden light below, cloud banks."""
    r = random.Random(7211); wgrad(c, [(0, (30, 40, 110)), (.55, (120, 110, 190)), (1, (250, 200, 150))], -320, H + 320); stars(c, r, 40, 600)
    cloudbank(c, r, 7, 900, 1500, (240, 236, 255), .6, .8, 1.5)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((236, 230, 250)))
    for i in range(14): x = r.uniform(-300, 1380); c.drawCircle(x, 1430 + r.uniform(-20, 30), r.uniform(80, 160), fill((250, 248, 255)))
def p_agni(c):
    """Dark night backdrop for the nectar pot in its ring of fire."""
    r = random.Random(7212); wgrad(c, [(0, (14, 6, 20)), (.6, (70, 24, 30)), (1, (30, 10, 14))], -320, H + 320)
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(100, 1300), r.uniform(3, 7), fill((255, 170, 70), .3))
    c.drawRect(R(-320, 1450, W + 320, H + 320), fill((50, 22, 20)))
def p_divya(c):
    """A divine space for the sage's weapons: violet-gold glow, faint rays."""
    r = random.Random(7213); wgrad(c, [(0, (40, 20, 70)), (.5, (150, 80, 120)), (1, (255, 190, 110))], -320, H + 320)
    for i in range(16):
        a = -pi + i * pi / 15; c.drawLine(540, 1100, 540 + cos(a) * 1600, 1100 + sin(a) * 1600, line((255, 230, 170), 26, .07))
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((110, 60, 70)))
def p_van(c):
    """The road out of Ayodhya at dawn: the golden city far behind, trees, a dusty path."""
    r = random.Random(7214); wgrad(c, [(0, (110, 160, 220)), (.6, (255, 210, 160)), (1, (255, 236, 200))], -320, H + 320)
    cloudbank(c, r, 5, 300, 650, (255, 246, 236), .5, .7, 1.3)
    for x, h in ((820, 260), (900, 330), (980, 240)): c.drawRect(R(x - 30, 1150 - h, x + 30, 1150), fill((230, 190, 120)))
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((120, 160, 80)))
    for x, h in ((-80, 640), (160, 520), (1160, 600)): tree(c, x, 1220, h, r, (60, 130, 70))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((206, 170, 120)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 30, y, line((176, 140, 96), 4))

# ---------------- things
G = GY + 40
def flash(c, t, at, a=.5, rgb=(255, 230, 255)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def kalash(c, x, y, k, T):
    """A golden pot of nectar (amrit) with a soft shine and a lid."""
    shape(c, smooth([(x - 70 * k, y), (x - 120 * k, y - 110 * k), (x - 90 * k, y - 210 * k), (x - 46 * k, y - 240 * k), (x + 46 * k, y - 240 * k), (x + 90 * k, y - 210 * k), (x + 120 * k, y - 110 * k), (x + 70 * k, y)]), (240, 190, 60), 6)
    c.drawRect(R(x - 60 * k, y - 270 * k, x + 60 * k, y - 236 * k), fill((220, 160, 40)))
    c.drawCircle(x, y - 300 * k, 30 * k, fill((250, 210, 80)))
    c.drawOval(R(x - 70 * k, y - 190 * k, x - 30 * k, y - 120 * k), fill((255, 250, 220), .5 + .2 * sin(T * 3)))
    for i in range(3): q = (T * .7 + i / 3) % 1; c.drawCircle(x + 20 * sin(T + i), y - 330 * k - 160 * q, 10 * (1 - q), fill((255, 250, 200), .8 * (1 - q)))
def ring(c, x, y, T, rx, ry, k, n=9, back=True):
    """Flames on an ellipse around (x, y): back half (behind the pot) or front half."""
    for i in range(n):
        a = pi + i * pi / (n - 1) if back else i * pi / (n - 1)
        fire(c, x + cos(a) * rx, y + sin(a) * ry, T + i * .7, k, 1.)
def astra(c, T, cx, cy, r0, a):
    """Divine weapons (arrows, discs, spears) slowly circling the sage."""
    for i in range(8):
        ang = T * .6 + i * pi / 4; x = cx + cos(ang) * r0; y = cy + sin(ang) * r0 * .55
        c.save(); c.translate(x, y); c.scale(1.8, 1.8); c.rotate(ang * 180 / pi + 90)
        if i % 3 == 0:
            c.drawCircle(0, 0, 36, fill((255, 210, 70), a)); c.drawCircle(0, 0, 36, line((200, 120, 30), 5, a)); c.drawCircle(0, 0, 12, fill((230, 80, 40), a)); [c.drawLine(cos(q) * 12, sin(q) * 12, cos(q) * 34, sin(q) * 34, line((200, 120, 30), 4, a)) for q in np.arange(8) * pi / 4]
        elif i % 3 == 1:
            c.drawLine(0, -70, 0, 70, line((250, 230, 200), 10, a)); c.drawPath(poly([(0, 60), (-16, 84), (16, 84)]), fill((220, 60, 50), a)); c.drawPath(poly([(0, -100), (-18, -66), (18, -66)]), fill((255, 210, 80), a))
        else:
            c.drawLine(0, -80, 0, 80, line((200, 150, 90), 11, a)); c.drawPath(poly([(0, -130), (-22, -74), (22, -74)]), fill((240, 240, 255), a))
        c.restore()
def dust(c, T, n, a, seed):
    """Dust and small stones falling from above while the earth shakes."""
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(-200, 1280); q = (T * r.uniform(.5, 1.) + r.random()) % 1
        c.drawCircle(x, -100 + 1500 * q, r.uniform(4, 10), fill((200, 170, 130), a * (1 - q * .6)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: King Dashrath, big, close, facing us, torn; the sage's angry red light flickers behind him."""
    sx, sy = punchcam(t, [(.5, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "sabha", p_sabha, 30 * u, -20 * u)
    c.drawPaint(fill((60, 10, 10), .18 + .08 * sin(T * 3)))
    glow(c, 540, y0 - 520, 380 + 40 * sin(T * 2.4), (255, 110, 50), .32)
    front(c, "dashrath", 540 + 5 * sin(T * 1.3), y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), mood="sad", shadow=False)
    petals(c, T, 6, 7221); vig(c)
def s_kul(c, t, D, tk, T):
    """Vishvamitra, close, facing us, angry: 'Born in Raghu's line, will you break your promise?'"""
    sx, sy = punchcam(t, [(.1, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.48 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "sabha", p_sabha, -20 * u, 10)
    c.drawPaint(fill((70, 12, 10), .2))
    glow(c, 540, y0 - 520, 400 + 40 * sin(T * 3), (255, 110, 40), .35)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .55 else ("talk", "abhay", ss((t - D * .55) / .3))
    front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=arms, talk=tk.get("VM", 0), mood="angry", shadow=False)
    vig(c)
def s_jaata(c, t, D, tk, T):
    """The sage turns away and strides off; Dashrath, hands folded, steps after him, pleading."""
    u = ss(t / D); z = 1.02 + .06 * u; cam(c, z, 560, hy(z, G - 780, 600)); bg(c, "sabha", p_sabha, -20 + 30 * u, -20)
    c.drawPaint(fill((30, 10, 30), .15))
    walk(c, "dashrath", 250, 380, t, D * .45, D * .75, 1.0, 1, G + 60, n="namaste", A=40, mood="sad", head=8, lean=8)
    trn = ss((t - .5) / .3)
    if trn < 1:
        turn(c, 760, trn * 2 if trn < .5 else 1, lambda: stand(c, "vishvamitra", "talk", 760, T, 1.04, -1, G + 60, weapon=False, mood="angry", talk=tk.get("VM", 0), a1u=40, a1f=90),
             lambda: stand(c, "vishvamitra", "stand", 760, T, 1.04, 1, G + 60, weapon=False, mood="angry", talk=tk.get("VM", 0)))
    else:
        walk(c, "vishvamitra", 760, 1000, t, .9, D * .8, 1.04, 1, G + 60, A=46, mood="angry", talk=tk.get("VM", 0), head=-6 + 4 * sin(T * 2))
    petals(c, T, 5, 7222); vig(c)
def s_kaanp(c, t, D, tk, T):
    """The earth shakes at his wrath: the court trembles, dust falls; cut to the sky, where Indra trembles on his cloud."""
    cut = D * .5; sh = 14 * sin(T * 31) + 8 * sin(T * 47)
    c.translate(sh, .6 * sh)
    if t < cut:
        u = ss(t / cut); z = 1.05 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 860, 620)); bg(c, "sabha", p_sabha, 0, -10)
        c.drawPaint(fill((60, 14, 10), .22))
        glow(c, 540, y0 - 500, 460 + 50 * sin(T * 5), (255, 100, 40), .4)
        front(c, "vishvamitra", 540, y0, .98, T, sit=0, arms=("rest", "abhay", ss(t / .3)), mood="angry", shadow=False)
        dust(c, T, 40, .8, 7231); flash(c, t, .05, .3, (255, 200, 150))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.3 + .1 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "swarg", p_swarg, 20 * u)
        flash(c, q, .03, .35)
        front(c, "indra", 540 + 6 * sin(T * 30), y0, 1.0, T, sit=0, arms=("rest", "namaste", ss(q / .4)), mood="sad", shadow=False)
        dust(c, T, 16, .4, 7232)
    vig(c)
def s_guru(c, t, D, tk, T):
    """Vasishtha, the royal guru, strides in from the left, staff in hand; Dashrath turns to him."""
    u = ss(t / D); z = 1.02 + .06 * u; cam(c, z, 540, hy(z, G - 780, 600)); bg(c, "sabha", p_sabha, 40 - 40 * u, -10)
    walk(c, "vasishtha", -200, 260, t, 0., D * .65, 1.04, 1, G + 60, A=44, mood="n", weapon=False)
    look = ss((t - D * .3) / .4)
    stand(c, "dashrath", "namaste", 870, T, 1.04, -1, G + 60, weapon=False, mood="sad", head=10 - 10 * look, lean=6)
    petals(c, T, 6, 7241); vig(c)
def s_punya(c, t, D, tk, T):
    """Vasishtha, close, facing us, firm: 'He who breaks his word loses the merit of all his good deeds!'"""
    u = ss(t / D); z = 1.46 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "sabha", p_sabha, 20 - 30 * u, 0)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .5 else ("talk", "abhay", ss((t - D * .5) / .3))
    front(c, "vasishtha", 540 + 4 * sin(T * .8), y0, 1.04, T, sit=0, arms=arms, talk=tk.get("VS", 0), mood="n", shadow=False)
    petals(c, T, 5, 7242); vig(c)
def s_amrit(c, t, D, tk, T):
    """Nectar pot in a ring of fire; then Ram stands safe with Vishvamitra raising a protecting hand behind him."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.2 + .14 * u; cam(c, z, 540, hy(z, G - 640, 760)); bg(c, "agni", p_agni, 20 * u)
        rise = ss(t / .5); cx, cy = 540, G - 40
        glow(c, cx, cy - 200, 380, (255, 200, 90), .35)
        ring(c, cx, cy, T, 380, 90, .8 * rise, back=True); kalash(c, cx, cy, 1.25, T); ring(c, cx, cy, T, 380, 90, .9 * rise, back=False)
        sparks(c, cx, cy - 200, T, t, 14, rise)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.12 + .06 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 880, 600)); bg(c, "sabha", p_sabha, -20 * u)
        stand(c, "vishvamitra", "stand", 810, T, 1.0, -1, y0 + 10, weapon=False, mood="n", a1u=60 * ss(q / .5), a1f=60 + 60 * ss(q / .5), head=-4 + 3 * sin(T * 1.4))
        front(c, "ram", 360, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((q - .2) / .5)), mood="happy", shadow=False)
    vig(c)
def s_astra(c, t, D, tk, T):
    """Vishvamitra, big, facing us; the divine weapons he masters circle him in a golden glow."""
    u = ss(t / D); z = 1.24 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "divya", p_divya, 0, -20 * u)
    a = ss((t - .2) / .6); cx, cy = 540, y0 - 560
    glow(c, cx, cy, 460 + 30 * sin(T * 2), (255, 210, 120), .35 * a)
    c.save(); c.clipRect(R(-400, -400, W + 400, cy)); astra(c, T, cx, cy, 520, a); c.restore()
    front(c, "vishvamitra", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .5)), mood="happy", shadow=False)
    c.save(); c.clipRect(R(-400, cy, W + 400, H + 400)); astra(c, T, cx, cy, 520, a); c.restore()
    vig(c)
def s_maan(c, t, D, tk, T):
    """The answer: Dashrath, on his throne facing us, smiles and raises his hand: Ram may go; petals fall."""
    u = ss(t / D); z = 1.2 + .14 * u; cam(c, z, 540, hy(z, sit_ground(.94) - 680, 640)); bg(c, "sabha", p_sabha, 0, -30 * u)
    glow(c, 540, sit_ground(.94) - 520, 420, (255, 230, 160), .25 * ss(t / .6))
    throne(c, 540)
    seated(c, "dashrath", T, x=540, s=.94, arms=("namaste", "abhay", ss((t - D * .45) / .4)), mood="happy")
    petals(c, T, 16, 7251); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 22): on the road at dawn, Vishvamitra leads, Ram and Lakshman with their bows walk behind him."""
    u = ss(t / D); z = 1.04 + .04 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 860, 600)); bg(c, "van", p_van, -40 * u)
    walk(c, "vishvamitra", 1140, 880, t, 0., 2.4, .9, -1, y0 - 30, A=44, mood="happy")
    walk(c, "lakshman", 1360, 600, t, 0., 3.0, .92, -1, y0 - 10, A=48, mood="n", weapon=True)
    walk(c, "ram", 1120, 310, t, .2, 3.2, .98, -1, y0 + 10, A=48, mood="happy", weapon=True)
    petals(c, T, 12, 7252); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); VS = (M, "-6%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "सोचो, अगर राजा दशरथ अपना वचन तोड़ देते, तो क्या होता?", "Socho, agar Raja Dashrath apna *vachan* tod dete, to *kya hota*?", pad=.12),
 L("kul", "VM", (M, "+2%", "-20Hz"), "रघुकुल में जन्म लेकर वचन तोड़ोगे? ये तुम्हारे कुल के योग्य नहीं!", "*Raghukul* mein janm lekar vachan todoge? Ye tumhare kul ke *yogya nahi*!", pad=.12),
 L("jaata", "VM", (M, "-2%", "-18Hz"), "ठीक है, मैं चला जाता हूँ। तुम अपनों के साथ सुख से रहो, हे वचन तोड़ने वाले!", "Theek hai, main *chala jaata* hoon. Tum apnon ke saath sukh se raho, he *vachan todne* wale!", pad=.15),
 L("kaanp", "N", (S, "+12%", "-2Hz"), "ऋषि के क्रोध से पूरी धरती काँप उठी, और देवता भी डर गए!", "Rishi ke krodh se poori *dharti kaanp* uthi, aur *devta* bhi dar gaye!", pad=.15),
 L("guru", "N", (S, "+0%", "+0Hz"), "तब कुलगुरु वसिष्ठ बीच में आए, और राजा को धर्म याद दिलाया।", "Tab kulguru *Vasishtha* beech mein aaye, aur raja ko *dharm* yaad dilaya.", pad=.12),
 L("punya", "VS", (M, "-8%", "-14Hz"), "राजन, जो वचन देकर नहीं निभाता, उसके सारे पुण्य नष्ट हो जाते हैं!", "Rajan, jo vachan dekar nahi nibhata, uske *saare punya* nasht ho jaate hain!", pad=.15, pre=.3),
 L("amrit", "VS", (M, "-4%", "-14Hz"), "राम विश्वामित्र की रक्षा में रहेंगे। आग से घिरे अमृत को कौन चुरा सकता है?", "Ram Vishwamitra ki *raksha* mein rahenge. Aag se ghire *amrit* ko kaun chura sakta hai?", pad=.15),
 L("astra", "VS", (M, "+2%", "-14Hz"), "ये ऋषि हज़ार दिव्य अस्त्र जानते हैं। ये राम को राम के ही भले के लिए माँग रहे हैं।", "Ye rishi hazaar *divya astra* jaante hain. Ye Ram ko Ram ke hi *bhale* ke liye maang rahe hain.", pad=.15),
 L("maan", "N", (S, "-6%", "+2Hz"), "गुरु की बात सुनकर राजा दशरथ प्रसन्न मन से मान गए। राम ऋषि के साथ जाएँगे!", "Guru ki baat sunkar Raja Dashrath *prasann* man se *maan gaye*. Ram rishi ke saath jaayenge!", pad=.3, pre=.4),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: राम और लक्ष्मण, विश्वामित्र के साथ चल पड़े!", "Agle bhaag mein: *Ram aur Lakshman*, Vishwamitra ke saath *chal pade*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, kul=3, jaata=2, kaanp=3, guru=1, punya=1, amrit=2, astra=2, maan=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .14), (73.4, .1), (110, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 262, 294, 330, 392, 440]; r = random.Random(72)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .6 if k % 8 == 0 else .45)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .2)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .5, boom(1.0), .25); au.add(f, s + .3, au.bell(440, 2.4), .14)
        if n == "kul": au.add(f, s + .1, boom(1.0), .35)
        if n == "jaata": wh(s + .5, .2, .4)
        if n == "kaanp": au.add(f, s + .05, boom(1.6), .5); au.add(f, s + D * .5, boom(1.0), .35)
        if n == "guru": au.add(f, s + .2, au.bell(330, 2.4), .14)
        if n == "punya": au.add(f, s + D * .5, au.bell(294, 2.6), .12)
        if n == "amrit": wh(s + .2, .3, .7); au.add(f, s + D * .5, au.bell(392, 2.4), .14)
        if n == "astra": wh(s + .3, .25, .8); au.add(f, s + .4, au.bell(523, 2.6), .14)
        if n == "maan": au.add(f, s + .3, au.bell(440, 3.0), .18); au.add(f, s + D * .45, au.bell(660, 3.0), .14)
        if n == "end": au.add(f, s + .3, au.bell(523, 3.0), .18)
if __name__ == "__main__": run("bhaag072", LINES, SH, ("RAMAYAN  |  BHAAG 72", "DASHRATH MAAN GAYE"), mus, fx)
