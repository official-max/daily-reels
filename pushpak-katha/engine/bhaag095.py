"""Ramayan bhaag 95 (Baal kaand, sarg 44): Bhagiratha, with Ganga following him, reaches the sea and enters the nether
region where Sagara's sons were burnt to ashes. As the water flows over the ashes, Brahma speaks: the sixty thousand
sons now dwell in heaven and will stay there as long as the waters of the sea remain on earth; Ganga shall be
Bhagiratha's eldest daughter and be known by his name: Ganga, Tripathaga and Bhagirathi. Sagara could not do it,
Amshuman failed, Dilipa prayed in vain: Bhagiratha alone achieved it. Brahma tells him to bathe in the holy stream,
perform the funeral rites of his ancestors and return to his capital, and goes back to his abode. Bhagiratha performs
the rites with the water of Ganga, returns to his capital and rules again; his people are freed from suffering and
grow in wealth. (Vishvamitra ends the story at dusk with its merit: left out.)
Script: scripts/095.md. Bhagirath, Brahma, Sagar, Amshuman from the cast (unchanged). Ram, Lakshman, Vishvamitra in the
teaser. Two citizens are nameless (fa.auto).
    python engine/bhaag095.py preview   -> out/preview_bhaag095.jpg
    python engine/bhaag095.py           -> out/sample_bhaag095.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
import front as frontmod
from front import front, turn
from bhaag001 import throne, seated, p_sabha
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag074 import boat
from bhaag085 import ganga, faded
from bhaag087 import lotus
from bhaag091 import p_paatal
from bhaag092 import heaps
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Bhagirath", "Brahma", "Sagar", "Amshuman", "Ram", "Lakshman", "Vishvamitra"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, col in enumerate(((60, 140, 90), (200, 80, 60))):
    sp = fa.auto("sainik", 9500 + i, CASTF, f"Nagarik {i + 1}"); sp.update(weapon="none", top="uttariya", crown="turban", cloth=list(col))
    rig.CAST[f"praja{i}"] = fa.make(sp)

# ---------------- places
G = GY + 40
def p_tat(c):
    """Where Ganga meets the sea: a wide morning sky, the sea to the horizon, a sandy shore; the river comes from the
    green hills at the left and runs into the sea."""
    r = random.Random(9501); wgrad(c, [(0, (60, 110, 190)), (.4, (160, 200, 236)), (.58, (255, 226, 180)), (1, (250, 240, 220))], -320, H + 320)
    glow(c, 820, 1010, 420, (255, 240, 200), .55); c.drawCircle(820, 1010, 80, fill((255, 248, 226)))
    cloudbank(c, r, 6, 300, 700, (255, 255, 255), .55, .8, 1.3)
    c.drawRect(R(-320, 1060, W + 320, 1330), fill((60, 130, 170)))
    for i in range(16):
        y = 1080 + i * 16; x = r.uniform(-200, 1200); c.drawLine(x, y, x + r.uniform(60, 200), y, line((200, 230, 245), 4, .5))
    c.drawPath(smooth([(-320, 1080), (-100, 960), (120, 1000), (300, 1070), (-320, 1120)]), fill((80, 140, 90)))
    c.drawPath(smooth([(-320, H + 320), (-320, 1330), (300, 1300), (700, 1320), (W + 320, 1290), (W + 320, H + 320)]), fill((236, 214, 170)))
    for i in range(26): x, y = r.uniform(-300, 1380), r.uniform(1380, 2200); c.drawOval(R(x - 30, y - 6, x + 30, y + 6), fill((216, 192, 146)))
def p_snaan(c):
    """The broad river near the sea at sunrise: water from the bottom to the far bank, low hills, a golden sky."""
    r = random.Random(9502); wgrad(c, [(0, (90, 90, 170)), (.35, (240, 160, 140)), (.55, (255, 220, 160)), (1, (90, 150, 180))], -320, H + 320)
    glow(c, 540, 980, 520, (255, 236, 190), .6); c.drawCircle(540, 1000, 90, fill((255, 246, 220)))
    pts = [(-320, 1120)]; x = -320
    while x < W + 320: pts += [(x + 150, 1010 - r.uniform(10, 70)), (x + 300, 1040)]; x += 300
    pts += [(W + 320, 1120)]; c.drawPath(smooth(pts), fill((90, 120, 110)))
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((70, 140, 180)))
    for i in range(30):
        y = 1080 + i * 30; x = r.uniform(-200, 1200); c.drawLine(x, y, x + r.uniform(80, 260), y, line((220, 240, 250), 4, .45))
    c.drawPath(smooth([(540 - 60, 1070), (540 + 60, 1070), (540 + 160, 1500), (540 - 160, 1500)]), fill((255, 230, 170), .3))
def p_smriti(c):
    """A soft golden mist of memory (the kings of the past)."""
    r = random.Random(9503); wgrad(c, [(0, (90, 60, 100)), (.5, (200, 150, 120)), (1, (120, 90, 90))], -320, H + 320)
    cloudbank(c, r, 10, 1300, 1600, (240, 210, 190), .5, 1.0, 1.8)
    cloudbank(c, r, 8, 200, 600, (230, 200, 190), .35, .8, 1.4)
def p_paar(c):
    """Dusk over the Ganga: an orange sky, the river wide, a far city of white towers on the north bank."""
    r = random.Random(9504); wgrad(c, [(0, (70, 50, 110)), (.4, (230, 120, 90)), (.58, (255, 190, 120)), (1, (110, 110, 150))], -320, H + 320)
    glow(c, 260, 1000, 360, (255, 200, 140), .5)
    for i in range(11):
        x = 380 + i * 80; h = r.uniform(140, 300); c.drawRect(R(x, 1080 - h, x + 60, 1080), fill((240, 226, 210)))
        c.drawPath(poly([(x - 6, 1080 - h), (x + 30, 1080 - h - 60), (x + 66, 1080 - h)]), fill((230, 170, 80)))
    c.drawRect(R(-320, 1070, W + 320, 1100), fill((90, 110, 90)))
    c.drawRect(R(-320, 1100, W + 320, H + 320), fill((110, 120, 160)))
    for i in range(30):
        y = 1110 + i * 28; x = r.uniform(-200, 1200); c.drawLine(x, y, x + r.uniform(80, 240), y, line((250, 200, 160), 4, .4))

# ---------------- things
def head_y(y0, s): return y0 - 600 * s        # centre of a standing front-view head (front(), sit=0)
def top_y(y0, s): return y0 - 700 * s
def ripples(c, x, y, T, n=3, w=260, a=1.):
    """Rings on the water around a person standing in it."""
    for i in range(n):
        q = (T * .6 + i / n) % 1; rw = w * (.5 + q)
        c.drawOval(R(x - rw, y - rw * .16, x + rw, y + rw * .16), line((235, 248, 255), 6, .7 * a * (1 - q)))
def rising(c, T, xs, y0, a, seed=951, n=14):
    """Small golden lights rising from the ash heaps (the sons going to heaven)."""
    if a <= 0: return
    r = random.Random(seed)
    for i in range(n):
        x = r.choice(xs) + r.uniform(-120, 120); ph = r.uniform(0, 1); yy = y0 - 60 - ((T * .25 + ph) % 1) * 1100
        c.drawCircle(x, yy, 12, fill((255, 236, 170), .9 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: King Bhagirath, big and facing us on the shore where Ganga runs into the sea; the river shines behind him;
    he joins his palms to her."""
    look.sun(.3, .1, .3); u = ss(t / D); z = 1.32 + .1 * u; y0 = G + 60; s = 1.04
    cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "tat", p_tat, -30 * u, 0)
    ganga(c, T, [(-200, 980), (60, 1100), (300, 1220), (640, 1290)], 60, 170, 1.)
    front(c, "bhagirath", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .7)), mood="happy", shadow=True)
    vig(c)
def s_paatal(c, t, D, tk, T):
    """Deep under the earth: Ganga flows in over the grey ash heaps of Sagara's sons; Bhagirath walks in behind her."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.1 + .08 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 760, 600)); bg(c, "paatal", p_paatal, -20 * u, 0)
    a = ss(t / (D * .5))
    ganga(c, T, [(1300, 900), (1100, 1250), (900, 1430), (1100 - 1000 * a, y0 + 30)], 60, 180, 1.)
    heaps(c, y0 + 10, (500, 800), .9)
    walk(c, "bhagirath", -160, 250, t, .2, D * .75, 1.02, 1, y0 + 70, mood="n", weapon=False)
    look.light(c, 900, y0 - 100, (200, 230, 255), 420, .5); vig(c)
def s_brahma(c, t, D, tk, T):
    """Golden light in the dark cavern: Brahma comes down on his lotus over the ash heaps; Bhagirath, startled, joins
    his palms and bows."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.12 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 860, 520)); bg(c, "paatal", p_paatal, -10 * u, 0)
    ganga(c, T, [(1300, 900), (1100, 1250), (900, 1430), (100, y0 + 30)], 60, 180, 1.)
    heaps(c, y0 + 10, (500, 800), .9)
    a = ss(t / 1.2); dy = 260 * (1 - a)
    look.light(c, 760, y0 - 560 - dy, (255, 220, 150), 560, .8 * a)
    faded(c, a, lambda: (lotus(c, 760, y0 - 270 - dy, 210),
                         front(c, "brahma", 760, y0 - 310 - dy, .86, T, sit=0, arms=("rest", "abhay", ss((t - .8) / .5)), mood="happy", shadow=False)))
    w = ss((t - .5) / .6)
    stand(c, "bhagirath", "namaste" if w > .5 else "stand", 250, T, 1.02, 1, y0 + 70, weapon=False, mood="shock" if w < .5 else "happy", head=-10 * w, lean=8 * w)
    vig(c)
def s_swarg(c, t, D, tk, T):
    """Close on Brahma, speaking; behind him the golden lights rise from the ashes to heaven."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.55 + .1 * u; y0 = G + 40; s = .98
    cam(c, z, 540, hy(z, top_y(y0, s) - 60, 620)); bg(c, "paatal", p_paatal, 20 * u, 0)
    look.light(c, 540, y0 - 250, (255, 220, 150), 620, .3)
    rising(c, T, (260, 820), y0 + 200, ss(t / 1.), 952, 18)
    front(c, "brahma", 540, y0, s, T, sit=0, arms=("rest", ("abhay", "talk", ss((t - 1.5) / .5)), 1), talk=tk.get("BR", 0), mood="happy", shadow=False)
    vig(c)
def s_peedhi(c, t, D, tk, T):
    """Memory: King Sagara and Amshuman stand in a golden mist, sad, their hands empty; then close on Bhagirath, humble,
    bowing his head with joined palms while Brahma praises him."""
    cut = D * .5
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.12 + .08 * u; y0 = G + 60
        cam(c, z, 540, hy(z, y0 - 700, 600)); bg(c, "smriti", p_smriti, 20 * u, 0)
        a = ss(t / .5)
        faded(c, a * .9, lambda: front(c, "sagar", 300, y0, .94, T, sit=0, arms=("rest", "namaste", 1), mood="sad", shadow=False))
        faded(c, ss((t - .5) / .5) * .9, lambda: front(c, "amshuman", 780, y0 + 10, .92, T + 1, sit=0, arms=("rest", "namaste", 1), mood="sad", shadow=False))
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.6 + .08 * u; y0 = G + 40; s = 1.0
    look.mood("raat"); look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "paatal", p_paatal, -20 * u, 0)
    look.light(c, 760, y0 - 700, (255, 220, 150), 500, .5)
    front(c, "bhagirath", 540, y0 + 6 * ss(q / .8), s, T, sit=0, arms=("rest", "namaste", 1), mood="happy" if q > .6 else "sad", shadow=False)
    vig(c)
def s_naam(c, t, D, tk, T):
    """Payoff: Brahma, closer, gives Ganga her name; then Bhagirath on the shore, the river shining behind him, joyful."""
    cut = D * .55
    if t < cut:
        look.mood("raat"); look.sun(a=0); u = ss(t / cut); z = 1.7 + .12 * u; y0 = G + 40; s = .98
        cam(c, z, 540, hy(z, top_y(y0, s) - 60, 640)); bg(c, "paatal", p_paatal, 10 * u, 0)
        look.light(c, 540, y0 - 250, (255, 220, 150), 620, .35)
        front(c, "brahma", 540, y0, s, T, sit=0, arms=("rest", "abhay", 1), talk=tk.get("BR", 0), mood="happy", shadow=False)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.45 + .1 * u; y0 = G + 60; s = 1.04
    look.sun(.3, .1, .3); cam(c, z, 540, hy(z, top_y(y0, s), 600)); bg(c, "tat", p_tat, 30 * u, 0)
    g = ss(q / .8)
    ganga(c, T, [(-200, 980), (60, 1100), (300, 1220), (640, 1290)], 60, 170, 1.)
    look.light(c, 300, 1200, (220, 240, 255), 380, .5 * g)
    front(c, "bhagirath", 540, y0, s, T, sit=0, arms=("namaste", "abhay", ss((q - .4) / .5)), mood="happy", shadow=True)
    vig(c)
def s_tarpan(c, t, D, tk, T):
    """At sunrise Bhagirath stands in the river, waist deep; he dips under the water and comes up again (snaan), then
    joins his palms for his ancestors (tarpan); rings spread on the water around him."""
    look.sun(a=0); u = ss(t / D); z = 1.3 + .06 * u; y0 = G + 260; s = 1.0
    cam(c, z, 540, hy(z, top_y(y0, s), 620)); bg(c, "snaan", p_snaan, -20 * u, 0)
    dip = sin(pi * ss((t - .4) / 1.4)) if t < 2.0 else 0
    yy = y0 + 330 * dip; wl = y0 - 330
    front(c, "bhagirath", 540, yy, s, T, sit=0, arms="namaste" if t > 2.2 else "rest", mood="happy", shadow=False)
    c.drawRect(R(-300, wl, 1400, y0 + 600), fill((70, 140, 180)))
    for i in range(6): c.drawLine(200 + i * 110, wl + 30 + i * 22, 300 + i * 110, wl + 30 + i * 22, line((220, 240, 250), 4, .5))
    ripples(c, 540, wl + 10, T, 3, 260, 1.)
    if 1.0 < t < 2.4:
        k = 1 - abs(t - 1.7) / .7; r = random.Random(int(T * 10))
        for i in range(12): c.drawCircle(540 + r.uniform(-180, 180), wl - r.uniform(0, 160) * k, 10, fill((240, 250, 255), .8 * k))
    vig(c)
def s_ayodhya(c, t, D, tk, T):
    """Ayodhya court: Bhagirath back on his throne, facing us, blessing; two happy citizens join their palms to him."""
    u = ss(t / D); z = 1.18 + .1 * u; cam(c, z, 540, 1040 + 30 * u); bg(c, "sabha", p_sabha, 20 * u, 0)
    for x in (300, 780): look.diya(c, x, 1210, 1.2, T, x)
    seated(c, "bhagirath", T, x=540, s=.94, arms=("knees", "abhay", ss((t - .4) / .5)), mood="happy")
    stand(c, "praja0", "namaste", 200, T, 1.0, 1, 1560, weapon=False, mood="happy", head=-6 + 5 * sin(T * 1.8))
    stand(c, "praja1", "namaste", 880, T + .7, .98, -1, 1570, weapon=False, mood="happy", head=-6 + 5 * sin(T * 1.6 + 1))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 45): at dusk Ram, Lakshman and Vishvamitra cross the Ganga in a boat towards a city of white towers."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.1; y0 = G + 40
    bob = 8 * sin(T * 2); bx = 500 + 120 * u
    cam(c, z, bx, hy(z, y0 - 860, 640)); bg(c, "paar", p_paar, -50 * u, 0)
    for x, who, s in ((bx - 300, "lakshman", .94), (bx, "ram", .98), (bx + 300, "vishvamitra", 1.0)):
        stand(c, who, "stand", x, T, s, 1, y0 + bob, weapon=True, mood="happy" if who != "lakshman" else "n", head=3 * sin(T * 1.3 + x))
    boat(c, bx, y0 - 60 + bob, T)
    c.drawRect(R(-300, y0 - 20 + bob, 1400, y0 + 400), fill((110, 120, 160), .8))
    vig(c)

N = (S, "+2%", "+0Hz"); BRV = (M, "-8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+2%", "+6Hz"), "क्या आप जानते हैं, गंगा का नाम भागीरथी कैसे पड़ा?", "Kya aap jaante hain, *Ganga* ka naam *Bhagirathi* kaise pada?", pad=.1),
 L("paatal", "N", (S, "+10%", "+2Hz"), "गंगा के साथ भगीरथ समुद्र से पाताल पहुँचे, जहाँ पूर्वजों की राख पड़ी थी।", "Ganga ke saath *Bhagirath* samudra se *paatal* pahunche, jahan purvajon ki raakh padi thi.", pad=.1),
 L("brahma", "N", (S, "-4%", "+0Hz"), "जल राख पर बहा, और वहाँ स्वयं ब्रह्मा प्रकट हुए!", "Jal raakh par baha, aur wahan swayam *Brahma* prakat hue!", pad=.1, pre=.3),
 L("swarg", "BR", BRV, "राजन, सगर के साठ हज़ार पुत्र अब स्वर्ग में हैं। जब तक समुद्र में जल है, वे वहीं रहेंगे!", "Rajan, Sagar ke saath hazaar putra ab *swarg* mein hain. Jab tak *samudra* mein jal hai, ve wahin rahenge!", pad=.12),
 L("peedhi", "BR", (M, "-4%", "-12Hz"), "जो सगर, अंशुमान और तुम्हारे पिता दिलीप न कर सके, वह तुमने अकेले कर दिखाया!", "Jo Sagar, *Anshuman* aur tumhare pita *Dilip* na kar sake, woh tumne akele kar dikhaya!", pad=.12),
 L("naam", "BR", (M, "-10%", "-14Hz"), "आज से गंगा तुम्हारी बड़ी बेटी होगी, और संसार उसे भागीरथी कहेगा!", "Aaj se Ganga tumhari *badi beti* hogi, aur sansaar use *Bhagirathi* kahega!", pad=.15, pre=.4),
 L("tarpan", "N", (S, "-6%", "+0Hz"), "ब्रह्मा की आज्ञा से भगीरथ ने गंगा में स्नान किया, और गंगाजल से पूर्वजों का तर्पण किया।", "Brahma ki aagya se Bhagirath ne Ganga mein *snaan* kiya, aur Gangajal se purvajon ka *tarpan* kiya.", pad=.1),
 L("ayodhya", "N", (S, "+4%", "+2Hz"), "फिर वे अपनी राजधानी लौटे, और प्रजा के सारे दुख दूर हो गए।", "Phir ve apni *rajdhani* laute, aur praja ke saare *dukh* door ho gaye.", pad=.2),
 L("agle", "N", (S, "+6%", "+4Hz"), "अगले भाग में: गंगा पार एक नगरी... और समुद्र मंथन की कथा!", "Agle bhaag mein: Ganga paar ek nagri... aur *samudra manthan* ki katha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, paatal=1, brahma=2, swarg=1, peedhi=1, naam=2, tarpan=0, ayodhya=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(95)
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
    flow = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 200, 1800) * np.minimum(1, np.arange(int(d * SR)) / SR / .4), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n in ("hook", "paatal"): flow(s, D, .1)
        if n == "hook": au.add(f, s + .05, boom(1.0), .18)
        if n == "brahma": au.add(f, s + .3, au.bell(392, 3.0), .14); au.add(f, s + .3, boom(.8), .12)
        if n == "swarg": au.add(f, s + .4, au.bell(523, 3.0), .1)
        if n == "naam": au.add(f, s + .2, boom(1.0), .2); au.add(f, s + D * .55, au.bell(659, 3.0), .14)
        if n == "tarpan": flow(s, D, .08); au.add(f, s + 1.0, au.band(au.noise(.6), 300, 3000) * np.hanning(int(.6 * SR)), .2)
        if n == "ayodhya": au.add(f, s + .3, au.bell(440, 3.0), .12)
        if n == "agle": au.add(f, s + .2, au.bell(440, 3.0), .12)
if __name__ == "__main__": run("bhaag095", LINES, SH, ("RAMAYAN  |  BHAAG 95", "BHAGIRATHI NAAM"), mus, fx)
