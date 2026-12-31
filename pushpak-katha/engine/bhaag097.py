"""Ramayan bhaag 97 (Baal kaand, sarg 46): Vishvamitra goes on. Diti, grieving that her sons were slain, asks her
husband Kashyap for a son able to destroy Indra and offers to do great penance. Kashyap: "Be it so! Remain pure for a
thousand years, then you shall bear a son who can destroy Indra; he shall rule the three worlds", and leaves to do
penance. Diti does severe austerities in the Kushaplava forest. Indra comes, pays reverence and serves her (fire,
kusha grass, every need) for a thousand years less ten days. Diti, glad, tells him: "you shall soon see your brother;
with him share the three worlds and be happy". In the afternoon Diti, overcome by sleep, lies with her feet where her
head had been, an impure posture. Indra rejoices, laughs, and divides the unborn child into seven parts; Diti cries
"do not destroy it". Indra, humbly: "you slept impurely; he was to be the cause of my destruction. Devi, pardon me."
Left out / not shown (family-safe): the massage, Indra entering the womb, the child crying, the second blow; the act is
only told in one line, the picture shows a flash of the vajra and Diti waking in fear.
Script: scripts/097.md. Indra, Kashyap, Diti from the cast (unchanged).
    python engine/bhaag097.py preview   -> out/preview_bhaag097.jpg
    python engine/bhaag097.py           -> out/sample_bhaag097.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, moon
import factory as fa
from front import front, turn
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag049 import fire
from bhaag073 import flash
from bhaag080 import rock
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Indra", "Kashyap", "Diti"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places
G = GY + 40
def p_kush(c):
    """The Kushaplava forest at dusk: tall dark trees, a violet-orange sky, a clearing of kusha grass."""
    r = random.Random(9701); wgrad(c, [(0, (40, 34, 90)), (.38, (160, 80, 110)), (.58, (250, 150, 90)), (1, (90, 70, 50))], -320, H + 320)
    glow(c, 760, 1120, 380, (255, 190, 120), .5)
    for x, h in ((-220, 1120), (20, 900), (220, 760), (860, 780), (1060, 940), (1300, 1120)): tree(c, x, 1300, h, r, (40, 70, 54), (60, 40, 34))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((110, 96, 60)))
    for i in range(120):
        x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + r.uniform(-14, 14), y - r.uniform(30, 70), line((160, 150, 80), 4, .8))
def p_kush_din(c):
    """The same clearing at a hot afternoon: white-yellow sky, harsh light, pale grass."""
    r = random.Random(9701); wgrad(c, [(0, (150, 190, 230)), (.4, (250, 240, 200)), (.6, (255, 230, 160)), (1, (170, 150, 90))], -320, H + 320)
    glow(c, 900, 300, 420, (255, 255, 230), .7)
    for x, h in ((-220, 1120), (20, 900), (220, 760), (860, 780), (1060, 940), (1300, 1120)): tree(c, x, 1300, h, r, (90, 130, 70), (100, 70, 50))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((190, 170, 100)))
    for i in range(120):
        x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + r.uniform(-14, 14), y - r.uniform(30, 70), line((220, 200, 120), 4, .8))
def p_ashram(c):
    """Kashyap's hermitage by day: green hills, a thatched hut, a banyan, a swept yard with a tulsi stand."""
    r = random.Random(9702); wgrad(c, [(0, (90, 160, 220)), (.45, (200, 230, 240)), (.62, (230, 236, 200)), (1, (180, 160, 110))], -320, H + 320)
    cloudbank(c, r, 5, 300, 600, (255, 255, 255), .55, .8, 1.2)
    c.drawPath(smooth([(-320, 1180), (0, 980), (300, 1060), (640, 940), (1000, 1050), (1400, 980), (1400, 1250), (-320, 1250)]), fill((120, 170, 110)))
    tree(c, 980, 1290, 1000, r, (60, 120, 70), (90, 64, 44))
    hx = 230
    c.drawPath(poly([(hx - 150, 1280), (hx - 150, 1110), (hx + 150, 1110), (hx + 150, 1280)]), fill((180, 130, 86)))
    c.drawPath(poly([(hx - 200, 1130), (hx, 950), (hx + 200, 1130)]), fill((210, 170, 96)))
    for i in range(9): c.drawLine(hx - 180 + i * 45, 1126, hx, 960, line((170, 130, 70), 3))
    c.drawRect(R(hx - 40, 1180, hx + 40, 1280), fill((70, 46, 36)))
    c.drawRect(R(-320, 1270, W + 320, H + 320), fill((206, 176, 124)))
    for i in range(46): x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + 34, y, line((180, 150, 100), 4))
def p_bhor(c):
    """Teaser: dawn over the forest, pale gold and blue, open sky."""
    r = random.Random(9703); wgrad(c, [(0, (60, 90, 170)), (.45, (190, 190, 230)), (.62, (255, 220, 170)), (1, (120, 110, 80))], -320, H + 320)
    glow(c, 540, 1200, 520, (255, 230, 180), .6)
    cloudbank(c, r, 6, 300, 800, (255, 240, 230), .5, .8, 1.3)
    for x, h in ((-200, 900), (60, 700), (1000, 720), (1280, 920)): tree(c, x, 1300, h, r, (50, 90, 70), (70, 50, 40))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((120, 110, 70)))

# ---------------- things
SEAT = G - 260                       # top of the stone on which Diti sits in tapas
def kund(c, x, y, T, k=1., flare=0.):
    """A small square fire pit of bricks with the penance fire (live)."""
    c.drawRect(R(x - 110 * k, y - 40 * k, x + 110 * k, y), fill((150, 80, 60))); c.drawRect(R(x - 110 * k, y - 40 * k, x + 110 * k, y), line(INK, 5))
    for i in range(4): c.drawLine(x - 110 * k + i * 73 * k, y - 40 * k, x - 110 * k + i * 73 * k, y, line((100, 50, 40), 3))
    fire(c, x, y - 36 * k, T, k * (.8 + .5 * flare))
    look.light(c, x, y - 120 * k, (255, 150, 60), 320 * k, .5 + .3 * flare)
def kusha(c, x, y, k=1.):
    """A bundle of kusha grass lying on the ground."""
    for i in range(14): a = (i - 7) * .05; c.drawLine(x - 90 * k, y, x + 90 * k * cos(a), y - 30 * k * sin(a) - i * 2, line((200, 190, 90), 5))
    c.drawLine(x - 10 * k, y - 18 * k, x - 10 * k, y + 6 * k, line((120, 80, 40), 8))
def tapasvini(c, x, T, s=1., arms="namaste", talk=0., mood="n", sleepy=False, rock_=True):
    """Diti sitting on a stone, facing us (front view, hips on the stone, feet on the ground)."""
    y0 = SEAT + 150 * s
    if rock_: rock(c, x, SEAT, 210 * s, G + 40)
    sp = rig.CAST["diti"]["spec"]; e0 = sp.get("eyes")
    if sleepy: sp["eyes"] = "sleepy"
    front(c, "diti", x, y0, s, T, sit=1, arms=arms, talk=talk, mood=mood, shadow=False)
    sp["eyes"] = e0
def lights(c, T, x, y, u, seed=9707):
    """Seven soft lights rising around a person (teaser: the seven who will become the Maruts)."""
    r = random.Random(seed)
    for i in range(7):
        a = -pi / 2 + (i - 3) * .42; d = 260 + 140 * u + 20 * sin(T * 2 + i)
        px, py = x + cos(a) * d * 1.2, y + sin(a) * d - 260 * u * r.uniform(.6, 1)
        c.drawCircle(px, py, 34, fill((200, 230, 255), .35 * u, 18)); c.drawCircle(px, py, 13, fill((250, 252, 255), .9 * u))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: dusk in the Kushaplava forest; Indra, big, with his vajra, stands by the penance fire and looks at Diti who
    sits in tapas behind it; the camera pushes in on his face; he slowly turns towards us, thinking."""
    look.mood("sandhya"); look.sun(-.3, .1, .3); u = ss(t / D); z = 1.32 + .14 * u; y0 = G + 60; s = 1.08
    cam(c, z, 470, hy(z, y0 - 900 * s, 660)); bg(c, "kush", p_kush, -30 * u, 0)
    tapasvini(c, 720, T, .74)
    kund(c, 620, G + 140, T, .8, .3 + .3 * sin(T * 3))
    stand(c, "indra", "stand", 330, T, s, 1, y0, weapon=True, mood="n", head=6 - 14 * ss((t - .8) / 1.2), a1u=20, a1f=50, lean=2 + 4 * u)
    look.particles(c, "ember", T, 14, (500, 900, 800, 1500), 971)
    vig(c)
def s_maang(c, t, D, tk, T):
    """Kashyap's hermitage by day: Diti, angry and grieving, steps up to her husband Kashyap and demands a son who will
    destroy Indra; Kashyap listens, nods gravely."""
    u = ss(t / D); z = 1.36 + .12 * u; y0 = G + 40; s = 1.0
    cam(c, z, 600 + 40 * u, hy(z, y0 - 900 * s, 640)); bg(c, "ashram", p_ashram, -20 * u, 0)
    stand(c, "kashyap", "stand", 860, T, 1.02, -1, y0 + 6, weapon=True, mood="sad" if t > D * .5 else "n", head=4 + 6 * ss((t - D * .6) / .5))
    walk(c, "diti", 260, 450, t, 0, .9, s, 1, y0, mood="angry", talk=tk.get("DITI", 0), a1u=40, a1f=100, head=-4)
    vig(c)
def s_vardan(c, t, D, tk, T):
    """Kashyap, facing us, close, raises his blessing hand ('Be it so!'); then he turns and walks away to his penance,
    Diti bows with joined hands."""
    cut = D * .72
    if t < cut:
        u = ss(t / cut); z = 1.5 + .1 * u; y0 = G + 40; s = 1.0
        cam(c, z, 540, hy(z, y0 - 900 * s - 40, 640)); bg(c, "ashram", p_ashram, 10 * u, 0)
        front(c, "kashyap", 540, y0, s, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), talk=tk.get("KS", 0), mood="happy", shadow=True)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.2; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "ashram", p_ashram, 10 + 10 * u, 0)
    walk(c, "kashyap", 640, 1000, q, .2, D - cut, 1.0, 1, y0 + 6, weapon=True, mood="n")
    stand(c, "diti", "namaste", 320, T, 1.0, 1, y0, weapon=False, mood="happy", head=14 + 4 * sin(T * 1.5))
    vig(c)
def s_tap(c, t, D, tk, T):
    """Kushaplava forest at dusk: Diti in deep tapas on a stone, the fire burning before her; Indra walks in from the
    left and joins his hands in reverence."""
    look.mood("sandhya"); look.sun(-.3, .1, .3); u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 60
    cam(c, z, 580, hy(z, SEAT - 750, 600)); bg(c, "kush", p_kush, 20 * u, 0)
    tapasvini(c, 760, T, 1.0)
    kund(c, 760, G + 200, T, .7)
    k = ss((t - D * .5) / .4)
    if k <= 0: walk(c, "indra", -120, 280, t, D * .12, D * .5, 1.0, 1, y0, weapon=False, mood="n")
    else: stand(c, "indra", "namaste", 280, T, 1.0, 1, y0, weapon=False, mood="happy", head=14 * k, lean=10 * k)
    vig(c)
def s_seva(c, t, D, tk, T):
    """The thousand years: Indra kneels by the fire and feeds it with kusha, the sky goes from day to night and back,
    again and again; Diti sits unmoving in tapas."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.18 + .08 * u; y0 = G + 70
    cam(c, z, 560, hy(z, SEAT - 750, 600)); bg(c, "kush", p_kush, -20 * u, 0)
    ph = (T * .55) % 1; nt = .5 - .5 * cos(2 * pi * ph)      # 0 = day, 1 = night
    c.drawRect(R(-400, -400, W + 400, 1300), fill((10, 14, 50), .55 * nt))
    sx = -200 + 1480 * ph; sy = 700 - 380 * sin(pi * ph)
    if nt < .5: glow(c, sx, sy, 200, (255, 230, 160), .5 * (1 - 2 * nt)); c.drawCircle(sx, sy, 60, fill((255, 240, 190), 1 - 2 * nt))
    else: moon(c, 1280 - sx, sy, 50)
    tapasvini(c, 780, T, 1.0)
    fl = max(0., sin(T * 2.6)); kund(c, 560, G + 170, T, .75, fl)
    kusha(c, 170, G + 210, .8)
    stand(c, "indra", "kneel", 300, T, 1.0, 1, y0, weapon=False, mood="n", a1u=60 + 30 * fl, a1f=80 + 20 * fl, head=10 + 6 * fl, lean=14 + 10 * fl)
    vig(c)
def s_bhai(c, t, D, tk, T):
    """Diti, close, facing us, glad, raises her blessing hand and tells Indra his brother will come soon; Indra, at the
    left, bows his head and nods."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.5 + .1 * u
    cam(c, z, 640, hy(z, SEAT - 690, 640)); bg(c, "kush", p_kush, 10 * u, 0)
    tapasvini(c, 760, T, 1.04, arms=("namaste", "abhay", ss((t - .2) / .5)), talk=tk.get("DITI", 0), mood="happy")
    stand(c, "indra", "stand", 380, T, 1.0, 1, G + 100, weapon=False, mood="n", head=12 + 6 * sin(T * 2.2), a1u=30, a1f=110, lean=8)
    vig(c)
def s_hans(c, t, D, tk, T):
    """A hot afternoon: Diti, worn out, nods off on her stone (eyes heavy); then Indra, close, sees it and laughs aloud."""
    cut = D * .5; u = ss(t / D)
    if t < cut:
        z = 1.3 + .1 * ss(t / cut)
        cam(c, z, 700, hy(z, SEAT - 690, 640)); bg(c, "kushdin", p_kush_din, -10 * u, 0)
        tapasvini(c, 700, T * .4, 1.04, arms="knees", mood="sad", sleepy=True)
        kund(c, 700, G + 200, T, .5, -.5)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.62 + .1 * v; y0 = G + 40; s = 1.0
    cam(c, z, 470, hy(z, y0 - 900 * s, 640)); bg(c, "kushdin", p_kush_din, 20 * v, 0)
    lg = ss((q - .3) / .4); laugh = lg * .55 * abs(sin(T * 11))
    stand(c, "indra", "stand", 470, T, s, 1, y0, weapon=True, mood="happy", talk=laugh, head=-4 - 10 * lg, lean=-4 * lg, a1u=30, a1f=60)
    vig(c)
def s_vajra(c, t, D, tk, T):
    """Indra lifts his vajra; one white flash fills the picture (nothing else is shown); then Diti, close, wakes in fear
    and lifts her hand: 'do not destroy it!'."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.36 + .1 * u; y0 = G + 40; s = 1.04
        sx = 12 * sin(T * 37) * ss((t - .6) / .2) * (1 - ss((t - 1.2) / .3))
        cam(c, z, 480 + sx, hy(z, y0 - 900 * s, 640)); bg(c, "kushdin", p_kush_din, -10 * u, 0)
        k = ss(t / .6)
        stand(c, "indra", "wind" if k > .5 else "stand", 480, T, s, 1, y0, weapon=True, mood="angry")
        flash(c, t, .9, .7, (250, 250, 255))
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.55 + .1 * u
    sx = 8 * sin(T * 29) * (1 - ss(q / .5))
    cam(c, z, 620 + sx, hy(z, SEAT - 690, 640)); bg(c, "kushdin", p_kush_din, 10 * u, 0)
    cry = ss((q - (D - cut) * .45) / .3)
    tapasvini(c, 620, T, 1.04, arms=("knees", "abhay", ss(q / .3)), talk=.6 * abs(sin(T * 9)) * cry, mood="sad")
    vig(c)
def s_kshama(c, t, D, tk, T):
    """Indra, close, humble, head bowed, asks Diti to pardon him; Diti at the right, sad, turns her face away a little."""
    u = ss(t / D); z = 1.42 + .08 * u; y0 = G + 40; s = 1.02
    cam(c, z, 530, hy(z, y0 - 900 * s, 640)); bg(c, "kushdin", p_kush_din, -20 * u, 0)
    tapasvini(c, 770, T, .9, arms="knees", mood="sad")
    j = ss((t - D * .7) / .4)
    stand(c, "indra", "namaste" if j > .5 else "stand", 360, T, s, 1, y0, weapon=False, mood="sad", talk=tk.get("INDRA", 0), head=12 + 6 * j, lean=6 + 6 * j, a1u=30, a1f=100)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 47): at dawn Diti stands calm, and seven soft lights rise around her into the sky (the Maruts)."""
    look.sun(a=0); u = ss(t / D); z = 1.32 - .1 * u; y0 = G + 40; s = 1.04
    cam(c, z, 540, hy(z, y0 - 900 * s, 660)); bg(c, "bhor", p_bhor, -20 * u, 0)
    front(c, "diti", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss(t / .6)), mood="happy", shadow=True)
    lights(c, T, 540, y0 - 560 * s, ss((t - .3) / 2.))
    vig(c)

N = (S, "+2%", "+0Hz"); DT = (S, "+0%", "+0Hz"); KS = (M, "-6%", "-14Hz"); IN = (M, "-2%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "जो इंद्र हज़ार साल दिति की सेवा करता रहा, उसके मन में क्या था?", "Jo *Indra* hazaar saal Diti ki *seva* karta raha, uske man mein kya tha?", pad=.1),
 L("maang", "DITI", (S, "+6%", "-4Hz"), "स्वामी, देवों ने मेरे बेटे मार डाले! मुझे इंद्र को मारने वाला पुत्र दो!", "Swami, devon ne mere bete maar daale! Mujhe *Indra* ko maarne wala *putra* do!", pad=.1),
 L("vardan", "KS", KS, "ऐसा ही हो! हज़ार साल पवित्र रहकर तप करो।", "Aisa hi ho! Hazaar saal *pavitra* rehkar *tap* karo.", pad=.1),
 L("tap", "N", (S, "+4%", "+0Hz"), "दिति वन में तप करने लगीं, और इंद्र उनकी सेवा करने आए!", "Diti van mein *tap* karne lagin, aur *Indra* unki seva karne aaye!", pad=.1),
 L("seva", "N", (S, "-6%", "-2Hz"), "इंद्र आग और कुशा लाते रहे, हज़ार साल में बस दस दिन कम!", "Indra *aag* aur *kusha* laate rahe, hazaar saal mein bas *das din* kam!", pad=.1),
 L("bhai", "DITI", (S, "-2%", "+6Hz"), "इंद्र, जल्द तुम्हारा भाई आएगा। चिंता मत करो!", "Indra, jald tumhara *bhai* aayega. *Chinta* mat karo!", pad=.1),
 L("hans", "N", (S, "-8%", "-2Hz"), "एक दोपहर, दिति अशुद्ध मुद्रा में सो गईं... और इंद्र हँस पड़ा!", "Ek dopahar, Diti *ashuddh* mudra mein so gayin... aur Indra *hans* pada!", pad=.1, pre=.3),
 L("vajra", "N", (S, "+12%", "-4Hz"), "इंद्र ने गर्भ के शिशु के सात भाग कर दिए! दिति चीखीं: मत मारो!", "Indra ne garbh ke shishu ke *saat bhaag* kar diye! Diti cheekhin: *mat maaro*!", pad=.12, pre=.4),
 L("kshama", "INDRA", IN, "देवी, यह पुत्र मेरा काल बनता। मुझे क्षमा करें!", "Devi, yeh putra mera *kaal* banta. Mujhe *kshama* karein!", pad=.2),
 L("agle", "N", (S, "+6%", "+4Hz"), "अगले भाग में: दिति के सात भाग बने मरुत देवता!", "Agle bhaag mein: Diti ke saat bhaag bane *Marut* devta!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, maang=1, vardan=0, tap=1, seva=0, bhai=0, hans=1, vajra=2, kshama=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49.0, .12), (73.4, .07), (98.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [196, 220, 233, 294, 311, 392]; r = random.Random(97)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .28
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .34 if k % 8 == 0 else .22)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 480 * x) * np.exp(-x * 50), .07)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    crackle = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 1500, 6000) * (np.random.RandomState(97).rand(int(d * SR)) > .995) * 3, g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); crackle(s, D, .08)
        if n in ("tap", "seva"): crackle(s, D, .07)
        if n == "vardan": au.add(f, s + .4, au.bell(523, 3.0), .12)
        if n == "hans": au.add(f, s + D * .5, au.bell(311, 2.0), .1)
        if n == "vajra": au.add(f, s + .9, boom(1.2), .26); wh(s + .7, .2, .4)
        if n == "kshama": au.add(f, s + .2, au.bell(392, 3.0), .08)
        if n == "agle": au.add(f, s + .3, au.bell(659, 3.0), .12); au.add(f, s + 1.2, au.bell(784, 3.0), .1)
if __name__ == "__main__": run("bhaag097", LINES, SH, ("RAMAYAN  |  BHAAG 97", "DITI KA TAP"), mus, fx)
