"""Ramayan bhaag 33 (Uttar kaand, sarg 24): the curse of the women. Returning in high spirits, Ravan carries off the
young daughters of kings, rishis, gods, danavas and gandharvas, slays their kin and puts them in the Pushpak. They
tremble like black antelopes caught by a lion; their burning sighs make the Pushpak look like a sacrificial fire lit
on all sides. "What will become of my son without me?" "He is about to slay me! We see no end to our misery!" The
chaste women curse him: a woman will be the cause of the death of this wicked one. Celestial gongs sound, blossoms
fall, Ravan loses his lustre and is distracted. At Lanka Shurpanakha sinks to the earth: "I have been widowed by
your ruthless conduct! Should you not have spared your brother-in-law?" Ravan: "Dry your tears, sister, fear
nothing; in the fight I did not recognise him." He sends her to her cousin Khar, whom he makes guard of the Dandaka
forest with fourteen thousand rakshasas under the commander Dushan.
Script: scripts/033.md. Ravan, Shurpanakha from cast/ramayan.json; Khar and Dushan are new designs in the cast file;
the captive women and the rakshasa soldiers are one-time figures. 60 fps.
    python engine/bhaag033.py preview   -> out/preview_bhaag033.jpg
    python engine/bhaag033.py           -> out/sample_bhaag033.mp4
"""
import lab, rig
from math import radians
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY
import factory as fa
from bhaag001 import petals
from bhaag003 import pushpak
from bhaag006 import wgrad
import bhaag024                       # registers the whole cast file (and ravanbow)
from bhaag023 import flash
from bhaag024 import fade, fy
from bhaag031 import bl, dust
from bhaag005 import p_lankadwar
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Shurpanakha", "Khar", "Dushan"): rig.CAST[n.lower()] = fa.make(BY[n])
def woman(key, **k):
    sp = dict(name=key, kind="human", sex="f", age="young", hair="braid", crown="tiara", tilak="bindi", eyes="kind",
              top="blouse", lower="saree", weapon="none"); sp.update(k); rig.CAST[key] = fa.make(sp)
woman("raajkanya", skin="wheat", cloth=[30, 110, 120], edge=[250, 200, 70], jewel=[220, 40, 70])          # a king's daughter
woman("rishikanya", skin=[214, 160, 116], crown="none", hair="long", hair_rgb=[30, 20, 20], cloth=[236, 200, 120], edge=[200, 90, 40], jewel=[150, 80, 50], tilak="dot")
woman("gandharvi", skin="fair", cloth=[150, 60, 150], edge=[240, 240, 250], jewel=[60, 170, 230])
woman("daityakanya", kind="rakshas", skin=[120, 130, 170], cloth=[200, 60, 50], edge=[250, 210, 90], jewel=[250, 220, 60], fangs=False)
WOMEN = ("raajkanya", "rishikanya", "gandharvi", "daityakanya")
SOL = []
for i in range(3):
    sp = fa.auto("rakshas", 3300 + i, CASTF, f"sainik33_{i}"); rig.CAST[sp["name"]] = fa.make(sp); SOL.append(sp["name"])

# ---------------- places, painted once (new: the evening sky of the flight, the garden where the women are taken,
# the burning red sky of the lament, the Dandaka forest, the march of the teaser; Lanka's gate of bhaag 5 comes back
# because the story is at Lanka again)
def clouds(c, r, n, y0, y1, rgb, a=.8, k0=.7, k1=1.3):
    for i in range(n):
        x, y, k = r.uniform(-300, W + 300), r.uniform(y0, y1), r.uniform(k0, k1)
        for q in range(-2, 3): c.drawCircle(x + q * 70 * k, y - (2 - abs(q)) * 22 * k, 90 * k, fill(rgb, a))
def p_gagan(c):
    """Evening flight: gold and rose sky, banks of clouds below."""
    r = random.Random(3301); wgrad(c, [(0, (60, 60, 140)), (.4, (240, 140, 120)), (.62, (255, 210, 140)), (1, (250, 170, 120))], -320, H + 320)
    clouds(c, r, 8, 100, 700, (255, 236, 220), .45)
    clouds(c, r, 14, 1500, H + 200, (255, 240, 230), .9, 1, 1.6)
def p_upvan(c):
    """A king's garden: white pavilion, palms, a lotus pool, lawn."""
    r = random.Random(3302); wgrad(c, [(0, (120, 170, 230)), (.6, (230, 220, 200)), (1, (200, 220, 160))], -320, H + 320)
    c.drawRect(R(100, 700, 980, 1320), fill((246, 240, 228))); c.drawPath(smooth([(60, 720), (540, 420), (1020, 720)]), fill((214, 90, 60)))
    for x in range(160, 1000, 140): c.drawRect(R(x, 760, x + 40, 1320), fill((230, 216, 190)))
    for x in (-160, 1200, -40):
        c.drawLine(x, 1330, x + 30, 760, line((110, 80, 50), 26))
        for a in range(0, 360, 45): c.drawLine(x + 30, 760, x + 30 + 200 * cos(radians(a)), 760 + 110 * sin(radians(a)), line((50, 130, 60), 22))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((110, 170, 80)))
    c.drawOval(R(-200, 1600, 500, 1760), fill((90, 160, 210)))
    for i in range(40): c.drawCircle(r.uniform(-300, W + 300), r.uniform(1340, H + 300), r.uniform(3, 7), fill((250, 240, 120) if i % 2 else (240, 120, 160), .8))
def p_aag(c):
    """The lament: a burning red sky round the vimana, dark clouds below."""
    r = random.Random(3303); wgrad(c, [(0, (50, 10, 20)), (.45, (180, 50, 40)), (.62, (255, 150, 70)), (1, (90, 30, 30))], -320, H + 320)
    clouds(c, r, 10, 1500, H + 200, (90, 40, 50), .8, 1, 1.6)
def p_dandak(c):
    """The Dandaka forest at dusk: dark tall trees, a red path, mist."""
    r = random.Random(3304); wgrad(c, [(0, (40, 30, 60)), (.55, (150, 80, 70)), (1, (60, 50, 40))], -320, H + 320)
    for i in range(16):
        x = -300 + i * 110 + r.uniform(-30, 30); h = r.uniform(700, 1000); g = (30 + i % 3 * 10, 50 + i % 2 * 14, 40)
        c.drawLine(x, 1330, x, 1330 - h, line((50, 34, 30), 30))
        for q in range(4): c.drawCircle(x + r.uniform(-90, 90), 1330 - h + r.uniform(-60, 200), r.uniform(110, 170), fill(g))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((70, 50, 36)))
    c.drawPath(poly([(380, 1320), (700, 1320), (900, H + 320), (180, H + 320)]), fill((150, 70, 50), .6))
    for i in range(10): c.drawOval(R(r.uniform(-300, W), 1200 + r.uniform(0, 100), r.uniform(0, W) + 400, 1300 + r.uniform(0, 100)), fill((220, 200, 210), .12))
def p_kooch(c):
    """The teaser: a bright stormy morning, a red plain for the march."""
    r = random.Random(3305); wgrad(c, [(0, (90, 120, 190)), (.55, (250, 200, 150)), (1, (200, 120, 70))], -320, H + 320)
    clouds(c, r, 9, 200, 900, (255, 250, 240), .55)
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((180, 100, 60)))
    for i in range(20): c.drawLine(-320, 1340 + i * 40, W + 320, 1340 + i * 40, line((150, 80, 50), 3, .4))

# ---------------- things
def embers(c, T, n, seed, x0, x1, y0, y1, a=1.):
    """Sparks rising: the heat of the women's sighs round the Pushpak."""
    r = random.Random(seed)
    for i in range(n):
        x, sp, ph = r.uniform(x0, x1), r.uniform(80, 200), r.uniform(0, 9)
        y = y1 - ((T * sp + ph * 200) % (y1 - y0)); c.drawCircle(x + 20 * sin(T * 2 + i), y, r.uniform(4, 9), fill((255, 180 + i % 3 * 25, 60), .8 * a))
def heat(c, T, x, y, w, a=1.):
    """Low tongues of flame along the rim of the vimana (around the people, never on them)."""
    for i in range(13):
        q = (i - 6) / 6; h = (60 + 40 * (1 - abs(q)) + 25 * sin(T * 9 + i * 1.7)) * a; xx = x + q * w
        c.drawPath(smooth([(xx - 26, y), (xx - 6, y - h * .6), (xx + 4 * sin(T * 6 + i), y - h), (xx + 20, y - h * .5), (xx + 26, y)]), fill((255, 120 + 40 * (i % 3), 40), .8 * a))
def ship(c, x, y, k, T, tilt=0.):
    """The Pushpak; returns the deck line (feet of the people on it)."""
    pushpak(c, x, y, k, T, tilt=tilt); return y + 10 * sin(T * 2) - 60 * k
def ravan(c, n, x, T, s, d, y, **k):
    k.setdefault("weapon", False); k.setdefault("shadow", False); stand(c, "ravan", n, x, T, s, d, y, **k)
def wm(c, who, n, x, T, s, d, y, **k):
    k.setdefault("weapon", False); k.setdefault("shadow", False); stand(c, who, n, x, T, s, d, y, **k)
CURSE = dict(a1u=150, a1f=165)        # arm raised high towards Ravan
def B(a, b, u, **o): return {**bl(a, b, u), **o}   # blended pose with overrides

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = 1.3; sx, sy = punchcam(t, [(e, .8)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540, fy(z, 1480 - 78)); bg(c, "aag", p_aag, -30 * u)
    yy = ship(c, 540, 1480, 1.3, T)
    k = ss((t - .3) / .8)
    ravan(c, "stand" if t < e else "stagger", 400 - 30 * ss((t - e) / .5), T, 1.0, 1, yy, mood="angry" if t < e else "sad", head=-6 + 8 * ss((t - e) / .4))
    wm(c, "raajkanya", "stand", 840, T, 1.12, -1, yy, mood="angry", **B("stand", "point", k, **({} if k < .5 else CURSE)))
    embers(c, T, 16, 3311, 100, 1000, 600, 1500, ss((t - e + .2) / .4))
    flash(c, t, e, .45, (255, 230, 170)); vig(c)
def s_laut(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .08 * u; x = 300 + 420 * u; cam(c, z, x, fy(z, 1460 - 62) - 40); bg(c, "gagan", p_gagan, -120 * u)
    yy = ship(c, x, 1460, 1.05, T, tilt=-3)
    ravan(c, "hero", x - 40, T, 1.05, 1, yy, mood="happy", head=-10 + 4 * sin(T * 2))
    vig(c)
def s_haran(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 560 + 40 * u, fy(z, GY + 40)); bg(c, "upvan", p_upvan, -40 * u)
    k = ss(t / 1.2)
    for i, w in enumerate(WOMEN[:3]):
        x = 200 + i * 150 - 60 * u; wm(c, w, "run" if (T * 1.6 + i * .3) % 1 < .5 else "stand", x, T + i, .82, -1, GY - 10 - i * 14, mood="sad", head=10)
    ravan(c, "point", 760, T, 1.05, -1, GY + 40, mood="angry", **bl("stand", "point", k))
    vig(c)
def deck_women(c, T, yy, xs, s, mood="sad", raise_=0., talkers=()):
    for i, (w, x) in enumerate(zip(WOMEN, xs)):
        sh = 5 * sin(T * 24 + i * 2) * (1 - raise_)             # trembling
        if raise_ > 0: wm(c, w, "stand", x + sh, T + i, s, -1, yy, mood="angry", **B("namaste", "point", raise_, **(CURSE if raise_ > .5 else {})))
        else: wm(c, w, "block" if i % 2 else "namaste", x + sh, T + i, s, -1, yy, mood=mood, head=14 + 6 * sin(T * 2 + i))
def s_vilaap(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .12 * u; cam(c, z, 560, fy(z, 1480 - 78)); bg(c, "aag", p_aag, 30 * u)
    yy = ship(c, 540, 1480, 1.3, T)
    deck_women(c, T, yy, (330, 520, 700, 870), .82)
    heat(c, T, 540, yy + 70, 380, ss((t - D * .4) / 1.2))
    embers(c, T, 22, 3312, 100, 1000, 500, 1500, ss((t - D * .3) / 1.0)); vig(c)
def close_w(c, t, D, tk, T, who, key, pose, x0=520, flip=1):
    u = ss(t / D); z = 1.75 + .08 * u; cam(c, z, x0 + 40 * flip, GY - 300); bg(c, "aag", p_aag, -20 * u * flip)
    wm(c, who, pose, x0, T, 1.05, flip, GY + 40, mood="sad", talk=tk.get(key, 0), head=10 + 8 * sin(T * 1.7))
    embers(c, T, 12, 3313, 0, 1080, 400, 1500, .7); vig(c)
def s_beta(c, t, D, tk, T): close_w(c, t, D, tk, T, "gandharvi", "W1", "namaste", 520, -1)
def s_maar(c, t, D, tk, T): close_w(c, t, D, tk, T, "daityakanya", "W2", "block", 560, 1)
def s_ekjut(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, fy(z, 1480 - 78)); bg(c, "aag", p_aag, -30 * u)
    yy = ship(c, 540, 1480, 1.3, T)
    ravan(c, "stand", 330, T, .95, 1, yy, mood="angry", head=-4)
    deck_women(c, T, yy, (560, 700, 840, 980), .82, raise_=ss((t - .4) / 1.0))
    vig(c)
def s_shrap(c, t, D, tk, T):
    e = D * .62; sx, sy = punchcam(t, [(e, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.6 + .1 * u; cam(c, z, 600, GY - 300); bg(c, "aag", p_aag, 20 * u)
    wm(c, "raajkanya", "point", 640, T, 1.1, -1, GY + 40, mood="angry", talk=tk.get("W0", 0), **CURSE, head=-6)
    flash(c, t, e, .35, (255, 240, 200)); vig(c)
def s_phool(c, t, D, tk, T):
    u = ss(t / D); z = 1.18 + .06 * u; cam(c, z, 560, 1060); bg(c, "gagan", p_gagan, -30 * u)
    k = ss((t - D * .45) / 1.2)
    glow(c, 520, GY - 420, 420 * (1 - .7 * k), (255, 230, 150), .5 * (1 - k))
    ravan(c, "stand", 540, T, 1.1, 1, GY + 40, mood="sad" if k > .3 else "angry", **B("hero", "crouch", .55 * k, head=-6 + 26 * k))
    petals(c, T, 40, 3314); vig(c)
def s_lanka(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 560, fy(z, GY + 40)); bg(c, "lankadwar", p_lankadwar, -30 * u)
    ravan(c, "stand", 380 + 40 * ss(t / 1.2), T, 1.0, 1, GY + 40, mood="sad", head=6 * sin(T * 1.3))
    k = ss((t - .8) / 1.2)
    wm(c, "shurpanakha", "stand", 900, T, 1.0, -1, GY + 40 + 20 * k, mood="sad", **B("stand", "kneel", k, head=10 + 10 * k))
    if t > 1.6: dust(c, 900, GY + 50, t - 1.6, seed=3315)
    vig(c)
def s_vidhva(c, t, D, tk, T):
    u = ss(t / D); z = 1.6 + .08 * u; cam(c, z, 580, GY - 220); bg(c, "lankadwar", p_lankadwar, 20 * u)
    wm(c, "shurpanakha", "stand", 620, T, 1.1, -1, GY + 60, mood="angry" if t > D * .4 else "sad", talk=tk.get("SH", 0),
       **B("kneel", "point", ss((t - D * .4) / .6), head=-4))
    vig(c)
def s_saantvana(c, t, D, tk, T):
    u = ss(t / D); z = 1.18 + .05 * u; cam(c, z, 630, fy(z, GY + 40) - 40); bg(c, "lankadwar", p_lankadwar, -20 * u)
    ravan(c, "talk", 420, T, 1.0, 1, GY + 40, mood="n", talk=tk.get("RV", 0), a1u=60 + 12 * sin(T * 2), a1f=110)
    k = ss((t - D * .5) / 1.4)
    wm(c, "shurpanakha", "stand", 870, T, .95, -1, GY + 40 + 20 * (1 - k), mood="sad", **B("kneel", "stand", k, head=14 - 8 * k))
    petals(c, T, 6, 3316); vig(c)
def s_khar(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .08 * u; cam(c, z, 560, fy(z, GY + 40) - 30); bg(c, "dandak", p_dandak, -40 * u)
    for row, (y, s, n) in enumerate(((1250, .42, 8), (1300, .5, 6))):
        for i in range(n):
            x = 120 + (i + .5) * (900 / n) + 40 * u; ph = T * 2 + i * .7 + row
            stand(c, SOL[(i + row) % 3], "run" if ph % 1 < .5 else "guard", x, T + i, s, 1, y, weapon=True, mood="angry", shadow=False)
    stand(c, "dushan", "guard", 930, T, .9, -1, GY + 30, weapon=True, mood="angry")
    stand(c, "khar", "hero", 490, T, 1.1, 1, GY + 40, weapon=True, mood="angry", head=-6 + 4 * sin(T * 1.5))
    wm(c, "shurpanakha", "stand", 215, T, .85, 1, GY + 36, mood="n")
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 560, fy(z, GY + 40)); bg(c, "kooch", p_kooch, -60 * u)
    for i in range(7):
        x = 520 + i * 110 + 120 * u; ph = T * 2 + i * .6
        stand(c, SOL[i % 3], "run" if ph % 1 < .5 else "guard", x, T + i, .5, 1, 1300, weapon=True, mood="angry", shadow=False)
    stand(c, "ravan", "run" if (T * 1.8) % 1 < .5 else "hero", 420 + 100 * u, T, 1.05, 1, GY + 40, weapon=True, mood="angry")
    vig(c)

N, RV, SHV = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (S, "+0%", "-10Hz")
W0, W1, W2 = (S, "+0%", "+6Hz"), (S, "+4%", "+12Hz"), (S, "+6%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "पुष्पक में क़ैद स्त्रियों ने रावण को ऐसा श्राप दिया, जो आगे चलकर उसकी मृत्यु का कारण बना!", "Pushpak mein kaid striyon ne Ravan ko aisa *shrap* diya, jo aage chalkar uski *mrityu* ka kaaran bana!", pad=.2),
 L("laut", "N", N, "कपिल भगवान के पास से लौटते हुए रावण का मन घमंड से भरा था।", "Kapil Bhagvaan ke paas se lautte hue Ravan ka man *ghamand* se bhara tha.", pad=.2),
 L("haran", "N", N, "रास्ते में उसने राजाओं, ऋषियों, देवों, दानवों और गंधर्वों की कन्याओं को पकड़ लिया, और उन्हें पुष्पक में बिठा लिया।", "Raaste mein usne rajaon, rishiyon, devon, daanavon aur gandharvon ki *kanyaon* ko pakad liya, aur unhe *Pushpak* mein bitha liya.", pad=.2),
 L("vilaap", "N", N, "शेर के पकड़े हिरन की तरह वे काँप रही थीं। उनकी गर्म आहों से पुष्पक चारों ओर जलती यज्ञ-अग्नि जैसा लगने लगा।", "Sher ke pakde *hiran* ki tarah ve kaanp rahi thin. Unki garam aahon se Pushpak chaaron or jalti *yagya-agni* jaisa lagne laga.", pad=.2),
 L("beta", "W1", W1, "मेरे बिना मेरे बेटे का क्या होगा?", "Mere bina mere *bete* ka kya hoga?", pad=.2),
 L("maar", "W2", W2, "यह हमें मार डालेगा! हमारे दुख का कोई अंत नहीं!", "Yeh humein maar daalega! Hamare *dukh* ka koi ant nahi!", pad=.2),
 L("ekjut", "N", N, "तब उन पतिव्रता स्त्रियों ने एक साथ श्राप दिया:", "Tab un *pativrata* striyon ne ek saath shrap diya:", pad=.2),
 L("shrap", "W0", W0, "पराई स्त्रियों से सुख चाहने वाला यह पापी! एक स्त्री ही इसकी मृत्यु का कारण बनेगी!", "Paraayi striyon se sukh chaahne waala yeh paapi! *Ek stri* hi iski *mrityu* ka kaaran banegi!", pad=.3),
 L("phool", "N", N, "आकाश में दुंदुभी बजी, फूलों की वर्षा हुई, और रावण का तेज फीका पड़ गया।", "Aakash mein *dundubhi* baji, phoolon ki varsha hui, aur Ravan ka *tej* pheeka pad gaya.", pad=.2),
 L("lanka", "N", N, "लंका पहुँचते ही उसकी बहन शूर्पणखा रोते हुए धरती पर गिर पड़ी।", "Lanka pahunchte hi uski behen *Shurpanakha* rote hue dharti par gir padi.", pad=.2),
 L("vidhva", "SH", SHV, "तुम्हारी निर्दयता ने मुझे विधवा बना दिया! क्या अपने बहनोई को भी नहीं छोड़ सकते थे?", "Tumhari nirdayata ne mujhe *vidhva* bana diya! Kya apne *behnoi* ko bhi nahi chhod sakte the?", pad=.2),
 L("saantvana", "RV", RV, "आँसू पोंछो बहन, डरो मत! युद्ध में जीत की धुन में मैं उसे पहचान नहीं पाया।", "Aansu poncho behen, daro mat! Yuddh mein jeet ki dhun mein main use *pehchaan* nahi paaya.", pad=.2),
 L("khar", "N", N, "फिर रावण ने उसे मौसेरे भाई खर के पास दंडक वन भेजा, चौदह हज़ार राक्षसों और सेनापति दूषण के साथ।", "Phir Ravan ne use mausere bhai *Khar* ke paas *Dandak van* bheja, chaudah hazaar rakshason aur senapati Dushan ke saath.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण की बहन कुंभीनसी को मधु उठा ले गया, और रावण सेना लेकर चल पड़ा!", "Agle bhaag mein: Ravan ki behen *Kumbhinasi* ko Madhu utha le gaya, aur Ravan *sena* lekar chal pada!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, laut=1, haran=2, vilaap=1, beta=0, maar=1, ekjut=2, shrap=3, phool=1, lanka=1, vidhva=2, saantvana=0, khar=2, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.5, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .13 * q + f))
    sc = [220, 233, 277, 294, 330, 349, 415]; r = random.Random(33)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 400 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    chime = lambda t, g=.25: (au.add(f, t, au.bell(784, 2.0), g), au.add(f, t + .15, au.bell(1046, 1.8), g * .7))
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + 1.3, boom(1.0), .45)
        if n == "laut": wh(s + .3, .25, 1.2)
        if n == "vilaap": wh(s + D * .4, .2, 1.5)
        if n == "ekjut": au.add(f, s + .5, boom(.8), .25)
        if n == "shrap": au.add(f, s + D * .62, boom(1.2), .5)
        if n == "phool": [au.add(f, s + .2 + i * .35, thump(), .9) for i in range(4)]; chime(s + 1.6, .22)
        if n == "lanka": au.add(f, s + 1.6, thump(), .7)
        if n == "khar": [au.add(f, s + .3 + i * .5, thump(), .6) for i in range(6)]
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + 1.0, boom(.9), .3)
if __name__ == "__main__": run("bhaag033", LINES, SH, ("RAMAYAN  |  BHAAG 33", "STRIYON KA SHRAP"), mus, fx)
