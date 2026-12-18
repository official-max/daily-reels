"""Ramayan bhaag 47 (Uttar kaand, sarg 35, second half): hearing Rahu, Indra rose astonished from his throne and mounted
Airavata; he sent Rahu ahead. The child Hanuman let go of the sun, took Rahu for a fruit and sprang at him; Rahu cried
"Indra, Indra!" and Indra answered "Have no fear, I am about to slay him!". Then the child saw Airavata ("O, the lovely
fruit!") and rushed at Indra; Indra, not unduly angered, loosed the thunderbolt from his finger; the child fell on a
mountain, breaking his left jaw. Vayu, enraged, bore his son into a cave and stopped the breath of all beings: their
joints locked, they became like wood, sacred rites stopped, the three worlds became a hell. All went to Prajapati
(Brahma), who explained the cause, and with the Devas he came to Vayu's cave and was moved by the child.
(Next, sarg 36: Brahma revives the child, the gods give boons.)
Script: scripts/047.md. Indra, Rahu, Bal Hanuman, Brahma from cast/ramayan.json (unchanged); new design: Vayu. 60 fps.
    python engine/bhaag047.py preview   -> out/preview_bhaag047.jpg
    python engine/bhaag047.py           -> out/sample_bhaag047.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front
from bhaag001 import bolt                 # also registers Indra's vajra
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag039 import airavat
from bhaag046 import sunball, clouds_by, leaves
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Indra", "Rahu", "Brahma", "Vayu"): rig.CAST[n.lower()] = fa.make(BY[n])
BAL = fa.make(BY["Bal Hanuman"]); BAL["hs"] = 1.5; BAL["bulk"] = .84      # a child: big head on a small body (as in bhaag 46)
rig.CAST["bal"] = BAL
RISHI = fa.make(fa.auto("rishi", 4701, CASTF, "rishi47")); RISHI["weapon"] = None; rig.CAST["rishi"] = RISHI
DEVA = fa.make(dict(fa.auto("sainik", 4702, CASTF, "deva47"), crown="tall", weapon="none", top="uttariya", cloth=[250, 230, 200]))
rig.CAST["deva"] = DEVA

# ---------------- places, painted once (all new)
def p_gufa(c):
    """Vayu's dark cave: blue-grey rock, a pale light from the mouth behind."""
    r = random.Random(4701); wgrad(c, [(0, (16, 18, 34)), (.5, (40, 46, 70)), (1, (24, 24, 38))], -320, H + 320)
    glow(c, 540, 820, 520, (150, 180, 220), .45)
    c.drawPath(smooth([(300, 1300), (330, 760), (540, 600), (750, 760), (780, 1300)]), fill((120, 150, 190), .35))
    for i in range(16):
        x = r.uniform(-320, 1400); w = r.uniform(120, 260); h = r.uniform(200, 520)
        shape(c, poly([(x - w, -320), (x, h - 320 + r.uniform(200, 500)), (x + w, -320)]), mix((50, 56, 80), (30, 32, 50), r.random()), 5)
    for x in (-160, 1240): shape(c, poly([(x - 300, H + 320), (x - 160, 400), (x + 80, 300), (x + 300, H + 320)]), (44, 48, 72), 6)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((56, 58, 78)))
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1420, 2200), r.uniform(40, 110), r.uniform(16, 36)), (70, 72, 96), 4)
def p_swarg(c):
    """The road of heaven: deep blue sky, gold-edged clouds, Indra's city far below."""
    r = random.Random(4702); wgrad(c, [(0, (30, 50, 130)), (.5, (110, 150, 220)), (.8, (250, 220, 170)), (1, (230, 190, 140))], -320, H + 320)
    for x, h in ((-60, 300), (140, 420), (880, 380), (1100, 300)):
        c.drawPath(poly([(x - 40, 1250), (x - 40, 1250 - h), (x, 1150 - h), (x + 40, 1250 - h), (x + 40, 1250)]), fill((255, 236, 190), .45))
    cloudbank(c, r, 12, 300, 700, (255, 255, 255), .45, .9, 1.6); cloudbank(c, r, 16, 1260, 1420, (255, 250, 236), .95, 1.2, 2.0)
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((252, 246, 232)))
def p_suryapath(c):
    """Beside the sun (left), a hot orange sky; Rahu flees from here."""
    r = random.Random(4703); wgrad(c, [(0, (90, 30, 60)), (.5, (240, 120, 60)), (1, (255, 190, 110))], -320, H + 320)
    cloudbank(c, r, 10, 200, 700, (255, 200, 150), .45, .9, 1.6); cloudbank(c, r, 14, 1500, 1900, (255, 170, 110), .9, 1.2, 2.0)
def p_parvat(c):
    """A lonely rocky mountain top under a dim sky, where the child falls."""
    r = random.Random(4704); wgrad(c, [(0, (40, 40, 80)), (.55, (150, 120, 140)), (1, (90, 70, 70))], -320, H + 320)
    mountains(c, r, 1100, 300, (110, 100, 120), False); mountains(c, r, 1240, 200, (90, 80, 96), False)
    shape(c, smooth([(-320, 1500), (120, 1380), (540, 1350), (960, 1390), (1400, 1500), (1400, H + 320), (-320, H + 320)]), (120, 100, 92), 6)
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(1500, 2200), r.uniform(40, 120), r.uniform(16, 40)), (100, 84, 80), 4)
def p_jagat(c):
    """The world without breath: a grey ashram, a dead-still yagya altar, still trees."""
    r = random.Random(4705); wgrad(c, [(0, (90, 90, 100)), (.6, (150, 146, 140)), (1, (110, 104, 96))], -320, H + 320)
    mountains(c, r, 1100, 220, (120, 120, 126), False)
    for x in (-120, 120, 960, 1220):
        c.drawLine(x, 1420, x, 860, line((80, 70, 60), 40))
        for q in range(5): c.drawCircle(x + (q - 2) * 70, 820 - (2 - abs(q - 2)) * 40, 110, fill((96, 110, 90)))
    shape(c, poly([(600, 1150), (760, 1020), (920, 1150)]), (150, 130, 110), 5); c.drawRect(R(620, 1150, 900, 1400), fill((160, 146, 126)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((130, 124, 112)))
def p_dwar(c):
    """Outside the cave mouth: a dark arch in a cliff, the gods arrive on a pale path."""
    r = random.Random(4706); wgrad(c, [(0, (60, 70, 120)), (.6, (170, 170, 200)), (1, (140, 130, 140))], -320, H + 320)
    shape(c, poly([(-320, H + 320), (-320, 300), (300, 200), (900, 240), (1400, 380), (1400, H + 320)]), (100, 96, 110), 6)
    c.drawPath(smooth([(380, 1420), (400, 900), (600, 760), (800, 900), (820, 1420)]), fill((14, 14, 26)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((170, 160, 150)))
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(40, 100), r.uniform(14, 30)), (140, 130, 124), 4)

# ---------------- things
G = GY + 40
def inwind(c, x, y, T, r0=330, n=12, a=.6):
    """Vayu drawing all the wind back to himself: streaks rushing in from far away and ending at a circle around him."""
    for i in range(n):
        q = i / n * 2 * pi + .3; k = (T * .9 + i * .37) % 1; rr = r0 + (1 - k) * 900
        x1, y1 = x + cos(q) * rr, y + sin(q) * rr * .8; x2, y2 = x + cos(q + .25) * (rr - 160), y + sin(q + .25) * (rr - 160) * .8
        if rr - 160 < r0: continue
        c.drawPath(smooth([(x1, y1), ((x1 + x2) / 2 + 20, (y1 + y2) / 2), (x2, y2)], False), line((190, 220, 255), 12, a * sin(pi * k)))
def B_(c, n, x, T, s, d, y, **k):
    """The child Hanuman (side view)."""
    k.setdefault("weapon", False); return stand(c, "bal", n, x, T, s, d, y, **k)
def lying(c, x, y, s, T, d=1, a=1.):
    """The child lying still (fallen): the down pose, eyes closed look via sad mood, no marks drawn on him."""
    B_(c, "down", x, T, s, d, y, mood="sad", head=-6, shadow=False)
def indra_on(c, x, y, K, T, d=1, walk_=1., **k):
    k.setdefault("weapon", True); k.setdefault("shadow", False)
    airavat(c, x, y, K, T, d, walk=walk_, rider=lambda c: stand(c, "indra", k.pop("n", "guard"), x - 30 * K * d, T, 1.04, d, y - 215 * K, **k))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Vayu, huge and angry, in the dark cave; all the wind of the world rushes in to him."""
    u = ss(t / D); z = 1.1 + .1 * u; cam(c, z, 560, hy(z, G - 900, 690) + 110); bg(c, "gufa", p_gufa, 0, -30 * u)
    inwind(c, 460, G - 520, T, 420, 14, .7)
    front(c, "vayu", 440, G - 20, 1.1, T, sit=0, arms=("rest", "talk", .3 + .2 * sin(T * 2)), mood="angry", shadow=False)
    vig(c)
def s_savaar(c, t, D, tk, T):
    """Indra rides out on Airavat, Rahu runs ahead of him across the clouds."""
    u = ss(t / D); K = 1.05; x = 260 + 100 * u; z = .96 + .05 * u
    cam(c, z, 600, hy(z, G + 60 - 215 * K - 640, 520)); bg(c, "swarg", p_swarg, -160 * u)
    clouds_by(c, T, 300, 300, 700, 4791, 4, a=.4)
    indra_on(c, x, G + 60, K, T, 1, mood="angry", head=-4, a1u=40, a1f=110)
    stand(c, "rahu", "run", 880 + 30 * u + 8 * sin(T * 9), T, .9, 1, G + 80, weapon=False, mood="angry", head=-6 + 4 * sin(T * 9), shadow=False)
    vig(c)
def s_jhapat(c, t, D, tk, T):
    """The child lets go of the sun and springs at Rahu, arms out: another fruit! Rahu looks back in terror and runs."""
    u = ss(t / D); z = 1.04; cam(c, z, 560, hy(z, G - 820, 560)); bg(c, "suryapath", p_suryapath, -120 * u)
    sunball(c, 60 - 80 * u, 760, 300, T, red=.2)
    k = ss((t - .5) / 1.4)
    if t < .5: B_(c, "fly", 260, T, 1.2, 1, 1240 + 20 * sin(T * 3), mood="happy", head=-40, shadow=False)
    else: B_(c, "leap", 240 + 160 * k, T, 1.2, 1, 1700 - 60 * sin(pi * k), j=250, rot=-10, mood="happy", head=-14, a1u=112, a1f=126, a2u=100, a2f=120, shadow=False)
    rx = 860 + 260 * ss((t - 1.2) / (D - 1.2))
    stand(c, "rahu", "run", rx + 6 * sin(T * 10), T, 1.0, 1, G + 60, weapon=False, mood="sad", head=20 + 6 * sin(T * 6), lean=18, shadow=False)
    clouds_by(c, T, 1100, 1500, 1900, 4792, 5, rgb=(255, 210, 160))
    vig(c)
def s_pukaar(c, t, D, tk, T):
    """Close on Rahu, fleeing and looking back over his shoulder: 'Indra! Indra!'"""
    u = ss(t / D); z = 1.6 + .1 * u; sx = 5 * sin(T * 23); c.translate(sx, 0)
    cam(c, z, 560, hy(z, G - 1000, 560)); bg(c, "suryapath", p_suryapath, -300 * u - 120)
    clouds_by(c, T, 1600, 1350, 1700, 4793, 5, rgb=(255, 210, 160), a=.7)
    stand(c, "rahu", "talk", 560, T, 1.08, -1, G + 40, weapon=False, talk=tk.get("RH", 0), mood="sad", head=-4 + 5 * sin(T * 4), a1u=60, a1f=118, lean=-10, shadow=False)
    vig(c)
def s_abhay(c, t, D, tk, T):
    """Close on Indra on Airavat: 'Have no fear, I am about to strike him down!'"""
    u = ss(t / D); K = 1.15; x = 520; z = 1.45 + .08 * u
    cam(c, z, x + 60, hy(z, G + 60 - 215 * K - 600, 680)); bg(c, "swarg", p_swarg, -60 * u - 80)
    indra_on(c, x, G + 60, K, T, 1, walk_=.4, n="talk", talk=tk.get("IN", 0), mood="angry", head=-4, a1u=60, a1f=118)
    vig(c)
def s_phal(c, t, D, tk, T):
    """The child sees the white elephant, beams ('what a lovely fruit!') and throws himself at it."""
    u = ss(t / D); z = 1.02 + .04 * u; K = 1.05; cam(c, z, 560, hy(z, G - 820, 560)); bg(c, "swarg", p_swarg, -40 * u - 200)
    indra_on(c, 960, G + 60, K, T, -1, walk_=.3, n="stand", mood="n", head=-8, a1u=30, a1f=60)
    jump = D * .55; k = ss((t - jump) / (D - jump))
    if t < jump: B_(c, "stand", 200, T, 1.05, 1, G + 40, mood="happy", head=-14 + 4 * sin(T * 3), a1u=60 + 70 * ss(t / 1.0), a1f=100 + 30 * ss(t / 1.0), lean=-4)
    else: B_(c, "leap", 200 + 160 * k, T, 1.05, 1, G + 300 - 200 * sin(pi * min(1, k * .8)), j=200, rot=-12, mood="happy", head=-14, a1u=112, a1f=126, a2u=100, a2f=120, shadow=False)
    vig(c)
def s_vajra(c, t, D, tk, T):
    """Indra flicks the vajra from his finger; a flash; the child tumbles down onto a mountain and lies still."""
    hit = D * .32; cut = D * .5
    if t < cut:
        z = 1.08; sx, sy = punchcam(t, [(hit, .9)], 14); c.translate(sx, sy)
        cam(c, z, 560, hy(z, G - 820, 560)); bg(c, "swarg", p_swarg, -220)
        flick = ss((t - hit + .25) / .2)
        indra_on(c, 960, G + 60, 1.05, T, -1, walk_=0, n="point", mood="angry", head=-6, a1u=70 + 20 * flick, a1f=92)
        if t < hit:
            B_(c, "leap", 340, T, 1.05, 1, G + 220 - 30 * sin(T * 4), j=200, rot=-12, mood="happy", head=-14, a1u=112, a1f=126, a2u=100, a2f=120, shadow=False)
        else:
            k = ss((t - hit) / (cut - hit)); a = max(0., 1 - (t - hit) / .35)
            if a > 0: bolt(c, t, 47, 760, G - 420, G - 160, a); burst(c, 420, G - 120, t - hit, 200, (220, 230, 255))
            B_(c, "tuck", 360 - 140 * k, T, 1.05, -1, G + 100 + 700 * k * k, rot=-40 - 300 * k, mood="sad", head=10, shadow=False)
    else:
        t2 = t - cut; k = ss(t2 / .5); z = 1.35 - .1 * ss(t2 / (D - cut)); sx, sy = punchcam(t2, [(.45, .7)], 12); c.translate(sx, sy)
        cam(c, z, 540, hy(z, 1350 - 500, 760)); bg(c, "parvat", p_parvat, 0, 20 * ss(t2 / (D - cut)))
        if t2 < .45: B_(c, "tuck", 540, T, 1.0, -1, 1360 - 700 * (1 - k), rot=-200 - 160 * k, mood="sad", shadow=False)
        else: dust(c, 540, 1360, t2 - .45, 14, 360, (190, 170, 160), seed=47); lying(c, 540, 1360, 1.05, T)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """In the cave: Vayu kneels by his still son, grief turns to anger; the wind of the world pours in to him."""
    u = ss(t / D); z = 1.14 + .08 * u; cam(c, z, 600, hy(z, G - 640, 500)); bg(c, "gufa", p_gufa, 40 * u)
    ang = ss((t - D * .4) / .6)
    if ang > 0: inwind(c, 520, G - 330, T, 430, 12, .65 * ang)
    lying(c, 850, G + 30, .95, T, 1)
    stand(c, "vayu", "kneel", 270, T, 1.15, 1, G + 30, weapon=False, mood="sad" if ang < .5 else "angry", head=24 * (1 - ang) - 4 * ang, a1u=50 - 20 * ang, a1f=90, lean=20 - 14 * ang)
    vig(c)
def s_jagat(c, t, D, tk, T):
    """No breath anywhere: a rishi frozen at a cold altar, the trees dead still. Then Brahma leads the gods to the cave."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.15 + .1 * u; cam(c, z, 600, hy(z, G - 640, 640)); bg(c, "jagat", p_jagat, -30 * u)
        c.drawRect(R(-400, -400, W + 400, H + 400), fill((60, 60, 70), .15 + .15 * u))
        stand(c, "rishi", "kneel", 360, T * (1 - u), 1.1, 1, G + 20, mood="sad", head=10, a1u=42, a1f=140, a2u=38, a2f=138, lean=10)
        stand(c, "deva", "stagger", 900, T * (1 - u), 1.0, -1, G + 40, weapon=False, mood="sad", head=20, shadow=False)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12; cam(c, z, 560, hy(z, G - 760, 560)); bg(c, "dwar", p_dwar, -40 * u)
        walk(c, "deva", -200, 220, t2, 0, D - cut, .95, 1, G + 40, mood="sad", shadow=False)
        walk(c, "brahma", 60, 560, t2, 0, D - cut, 1.1, 1, G + 60, mood="n", shadow=False)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Brahma bends over the child in the cave; a soft golden light gathers around the child."""
    u = ss(t / D); z = 1.18 + .08 * u; cam(c, z, 540, hy(z, G - 700, 460)); bg(c, "gufa", p_gufa, -20 * u)
    reach = ss((t - .6) / 1.0)
    glow(c, 790, G - 20, 260 + 60 * reach, (255, 220, 130), .5 * reach)
    lying(c, 820, G + 30, .95, T, 1)
    stand(c, "brahma", "kneel", 180, T, 1.1, 1, G + 30, weapon=False, mood="happy" if reach > .5 else "n", head=20, a1u=40 + 40 * reach, a1f=80 + 20 * reach, lean=14 + 8 * reach)
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+4Hz"), "क्या आप जानते हैं, वायु देव ने सारी दुनिया की साँस क्यों रोक दी थी?", "Kya aap jaante hain, *Vayu dev* ne saari duniya ki *saans* kyon rok di thi?", pad=.15),
 L("savaar", "N", (S, "+10%", "+0Hz"), "राहु की शिकायत पर इंद्र ऐरावत पर चढ़े, और राहु आगे-आगे दौड़ा।", "Rahu ki shikayat par *Indra* Airavat par chadhe, aur *Rahu* aage-aage dauda.", pad=.12),
 L("jhapat", "N", (S, "+14%", "+4Hz"), "पर नन्हे हनुमान ने सूरज छोड़ा, और राहु को भी फल समझकर उस पर झपट पड़े!", "Par nanhe *Hanuman* ne sooraj chhoda, aur Rahu ko bhi *phal* samajhkar us par jhapat pade!", pad=.12),
 L("pukaar", "RH", (M, "+14%", "-24Hz"), "इंद्र! इंद्र! इंद्र!", "Indra! *Indra!* Indra!", pad=.12),
 L("abhay", "IN", (M, "+4%", "-6Hz"), "डरो मत! मैं इसे अभी मार गिराता हूँ!", "*Daro mat!* Main ise abhi *maar girata* hoon!", pad=.15),
 L("phal", "N", (S, "+6%", "+6Hz"), "तभी हनुमान ने ऐरावत देखा... कितना सुंदर फल! और इंद्र की ओर लपके!", "Tabhi Hanuman ne *Airavat* dekha... kitna sundar *phal*! Aur Indra ki or lapke!", pad=.12, pre=.2),
 L("vajra", "N", (S, "-4%", "-4Hz"), "इंद्र ने उंगली से वज्र छोड़ा, और नन्हे हनुमान एक पर्वत पर जा गिरे, उनकी बाईं ठोड़ी टूट गई।", "Indra ne ungli se *vajra* chhoda, aur nanhe Hanuman ek *parvat* par ja gire, unki baayi thodi toot gayi.", pad=.15, pre=.3),
 L("krodh", "N", (S, "-6%", "-6Hz"), "बेटे को बेसुध देख वायु क्रोधित हुए, उसे गुफा में ले गए, और सबकी साँस रोक दी!", "Bete ko besudh dekh *Vayu* krodhit hue, use gufa mein le gaye, aur sabki *saans* rok di!", pad=.15, pre=.3),
 L("jagat", "N", (S, "-10%", "-2Hz"), "साँस के बिना सब लकड़ी जैसे अकड़ गए, तब देवता ब्रह्मा जी के साथ गुफा पहुँचे।", "Saans ke bina sab *lakdi* jaise akad gaye; tab devta *Brahma ji* ke saath gufa pahunche.", pad=.15),
 L("end", "N", (S, "+6%", "+2Hz"), "अगले भाग में: ब्रह्मा जी के स्पर्श से जागे हनुमान, और देवताओं ने दिए वरदान!", "Agle bhaag mein: Brahma ji ke *sparsh* se jaage Hanuman, aur devtaon ne diye *vardaan*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, savaar=2, jhapat=3, pukaar=3, abhay=2, phal=2, vajra=3, krodh=1, jagat=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(47)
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
        if n == "hook": au.add(f, s + .1, boom(.8), .5); wh(s + .2, .4, 2.4)
        if n == "savaar": au.add(f, s + .3, au.bell(440, 2.0), .2)
        if n == "jhapat": wh(s + .5, .45, 1.4)
        if n == "pukaar": au.add(f, s + .1, boom(.5), .3)
        if n == "abhay": au.add(f, s + .2, au.bell(330, 2.4), .2)
        if n == "phal": au.add(f, s + D * .55, boom(.6), .4); wh(s + D * .55, .4, 1.2)
        if n == "vajra": au.add(f, s + D * .32, boom(1.0), .7); au.add(f, s + D * .5 + .45, boom(.8), .5)
        if n == "krodh": wh(s + D * .4, .4, 2.6); wh(s + D * .7, .35, 2.0)
        if n == "jagat": au.add(f, s + D * .5, au.bell(523, 3.0), .2)
        if n == "end": au.add(f, s + .6, au.bell(660, 3.0), .3)
if __name__ == "__main__": run("bhaag047", LINES, SH, ("RAMAYAN  |  BHAAG 47", "HANUMAN PAR VAJRA"), mus, fx)
