"""Ramayan bhaag 91 (Baal kaand, sarg 40): Brahma tells the gods that the earth belongs to Vasudeva, who as the sage
Kapila supports it; the princes will fall to Kapila's wrath. The digging of Sagara's sons roars like thunder. Having
gone round the whole earth they return to their father: "we found no trace of the horse nor of the thief." Sagara in
anger: "dig the earth once more, capture the horse, then return." Digging again they meet the world elephants that
hold up the quarters of the earth: Virupaksha (when he moves his feet from fatigue the world quakes), Mahapadma in the
south, the snow-white Hima-Pandara in the north; they bow to each and go round them. In the renowned quarter they find
Kapila, the eternal Lord Vasudeva, with the horse grazing near him. Thinking him the thief they rush at him with
ploughs, trees and stones: "You are the stealer of the horse, the thief!" Kapila in rage utters "Hum" and by his power
all the sons of Sagara are reduced to ashes.
Family-safe: the burning is shown only as one flash of light and grey ash drifting over the empty ground.
Script: scripts/091.md. Sagar, Amshuman from the cast (unchanged); Kapil is a new cast design (he comes back in sarg
41); the princes are the nameless ones of bhaag090.
    python engine/bhaag091.py preview   -> out/preview_bhaag091.jpg
    python engine/bhaag091.py           -> out/sample_bhaag091.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front
from bhaag006 import wgrad
from bhaag034 import hy
from bhaag073 import flash
from bhaag059 import ashva
from bhaag090 import p_bhoomi, p_khet, p_sung, aasan, dust, stones, shake   # also sets up Sagar, Amshuman, yuva0-5
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Sagar", "Amshuman", "Kapil"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once
G = GY + 40
def p_paatal(c):
    """Deep under the earth: a huge dark cavern, the rock roof far above, layers of stone, a dim warm glow below."""
    r = random.Random(9101); vgrad(c, [(0, (26, 20, 26)), (.45, (64, 48, 46)), (.75, (90, 66, 52)), (1, (44, 32, 28))], -320, H + 320)
    glow(c, 540, 1200, 600, (255, 210, 150), .35)
    shape(c, smooth([(-320, -320), (W + 320, -320), (W + 320, 260), (900, 330), (540, 300), (200, 340), (-320, 260)]), (40, 30, 30), 0)
    for i in range(8):
        y = 420 + i * 120; c.drawPath(smooth([(-320, y), (300, y + r.uniform(-40, 40)), (800, y + r.uniform(-40, 40)), (1400, y)], False), line((84, 62, 54), 14, .4))
    for i in range(7):
        x = r.uniform(-200, 1300); c.drawPath(poly([(x - 30, 300), (x + 30, 300), (x, 300 + r.uniform(80, 200))]), fill((34, 26, 26)))
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((70, 52, 42)))
    for i in range(20): x, y = r.uniform(-300, 1380), r.uniform(1470, 2200); c.drawOval(R(x - 40, y - 8, x + 40, y + 8), fill((56, 42, 34)))
def p_kapil(c):
    """The renowned quarter where Kapila sits: a calm, softly lit hollow deep in the earth, a smooth rock seat, a little
    grass where the horse grazes, light falling from a far opening above."""
    r = random.Random(9102); vgrad(c, [(0, (40, 34, 50)), (.35, (110, 96, 110)), (.6, (190, 170, 140)), (1, (90, 80, 60))], -320, H + 320)
    for i in range(5):
        x = 360 + i * 90; c.drawPath(poly([(x, -320), (x + 70, -320), (x + 200 - i * 30, 1400), (x - 120 + i * 30, 1400)]), fill((255, 240, 200), .06))
    shape(c, smooth([(-320, -320), (-320, H + 320), (60, H + 320), (120, 1200), (60, 600), (160, -320)]), (44, 36, 40), 0)
    shape(c, smooth([(W + 320, -320), (W + 320, H + 320), (1020, H + 320), (960, 1200), (1030, 600), (920, -320)]), (44, 36, 40), 0)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((120, 110, 70)))
    for i in range(70):
        x, y = r.uniform(-300, 1380), r.uniform(1430, 2200); c.drawLine(x, y, x + r.uniform(-8, 8), y - r.uniform(14, 30), line((90, 130, 60), 4, .8))

# ---------------- things
def diggaj(c, x, y, k, T, rgb, d=1, shift=0.):
    """A world elephant (side view, trunk toward d) holding up a slab of the earth on its back; `shift` lifts one
    front foot (when he eases his feet the world quakes)."""
    W_ = rgb; dk = mix(rgb, (20, 20, 30), .35); GO = (230, 190, 90)
    def leg(lx, back, lift=0.):
        c.save(); c.translate(lx, -200 - lift); shape(c, poly([(-40, 0), (-36, 200), (40, 200), (40, 0)]), mix(W_, dk, .5 * back), 5)
        c.drawOval(R(-38, 186, 40, 204), fill(mix(W_, (255, 255, 255), .3))); c.restore()
    c.save(); c.translate(x, y); c.scale(k * d, k)
    leg(-120, 1); leg(110, 1)
    shape(c, smooth([(-210, -200), (-180, -340), (0, -390), (150, -350), (205, -240), (170, -170), (-190, -160)]), W_, 7)
    shape(c, smooth([(-260, -380), (-120, -430), (120, -440), (260, -400), (240, -370), (-240, -360)]), (86, 66, 54), 6)  # the earth slab
    c.drawPath(smooth([(-250, -395), (0, -425), (250, -392)], False), line((60, 46, 38), 6))
    shape(c, oval(225, -300, 96, 90), W_, 6)
    tr = smooth([(275, -260), (305, -160), (296, -60), (326 + 24 * sin(T * .9), -10)], False); c.drawPath(tr, line(INK, 52)); c.drawPath(tr, line(W_, 40))
    for dy in (0, 26): shape(c, smooth([(255, -230 + dy), (335, -200 + dy), (372, -170 + dy), (332, -186 + dy), (262, -210 + dy)]), (255, 250, 236), 4)
    shape(c, smooth([(150, -362), (90, -300), (100, -200), (172, -222), (192, -322)]), mix(W_, dk, .3), 5)
    c.drawCircle(256, -322, 9, fill(INK))
    c.drawPath(smooth([(-210, -200), (-240, -140), (-230, -100)], False), line(W_, 10))
    leg(-90, 0); leg(140, 0, shift)
    c.restore()
def seat(c, x, y, k=1.):
    """A smooth flat rock where Kapila sits."""
    shape(c, smooth([(x - 220 * k, y + 10), (x - 200 * k, y - 60 * k), (x, y - 80 * k), (x + 200 * k, y - 60 * k), (x + 220 * k, y + 10)]), (120, 110, 110), 5)
    c.drawPath(smooth([(x - 180 * k, y - 50 * k), (x, y - 66 * k), (x + 180 * k, y - 50 * k)], False), line((160, 150, 150), 6, .7))
def ring(c, x, y, r, T, a):
    """One soft ring of light around a person (never on the face)."""
    c.drawCircle(x, y, r + 10 * sin(T * 4), line((255, 220, 140), 40, .25 * a)); c.drawCircle(x, y, r + 10 * sin(T * 4), line((255, 246, 210), 10, .7 * a))
def thunder(c, t, at, a=.35): flash(c, t, at, a, (230, 230, 255))
def hold(n, w, **k):
    a, b = POSE["wind"], POSE[n]; return {q: a[q] + (b[q] - a[q]) * w for q in a if isinstance(a[q], (int, float)) and q in b and q != "x"}

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the sage Kapila, big, facing us, sitting calm in meditation; the white horse grazes beside him; a soft light
    behind him (the one glow)."""
    look.sun(a=0); u = ss(t / D); z = 1.24 - .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 860, 640)); bg(c, "kapil", p_kapil, 20 * u, 0)
    glow(c, 470, y0 - 440, 360 + 20 * sin(T * 2), (255, 236, 190), .45)
    ashva(c, 900, y0 - 60, .8, 0, -1, False)
    seat(c, 470, y0 + 10, 1.2)
    front(c, "kapil", 470, y0 - 50, 1.2, T, sit=1, arms="knees", mood="n", shadow=False)
    look.particles(c, "dust", T, 18, (200, 300, 900, 1400), 911, .7); vig(c)
def s_garaj(c, t, D, tk, T):
    """The sons of Sagara dig on and on: staffs strike the ground, dust bursts, lightning-white flashes with the roar."""
    u = ss(t / D); z = 1.14 + .08 * u; y0 = 1480; shake(c, t, .5 + .5 * abs(sin(t * 3)))
    cam(c, z, 540, hy(z, y0 - 760, 600)); bg(c, "khet", p_khet, 20 * u, 0)
    for i, (x, s, ph, y) in enumerate(((150, .86, 0., y0 - 90), (900, .86, .5, y0 - 90), (380, 1.05, .25, y0 + 20), (720, 1.05, .75, y0 + 20))):
        w = (T * 1.3 + ph) % 1; w = ss(w / .35) if w < .5 else 1 - ss((w - .5) / .5)
        stand(c, f"yuva{i}", "stand", x, T + i, s, 1 if x < 540 else -1, y, weapon=True, mood="angry", **hold("crouch", w))
        dust(c, x + (90 if x < 540 else -90) * s, y + 10, T + ph, s, .9, 20 + i)
    look.particles(c, "dust", T, 20, (-100, 600, 1180, 1500), 912, .8)
    thunder(c, t, .3); thunder(c, t, D * .6, .25); vig(c)
def s_lautna(c, t, D, tk, T):
    """Back at the sacrifice: a prince, big in front, tells his father (on his seat, right) they found nothing; the other
    princes stand behind with lowered heads."""
    u = ss(t / D); z = 1.3 + .06 * u; y0 = 1440; cam(c, z, 520, hy(z, y0 - 780, 620)); bg(c, "bhoomi", p_bhoomi, -20 * u, 0)
    look.sun(a=0)
    for i, x in enumerate((-40, 120)):
        stand(c, f"yuva{i + 2}", "stand", x, T + i, .8, 1, y0 - 60, weapon=True, mood="sad", head=14 + 4 * sin(T * 1.3 + i))
    aasan(c, 820, y0 + 10)
    front(c, "sagar", 820, y0 - 40, .9, T, sit=1, arms="knees", mood="sad" if t < D * .6 else "angry", shadow=False)
    stand(c, "yuva0", "talk", 380, T, 1.12, 1, y0 + 80, weapon=False, mood="sad", talk=tk.get("YU", 0), lean=6)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """Close on Sagara, angry, commanding: dig once more."""
    u = ss(t / D); z = 1.5 + .1 * u; y0 = 1420; cam(c, z, 600, hy(z, y0 - 790, 660)); bg(c, "bhoomi", p_bhoomi, 20, 20)
    look.sun(a=0); aasan(c, 600, y0 + 10)
    front(c, "sagar", 600, y0 - 40, .96, T, sit=1, arms=("knees", "talk", ss(t / .4)), talk=tk.get("SA", 0), mood="angry", shadow=False)
    flash(c, t, .02, .2, (255, 250, 230)); vig(c)
def s_virupaksh(c, t, D, tk, T):
    """Deep in the earth: the mountain-like elephant Virupaksha holds up the earth; he eases a foot and the cavern
    quakes; small princes bow at his feet."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.0 + .1 * u
    sh = max(0., sin(t * 1.6)) if t > 1.2 else 0.; shake(c, t, .7 * sh)
    cam(c, z, 540, 1000 - 40 * u); bg(c, "paatal", p_paatal, 0, -30 * u)
    look.light(c, 540, 900, (255, 200, 140), 600, .5)
    diggaj(c, 400, 1450, 1.7, T, (110, 104, 112), 1, 40 * sh)
    for i, x in enumerate((90, 220, 900)):
        b = ss((t - .4 - i * .2) / .5)
        stand(c, f"yuva{i}", "namaste" if b > .5 else "stand", x, T + i, .62, 1 if x < 540 else -1, 1520, weapon=False, mood="shock", lean=10 * b, head=12 * b)
    stones(c, T, 100, 980, 300, 1500, 10 * (sh > .2), 913)
    look.particles(c, "dust", T, 24, (0, 300, 1080, 1500), 914, .7); vig(c)
def s_disha(c, t, D, tk, T):
    """South: the great elephant Mahapadma; cut: north, the snow-white Hima-Pandara; the princes bow and go round."""
    look.mood("raat"); look.sun(a=0); cut = D * .45; white = t >= cut; q = t - cut if white else t; d0 = D - cut if white else cut
    u = ss(q / d0); z = 1.08 + .08 * u; cam(c, z, 540 + (30 if white else -30) * u, 1000); bg(c, "paatal", p_paatal, 0, 0)
    look.light(c, 540, 900, (220, 230, 255) if white else (255, 200, 140), 600, .5)
    diggaj(c, 660 if white else 400, 1450, 1.65, T, (246, 248, 252) if white else (80, 70, 90), -1 if white else 1)
    for i in range(3):
        x = (120 + 160 * i + 200 * q) if not white else (960 - 150 * i - 120 * q)
        walk(c, f"yuva{(i + 3 * white) % 6}", x, x + (1 if not white else -1) * 30, q, 0., d0, .6, 1 if not white else -1, 1530, n="namaste", mood="shock", weapon=False)
    flash(c, q, .02, .3, (240, 240, 255)); look.particles(c, "dust", T, 20, (0, 300, 1080, 1500), 915, .7); vig(c)
def s_mila(c, t, D, tk, T):
    """The renowned quarter: Kapila sits in meditation, the horse grazes near him; the princes burst in from the left."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .08 * u; y0 = G + 40
    cam(c, z, 600, hy(z, y0 - 760, 640)); bg(c, "kapil", p_kapil, -20 * u, 0)
    glow(c, 640, y0 - 360, 280, (255, 236, 190), .35)
    ashva(c, 960, y0 - 30, .72, 0, -1, False)
    seat(c, 640, y0 + 10, 1.0)
    front(c, "kapil", 640, y0 - 40, .98, T, sit=1, arms="knees", mood="n", shadow=False)
    for i in range(2):
        walk(c, f"yuva{i}", -200 - 90 * i, 160 - 110 * i, t, .8 + .25 * i, D - .2, .9, 1, y0 + 100 + 30 * i, n="point" if i == 0 else "stand", mood="shock", weapon=True)
    vig(c)
def s_aarop(c, t, D, tk, T):
    """Close on a furious prince, staff raised, shouting "you are the thief!"; other princes lift stones and staffs."""
    look.sun(a=0); u = ss(t / D); z = 1.36 + .06 * u; y0 = G + 60
    cam(c, z, 460, hy(z, y0 - 780, 640)); bg(c, "kapil", p_kapil, 60, 0)
    for i, x in enumerate((60, 720)):
        w = .5 + .5 * sin(T * 3 + i * 2)
        stand(c, f"yuva{i + 2}", "stand", x, T + i, .82, 1, y0 - 70, weapon=True, mood="angry", **hold("roar", w))
    stand(c, "yuva1", "talk", 420, T, 1.14, 1, y0 + 60, weapon=True, mood="angry", talk=tk.get("YA", 0), a2u=150 + 20 * sin(T * 4), a2f=190, lean=8)
    flash(c, t, .02, .2, (255, 230, 200)); vig(c)
def s_hum(c, t, D, tk, T):
    """Payoff: close on Kapila, eyes opening in wrath, the one ring of light swells around him; a blinding flash; then the
    empty ground with grey ash drifting where the princes stood, the horse grazing on."""
    look.sun(a=0); cut = D * .5; y0 = G + 40
    if t < cut:
        u = ss(t / cut); z = 1.55 + .1 * u; cam(c, z, 520, hy(z, y0 - 860, 680)); bg(c, "kapil", p_kapil, 0, 0)
        a = ss((t - .3) / (cut - .3)); look.light(c, 470, y0 - 380, (255, 210, 120), 420, .5 * a)
        ring(c, 470, y0 - 380, 330 + 60 * a, T, a)
        seat(c, 470, y0 + 10, 1.2)
        front(c, "kapil", 470, y0 - 50, 1.2, T, sit=1, arms=("knees", "abhay", a), mood="angry" if t > .4 else "n", shadow=False)
        flash(c, t, cut - .05, .9, (255, 250, 230))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.0 + .06 * u; cam(c, z, 540, hy(z, y0 - 760, 640)); bg(c, "kapil", p_kapil, 0, 0)
        ashva(c, 900, y0 - 30, .72, 0, -1, False)
        for x in (170, 440, 690):
            shape(c, smooth([(x - 150, y0 + 10), (x - 70, y0 - 80), (x + 50, y0 - 90), (x + 150, y0 + 10)]), (176, 170, 166), 4)
            c.drawPath(smooth([(x - 80, y0 - 30), (x, y0 - 60), (x + 80, y0 - 30)], False), line((130, 124, 122), 6, .8))
        dust(c, 400, y0, T, 1.4, .6 * (1 - u), 31)
        look.particles(c, "ash", T, 90, (0, 300, 1080, 1550), 916, 1.)
        flash(c, q, 0., .9, (255, 250, 230))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 41): Amshuman walks down the dark tunnel towards the light, bow in hand, searching."""
    look.sun(a=0); u = ss(t / D); z = 1.2 + .14 * u; y0 = 1480; cam(c, z, 560, hy(z, y0 - 780, 640)); bg(c, "sung", p_sung, 0, 0)
    glow(c, 700, 1150, 260 + 30 * sin(T * 2), (255, 236, 190), .45)
    walk(c, "amshuman", 260, 560, t, .2, D - 1., 1.08, 1, y0, n="stand", mood="n", weapon=True, head=-4)
    look.particles(c, "dust", T, 20, (300, 600, 900, 1500), 917, .8); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "सोचो, अगर कोई एक महान ऋषि को चोर कह दे... तो क्या होगा?", "Socho, agar koi ek mahaan *rishi* ko *chor* keh de... to kya hoga?", pad=.1),
 L("garaj", "N", (S, "+12%", "+2Hz"), "राजा सगर के साठ हज़ार पुत्र, यज्ञ का चोरी हुआ घोड़ा ढूँढते, धरती खोद रहे थे!", "Raja Sagar ke *saath hazaar* putra, yagya ka chori hua *ghoda* dhoondhte, dharti khod rahe the!", pad=.1),
 L("lautna", "YU", (M, "-6%", "+6Hz"), "पिताजी, हमने पूरी धरती छान मारी, पर न घोड़ा मिला, न चोर!", "Pitaji, humne poori dharti chhaan maari, par na *ghoda* mila, na *chor*!", pad=.1),
 L("krodh", "SA", (M, "+4%", "-12Hz"), "जाओ, धरती फिर से खोदो! घोड़ा पकड़कर ही लौटना!", "Jaao, dharti *phir se* khodo! Ghoda pakadkar hi *lautna*!", pad=.12),
 L("virupaksh", "N", (S, "-8%", "-2Hz"), "नीचे मिला धरती को थामे पहाड़ जैसा हाथी विरूपाक्ष। वह पैर हिलाता, तो धरती काँप उठती!", "Neeche mila dharti ko thaame pahaad jaisa haathi *Virupaksh*. Woh pair hilaata, to dharti *kaanp* uthti!", pad=.12),
 L("disha", "N", (S, "-4%", "+0Hz"), "दक्षिण में महापद्म, उत्तर में बर्फ़ जैसा सफ़ेद हाथी। सबको प्रणाम कर, वे आगे बढ़े।", "Dakshin mein *Mahapadm*, uttar mein barf jaisa *safed* haathi. Sabko pranaam kar, woh aage badhe.", pad=.12),
 L("mila", "N", (S, "+6%", "+4Hz"), "फिर दिखे कपिल मुनि, और उनके पास चरता यज्ञ का घोड़ा!", "Phir dikhe *Kapil muni*, aur unke paas charta yagya ka *ghoda*!", pad=.1, pre=.3),
 L("aarop", "YA", (M, "+12%", "-2Hz"), "तू ही है घोड़े का चोर! दुष्ट, हमने तुझे पकड़ लिया!", "Tu hi hai ghode ka *chor*! Dusht, humne tujhe *pakad* liya!", pad=.12),
 L("hum", "N", (S, "-10%", "-4Hz"), "कपिल मुनि ने क्रोध में बस 'हुम्' कहा... और साठ हज़ार राजकुमार भस्म हो गए!", "Kapil muni ne krodh mein bas *'Hum'* kaha... aur saath hazaar rajkumar *bhasm* ho gaye!", pad=.3, pre=.5),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: अंशुमान को मिला घोड़ा, और चाचाओं की राख।", "Agle bhaag mein: *Amshuman* ko mila ghoda, aur chachaon ki *raakh*.", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=1, garaj=2, lautna=0, krodh=1, virupaksh=1, disha=1, mila=1, aarop=2, hum=2, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (73.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 392, 440]; r = random.Random(91)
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
        if n == "hook": au.add(f, s + .05, au.bell(392, 3.0), .12)
        if n == "garaj":
            au.add(f, s + .3, boom(1.0), .3); au.add(f, s + D * .6, boom(1.0), .22); rumble(s, D, .3)
            for k in range(int(D / .62)): au.add(f, s + .3 + k * .62, thump(), .3)
        if n == "krodh": au.add(f, s, boom(1.0), .15)
        if n == "virupaksh": rumble(s + 1.2, D - 1.2, .35)
        if n == "disha": au.add(f, s + D * .45, au.bell(440, 2.4), .1)
        if n == "mila": au.add(f, s, au.bell(523, 2.4), .12)
        if n == "hum": au.add(f, s + D * .5, boom(1.0), .4); wh(s + D * .5, .3, 1.0); rumble(s, D * .5, .25)
        if n == "agle": au.add(f, s + .2, au.bell(392, 3.0), .12)
if __name__ == "__main__": run("bhaag091", LINES, SH, ("RAMAYAN  |  BHAAG 91", "KAPIL MUNI KA KRODH"), mus, fx)
