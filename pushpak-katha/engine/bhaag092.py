"""Ramayan bhaag 92 (Baal kaand, sarg 41): a long time has passed and Sagara's sons have not come back. Sagara sends his
grandson Amshuman, armed with sword, bow and arrows: "pay reverence to those worthy of it, slay those who obstruct you,
then return successful." Honoured on the way by devas, nagas and others, Amshuman bows to the world elephant, who says:
"you will accomplish your purpose and soon return"; the other elephants send him on. He comes to the heaped ashes of his
uncles and weeps; then he sees the sacrificial horse grazing nearby. He looks for water for the rite but finds none.
His maternal uncle Garuda, the holy eagle, speaks: "grieve not; they were consumed by the Mahatma Kapila; the usual
rites are not fitting; when the waters of Ganga, daughter of Himalaya, flow over their ashes, the sixty thousand princes
will be received into heaven." Amshuman returns with the horse, the sacrifice is completed, but Sagara finds no way to
bring Ganga down to earth.
Script: scripts/092.md. Sagar, Amshuman from the cast (unchanged). Garud is drawn here as the great divine eagle
(garuda() below: hooked beak, golden-red wings, strong body, a small gold mukut). Bhagirath (teaser) is a new cast
design (he comes back in sarg 42-44).
    python engine/bhaag092.py preview   -> out/preview_bhaag092.jpg
    python engine/bhaag092.py           -> out/sample_bhaag092.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
import front as frontmod
from front import front
from bhaag034 import hy
from bhaag073 import flash
from bhaag059 import ashva
from bhaag090 import p_bhoomi, aasan, shake
from bhaag091 import p_paatal, p_kapil, diggaj
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Sagar", "Amshuman", "Bhagirath"):
    rig.CAST[n.lower()] = fa.make(BY[n])
frontmod.ARMS.setdefault("up", ((-62, -30), (-70, -170)))   # both arms raised (tapasya), mirrored by front()

# ---------------- places (p_bhoomi from bhaag090, p_paatal and p_kapil from bhaag091: the story is there again)
G = GY + 40
def p_himgiri(c):
    """Teaser: a snowy Himalayan ledge at dusk, peaks behind, a flat rock where the tapasvi stands."""
    r = random.Random(9201); vgrad(c, [(0, (40, 40, 90)), (.4, (190, 120, 120)), (.62, (250, 190, 130)), (1, (90, 80, 90))], -320, H + 320)
    for k, (yb, col, sn) in enumerate(((1050, (120, 110, 150), (240, 236, 250)), (1250, (80, 76, 110), (220, 220, 240)))):
        pts = [(-320, yb + 300)]; x = -320
        while x < W + 320: pts += [(x + 120, yb - r.uniform(200, 420)), (x + 240, yb - r.uniform(0, 120))]; x += 240
        pts += [(W + 320, yb + 300)]; c.drawPath(poly(pts), fill(col))
        for i in range(1, len(pts) - 1, 2):
            px, py = pts[i]; c.drawPath(poly([(px, py), (px - 50, py + 70), (px + 50, py + 70)]), fill(sn))
    c.drawRect(R(-320, 1430, W + 320, H + 320), fill((210, 210, 226)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1450, 2200); c.drawOval(R(x - 50, y - 8, x + 50, y + 8), fill((236, 236, 248)))

# ---------------- things
def heaps(c, y0, xs=(170, 440, 690), k=1.):
    """Grey heaps of ash on the ground (no bodies shown)."""
    for x in xs:
        c.save(); c.translate(x, y0); c.scale(k, k)
        shape(c, smooth([(-150, 10), (-70, -80), (50, -90), (150, 10)]), (176, 170, 166), 4)
        c.drawPath(smooth([(-80, -30), (0, -60), (80, -30)], False), line((130, 124, 122), 6, .8)); c.restore()
def blend(a, b, w, **over):
    A, B = POSE[a], POSE[b]; d = {q: A[q] + (B[q] - A[q]) * w for q in A if isinstance(A[q], (int, float)) and q in B and q != "x"}
    d.update(over); return d

GOLD_ = (255, 196, 60); RED_ = (200, 50, 36); BODY_ = (128, 62, 36); BREAST = (236, 178, 80); CREAM = (252, 244, 222)
def gwing(c, sx, sy, ang, k, near=True):
    """One great wing: golden coverts, long primaries going from gold to red at the tips."""
    dk = 1. if near else .72; m = lambda col: tuple(int(v * dk) for v in col)
    c.save(); c.translate(sx, sy); c.rotate(ang); c.scale(k, k)
    for i in range(8):   # primaries, back to front
        L_ = 300 + 34 * i if i < 6 else 500 - (i - 6) * 60; y = -40 + i * 15; x0 = 160 + 20 * i
        f = poly([(x0 - 40, y - 16), (x0 + L_ * .55, y - 26), (x0 + L_, y - 4), (x0 + L_ * .6, y + 20), (x0 - 40, y + 18)])
        shape(c, f, m(mix(GOLD_, RED_, .3 + .12 * (i % 3))), 4)
        c.save(); c.clipPath(f, True); c.drawCircle(x0 + L_, y, L_ * .3, fill(m(RED_))); c.restore()
        c.drawLine(x0, y, x0 + L_ * .8, y - 4, line(m((255, 236, 170)), 3, .7))
    shape(c, smooth([(-40, -70), (140, -90), (300, -60), (340, 10), (230, 60), (40, 70), (-50, 30)]), m(GOLD_), 5)
    for j in range(3):
        for i in range(5):
            x = 40 + i * 58 + j * 20; y = -48 + j * 32; c.drawPath(smooth([(x - 26, y), (x, y + 24), (x + 26, y)], False), line(m((220, 130, 40)), 4, .8))
    c.restore()
def garuda(c, x, y, k, T, d=-1, spread=.2, talk=0., flap=0.):
    """Garud, the divine eagle (side view, beak toward d), standing upright with talons on (x, y). spread 0 = wings
    folded, 1 = raised high; flap adds a beat. Majestic: bronze body, golden breast, white eagle head with a strong
    hooked beak and fierce brow, great golden-red wings, a small gold mukut."""
    ang = 170 + 80 * spread + flap * 18 * sin(T * 9)
    c.save(); c.translate(x, y); c.scale(k * d, k)
    gwing(c, -30, -400, ang + 10, 1.15, near=False)
    for i in range(6):   # tail fan, down and back
        a = .9 + i * .1; shape(c, poly([(-70, -170), (-70 - 300 * cos(a) - 20, -170 + 300 * sin(a)), (-70 - 300 * cos(a) + 30, -150 + 300 * sin(a) + 10), (-40, -150)]), mix(BODY_, RED_, .3 + .15 * (i % 2)), 4)
    for lx in (-30, 40):   # strong feathered legs, gold feet, dark talons
        shape(c, smooth([(lx - 34, -190), (lx + 34, -190), (lx + 26, -70), (lx - 22, -70)]), mix(BODY_, BREAST, .4), 4)
        shape(c, poly([(lx - 14, -80), (lx + 16, -80), (lx + 14, -12), (lx - 10, -12)]), (246, 186, 60), 4)
        for j in range(3):
            ex = lx + (j - 1) * 30 + 16; c.drawLine(lx + 2, -16, ex, -2, line((246, 186, 60), 13))
            c.drawPath(smooth([(ex, -6), (ex + 16, 2), (ex + 10, 14)], False), line(INK, 7))
    body_ = smooth([(-120, -190), (-110, -380), (-40, -470), (60, -480), (130, -420), (150, -300), (110, -190), (0, -150)])
    shape(c, body_, BODY_, 7)
    c.save(); c.clipPath(body_, True)
    c.drawOval(R(0, -470, 220, -150), fill(BREAST))
    for j in range(5):
        for i in range(3): xx = 50 + i * 40 - j * 4; yy = -410 + j * 48; c.drawPath(smooth([(xx - 16, yy), (xx, yy + 14), (xx + 16, yy)], False), line((200, 130, 50), 4, .7))
    c.restore()
    shape(c, smooth([(20, -450), (40, -540), (100, -600), (170, -596), (210, -556), (196, -500), (140, -450)]), CREAM, 6)   # neck and head
    for i in range(5): shape(c, poly([(40 - i * 4, -540 + i * 20), (-20 - i * 10, -500 + i * 22), (40 - i * 2, -500 + i * 20)]), mix(CREAM, (220, 200, 170), .4), 3)   # swept-back ruff
    m = 16 * min(1., talk * 1.6)
    shape(c, poly([(196, -548), (240, -548), (256, -530 + m * .3), (232, -522 + m * .6), (196, -526)]), (226, 150, 40), 4)   # lower beak (opens)
    shape(c, poly([(186, -584), (236, -580), (270, -562), (284, -534), (272, -508), (262, -530), (240, -546), (190, -548)]), (252, 200, 50), 5)  # strong hooked upper beak
    c.drawPath(poly([(272, -508), (284, -534), (276, -520)]), fill(INK))
    c.drawCircle(166, -562, 15, fill((255, 200, 40))); c.drawCircle(170, -562, 8, fill(INK)); c.drawCircle(173, -565, 3, fill((255, 255, 255)))
    c.drawPath(poly([(134, -584), (200, -592), (204, -578), (140, -572)]), fill((110, 60, 30)))   # proud brow ridge
    shape(c, poly([(84, -596), (90, -640), (108, -618), (124, -660), (140, -618), (158, -640), (160, -594)]), (250, 200, 60), 4)   # small mukut
    c.drawCircle(124, -612, 7, fill((220, 40, 60)))
    gwing(c, -60, -390, ang, 1.15, near=True)
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Amshuman, big, kneels grieving before the heaps of his uncles' ashes; ash drifts in the dim light."""
    look.sun(a=0); u = ss(t / D); z = 1.42 - .08 * u; y0 = G + 40
    cam(c, z, 600 + 30 * u, hy(z, y0 - 640, 830)); bg(c, "kapil", p_kapil, 20 * u, 0)
    heaps(c, y0 - 120, (930, 760), 1.4)
    w = ss((t - .2) / .8)
    stand(c, "amshuman", "stand", 400, T, 1.22, 1, y0 + 30, weapon=True, mood="sad", **blend("stand", "kneel", w, head=10 + 8 * w))
    look.particles(c, "ash", T, 50, (0, 500, 1280, 1600), 921, .9); vig(c)
def s_bhej(c, t, D, tk, T):
    """The sacrificial ground: Sagara on his seat (right) speaks; young Amshuman (left), bow on his shoulder, bows."""
    look.sun(a=0); u = ss(t / D); z = 1.24 + .06 * u; y0 = 1440; cam(c, z, 560, hy(z, y0 - 800, 620)); bg(c, "bhoomi", p_bhoomi, -20 * u, 0)
    aasan(c, 820, y0 + 10)
    front(c, "sagar", 820, y0 - 40, .92, T, sit=1, arms=("knees", "talk", ss((t - .6) / .5)), mood="sad" if t < D * .4 else "n", shadow=False)
    b = ss((t - D * .5) / .6)
    walk(c, "amshuman", 130, 330, t, .1, D * .45, 1.12, 1, y0 + 80, n="namaste" if b > .4 else "stand", mood="n", weapon=True, head=8 * b)
    vig(c)
def s_aagya(c, t, D, tk, T):
    """Close on Sagara giving the order, his hand raised."""
    look.sun(a=0); u = ss(t / D); z = 1.5 + .1 * u; y0 = 1420; cam(c, z, 600, hy(z, y0 - 790, 660)); bg(c, "bhoomi", p_bhoomi, 20, 20)
    aasan(c, 600, y0 + 10)
    front(c, "sagar", 600, y0 - 40, .96, T, sit=1, arms=("knees", "talk", ss(t / .4)), talk=tk.get("SA", 0), mood="angry" if t > D * .45 else "n", shadow=False)
    vig(c)
def s_diggaj(c, t, D, tk, T):
    """Deep in the earth: the great world elephant holding up the earth lifts his trunk in blessing; Amshuman, big in
    front, bows with folded hands."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.06 + .1 * u
    cam(c, z, 560, 1000 - 30 * u); bg(c, "paatal", p_paatal, 0, -30 * u)
    look.light(c, 600, 900, (255, 210, 150), 620, .55)
    diggaj(c, 220, 1400, 1.4, T + 2 * u, (112, 106, 116), 1, 0)
    b = ss((t - .3) / .6)
    stand(c, "amshuman", "namaste" if b > .5 else "stand", 930, T, .96, -1, 1520, weapon=True, mood="n" if t < D * .6 else "happy", lean=8 * b, head=10 * b)
    look.particles(c, "dust", T, 18, (0, 300, 1080, 1500), 922, .6); vig(c)
def s_raakh(c, t, D, tk, T):
    """Amshuman walks into the hollow, sees the ash heaps, sinks to his knees; then the white horse is seen grazing."""
    look.sun(a=0); u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 40
    cam(c, z, 520 + 80 * u, hy(z, y0 - 700, 640)); bg(c, "kapil", p_kapil, -20 * u, 0)
    ashva(c, 1060 - 40 * u, y0 - 10, .78, 0, -1, False)
    heaps(c, y0 - 10, (500, 760))
    t1 = D * .35; w = ss((t - t1 - .2) / .6)
    if t < t1 + .2: walk(c, "amshuman", -150, 230, t, .0, t1, 1.08, 1, y0 + 60, n="stand", mood="shock", weapon=True)
    else: stand(c, "amshuman", "stand", 230, T, 1.08, 1, y0 + 60, weapon=True, mood="sad", **blend("stand", "kneel", w, head=12 * w))
    look.particles(c, "ash", T, 30, (200, 900, 1100, 1550), 923, .7); vig(c)
def s_garud(c, t, D, tk, T):
    """Amshuman looks around for water, finds none; then Garud swoops down with spread wings and lands on the rock."""
    look.sun(a=0); u = ss(t / D); z = 1.04 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 760, 600)); bg(c, "kapil", p_kapil, 0, 0)
    a = ss((t - D * .3) / (D * .45))
    look.light(c, 760, y0 - 600 + 500 * (1 - a), (255, 220, 140), 520, .55 * a)
    shape(c, smooth([(560, y0 + 20), (600, y0 - 110), (960, y0 - 130), (1060, y0 + 20)]), (120, 110, 110), 5)
    if t > D * .25: garuda(c, 790, y0 - 110 - 1000 * (1 - a), 1.05, T, -1, 1. - .55 * ss((a - .8) / .2), flap=1 - a)
    look_ = sin(t * 2.4) * 16 if a < .3 else -6
    stand(c, "amshuman", "stand", 250, T, 1.02, 1, y0 + 70, weapon=True, mood="sad" if a < .5 else "shock", head=look_, lean=-6 * a)
    if a > 0 and a < 1: look.particles(c, "dust", T, 20, (500, 1100, 1080, 1500), 924, a)
    vig(c)
def s_shok(c, t, D, tk, T):
    """Close: Garud, big and majestic, speaks to Amshuman, who listens with folded hands."""
    look.sun(a=0); u = ss(t / D); z = 1.34 + .06 * u; y0 = G + 40
    cam(c, z, 600, hy(z, y0 - 860, 600)); bg(c, "kapil", p_kapil, 40, 0)
    shape(c, smooth([(540, y0 + 20), (580, y0 - 130), (1000, y0 - 150), (1120, y0 + 20)]), (120, 110, 110), 5)
    garuda(c, 820, y0 - 130, 1.12, T, -1, .45 + .06 * sin(T * 1.5), talk=tk.get("GA", 0))
    stand(c, "amshuman", "namaste", 300, T, 1.08, 1, y0 + 80, weapon=True, mood="sad", head=6 + 3 * sin(T * 1.2))
    vig(c)
def s_ganga(c, t, D, tk, T):
    """Payoff: Garud raises his great wings as he names Ganga; a soft golden light around him; Amshuman looks up in hope."""
    look.sun(a=0); u = ss(t / D); z = 1.16 + .08 * u; y0 = G + 40
    cam(c, z, 620, hy(z, y0 - 960, 560)); bg(c, "kapil", p_kapil, 60, 0)
    sp = ss((t - .3) / 1.0)
    glow(c, 820, y0 - 560, 380 + 30 * sin(T * 2), (255, 230, 160), .35 * sp)
    shape(c, smooth([(540, y0 + 20), (580, y0 - 130), (1000, y0 - 150), (1120, y0 + 20)]), (120, 110, 110), 5)
    garuda(c, 820, y0 - 130, 1.12, T, -1, .45 + .5 * sp, talk=tk.get("GA", 0))
    stand(c, "amshuman", "stand", 300, T, 1.08, 1, y0 + 80, weapon=True, mood="happy" if t > D * .5 else "n", head=-10 * sp)
    vig(c)
def s_laute(c, t, D, tk, T):
    """Back at the sacrifice: Amshuman leads the white horse in; Sagara rejoices, then his face falls (no way to bring Ganga)."""
    look.sun(a=0); u = ss(t / D); z = 1.12 + .08 * u; y0 = 1440; cam(c, z, 540, hy(z, y0 - 780, 620)); bg(c, "bhoomi", p_bhoomi, 20 * u, 0)
    aasan(c, 880, y0 + 10)
    front(c, "sagar", 880, y0 - 40, .86, T, sit=1, arms=("knees", "abhay", ss((t - .8) / .5) * (1 - ss((t - D * .6) / .5))), mood="happy" if t < D * .55 else "sad", shadow=False)
    a = ss(t / (D * .45)); hx = -260 + 440 * a
    ashva(c, hx - 80, y0 + 40, .8, T if a < .99 else 0, 1, a < .99)
    walk(c, "amshuman", 60, 440, t, 0., D * .45, 1.0, 1, y0 + 90, n="namaste", mood="happy" if t < D * .55 else "sad", weapon=True)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 42): on a Himalayan ledge King Bhagirath stands in tapasya, both arms raised, fires burning around."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.3 + .1 * u; y0 = 1450
    cam(c, z, 540, hy(z, y0 - 880, 640)); bg(c, "himgiri", p_himgiri, 0, -20 * u)
    look.light(c, 540, y0 - 300, (255, 160, 70), 560, .6)
    for i, fx_ in enumerate((260, 820)):
        h = 70 + 16 * sin(T * 9 + i * 2)
        shape(c, smooth([(fx_ - 50, y0), (fx_ - 30, y0 - h * .6), (fx_, y0 - h), (fx_ + 30, y0 - h * .6), (fx_ + 50, y0)]), (255, 140, 40), 0)
        shape(c, smooth([(fx_ - 24, y0), (fx_, y0 - h * .55), (fx_ + 24, y0)]), (255, 230, 120), 0)
    front(c, "bhagirath", 540, y0, 1.02, T, sit=0, arms=("rest", "up", ss((t - .2) / .7)), mood="n", shadow=False)
    look.particles(c, "ember", T, 24, (150, 900, 950, 1450), 925, .8); vig(c)

N = (S, "+2%", "+0Hz"); GA = (M, "-4%", "-20Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "-2%", "+4Hz"), "साठ हज़ार राजकुमारों की राख... उन्हें स्वर्ग कौन पहुँचा सकता था?", "Saath hazaar rajkumaron ki *raakh*... unhe *swarg* kaun pahuncha sakta tha?", pad=.1),
 L("bhej", "N", (S, "+10%", "+2Hz"), "पुत्र न लौटे, तो राजा सगर ने पोते अंशुमान को धनुष देकर भेजा।", "Putra na laute, to Raja Sagar ne pote *Amshuman* ko *dhanush* dekar bheja.", pad=.1),
 L("aagya", "SA", (M, "+4%", "-12Hz"), "पूज्य को प्रणाम करना, और घोड़ा लेकर ही लौटना!", "Pujya ko *pranaam* karna, aur *ghoda* lekar hi lautna!", pad=.1),
 L("diggaj", "N", (S, "-4%", "+0Hz"), "पाताल में दिग्गज हाथी ने आशीर्वाद दिया: तुम सफल होगे!", "Paatal mein *diggaj* haathi ne aashirvaad diya: tum *safal* hoge!", pad=.1),
 L("raakh", "N", (S, "-10%", "-4Hz"), "फिर मिले चाचाओं की राख के ढेर, और पास चरता घोड़ा! अंशुमान रो पड़े।", "Phir mile chachaon ki *raakh* ke dher, aur paas charta *ghoda*! Amshuman ro pade.", pad=.12, pre=.2),
 L("garud", "N", (S, "+8%", "+4Hz"), "तर्पण को जल नहीं था... तभी उतरे उनके मामा, पक्षीराज गरुड़!", "Tarpan ko *jal* nahi tha... tabhi utre unke mama, pakshiraj *Garud*!", pad=.12),
 L("shok", "GA", GA, "शोक मत करो! ये कपिल मुनि के तेज से भस्म हुए। साधारण जल काम नहीं आएगा।", "Shok mat karo! Yeh *Kapil muni* ke tej se bhasm hue. *Saadharan* jal kaam nahi aayega.", pad=.12),
 L("ganga", "GA", (M, "-8%", "-20Hz"), "जब गंगा का जल इस राख पर बहेगा, तभी ये साठ हज़ार स्वर्ग जाएँगे!", "Jab *Ganga* ka jal is raakh par bahega, tabhi yeh saath hazaar *swarg* jayenge!", pad=.3, pre=.4),
 L("laute", "N", (S, "+0%", "+0Hz"), "घोड़ा लौटा, यज्ञ पूरा हुआ... पर सगर गंगा को धरती पर न ला सके।", "Ghoda lauta, yagya poora hua... par Sagar *Ganga* ko dharti par *na* la sake.", pad=.15),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: गंगा को लाने के लिए, भगीरथ का कठोर तप!", "Agle bhaag mein: Ganga ko laane ke liye, *Bhagirath* ka kathor *tap*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=0, bhej=1, aagya=1, diggaj=1, raakh=0, garud=2, shok=1, ganga=2, laute=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 392, 440]; r = random.Random(92)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, au.bell(330, 3.0), .12)
        if n == "diggaj": au.add(f, s + .3, au.bell(392, 2.4), .1)
        if n == "garud":
            for k in range(4): wh(s + D * .35 + k * .3, .22, .4)
            au.add(f, s + D * .75, boom(1.0), .25)
        if n == "ganga": au.add(f, s + .3, au.bell(523, 3.0), .14); au.add(f, s + 1.2, au.bell(659, 3.0), .1)
        if n == "laute": au.add(f, s + .2, au.bell(440, 2.0), .1)
        if n == "agle": au.add(f, s + .2, au.bell(392, 3.0), .12)
if __name__ == "__main__": run("bhaag092", LINES, SH, ("RAMAYAN  |  BHAAG 92", "RAAKH AUR GARUD"), mus, fx)
