"""Ramayan bhaag 65 (Baal kaand, sarg 14): After a year the horse returns and the sacrifice goes on at the Saryu under
Rishyasringa; no oblation is omitted or wrongly offered. Eighteen golden pillars stand at the place of sacrifice and
the king's fire pit is shaped like a great golden eagle with gem-set wings. Nobody goes hungry: "How delicious is the
food, we are well content". At the end the king gives the whole kingdom as dakshina to the priests; they give it
back ("we are dedicated to holy study, we cannot rule; give us gold instead"), he gives crores of gold and silver, and
a needy mendicant even receives the king's own diamond bracelet. Then Dasaratha asks Rishyasringa what more he must do
for an heir: "O King, you shalt be blessed with four sons."
(The animal rites of the chapter are left out: family-safe, nothing of it shown or told.)
Script: scripts/065.md. Dashrath, Vasishtha, Rishyashring, Vishnu from the cast (unchanged). The purohits, the
mendicant and the guests are nameless (factory). 60 fps.
    python engine/bhaag065.py preview   -> out/preview_bhaag065.jpg
    python engine/bhaag065.py           -> out/sample_bhaag065.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, pillar, lamp
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag056 import flag, GOLDC
from bhaag057 import kund
from bhaag059 import mandap, ashva
from bhaag037 import p_vaikunth
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("vasishtha", "Vasishtha"), ("rishyashring", "Rishyashring"), ("vishnu", "Vishnu")):
    rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("purohit", "rishi", 6501, cloth=(240, 196, 60), weapon="none", age="old", beard="long", hair_rgb=(236, 232, 222))
minor("purohit2", "rishi", 6502, cloth=(232, 120, 40), weapon="none")
minor("yachak", "rishi", 6503, cloth=(170, 140, 100), weapon="none", age="old", top="bark", lower="bark", build="thin")
minor("sevak", "sainik", 6506, crown="none", top="uttariya", cloth=(240, 230, 210), edge=(250, 200, 60), weapon="none", beard="none")
minor("atithi1", "sainik", 6504, crown="turban", top="uttariya", cloth=(60, 140, 200), weapon="none", beard="moustache")
minor("atithi2", "sainik", 6505, crown="turban", top="uttariya", cloth=(220, 80, 120), weapon="none", age="adult")

# ---------------- places, painted once
def p_vedi(c):
    """The great sacrificial ground at noon: a row of tall golden octagonal pillars wrapped in red cloth and garlands,
    saffron canopy above, white marble floor."""
    r = random.Random(6511); wgrad(c, [(0, (250, 200, 120)), (.45, (255, 236, 200)), (1, (236, 222, 200))], -320, H + 320)
    c.drawRect(R(-320, 220, W + 320, 300), fill((200, 50, 40)))
    for i in range(16): xx = -300 + i * 110; c.drawPath(smooth([(xx, 300), (xx + 55, 350), (xx + 110, 300)], False), line((255, 190, 40), 10))
    for x in (-220, 40, 300, 780, 1040, 1300):
        c.drawRect(R(x - 34, 300, x + 34, 1180), fill((236, 180, 50))); c.drawRect(R(x - 12, 300, x + 4, 1180), fill((255, 230, 140), .7))
        for j in range(3): yy = 480 + j * 240; c.drawRect(R(x - 40, yy, x + 40, yy + 60), fill((200, 40, 60))); c.drawLine(x - 40, yy + 30, x + 40, yy + 30, line((255, 210, 80), 5))
        for j in range(5): c.drawCircle(x, 420 + j * 170, 9, fill((255, 120, 40)))
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((240, 232, 220)))
    for i in range(9): c.drawLine(-320, 1220 + i * 110, W + 320, 1220 + i * 110, line((220, 210, 196), 3))
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(1200, 2200), r.uniform(4, 8), fill((255, 140, 50) if i % 2 else (255, 220, 70), .8))
def p_bhoj(c):
    """The feasting ground: long striped awnings, mountains of laddus and rice on leaf plates, banana trees, a soft sky."""
    r = random.Random(6512); wgrad(c, [(0, (140, 200, 240)), (.45, (250, 236, 210)), (1, (210, 190, 140))], -320, H + 320)
    for x in (-200, 1260):
        c.drawLine(x, 1150, x, 520, line((120, 140, 60), 26))
        for q in range(6): a = -pi / 2 + (q - 2.5) * .45; c.drawPath(smooth([(x, 540), (x + cos(a) * 160, 540 + sin(a) * 110 + 40), (x + cos(a) * 280, 560 + sin(a) * 60 + 120)], False), line((80, 170, 70), 34))
    for i in range(12): c.drawRect(R(-320 + i * 150, 380, -320 + i * 150 + 75, 470), fill((240, 140, 40))); c.drawRect(R(-245 + i * 150, 380, -170 + i * 150, 470), fill((250, 240, 220)))
    c.drawRect(R(-320, 460, W + 320, 480), fill((180, 60, 40)))
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((210, 180, 130)))
    for i in range(50): c.drawCircle(r.uniform(-300, 1380), r.uniform(1100, 2300), r.uniform(4, 9), fill((190, 160, 110), .7))

# ---------------- things
G = GY + 40
def garud_kund(c, x, y, T, k=1., flare=0.):
    """The king's fire altar shaped like a great golden eagle (front view): spread gem-set wings, a proud eagle head with
    a hooked beak on top, the fire burning in its breast."""
    c.save(); c.translate(x, y); c.scale(k, k)
    for d in (-1, 1):   # wings: layered golden feathers, gems along the top edge
        for j in range(4):
            pts = [(d * 70, -150 + j * 26), (d * (190 + j * 30), -260 + j * 40), (d * (360 - j * 20), -230 + j * 50), (d * (330 - j * 40), -150 + j * 40), (d * 70, -60 + j * 10)]
            shape(c, smooth(pts), mix((255, 200, 60), (200, 110, 40), j * .25), 4)
        for i in range(6): gx, gy = d * (120 + i * 40), -236 + i * 3 - (i * i * 1.4); c.drawPath(poly([(gx, gy - 12), (gx + 10, gy), (gx, gy + 12), (gx - 10, gy)]), fill(((220, 30, 60), (40, 160, 230), (40, 190, 100))[i % 3]))
    shape(c, smooth([(-80, 0), (-90, -160), (-50, -250), (50, -250), (90, -160), (80, 0)]), (240, 180, 50), 5)   # body
    shape(c, poly([(-150, 0), (150, 0), (130, -40), (-130, -40)]), (210, 140, 60), 4)                             # step
    shape(c, poly([(-36, -250), (-30, -330), (10, -372), (40, -360), (54, -330), (44, -250)]), (255, 214, 90), 4)   # neck and head (profile, facing left)
    for i in range(4): c.drawPath(poly([(20 + i * 10, -370 + i * 4), (56 + i * 14, -392 + i * 12), (34 + i * 10, -352 + i * 6)]), fill((230, 150, 40)))  # swept-back crest
    shape(c, poly([(-26, -346), (-74, -344), (-96, -326), (-84, -300), (-80, -318), (-26, -316)]), (240, 140, 30), 3)  # long hooked beak
    shape(c, poly([(-12, -350), (8, -348), (2, -338), (-14, -338)]), (120, 40, 20), 0)                               # fierce brow
    c.drawCircle(-4, -334, 5, fill((30, 10, 10)))
    c.restore()
    kund(c, x, y - 40 * k, T, .62 * k, flare)
def coins(c, T, x, y, n=22, a=1., seed=6513):
    """Gold coins tumbling down and piling up."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); sp = r.uniform(.5, .9); q = (T * sp + ph) % 1; cx = x + r.uniform(-260, 260); cy = y - 500 + q * 520
        w = 16 * abs(cos(T * 6 + i)); c.drawOval(R(cx - w - 2, cy - 16, cx + w + 2, cy + 16), fill((255, 200, 50), a))
    for j in range(5):
        for i in range(8 - j): c.drawOval(R(x - 200 + i * 50 + j * 25, y - j * 22 - 14, x - 160 + i * 50 + j * 25, y - j * 22 + 10), fill(mix((240, 170, 40), (255, 220, 90), (i + j) % 2), a))
def laddus(c, x, y, k=1.):
    shape(c, oval(x, y, 150 * k, 30 * k), (60, 150, 60), 4)
    for j in range(4):
        for i in range(5 - j): c.drawCircle(x + (-80 + i * 40 + j * 20) * k, y - (14 + j * 34) * k, 20 * k, fill((250, 170, 40))); c.drawCircle(x + (-86 + i * 40 + j * 20) * k, y - (20 + j * 34) * k, 6 * k, fill((255, 220, 120)))
def kangan(c, x, y, T, k=1.):
    """The diamond-studded gold bracelet, twinkling."""
    c.drawOval(R(x - 34 * k, y - 22 * k, x + 34 * k, y + 22 * k), line(GOLDC, 10 * k))
    for i in range(6): a = i * pi / 3 + T; c.drawCircle(x + cos(a) * 34 * k, y + sin(a) * 22 * k, 6 * k * (1 + .4 * max(0., sin(T * 5 + i))), fill((240, 250, 255)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Golden pillars: King Dashrath, big, facing us, opens his hands to give; coins pour down beside him."""
    u = ss(t / D); z = 1.52 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 650)); bg(c, "vedi", p_vedi, 30 * u, -20 * u)
    glow(c, 540, y0 - 560, 300 + 20 * sin(T * 2), (255, 230, 170), .25)
    coins(c, T, 880, y0 - 40, 14, ss(t / .3))
    front(c, "dashrath", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss((t - .2) / .5)), mood="happy", shadow=True)
    petals(c, T, 14, 6531); vig(c)
def s_ghoda(c, t, D, tk, T):
    """The yagya ground: the white sacrificial horse gallops back and stops; Rishyashring raises his hand, the fire leaps."""
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 540, hy(z, G - 820, 440)); bg(c, "vedi", p_vedi, 20 - 40 * u)
    a = ss(t / (D * .55)); hx = 1500 - 820 * a
    ashva(c, hx, G - 20, 1.0, T, -1, a < .98)
    kund(c, 880, G + 80, T, .7, .3 + .6 * ss((t - D * .55) / .6))
    stand(c, "rishyashring", "stand", 250, T, 1.06, 1, G + 60, weapon=False, mood="happy", a1u=40 + 90 * ss((t - D * .5) / .5), a1f=80 + 60 * ss((t - D * .5) / .5), head=-4)
    vig(c)
def s_stambh(c, t, D, tk, T):
    """The camera rises past the golden pillars to the eagle-shaped golden altar; the fire in its breast leaps."""
    u = ss(t / D); z = 1.1 + .12 * u; cam(c, z, 540, 1000 + 120 * u); bg(c, "vedi", p_vedi, 0, -40 * u)
    garud_kund(c, 540, G - 20, T, 1.5, .4 + .4 * ss((t - D * .5) / .6))
    r = random.Random(6514)
    for i in range(16): q = (T * r.uniform(.3, .6) + r.random()) % 1; c.drawCircle(540 + r.uniform(-140, 140) + 20 * sin(T * 2 + i), G - 160 - q * 700, 6 * (1 - q), fill((255, 200, 80), 1 - q))
    vig(c)
def s_bhoj(c, t, D, tk, T):
    """The feast: heaps of laddus; two guests eat happily and nod; a servant walks in with another plate."""
    u = ss(t / D); z = 1.04; cam(c, z, 560 - 60 * u, hy(z, G - 820, 430)); bg(c, "bhoj", p_bhoj, 30 - 60 * u)
    laddus(c, 300, G + 120, 1.0)
    walk(c, "sevak", 1350, 860, t, .2, D * .7, .92, -1, G + 10, A=46, mood="happy")
    laddus(c, (1350 - 490 * ss((t - .2) / (D * .7 - .2))) - 70, G - 250, .5)
    e = abs(sin(T * 3.2))
    stand(c, "atithi1", "stand", 110, T, 1.0, 1, G + 60, weapon=False, mood="happy", a1u=40 + 30 * e, a1f=100 + 30 * e, head=4 + 8 * e)
    stand(c, "atithi2", "stand", 480, T + .8, .96, -1, G + 90, weapon=False, mood="happy", head=6 * abs(sin(T * 2.1)), a1u=30, a1f=80)
    petals(c, T, 10, 6532); vig(c)
def s_rajya(c, t, D, tk, T):
    """Dashrath, close, facing us, opens both hands: he gives away his whole kingdom; a gold light grows behind him."""
    u = ss(t / D); z = 1.6 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "vedi", p_vedi, -30 * u)
    glow(c, 540, y0 - 560, 340 * ss((t - .4) / .8) + 20 * sin(T * 2), (255, 220, 150), .32)
    arms = ("rest", "namaste", ss(t / .4)) if t < D * .45 else ("namaste", "talk", ss((t - D * .45) / .4))
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=arms, mood="happy", shadow=True)
    petals(c, T, 12, 6533); vig(c)
def s_lautana(c, t, D, tk, T):
    """The old purohit, close, facing us, speaks humbly: they are men of study and give the kingdom back."""
    u = ss(t / D); z = 1.62 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "vedi", p_vedi, 20 - 40 * u)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .7 else ("talk", "namaste", ss((t - D * .7) / .4))
    front(c, "purohit", 540, y0, 1.0, T, sit=0, arms=arms, talk=tk.get("PU", 0), mood="n", shadow=True)
    vig(c)
def s_sona(c, t, D, tk, T):
    """Gold pours down in heaps; a poor mendicant holds out his hands and Dashrath gives him his own bracelet."""
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, hy(z, G - 820, 430)); bg(c, "vedi", p_vedi, 30 - 50 * u)
    coins(c, T, 540, G - 60, 24, 1 - .6 * ss((t - D * .45) / .5))
    g = D * .45; m = ss((t - g) / 1.2)
    stand(c, "dashrath", "stand", 260, T, 1.06, 1, G + 70, weapon=False, mood="happy", a1u=30 + 60 * m, a1f=70 + 80 * m, head=-2 + 6 * m)
    walk(c, "yachak", 1320, 820, t, 0, g, .98, -1, G + 70, A=36, mood="sad")
    if t > g:
        kx = (410 + 280 * m, G - 560)
        glow(c, kx[0], kx[1], 90, (255, 240, 190), .45); kangan(c, kx[0], kx[1], T, 1.2)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Dashrath turns to Rishyashring with folded hands and asks what more he must do for a son."""
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 550, hy(z, G + 40 - 850, 420)); bg(c, "vedi", p_vedi, 20 - 40 * u)
    stand(c, "dashrath", "talk", 300, T, 1.04, 1, G + 40, weapon=False, talk=tk.get("DA", 0), mood="sad", a1u=30, a1f=90)
    stand(c, "rishyashring", "stand", 830, T, 1.04, -1, G + 40, weapon=False, mood="n", head=3 + 6 * abs(sin(T * 1.9)), a1u=24, a1f=70)
    vig(c)
def s_vachan(c, t, D, tk, T):
    """Payoff: Rishyashring, close, facing us, blesses: four sons; a warm light opens behind him, petals fall."""
    u = ss(t / D); z = 1.64 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 850, 560)); bg(c, "vedi", p_vedi, -20 * u)
    glow(c, 540, y0 - 560, 360 * ss(t / .8) + 20 * sin(T * 2), (255, 226, 160), .34)
    arms = ("rest", "abhay", ss(t / .4)) if t < D * .5 else ("abhay", "talk", ss((t - D * .5) / .4))
    front(c, "rishyashring", 540, y0, 1.02, T, sit=0, arms=arms, talk=tk.get("RS", 0), mood="happy", shadow=True)
    petals(c, T, 16, 6534); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 15): Vishnu in his blue-gold realm, majestic, raising his hand."""
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 560, hy(z, G - 800, 440)); bg(c, "vaikunth", p_vaikunth, -40 * u)
    g = ss((t - .6) / .6)
    stand(c, "vishnu", "hero", 600, T, 1.1, -1, G, weapon=True, mood="n", head=-4 + 3 * sin(T * 1.2), shadow=False, a2u=40 + 70 * g, a2f=60 + 90 * g)
    petals(c, T, 12, 6535); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+8Hz"), "सोचो, एक राजा ने अपना पूरा राज्य ही दान कर दिया। फिर क्या हुआ?", "Socho, ek raja ne apna *poora rajya* hi daan kar diya. Phir kya hua?", pad=.12),
 L("ghoda", "N", (S, "+10%", "+2Hz"), "साल भर बाद यज्ञ का घोड़ा लौट आया, और ऋष्यशृंग ने यज्ञ आगे बढ़ाया।", "Saal bhar baad yagya ka *ghoda* laut aaya, aur *Rishyashring* ne yagya aage badhaya.", pad=.12),
 L("stambh", "N", (S, "-8%", "+0Hz"), "सोने के अठारह खंभे, और सोने के गरुड़ जैसा यज्ञ-कुंड!", "Sone ke *atharah khambhe*, aur sone ke *garud* jaisa yagya-kund!", pad=.12),
 L("bhoj", "N", (S, "+6%", "+2Hz"), "कोई भूखा नहीं लौटा। सब बोले: कितना स्वादिष्ट भोजन!", "Koi *bhookha* nahi lauta. Sab bole: kitna *swadisht* bhojan!", pad=.12),
 L("rajya", "N", (S, "-6%", "+0Hz"), "यज्ञ पूरा हुआ, तो दशरथ ने दक्षिणा में अपना पूरा राज्य पुरोहितों को दे दिया!", "Yagya poora hua, to Dashrath ne *dakshina* mein apna *poora rajya* purohiton ko de diya!", pad=.15, pre=.4),
 L("lautana", "PU", (M, "-6%", "-14Hz"), "राजन, हम वेदों के साधक हैं, राज्य नहीं चला सकते। इसे लौटाते हैं, थोड़ा सोना दे दीजिए।", "Rajan, hum *vedon* ke saadhak hain, rajya nahi chala sakte. Ise *lautaate* hain, thoda sona de dijiye.", pad=.15),
 L("sona", "N", (S, "+8%", "+2Hz"), "राजा ने करोड़ों स्वर्ण मुद्राएँ दीं, और एक याचक को अपना हीरे का कंगन भी दे दिया!", "Raja ne karodon *swarn mudrayein* di, aur ek yaachak ko apna *heere ka kangan* bhi de diya!", pad=.12),
 L("prashn", "DA", (M, "-4%", "-10Hz"), "ऋषिवर, अब पुत्र पाने के लिए मुझे और क्या करना होगा?", "Rishivar, ab *putra* paane ke liye mujhe aur kya karna hoga?", pad=.15),
 L("vachan", "RS", (M, "-8%", "+8Hz"), "राजन, आपके चार पुत्र होंगे, जो आपका वंश आगे बढ़ाएँगे!", "Rajan, aapke *chaar putra* honge, jo aapka *vansh* aage badhayenge!", pad=.2, pre=.5),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: रावण से डरे देवताओं ने किसे पुकारा?", "Agle bhaag mein: *Ravan* se dare devtaon ne kise *pukaara*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, ghoda=2, stambh=1, bhoj=1, rajya=3, lautana=1, sona=2, prashn=0, vachan=3, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(65)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook":
            au.add(f, s + .3, boom(1.0), .3)
            for k in range(6): au.add(f, s + .3 + k * .25, au.bell(1320 + k * 90, .6), .06)
        if n == "ghoda":
            for k in range(int(D * .55 / .18)): au.add(f, s + k * .18, au.band(au.noise(.05), 150, 900) * np.hanning(int(.05 * SR)), .3)
        if n == "stambh": au.add(f, s + .4, au.bell(523, 2.4), .14); au.add(f, s + D * .5, au.band(au.noise(1.2), 200, 2000) * np.hanning(int(1.2 * SR)), .12)
        if n == "bhoj": au.add(f, s + .5, au.bell(660, 1.4), .1)
        if n == "rajya": au.add(f, s, boom(1.0), .35); au.add(f, s + .5, au.bell(392, 2.6), .18)
        if n == "sona":
            for k in range(10): au.add(f, s + .2 + k * .2, au.bell(1500 + (k % 4) * 120, .4), .06)
            au.add(f, s + D * .45 + .6, au.bell(1760, 1.4), .1)
        if n == "vachan": au.add(f, s, boom(1.0), .3); au.add(f, s + .5, au.bell(784, 2.8), .18)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag065", LINES, SH, ("RAMAYAN  |  BHAAG 65", "DASHRATH KA MAHADAAN"), mus, fx)
