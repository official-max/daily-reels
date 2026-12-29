"""Ramayan bhaag 90 (Baal kaand, sarg 39): Ram asks how his ancestor Sagara performed the sacrifice. Vishvamitra: in
the land between the Himalayas and the Vindhyas Sagara performed it. The great archer Amshuman guarded the sacrificial
horse. A rakshasa in disguise stole it; the priests cried to the king: "someone is carrying off the horse, kill the
thief and restore it." Sagara (initiated, he could not leave) ordered his sixty thousand sons to scour the sea-girt
earth and dig it up till the horse was found. They dug with nails sharp as diamonds, with ploughs and spades; the earth
shook; many snakes, demons and titans were slain. The devas, gandharvas, asuras and nagas went in distress to Brahma:
"the sons of Sagara dig up the whole earth; whoever opposes them is slain as a thief."
Family-safe: nobody is shown being harmed. Script: scripts/090.md. Sagar, Amshuman, Brahma from the cast (unchanged);
priests, the disguised rakshas, the princes, the deva and the asura are nameless (defined here).
    python engine/bhaag090.py preview   -> out/preview_bhaag090.jpg
    python engine/bhaag090.py           -> out/sample_bhaag090.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag085 import faded
from bhaag059 import ashva
from bhaag057 import kund
from bhaag087 import p_brahmalok, lotus
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Sagar", "Amshuman", "Brahma"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, k in enumerate([(240, 200, 60), (240, 236, 220)]):
    sp = fa.auto("rishi", 900 + i, CASTF, f"Purohit {i + 1}"); sp["cloth"] = list(k); rig.CAST[f"puro{i}"] = fa.make(sp)
VESH = dict(name="Veshdhari", kind="human", age="adult", build="normal", skin=[150, 120, 110], hair="short", hair_rgb=[30, 26, 30], beard="stubble",
            crown="turban", tilak="none", eyes="calm", top="uttariya", lower="dhoti", cloth=[96, 92, 100], edge=[140, 136, 140], jewel=[120, 110, 100],
            weapon="none", pose="stand", size=1.0)
rig.CAST["vesh"] = fa.make(VESH)
sp = fa.auto("rakshas", 901, CASTF, "Chor rakshas"); sp["weapon"] = "none"; rig.CAST["chor"] = fa.make(sp)
YC = [(220, 60, 50), (60, 110, 190), (240, 170, 40), (80, 150, 90), (170, 60, 150), (40, 150, 160)]
YS = [(236, 196, 156), (210, 160, 120), (190, 136, 96), (226, 180, 140)]
for i in range(6):
    rig.CAST[f"yuva{i}"] = fa.make(dict(name=f"Rajkumar {i + 1}", kind="human", age="young", build="strong" if i % 2 else "normal", skin=list(YS[i % 4]),
                                        hair="crown" if i % 3 else "long", hair_rgb=[30, 22, 22], beard="none", crown="low", tilak="u", eyes="fierce",
                                        top="uttariya", lower="dhoti", cloth=list(YC[i]), edge=[250, 210, 80], jewel=[250, 240, 220], weapon="danda", pose="stand", size=1.0))
rig.CAST["deva"] = fa.make(dict(name="Devta", kind="human", age="young", build="normal", skin=[240, 200, 160], hair="crown", hair_rgb=[40, 30, 30], beard="none",
                                crown="tall", tilak="u", eyes="calm", top="uttariya", lower="dhoti", cloth=[250, 230, 120], edge=[250, 250, 250], jewel=[120, 200, 240],
                                weapon="none", pose="namaste", size=1.0))
sp = fa.auto("rakshas", 902, CASTF, "Asur"); sp["weapon"] = "none"; rig.CAST["asur"] = fa.make(sp)

# ---------------- places, painted once
G = GY + 40
def p_bhoomi(c):
    """The sacrificial land between the Himalayas (snowy, left) and the Vindhyas (green-brown ridges, right) in the
    morning: an open plain, a mandap with saffron flags, a deer-skin seat by the altar."""
    r = random.Random(9001); wgrad(c, [(0, (110, 160, 220)), (.42, (230, 226, 210)), (.6, (250, 226, 170)), (1, (200, 160, 100))], -320, H + 320)
    glow(c, 760, 640, 360, (255, 246, 210), .6)
    c.save(); c.clipRect(R(-400, -400, 520, H)); mountains(c, r, 1000, 460, (140, 150, 190), (255, 255, 255), 5); c.restore()
    c.save(); c.clipRect(R(520, -400, W + 400, H)); mountains(c, r, 1020, 260, (120, 120, 80), (150, 140, 90), 5); c.restore()
    mountains(c, r, 1120, 120, (150, 140, 100), (170, 160, 110), 9)
    for x in (60, 1020): c.drawRect(R(x - 16, 820, x + 16, 1260), fill((180, 50, 50))); c.drawLine(x, 820, x, 600, line((120, 80, 40), 7)); c.drawPath(poly([(x, 600), (x + (100 if x < 500 else -100), 630), (x, 660)]), fill((255, 130, 30)))
    shape(c, poly([(-40, 840), (540, 700), (1120, 840)]), (240, 180, 60), 6); c.drawRect(R(-40, 830, 1120, 860), fill((200, 140, 50)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((214, 176, 124)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); c.drawOval(R(x - 30, y - 6, x + 30, y + 6), fill((190, 150, 100)))
def p_khet(c):
    """The digging ground: a wide brown plain under a dusty sky, the earth torn open in long furrows and cracks."""
    r = random.Random(9002); wgrad(c, [(0, (150, 120, 100)), (.45, (230, 190, 140)), (.6, (210, 160, 110)), (1, (120, 80, 50))], -320, H + 320)
    mountains(c, r, 1080, 200, (140, 110, 90), (170, 140, 110), 8)
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((150, 100, 60)))
    for i in range(14):
        y = 1180 + i * 70; c.drawPath(smooth([(-320, y), (300, y + r.uniform(-20, 20)), (800, y + r.uniform(-20, 20)), (1400, y)], False), line((110, 70, 40), 6 + i, .7))
    for i in range(12):
        x = r.uniform(-200, 1300); y = r.uniform(1300, 2100); pts = [(x, y)]
        for k in range(4): x += r.uniform(-60, 60); y += r.uniform(30, 70); pts.append((x, y))
        c.drawPath(smooth(pts, False), line((60, 34, 20), 6))
def p_sung(c):
    """Deep under the earth: a dark rock tunnel, layers of stone, a far opening of soft light."""
    r = random.Random(9003); vgrad(c, [(0, (30, 22, 26)), (.5, (70, 50, 46)), (1, (40, 28, 26))], -320, H + 320)
    glow(c, 640, 1100, 420, (255, 220, 160), .5)
    for i in range(10):
        y = 200 + i * 190; c.drawPath(smooth([(-320, y), (300, y + r.uniform(-50, 50)), (800, y + r.uniform(-50, 50)), (1400, y)], False), line((90, 66, 56), 18, .5))
    shape(c, smooth([(-320, -320), (-320, H + 320), (250, H + 320), (340, 1400), (300, 900), (360, 500), (200, -320)]), (24, 18, 20), 0)
    shape(c, smooth([(W + 320, -320), (W + 320, H + 320), (900, H + 320), (840, 1400), (880, 900), (820, 500), (940, -320)]), (24, 18, 20), 0)
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((60, 44, 38)))

# ---------------- things
def aasan(c, x, y, k=1.):
    """A low wooden seat with a deer skin (the yajman's seat)."""
    shape(c, poly([(x - 170 * k, y), (x - 160 * k, y - 50 * k), (x + 160 * k, y - 50 * k), (x + 170 * k, y)]), (150, 90, 50), 4)
    c.drawOval(R(x - 150 * k, y - 76 * k, x + 150 * k, y - 34 * k), fill((200, 150, 90))); c.drawOval(R(x - 120 * k, y - 70 * k, x + 120 * k, y - 42 * k), fill((230, 190, 130)))
def dust(c, x, y, T, k=1., a=1., seed=1):
    """Puffs of earth thrown up by digging."""
    r = random.Random(seed)
    for i in range(8):
        q = (T * 1.4 + r.random()) % 1; px = x + r.uniform(-1, 1) * 120 * k * (.4 + q); py = y - 160 * k * q
        c.drawCircle(px, py, (30 + 50 * q) * k, fill((190, 150, 110), a * .55 * (1 - q), 10))
def stones(c, T, x0, x1, y0, y1, n, seed):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(x0, x1); q = (T * r.uniform(.5, .9) + r.random()) % 1; y = y0 + (y1 - y0) * q * q; s = r.uniform(8, 20)
        c.drawOval(R(x - s, y - s * .8, x + s, y + s * .8), fill((110, 90, 80), .9 * (1 - q * .3)))
def shake(c, t, a):
    c.translate(a * 10 * sin(t * 37), a * 7 * sin(t * 29 + 1))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Brahma, big, facing us on his lotus in Brahmalok, troubled; the ground quakes (camera trembles) and dust
    and stones rise from below."""
    look.sun(a=0); u = ss(t / D); z = 1.2 + .08 * u; y0 = G + 60; shake(c, t, .5 + .5 * abs(sin(t * 2)))
    cam(c, z, 540, hy(z, y0 - 860, 610)); bg(c, "brahmalok", p_brahmalok, 20 * u, 0)
    glow(c, 540, y0 - 450, 400 + 20 * sin(T * 3), (255, 230, 200), .4)
    lotus(c, 540, y0 + 20, 300)
    front(c, "brahma", 540, y0 - 30, 1.2, T, sit=1, arms=("knees", "abhay", ss((t - .6) / .5)), mood="sad", shadow=False)
    dust(c, 300, y0 + 260, T, 1.2, .8, 1); dust(c, 820, y0 + 280, T + .4, 1.2, .8, 2)
    flash(c, t, .05, .3, (255, 230, 200)); vig(c)
def s_yagya(c, t, D, tk, T):
    """The sacrificial land between the Himalayas and the Vindhyas: King Sagar sits on his deer-skin seat facing us,
    the havan fire burns in front-left, two priests offer into it."""
    u = ss(t / D); z = 1.0 + .14 * u; y0 = 1380; cam(c, z, 540 + 20 * u, hy(z, y0 - 680, 520)); bg(c, "bhoomi", p_bhoomi, -20 * u, 0)
    aasan(c, 600, y0 + 10)
    front(c, "sagar", 600, y0 - 40, .96, T, sit=1, arms=("knees", "abhay", ss((t - 1.) / .5)), mood="n", shadow=False)
    stand(c, "puro0", "namaste", 110, T, .9, 1, y0 + 120, weapon=False, mood="n", head=5 * sin(T * 1.2))
    stand(c, "puro1", "namaste", 980, T + .6, .88, -1, y0 + 120, weapon=False, mood="n", head=5 * sin(T * 1.4))
    fl = .5 * abs(sin(T * 1.7)); kund(c, 330, y0 + 180, T, .9, fl); look.light(c, 330, y0 + 20, (255, 160, 70), 320)
    look.particles(c, "ember", T, 10, (220, 900, 440, 1500), 901, .7); vig(c)
def s_raksha(c, t, D, tk, T):
    """The white sacrificial horse walks across the plain; beside it the archer Amshuman, bow in hand, guards it."""
    u = ss(t / D); z = 1.12 + .06 * u; y0 = 1460; x = 300 + 120 * (t / D)
    cam(c, z, 480 + 100 * (t / D), hy(z, y0 - 760, 600)); bg(c, "bhoomi", p_bhoomi, -60 * (t / D), 0)
    ashva(c, x + 310, y0 - 40, 1.05, T * .55, 1, True)
    walk(c, "amshuman", x - 220, x - 60, t, 0., D, 1.05, 1, y0 + 30, n="stand", mood="n", weapon=True)
    vig(c)
def s_chori(c, t, D, tk, T):
    """A man in a plain grey shawl takes the horse's rein; a flash - he is a rakshas - and he runs off with the horse;
    dust trails behind."""
    cut = D * .4; u = ss(t / D); z = 1.12; y0 = 1460
    cam(c, z, 560 + 60 * u, hy(z, y0 - 760, 600)); bg(c, "bhoomi", p_bhoomi, -40 * u, 0)
    if t < cut:
        ashva(c, 700, y0 - 10, 1.25, 0, 1, False)
        walk(c, "vesh", 200, 470, t, 0., cut * .8, 1.0, 1, y0 + 30, n="stand", mood="n", head=-6)
    else:
        q = t - cut; g = ss(q / (D - cut - .2))
        hx = 700 + 280 * g
        ashva(c, hx, y0 - 10, 1.25, T * 1.4, 1, True)
        glow(c, 470 + 300 * g, y0 - 400, 300, (120, 60, 140), .35 * (1 - .5 * g))
        walk(c, "chor", 470, 770, q, .1, D - cut - .2, 1.05, 1, y0 + 30, n="stand", mood="angry", A=70.)
        dust(c, 380 + 300 * g, y0 + 30, T, 1.1, .7, 3)
        flash(c, q, .03, .6, (230, 200, 255))
    vig(c)
def s_pukar(c, t, D, tk, T):
    """The two priests run up to the king, crying out and pointing where the horse went."""
    u = ss(t / D); z = 1.2 + .06 * u; y0 = 1460; cam(c, z, 540, hy(z, y0 - 760, 600)); bg(c, "bhoomi", p_bhoomi, 30 * u, 0)
    walk(c, "puro1", 1200, 800, t, 0., 1.2, 1.02, -1, y0 + 20, n="point", mood="shock", talk=tk.get("PU", 0))
    walk(c, "puro0", 1350, 1060, t, .15, 1.3, .98, -1, y0 + 30, n="stand", mood="shock")
    stand(c, "amshuman", "stand", 260, T, 1.05, 1, y0 + 30, weapon=True, mood="shock", head=4 * sin(T * 2) + 6 * ss((t - .8) / .4))
    vig(c)
def s_aadesh(c, t, D, tk, T):
    """Close on Sagar on his seat, speaking his command; cut: the princes in rows bow, staffs in hand, ready to go."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.4 + .08 * u; y0 = 1420; cam(c, z, 600, hy(z, y0 - 790, 640)); bg(c, "bhoomi", p_bhoomi, 20, 20)
        look.sun(a=0); aasan(c, 600, y0 + 10)
        front(c, "sagar", 600, y0 - 40, .96, T, sit=1, arms=("knees", "talk", ss(t / .4)), talk=tk.get("SA", 0), mood="angry", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.06 - .06 * u; y0 = 1440; cam(c, z, 540, hy(z, y0 - 760, 560)); bg(c, "bhoomi", p_bhoomi, -20 * u, 0)
        k = 0
        for xs, y, s in (((150, 380, 700, 930), y0 - 140, .7), ((40, 290, 540, 790, 1040), y0 + 40, .9)):
            for x in xs:
                b = ss((q - .2 - k * .07) / .4)
                stand(c, f"yuva{k % 6}", "namaste" if b > .5 else "stand", x, T + k * .37, s, 1 if x < 540 else -1, y, weapon=True, mood="angry" if k % 2 else "n", lean=6 * b, head=10 * b); k += 1
        flash(c, q, .02, .25, (255, 250, 230))
    vig(c)
def s_khudai(c, t, D, tk, T):
    """The princes dig: they strike the ground with their staffs again and again, dust bursts up, cracks open, the
    camera shakes with the earth."""
    u = ss(t / D); z = 1.12 + .08 * u; y0 = 1480; shake(c, t, .6 + .4 * abs(sin(t * 3)))
    cam(c, z, 540, hy(z, y0 - 760, 600)); bg(c, "khet", p_khet, 20 * u, 0)
    for i, (x, s, ph, y) in enumerate(((150, .86, 0., y0 - 90), (900, .86, .5, y0 - 90), (380, 1.05, .25, y0 + 20), (720, 1.05, .75, y0 + 20))):
        w = (T * 1.3 + ph) % 1; w = ss(w / .35) if w < .5 else 1 - ss((w - .5) / .5)
        a, b = POSE["wind"], POSE["crouch"]; v = {k2: a[k2] + (b[k2] - a[k2]) * w for k2 in a if isinstance(a[k2], (int, float)) and k2 in b and k2 != "x"}
        stand(c, f"yuva{i}", "stand", x, T + i, s, 1 if x < 540 else -1, y, weapon=True, mood="angry", **v)
        dust(c, x + (90 if x < 540 else -90) * s, y + 10, T + ph, s, .9, 10 + i)
    look.particles(c, "dust", T, 20, (-100, 600, 1180, 1500), 902, .8); vig(c)
def s_paatal(c, t, D, tk, T):
    """Deep under the earth: a dark rocky shaft, stones and earth falling, the shaft trembling (nobody shown hurt)."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.0 + .2 * u; shake(c, t, .5)
    cam(c, z, 540, 1000 + 80 * u); bg(c, "sung", p_sung, 0, -40 * u)
    stones(c, T, 300, 840, 0, 1500, 26, 903)
    dust(c, 540, 1460, T, 1.6, .7, 20)
    look.particles(c, "dust", T, 30, (300, 0, 840, 1500), 904, .8); vig(c)
def s_brahma(c, t, D, tk, T):
    """Payoff: in Brahmalok a deva and an asura bow before Brahma on his lotus; cut: close on the deva pleading, Brahma
    listening behind."""
    look.sun(a=0); cut = D * .38; y0 = G + 40
    if t < cut:
        u = ss(t / cut); z = 1.0 + .06 * u; cam(c, z, 560, hy(z, y0 - 760, 560)); bg(c, "brahmalok", p_brahmalok, 10 * u, 0)
        lotus(c, 760, y0 - 10, 240)
        front(c, "brahma", 760, y0 - 50, .9, T, sit=1, arms="knees", mood="sad", shadow=False)
        b = ss((t - .3) / .6)
        stand(c, "deva", "namaste", 300, T, .98, 1, y0 + 120, weapon=False, mood="shock", lean=8 * b, head=10 * b)
        stand(c, "asur", "namaste", 90, T + .5, .96, 1, y0 + 150, weapon=False, mood="shock", lean=10 * b, head=12 * b)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.36 + .08 * u; cam(c, z, 600, hy(z, y0 - 760, 620)); bg(c, "brahmalok", p_brahmalok, -20 * u, 20)
        glow(c, 790, y0 - 500, 300, (255, 240, 210), .35)
        front(c, "brahma", 790, y0 - 40, .95, T, sit=1, arms=("knees", "abhay", ss((q - 2.) / .5)), mood="n", shadow=False)
        stand(c, "deva", "talk", 350, T, 1.08, 1, y0 + 120, weapon=False, mood="shock", talk=tk.get("DE", 0))
        flash(c, q, .02, .25, (255, 250, 240))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 40): deep in the earth a tunnel opens into soft light; far away the white horse walks calmly."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .25 * u; cam(c, z, 600, 1100 - 40 * u); bg(c, "sung", p_sung, 0, 0)
    glow(c, 640, 1150, 260 + 40 * sin(T * 2), (255, 236, 190), .5)
    ashva(c, 560 + 80 * u, 1440, .9, T * .5, 1, True)
    look.particles(c, "dust", T, 24, (300, 600, 900, 1500), 905, .8); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "देवता, असुर, नाग, सब एक साथ घबरा उठे! आख़िर ऐसा क्या हुआ?", "Devta, *asur*, naag, sab ek saath *ghabra* uthe! Aakhir aisa kya hua?", pad=.1),
 L("yagya", "VM", (M, "-2%", "-18Hz"), "राम, तुम्हारे पूर्वज राजा सगर ने हिमालय और विंध्य के बीच यज्ञ किया।", "Ram, tumhare purvaj Raja *Sagar* ne Himalaya aur Vindhya ke beech *yagya* kiya.", pad=.1),
 L("raksha", "N", (S, "+0%", "+0Hz"), "यज्ञ के घोड़े की रक्षा कर रहे थे महान धनुर्धर अंशुमान।", "Yagya ke *ghode* ki raksha kar rahe the mahaan dhanurdhar *Amshuman*.", pad=.1),
 L("chori", "N", (S, "+12%", "-2Hz"), "तभी वेश बदलकर आया एक राक्षस, और घोड़ा ले भागा!", "Tabhi *vesh badalkar* aaya ek *rakshas*, aur ghoda le bhaga!", pad=.15, pre=.4),
 L("pukar", "PU", (M, "+12%", "-14Hz"), "देखो, कोई घोड़ा ले जा रहा है! चोर को मारो, घोड़ा लौटाओ!", "Dekho, koi ghoda le ja raha hai! *Chor* ko maaro, ghoda lautao!", pad=.12),
 L("aadesh", "SA", (M, "-2%", "-10Hz"), "पुत्रो, सागर से घिरी पूरी धरती छान मारो, खोद डालो, पर घोड़ा ढूँढ लाओ!", "Putro, saagar se ghiri poori *dharti* chhaan maaro, *khod daalo*, par ghoda dhoondh lao!", pad=.15),
 L("khudai", "N", (S, "+10%", "+2Hz"), "साठ हज़ार राजकुमारों ने हीरे जैसे नाख़ूनों और हलों से धरती खोद डाली। धरती काँप उठी!", "Saath hazaar rajkumaron ne *heere* jaise naakhoonon aur halon se dharti khod daali. Dharti *kaanp* uthi!", pad=.12),
 L("paatal", "N", (S, "-8%", "-4Hz"), "धरती के भीतर रहने वाले कई नाग और असुर भी मारे गए।", "Dharti ke bheetar rehne wale kai *naag* aur *asur* bhi maare gaye.", pad=.15),
 L("brahma", "DE", (M, "+4%", "+8Hz"), "प्रभु, सगर के पुत्र पूरी धरती खोद रहे हैं! जो रोके, उसे चोर कहकर मार देते हैं!", "Prabhu, Sagar ke putra poori dharti *khod* rahe hain! Jo roke, use *chor* kehkar maar dete hain!", pad=.2, pre=.4),
 L("agle", "N", (S, "+6%", "+6Hz"), "अगले भाग में: धरती खोदते सगर-पुत्रों को घोड़ा कहाँ मिला?", "Agle bhaag mein: dharti khodte Sagar-putron ko *ghoda* kahan mila?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, yagya=0, raksha=0, chori=2, pukar=2, aadesh=1, khudai=2, paatal=1, brahma=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(90)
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
    rumble = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 30, 200) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3); rumble(s, min(3., D), .3)
        if n == "chori": au.add(f, s + D * .4, boom(1.0), .25); wh(s + D * .4, .25, .8)
        if n == "aadesh": au.add(f, s + D * .55, au.bell(440, 2.4), .12)
        if n == "khudai":
            for k in range(int(D / .62)): au.add(f, s + .3 + k * .62, thump(), .35)
            rumble(s, D, .3)
        if n == "paatal": rumble(s, D, .35)
        if n == "brahma": au.add(f, s, au.bell(523, 2.4), .12)
        if n == "agle": au.add(f, s + .2, au.bell(392, 3.0), .12)
if __name__ == "__main__": run("bhaag090", LINES, SH, ("RAMAYAN  |  BHAAG 90", "YAGYA KA GHODA CHORI"), mus, fx)
