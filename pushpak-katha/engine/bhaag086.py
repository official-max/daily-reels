"""Ramayan bhaag 86 (Baal kaand, sarg 35): at daybreak by the Shona Vishvamitra wakes Ram; they ford the shallow river
and travel on; late one afternoon they reach the holy Ganga, lovely with swans and cranes. They bathe, light their fires,
offer water to the ancestors and sit down by the river. Ram asks: "how does the Ganga, passing through the three worlds,
at last merge in the ocean?" Vishvamitra: "Himavat, lord of the mountains, had two daughters by Mena, daughter of Meru:
the elder Ganga, the younger Uma. The devas, for certain sacred rites, asked for Ganga; Himavat, mindful of the good of
all beings, thinking it his duty, gave her to them, and they took her to heaven. Uma practised great austerity and was
given to Mahadeva. This daughter of the Himalaya, once resident in heaven, is the river Ganga whose waters destroy sin."
Script: scripts/086.md. Vishvamitra, Ram, Lakshman, Indra, Agni, Vayu, Parvati (= Uma) from the cast (unchanged);
Himavan and Ganga are new in the cast (they come back in sarg 36-44). Mena is only named.
    python engine/bhaag086.py preview   -> out/preview_bhaag086.jpg
    python engine/bhaag086.py           -> out/sample_bhaag086.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import throne, seated
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag076 import fire
from bhaag082 import rock
from bhaag085 import p_himgiri, faded
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Indra", "Agni", "Vayu", "Parvati", "Himavan", "Ganga"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once
G = GY + 40
def p_gangatat(c):
    """The bank of the Ganga late in the afternoon: warm golden sky, far bank with trees, the broad shining river, a
    pale sandy bank in front with reeds."""
    r = random.Random(8611); wgrad(c, [(0, (110, 150, 210)), (.4, (250, 210, 160)), (.52, (255, 190, 130)), (1, (210, 170, 120))], -320, H + 320)
    glow(c, 820, 760, 260, (255, 236, 170), .6)
    cloudbank(c, r, 4, 300, 620, (255, 236, 210), .5, .7, 1.2)
    for i in range(18): tree(c, -320 + i * 100, 960, r.uniform(90, 150), r, mix((90, 120, 70), (60, 90, 60), r.random()))
    c.drawRect(R(-320, 950, W + 320, 975), fill((200, 170, 120)))
    c.drawRect(R(-320, 970, W + 320, 1300), fill((150, 186, 206)))
    for y in range(985, 1295, 22): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((255, 240, 210), 2 + (y - 970) / 90, .45))
    c.drawPath(poly([(760, 975), (880, 975), (1000, 1300), (640, 1300)]), fill((255, 230, 170), .3))
    c.drawPath(smooth([(-320, 1300), (200, 1280), (700, 1296), (1400, 1284), (1400, H + 320), (-320, H + 320)]), fill((226, 200, 156)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1310, 2200); c.drawOval(R(x - 20, y - 6, x + 20, y + 6), fill((200, 174, 130)))
    for i in range(16):
        x = r.choice([r.uniform(-300, 120), r.uniform(980, 1380)]); y = 1300 + r.uniform(0, 30)
        for k in range(5): c.drawLine(x + k * 8, y, x + k * 8 + r.uniform(-20, 20), y - r.uniform(70, 140), line((120, 140, 70), 4))
def p_himsabha(c):
    """Himavan's hall high in the mountains: an icy blue-white hall of crystal pillars, snow peaks seen beyond, a pale
    floor with a blue carpet."""
    r = random.Random(8612); wgrad(c, [(0, (70, 110, 180)), (.45, (190, 220, 246)), (1, (150, 170, 200))], -320, H + 320)
    mountains(c, r, 1000, 440, (140, 160, 200), (252, 254, 255), 7)
    mountains(c, r, 1120, 220, (110, 130, 170), (236, 244, 252), 9)
    glow(c, 540, 760, 600, (240, 250, 255), .5)
    look.row(c, look.stambh((226, 238, 252), (140, 180, 230)), [-60, 120, 300], 1270, 1.0, .72, (200, 220, 246), dy=60)
    look.row(c, look.stambh((226, 238, 252), (140, 180, 230)), [1140, 960, 780], 1270, 1.0, .72, (200, 220, 246), dy=60)
    for i in range(12): x = -60 + i * 100; c.drawPath(smooth([(x, 250), (x + 50, 300), (x + 100, 250)], False), line((200, 226, 250), 16)); c.drawCircle(x + 50, 310, 9, fill((60, 110, 210)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((206, 220, 236)))
    c.drawPath(poly([(380, 1260), (700, 1260), (1150, H + 320), (-70, H + 320)]), fill((60, 100, 180)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((160, 180, 210), 3, .5))
def p_akash(c):
    """High heaven: a bright gold-rose sky, banks of white clouds below and around."""
    r = random.Random(8613); wgrad(c, [(0, (120, 110, 200)), (.4, (255, 200, 200)), (.7, (255, 236, 200)), (1, (255, 250, 240))], -320, H + 320)
    glow(c, 540, 700, 700, (255, 250, 230), .6)
    cloudbank(c, r, 8, 300, 900, (255, 250, 250), .55, .7, 1.4)
    cloudbank(c, r, 14, 1300, 2100, (255, 252, 252), .95, 1.0, 1.8)

# ---------------- things
def hans(c, x, y, k, T, d=1, a=1.):
    """A white swan swimming: body, S-curved neck, orange beak; it bobs on the water."""
    if a <= 0: return
    b = 3 * sin(T * 2 + x * .01); c.save(); c.translate(x, y + b); c.scale(k * d, k)
    c.drawOval(R(-70, 4, 70, 18), fill((40, 60, 80), .2 * a))
    c.drawPath(smooth([(-70, -10), (-40, -40), (30, -36), (60, -10), (30, 10), (-50, 8)]), fill((252, 252, 250), a))
    c.drawPath(smooth([(-60, -24), (-20, -44), (20, -30)], False), line((220, 224, 230), 4, a))
    c.drawPath(smooth([(36, -24), (54, -60), (40, -96), (52, -118)], False), line((252, 252, 250), 14, a))
    c.drawCircle(56, -118, 11, fill((252, 252, 250), a)); c.drawPath(poly([(62, -124), (86, -114), (62, -110)]), fill((240, 140, 40), a)); c.drawCircle(58, -122, 3, fill((20, 20, 24), a))
    c.restore()
def saras(c, x, y, k, T, d=1):
    """A grey crane standing at the edge of the water with a red head, dipping its beak now and then."""
    q = max(0., sin(T * .9 + x)) ** 4 * 30; c.save(); c.translate(x, y); c.scale(k * d, k)
    for lx in (-8, 8): c.drawLine(lx, 0, lx * .6, -120, line((70, 70, 80), 5))
    c.drawPath(smooth([(-50, -130), (-10, -170), (40, -150), (20, -120), (-30, -118)]), fill((170, 176, 186)))
    c.drawPath(smooth([(30, -150), (44, -200 + q), (40, -250 + q * 2)], False), line((190, 194, 200), 9))
    c.drawCircle(40, -254 + q * 2, 12, fill((210, 40, 40))); c.drawPath(poly([(46, -260 + q * 2), (90, -248 + q * 3), (46, -248 + q * 2)]), fill((80, 80, 70)))
    c.restore()
def ripple(c, x, y, T, w=260, a=.6):
    """Rings spreading on the water around someone standing in the river."""
    for i in range(3):
        u = (T * .5 + i / 3) % 1; c.drawOval(R(x - w * (.5 + u), y - 16 * (1 + u), x + w * (.5 + u), y + 16 * (1 + u)), line((255, 255, 255), 4, a * (1 - u)))
def gold(c, T, x, y, a=1.):
    """Soft golden sunbeams falling from the top of the frame (the light of heaven), never over a face."""
    for i in range(6):
        k = x - 500 + i * 200 + 30 * sin(T * .5 + i); c.drawPath(poly([(k - 40, -300), (k + 40, -300), (k + 180, y), (k + 20, y)]), fill((255, 240, 190), .09 * a * (1 + .3 * sin(T + i))))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ganga, big, facing us, stands over her shining river with her kamandal, soft white-blue light behind her;
    swans glide past on the water, which mirrors her (whose daughter was she?)."""
    u = ss(t / D); z = 1.0 + .05 * u; y0 = G - 140; cam(c, z, 540, y0 - 470 / z); bg(c, "gangatat", p_gangatat, -20 * u, -120)
    look.sun(a=0)
    glow(c, 540, y0 - 380, 430 + 30 * sin(T * 2), (210, 240, 255), .45)
    front(c, "ganga", 540, y0, 1.14, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .7)), mood="happy", shadow=False)
    look.water(c, y0 + 30, y0, (40, 110, 150))
    hans(c, 120 + 50 * t, y0 + 20, .8, T); hans(c, 960 - 40 * t, y0 + 24, .85, T, -1)
    vig(c)
def s_aagman(c, t, D, tk, T):
    """Vishvamitra leads Ram and Lakshman along the sandy bank of the Ganga in the golden afternoon; swans on the river,
    a crane at the water's edge; at the end Ram looks at the river with joy."""
    look.mood("sandhya"); u = ss(t / D); z = .95; y0 = G; cam(c, z, 470 + 70 * u, hy(z, y0 - 900, 640)); bg(c, "gangatat", p_gangatat, -60 * u, 0)
    for i, (x, s) in enumerate(((240, .9), (620, .8), (900, .85))): hans(c, x + 30 * T % 200 - 100 + 40 * t, 1150 + i * 40, s, T, 1 if i % 2 else -1)
    saras(c, 1120, 1300, 1.0, T, -1)
    walk(c, "lakshman", -560, 90, t, .0, D * .8, .98, 1, y0, n="stand", mood="happy")
    walk(c, "ram", -160, 480, t, .0, D * .8, 1.0, 1, y0, n="namaste", mood="happy")
    walk(c, "vishvamitra", 260, 900, t, .0, D * .8, 1.04, 1, y0, n="stand", mood="happy")
    vig(c)
def s_snaan(c, t, D, tk, T):
    """Ram, big, facing us, stands in the river with joined palms and offers water to the ancestors; Lakshman beside
    him in the water does the same; rings spread on the water, swans glide behind."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.24 + .08 * u; y0 = G + 60; cam(c, z, 600, hy(z, y0 - 1000, 620)); bg(c, "gangatat", p_gangatat, 20 * u, 40)
    hans(c, 300 + 40 * t, 1180, .8, T); hans(c, 980 - 30 * t, 1220, .9, T, -1)
    b = ss((t - .6) / .5) * (1 - ss((t - 2.6) / .5)); b2 = ss((t - 1.4) / .5)
    stand(c, "lakshman", "namaste", 230, T + .7, .96, 1, y0 + 10, weapon=False, mood="happy", lean=4 + 16 * b2, head=8 + 14 * b2)
    front(c, "ram", 680, y0, 1.08, T, sit=0, arms=("rest", "namaste", ss((t - .2) / .5)), mood="happy", shadow=False)
    wt = y0 - 210; look.water(c, wt, wt, (60, 120, 150)); ripple(c, 680, wt + 10, T); ripple(c, 260, wt + 10, T + 1.3, 200)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Evening by the Ganga: Vishvamitra sits on a rock, facing us, by the sacred fire; Ram, side view, asks him with
    wonder; Lakshman behind Ram listens."""
    look.mood("sandhya"); u = ss(t / D); z = 1.2 + .08 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 900, 620)); bg(c, "gangatat", p_gangatat, -20 * u, 0)
    rock(c, 820, y0, 180, 150)
    front(c, "vishvamitra", 820, y0, 1.04, T, sit=1, arms=("knees", "abhay", ss((t - D * .8) / .4)), mood="happy", shadow=False)
    stand(c, "lakshman", "namaste", 170, T + .5, .96, 1, y0 + 10, weapon=False, mood="n", head=6 + 4 * sin(T * 1.3))
    stand(c, "ram", "stand", 430, T, 1.02, 1, y0 + 10, weapon=False, mood="happy", talk=tk.get("R", 0), head=-4 + 3 * sin(T * 1.1))
    fire(c, 600, y0 + 140, T, .9); look.light(c, 600, y0 + 40, (255, 150, 60), 440, 1.1)
    vig(c)
def s_himavan(c, t, D, tk, T):
    """Himavan's crystal hall: the lord of the mountains on his throne, facing us; his two daughters stand on either
    side, Ganga at the left and Uma at the right; the camera comes down to him."""
    u = ss(t / D); z = 1.0 + .1 * u; cam(c, z, 540, 960 + 60 * u); bg(c, "himsabha", p_himsabha, 20 * u, 0)
    throne(c, 540)
    seated(c, "himavan", T, x=540, s=.94, arms=("knees", "abhay", ss((t - .6) / .5)), mood="happy")
    front(c, "ganga", 190, 1300, .9, T, sit=0, arms="namaste", mood="happy", shadow=True)
    front(c, "parvati", 890, 1300, .86, T + 1, sit=0, arms="namaste", mood="happy", shadow=True)
    vig(c)
def s_betiyan(c, t, D, tk, T):
    """Close on the two daughters: Ganga, the elder, then the camera moves to Uma, the younger; each raises a hand."""
    u = ss((t - .6) / (D - 1.4)); z = 1.5; cam(c, z, 330 + 420 * u, hy(z, 1300 - 900, 640)); bg(c, "himsabha", p_himsabha, -40 * u, 0)
    front(c, "ganga", 330, 1300, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), mood="happy", shadow=False)
    front(c, "parvati", 760, 1300, .94, T + 1, sit=0, arms=("rest", "abhay", ss((t - D * .55) / .5)), mood="happy", shadow=False)
    vig(c)
def s_devta(c, t, D, tk, T):
    """The devas Indra and Agni walk into the hall and join their palms to Himavan on his throne; Ganga stands
    beside her father."""
    u = ss(t / D); z = 1.0; cam(c, z, 620, 960); bg(c, "himsabha", p_himsabha, -20 * u, 0)
    throne(c, 300)
    seated(c, "himavan", T, x=300, s=.94, arms=("knees", "talk", .4 + .4 * sin(T * 1.4)), mood="n")
    look.light(c, 860, 700, (255, 240, 200), 500, .7)
    walk(c, "agni", 1400, 1000, t, .1, 2.0, .94, -1, G - 110, n="namaste", mood="happy")
    walk(c, "indra", 1160, 700, t, .2, 2.1, .96, -1, G - 100, n="namaste", mood="happy")
    vig(c)
def s_daan(c, t, D, tk, T):
    """Himavan blesses, his hand raised, and gives his daughter: Ganga walks from beside the throne to the devas, who
    bow to receive her."""
    u = ss(t / D); z = 1.04 + .04 * u; cam(c, z, 600, 980); bg(c, "himsabha", p_himsabha, 20 * u, 0)
    throne(c, 260)
    seated(c, "himavan", T, x=260, s=.94, arms=("knees", "abhay", ss((t - .2) / .5)), mood="happy")
    bw = ss((t - 2.6) / .6)
    stand(c, "agni", "namaste", 1100, T + .6, .9, -1, G - 110, weapon=False, mood="happy", lean=4 + 8 * bw, head=6 + 12 * bw)
    stand(c, "indra", "namaste", 900, T, .96, -1, G - 100, weapon=False, mood="happy", lean=4 + 8 * bw, head=6 + 12 * bw)
    walk(c, "ganga", 400, 520, t, .6, 2.0, .9, 1, G - 120, n="namaste", mood="happy")
    vig(c)
def s_swarg(c, t, D, tk, T):
    """Payoff. First: Ganga rises among the clouds of heaven with the devas, in golden light. Then: the Ganga bank at
    sunset; the river shines and Ram, big, facing us in front of it, joins his palms (this river is that daughter of the Himalaya)."""
    cut = D * .45
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.06 + .06 * u; cam(c, z, 540, 1000 - 120 * u); bg(c, "akash", p_akash, 0, 40 * u)
        gold(c, T, 540, 1700)
        y = 1500 - 260 * u
        stand(c, "indra", "namaste", 180, T, .82, 1, y + 120, weapon=False, mood="happy", shadow=False)
        front(c, "ganga", 560, y, 1.08, T, sit=0, arms="namaste", mood="happy", shadow=False)
        stand(c, "agni", "namaste", 920, T + .5, .82, -1, y + 120, weapon=False, mood="happy", shadow=False)
        r = random.Random(861)
        for i in range(8): x = r.uniform(-200, 1300); yy = 1450 + r.uniform(0, 300) - 60 * t; c.drawCircle(x, yy, r.uniform(110, 190), fill((255, 252, 252), .9))
    else:
        look.mood("sandhya"); look.sun(a=0); tt = t - cut; u = ss(tt / (D - cut)); z = 1.16 + .08 * u; y0 = G
        cam(c, z, 620, hy(z, y0 - 960, 620)); bg(c, "gangatat", p_gangatat, -20 * u, 0)
        look.light(c, 850, 1100, (255, 210, 140), 520, .8 + .4 * ss(tt / 1.5))
        for i, (x, s) in enumerate(((300, .8), (900, .9))): hans(c, x + 40 * tt * (1 if i else -1), 1160 + i * 60, s, T, -1 if i else 1)
        front(c, "ram", 620, y0, 1.08, T, sit=0, arms=("rest", "namaste", ss((tt - .3) / .6)), mood="happy", shadow=False)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: high in the snowy Himalaya the younger daughter Uma sits in austerity on a rock, facing us, palms joined,
    a soft light around her (next: Uma and Mahadev)."""
    u = ss(t / D); z = 1.14 + .1 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 860, 600)); bg(c, "himgiri", p_himgiri, 20 * u, 10)
    glow(c, 540, y0 - 300, 420 + 30 * sin(T * 1.6), (255, 236, 220), .45)
    rock(c, 540, y0, 220, 150)
    front(c, "parvati", 540, y0, 1.12, T, sit=1, arms="namaste", mood="n", shadow=False)
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-6%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+6Hz"), "सोचो, जिस गंगा में आप नहाते हैं, वो पहले किसकी बेटी थी?", "Socho, jis *Ganga* mein aap nahaate hain, woh pehle kiski *beti* thi?", pad=.1),
 L("aagman", "N", (S, "+10%", "+2Hz"), "शोण पार कर, विश्वामित्र, राम और लक्ष्मण गंगा के तट पहुँचे।", "Shona paar kar, Vishwamitra, Ram aur Lakshman *Ganga* ke tat pahunche.", pad=.1),
 L("snaan", "N", (S, "-4%", "+0Hz"), "सबने गंगा में स्नान किया, और पितरों को जल दिया।", "Sabne Ganga mein *snaan* kiya, aur *pitron* ko jal diya.", pad=.1),
 L("prashn", "R", (M, "+2%", "+6Hz"), "गुरुदेव, तीनों लोकों से बहती ये गंगा, सागर में कैसे मिलती है?", "Gurudev, *teenon lok* se behti yeh Ganga, *saagar* mein kaise milti hai?", pad=.15),
 L("himavan", "VM", VM, "राम, पर्वतों के राजा हिमवान और रानी मेना की दो बेटियाँ थीं।", "Ram, parvaton ke raja *Himavan* aur rani *Mena* ki do betiyan thin.", pad=.1),
 L("betiyan", "VM", (M, "-2%", "-16Hz"), "बड़ी थी गंगा, और छोटी उमा।", "Badi thi *Ganga*, aur chhoti *Uma*.", pad=.15),
 L("devta", "N", (S, "+10%", "+2Hz"), "एक दिन देवताओं ने एक पवित्र अनुष्ठान के लिए हिमवान से गंगा माँग ली!", "Ek din *devtaon* ne ek pavitra anushthaan ke liye Himavan se *Ganga maang li*!", pad=.15),
 L("daan", "VM", (M, "-8%", "-18Hz"), "सबके कल्याण को धर्म मानकर, हिमवान ने बेटी सौंप दी।", "Sabke *kalyan* ko dharm maankar, Himavan ne beti *saunp* di.", pad=.2),
 L("swarg", "N", (S, "-10%", "+0Hz"), "देवता उसे स्वर्ग ले गए। हिमालय की वही बेटी है ये गंगा, जिसका जल सब पाप धो देता है!", "Devta use *swarg* le gaye. Himalaya ki wahi beti hai yeh *Ganga*, jiska jal sab *paap* dho deta hai!", pad=.25, pre=.4),
 L("agle", "N", (S, "+4%", "+6Hz"), "अगले भाग में: हिमवान की छोटी बेटी उमा और महादेव की कथा।", "Agle bhaag mein: Himavan ki chhoti beti *Uma* aur *Mahadev* ki katha.", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, aagman=1, snaan=0, prashn=0, himavan=1, betiyan=0, devta=1, daan=1, swarg=2, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(86)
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
        if n in ("aagman", "snaan"): water(s, 2.5, .12)
        if n == "himavan": au.add(f, s + .3, au.bell(392, 2.4), .12)
        if n == "devta": au.add(f, s + .4, au.bell(523, 2.4), .12)
        if n == "swarg": au.add(f, s + .6, au.bell(659, 3.0), .14); water(s + D * .45, 3.0, .16)
        if n == "agle": au.add(f, s + .4, au.bell(523, 3.0), .14)
if __name__ == "__main__": run("bhaag086", LINES, SH, ("RAMAYAN  |  BHAAG 86", "GANGA KI UTPATTI"), mus, fx)
