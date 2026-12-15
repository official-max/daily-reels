"""Ramayan bhaag 35 (Uttar kaand, sarg 26, first half): on Kailash, the sun gone behind the western hills, Ravan camps
his army. The moon rises, the army sleeps; from the summit Ravan looks at the moonlit forests, lotus pools, the
Mandakini, hears the Kinnaras and the Apsaras singing in Kuber's abode, and his mind is stirred. Rambha, loveliest of
the Apsaras, in a dark blue cloth and celestial ornaments, on her way to a festival, passes through the ranks of the
army. Ravan rises and stops her with his hand: "Where are you going? Stay here; I am Dashanana, lord of the three
worlds." Rambha, trembling, with joined palms: "You are my elder; it is your duty to protect me; I am your
daughter-in-law." Ravan: "Only if you were my son's wife." Rambha: "I am the wife of Nalakuvara, son of your brother
Vaishravana; an ascetic in virtue, a warrior in valour, in wrath like Agni, in forbearance like the earth. I am going
to him; let me go, follow the path of the virtuous." Ravan does not listen (his answer and what follows: bhaag 36).
Script: scripts/035.md. Ravan from cast/ramayan.json; Rambha and Nalkuber are new designs in the cast file. 60 fps.
    python engine/bhaag035.py preview   -> out/preview_bhaag035.jpg
    python engine/bhaag035.py           -> out/sample_bhaag035.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, moon, stars
import factory as fa
from bhaag001 import petals, pillar, arch, lamp
from bhaag006 import wgrad
from bhaag033 import clouds as cloudrow
from bhaag024 import fade, fy
from bhaag031 import bl
from bhaag034 import walker, D_, B, hy, p_kailash
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Rambha", "Nalkuber"): rig.CAST[n.lower()] = fa.make(BY[n])
SOL = []
for i in range(3):
    sp = fa.auto("rakshas", 3500 + i, CASTF, f"sainik35_{i}"); rig.CAST[sp["name"]] = fa.make(sp); SOL.append(sp["name"])

# ---------------- places, painted once (new: Kailash at sunset, the moonlit summit, the lotus pool by the Mandakini,
# Nalkuber's palace in Alaka; the moonlit camp of bhaag 34 comes back because the army is really there)
def p_saanjh(c):
    """Kailash at sunset: orange sky, the white peak, the army arriving on the blue slopes."""
    r = random.Random(3501); wgrad(c, [(0, (60, 40, 110)), (.4, (230, 110, 90)), (.62, (255, 190, 110)), (1, (90, 60, 90))], -320, H + 320)
    cloudrow(c, r, 6, 300, 760, (255, 200, 170), .35)
    shape(c, poly([(-320, 1180), (120, 820), (380, 600), (560, 430), (760, 620), (1000, 840), (1400, 1180)]), (130, 110, 160), 6)
    c.drawPath(poly([(380, 600), (560, 430), (760, 620), (660, 650), (560, 580), (470, 660)]), fill((255, 236, 226)))
    shape(c, poly([(-320, 1260), (0, 1080), (300, 1160), (700, 1040), (1100, 1150), (1400, 1100), (1400, 1300), (-320, 1300)]), (90, 70, 120), 5)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((70, 56, 90)))
    for i in range(10): c.drawLine(-320 + i * 180, 1300, -520 + i * 220, H + 320, line((90, 74, 110), 4, .5))
def p_shikhar(c):
    """The summit at night: deep blue sky, big moon, a rock ledge, flowering trees and the forests far below."""
    r = random.Random(3502); wgrad(c, [(0, (8, 12, 44)), (.55, (40, 56, 120)), (1, (16, 24, 56))], -320, H + 320); stars(c, r, 180, 900)
    moon(c, 800, 430, 120)
    for k, (y, rgb) in enumerate(((1050, (40, 60, 110)), (1150, (30, 46, 90)))):
        for i in range(30): c.drawCircle(-320 + i * 60 + r.uniform(-20, 20), y + r.uniform(-30, 30), r.uniform(50, 90), fill(rgb))
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((30, 46, 90)))
    for x in (-160, 1240):
        c.drawLine(x, 1330, x + 40, 760, line((60, 40, 50), 30))
        for q in range(7): c.drawCircle(x + r.uniform(-170, 170), 780 + r.uniform(-140, 100), r.uniform(80, 120), fill((50, 80, 100)))
        for q in range(24): c.drawCircle(x + r.uniform(-200, 200), 780 + r.uniform(-180, 120), 9, fill((255, 210, 230), .9))
    shape(c, poly([(-320, 1300), (-100, 1270), (300, 1290), (700, 1265), (1100, 1290), (1400, 1280), (1400, H + 320), (-320, H + 320)]), (96, 100, 130), 6)
    for i in range(14): c.drawLine(-300 + i * 130, 1330 + (i % 3) * 60, -200 + i * 130, 1360 + (i % 3) * 60, line((70, 74, 100), 5, .7))
def p_sarovar(c):
    """The forest by moonlight: a lotus pool, the silver Mandakini, flowering trees."""
    r = random.Random(3503); wgrad(c, [(0, (14, 20, 60)), (.5, (50, 70, 130)), (1, (20, 40, 60))], -320, H + 320); stars(c, r, 100, 700)
    moon(c, 260, 380, 90)
    c.drawPath(smooth([(-320, 900), (200, 860), (600, 900), (1000, 870), (1400, 900), (1400, 1000), (-320, 1000)]), fill((40, 70, 90)))
    c.drawPath(poly([(380, 900), (700, 900), (1400, 1120), (1400, 1240), (-100, 1240)]), fill((170, 200, 236)))
    for i in range(16): y = 930 + i * 20; c.drawLine(380 + i * 30 - 200, y, 600 + i * 50, y, line((230, 240, 255), 3, .5))
    for x in (-120, 160, 940, 1220):
        c.drawLine(x, 1240, x, 900, line((60, 40, 50), 26))
        for q in range(6): c.drawCircle(x + r.uniform(-130, 130), 880 + r.uniform(-140, 60), r.uniform(80, 110), fill((40, 90, 80)))
        for q in range(20): c.drawCircle(x + r.uniform(-160, 160), 870 + r.uniform(-170, 90), 8, fill(r.choice([(255, 220, 120), (255, 160, 190), (250, 250, 240)]), .9))
    c.drawRect(R(-320, 1230, W + 320, H + 320), fill((30, 80, 100)))
    for i in range(22):
        x = r.uniform(-250, W + 250); y = r.uniform(1300, 1800); c.drawOval(R(x - 60, y - 18, x + 60, y + 18), fill((50, 130, 80)))
        if i % 2: [c.drawPath(poly([(x + q * 12 - 10, y - 4), (x + q * 12, y - 54), (x + q * 12 + 10, y - 4)]), fill((255, 150, 190))) for q in (-1, 0, 1)]
def p_alaka(c):
    """Nalkuber's palace in Alaka: emerald and gold, a big window with the moon, lamps."""
    r = random.Random(3504); wgrad(c, [(0, (20, 50, 50)), (.6, (40, 110, 90)), (1, (20, 60, 50))], -320, H + 320)
    c.drawPath(smooth([(240, 1300), (240, 640), (540, 380), (840, 640), (840, 1300)]), fill((16, 24, 60)))
    stars(c, r, 40, 900); moon(c, 640, 620, 70)
    c.drawPath(smooth([(240, 1300), (240, 640), (540, 380), (840, 640), (840, 1300)]), line((240, 190, 70), 22))
    for x in (-60, 1140): pillar(c, x, 260, 1330, 54, (30, 90, 70), (240, 190, 70))
    for x in (100, 980): lamp(c, x, 520)
    c.drawRect(R(-320, 1310, W + 320, H + 320), fill((30, 70, 60)))
    for i in range(14):
        for j in range(8):
            if (i + j) % 2: c.drawRect(R(-320 + i * 140, 1310 + j * 110, -180 + i * 140, 1420 + j * 110), fill((44, 96, 80)))

# ---------------- things
G = GY + 40
def sun(c, x, y, a=1.): glow(c, x, y, 380, (255, 170, 80), .5 * a); c.drawCircle(x, y, 90, fill((255, 220, 140), a))
def blossoms(c, T, n, seed, a=1.):
    """White and pink blossoms drifting down in the moonlight."""
    r = random.Random(seed)
    for i in range(n):
        x0, v, ph = r.uniform(-100, W + 100), r.uniform(60, 120), r.uniform(0, 9); y = (r.uniform(0, H) + T * v) % (H + 200) - 100
        c.drawCircle(x0 + sin(T * 1.1 + ph) * 50, y, r.uniform(6, 10), fill(r.choice([(255, 230, 240), (255, 180, 210), (250, 250, 236)]), .85 * a))
def notes(c, T, x, y, a=1.):
    """Music in the air: small notes rising from far away (Kuber's city)."""
    for i in range(6):
        h = (T * 70 + i * 90) % 540; xx = x + i * 40 + 30 * sin(T * 2 + i); yy = y - h; k = a * (1 - h / 540)
        c.drawCircle(xx, yy, 11, fill((255, 230, 160), .8 * k)); c.drawLine(xx + 10, yy, xx + 10, yy - 40, line((255, 230, 160), 4, .8 * k))
def moonveil(c, u):
    """A dark cloud slides over the sky (screen space)."""
    c.save(); c.resetMatrix(); r = random.Random(3510)
    for i in range(9): c.drawCircle(-500 + 1300 * u + i * 140, 150 + r.uniform(-40, 40), 170, fill((10, 10, 24), .8 * u))
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 600, hy(z, G - 720, 420)); bg(c, "shikhar", p_shikhar, -50 * u)
    k = ss(t / .5)
    D_(c, "ravan", "stand", 400, T, .84, 1, G, mood="angry", head=-4, a1u=40 + 50 * k, a1f=60 + 30 * k)
    D_(c, "rambha", "namaste", 880, T, 1.08, -1, G, mood="sad", head=10 + 4 * sin(T * 6), lean=-6 + 3 * sin(T * 7))
    blossoms(c, T, 14, 3511); vig(c)
def s_padaav(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 560, fy(z, G)); bg(c, "saanjh", p_saanjh, -40 * u)
    c.save(); c.resetMatrix(); sun(c, 860, 820 + 300 * u, 1 - .5 * u); c.restore()
    for i in range(4): walker(c, SOL[i % 3], (i * 300 + 240 * u + 120) % 1300 - 100, T + i, .5, 1, G - 140, 6, weapon=True, shadow=False)
    D_(c, "ravan", "point", 420, T, .9, 1, G, weapon=True, mood="n", head=-6 + 4 * sin(T), a1u=95 + 10 * sin(T * 1.5))
    vig(c)
def s_chaand(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 560, hy(z, G - 740, 420)); bg(c, "kailash", p_kailash, -30 * u, 20 * u)
    D_(c, "ravan", "stand", 580, T, .92, -1, G, mood="n", head=-14 + 8 * sin(T * .7), a1u=30, a1f=50)
    blossoms(c, T, 10, 3512); vig(c)
def s_van(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .1 * u; cam(c, z, 440 + 200 * u, 960 + 60 * u); bg(c, "sarovar", p_sarovar)
    notes(c, T, 700, 880, ss(t / 1.0)); blossoms(c, T, 26, 3513); vig(c)
def s_mann(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .08 * u; cam(c, z, 520, hy(z, G - 740, 420)); bg(c, "shikhar", p_shikhar, 40 * u)
    notes(c, T, 860, 1040, 1.)
    k = ss((t - D * .4) / .8)
    D_(c, "ravan", "stand", 500, T, .92, 1, G, mood="n" if k < .5 else "happy", head=-10 + 14 * k, a1u=30 + 20 * k, a1f=50 + 50 * k)
    vig(c)
def s_rambha(c, t, D, tk, T):
    u = ss(t / D); z = 1.25 + .05 * u; x = 1050 - 520 * ss(t / D); cam(c, z, x - 40, hy(z, G - 690, 430)); bg(c, "kailash", p_kailash, -80 * u)
    for i, (dx, d) in enumerate(((-480, 1), (420, -1), (900, -1))): D_(c, SOL[i], "guard", x + dx, T + i, .6, d, G - 150, weapon=True, mood="n", shadow=False)
    walker(c, "rambha", x, T, 1.05, -1, G, 5, mood="happy", head=4, a1u=20, a1f=40)
    petals(c, T, 10, 3514); vig(c)
def s_rasta(c, t, D, tk, T):
    e = 1.2; sx, sy = punchcam(t, [(e, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.05 + .04 * u; cam(c, z, 590, hy(z, G - 720, 420)); bg(c, "kailash", p_kailash, -20 * u)
    a = ss(t / 1.2); g = ss((t - 1.1) / .4)
    walker(c, "ravan", 200 + 160 * a, T, .84, 1, G, 6 * (1 - a) + .01, mood="angry", a1u=20 + 70 * g, a1f=40 + 50 * g, head=-4)
    D_(c, "rambha", "stand", 870 + 20 * g, T, 1.08, -1, G, mood="happy" if g < .5 else "sad", **B("stand", "block", g * .7, head=6 + 10 * g))
    vig(c)
def s_ravan(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 520, hy(z, G - 740, 420)); bg(c, "kailash", p_kailash, 30 * u)
    D_(c, "ravan", "talk", 500, T, .92, 1, G, mood="happy", talk=tk.get("RV", 0), a1u=60 + 25 * sin(T * 1.8) ** 2, a1f=100, head=-6 + 4 * sin(T * 1.3))
    vig(c)
def s_bahu(c, t, D, tk, T):
    u = ss(t / D); z = 1.7 + .1 * u; cam(c, z, 560, hy(z, G - 690, 420)); bg(c, "kailash", p_kailash, -30 * u)
    D_(c, "rambha", "namaste", 600, T, 1.05, -1, G, mood="sad", talk=tk.get("RB", 0), head=10 + 4 * sin(T * 6), lean=8 + 3 * sin(T * 7))
    blossoms(c, T, 8, 3515); vig(c)
def s_beta(c, t, D, tk, T):
    e = .2; sx, sy = punchcam(t, [(e, .4)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .08 * u; cam(c, z, 530, hy(z, G - 740, 420)); bg(c, "kailash", p_kailash, 20 * u)
    D_(c, "ravan", "stand", 510, T, .92, 1, G, mood="happy", talk=tk.get("RV", 0), **B("talk", "hero", .5 + .5 * sin(T * 1.4) ** 2, head=-12 + 4 * sin(T * 2)))
    vig(c)
def s_nalkuber(c, t, D, tk, T):
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.65 + .08 * u; cam(c, z, 560, hy(z, G - 690, 420)); bg(c, "kailash", p_kailash, -20 * u)
        D_(c, "rambha", "talk", 600, T, 1.05, -1, G, mood="n", talk=tk.get("RB", 0), head=4, a1u=60 + 30 * ss((t - .6) / .5), a1f=110)
    else:
        u = ss((t - cut) / (D - cut)); z = 1.35 + .1 * u; cam(c, z, 540, hy(z, G - 740, 440)); bg(c, "alaka", p_alaka, -30 * u)
        D_(c, "nalkuber", "stand", 540, T, 1.0, 1, G, weapon=True, mood="n", head=-4 + 3 * sin(T), a1u=30, a1f=60)
    vig(c)
def s_veer(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 540, hy(z, G - 740, 420)); bg(c, "alaka", p_alaka, 30 * u)
    k = ss((t - D * .45) / .8)
    glow(c, 540, G - 400, 420, mix((255, 150, 60), (140, 210, 140), k), .35)
    D_(c, "nalkuber", "hero", 540, T, 1.0, 1, G, weapon=True, mood="angry" if k < .5 else "happy", head=-4 + 3 * sin(T * 1.2))
    vig(c)
def s_vinti(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .04 * u; cam(c, z, 590, hy(z, G - 720, 420)); bg(c, "kailash", p_kailash, -30 * u)
    k = ss((t - .4) / .8)
    D_(c, "ravan", "stand", 350, T, .84, 1, G, mood="n", head=-4, a1u=40, a1f=60)
    D_(c, "rambha", "namaste", 860, T, 1.08, -1, G, mood="sad", talk=tk.get("RB", 0), **B("namaste", "kneel", .35 * k, head=12 + 6 * k))
    vig(c)
def s_anasuni(c, t, D, tk, T):
    u = ss(t / D); z = 1.04 + .05 * u; cam(c, z, 590, hy(z, G - 720, 420)); bg(c, "shikhar", p_shikhar, -40 * u)
    moonveil(c, ss(t / D))
    D_(c, "ravan", "stand", 330 + 40 * u, T, .86, 1, G, mood="angry", **B("guard", "roar", .3 * u, head=-8))
    D_(c, "rambha", "stand", 860, T, 1.05, -1, G, mood="sad", **B("namaste", "block", u, head=14))
    c.save(); c.resetMatrix(); c.drawPaint(fill((40, 0, 20), .3 * u)); c.restore(); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .1 * u; cam(c, z, 540, hy(z, G - 740, 430)); bg(c, "alaka", p_alaka, -30 * u)
    k = ss((t - .5) / .8)
    glow(c, 540, G - 380, 440, (255, 200, 120), .3 + .2 * k)
    D_(c, "nalkuber", "stand", 540, T, 1.0, 1, G, mood="angry", **B("stand", "namaste", k, head=-6))
    petals(c, T, 16, 3516); vig(c)

N, RV, RB = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (S, "-2%", "+6Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण ने रात में एक अप्सरा का रास्ता रोका... और वह बोली, मैं आपकी बहू हूँ!", "Ravan ne raat mein ek apsara ka *rasta* roka... aur woh boli, main aapki *bahu* hoon!", pad=.2),
 L("padaav", "N", N, "कैलाश पर सूरज डूबा, और रावण ने वहीं अपनी सेना का पड़ाव डाला।", "Kailash par suraj dooba, aur Ravan ne wahin apni sena ka *padaav* daala.", pad=.2),
 L("chaand", "N", N, "चाँद निकला, सेना सो गई, और रावण चोटी से चाँदनी में वन देखता रहा।", "Chaand nikla, sena so gayi, aur Ravan choti se *chaandni* mein van dekhta raha.", pad=.2),
 L("van", "N", N, "फूलों से लदे पेड़, कमल के तालाब, मंदाकिनी की धारा, और किन्नरों के मीठे गीत।", "Phoolon se lade ped, *kamal* ke taalaab, *Mandakini* ki dhaara, aur Kinnaron ke meethe geet.", pad=.2),
 L("mann", "N", N, "कुबेर की नगरी से अप्सराओं का संगीत आया, और रावण का मन भटकने लगा।", "Kuber ki nagri se apsaraon ka *sangeet* aaya, aur Ravan ka mann *bhatakne* laga.", pad=.2),
 L("rambha", "N", N, "तभी सबसे सुंदर अप्सरा रंभा, नीले वस्त्र पहने, सेना के बीच से गुज़री।", "Tabhi sabse sundar apsara *Rambha,* neele vastra pehne, sena ke beech se guzri.", pad=.2),
 L("rasta", "N", N, "रावण उठा, और हाथ बढ़ाकर उसने रंभा का रास्ता रोक लिया।", "Ravan utha, aur haath badhaakar usne Rambha ka *rasta* rok liya.", pad=.2),
 L("ravan", "RV", RV, "कहाँ जा रही हो? मैं तीनों लोकों का स्वामी दशानन हूँ। यहीं रुको!", "Kahan ja rahi ho? Main teenon lokon ka swami *Dashanan* hoon. Yahin *ruko!*", pad=.2),
 L("bahu", "RB", RB, "आप मेरे बड़े हैं! मेरी रक्षा करना आपका धर्म है, मैं आपकी बहू हूँ!", "Aap mere bade hain! Meri *raksha* karna aapka dharm hai, main aapki *bahu* hoon!", pad=.2),
 L("beta", "RV", RV, "बहू? तुम मेरे बेटे की पत्नी तो नहीं हो!", "Bahu? Tum mere *bete* ki patni to *nahi* ho!", pad=.2),
 L("nalkuber", "RB", RB, "आपके भाई कुबेर के पुत्र नलकूबर मेरे पति हैं। मैं उन्हीं से मिलने जा रही हूँ।", "Aapke bhai Kuber ke putra *Nalkuber* mere pati hain. Main unhi se *milne* ja rahi hoon.", pad=.2),
 L("veer", "N", N, "नलकूबर तपस्वी भी थे और वीर भी: क्रोध में अग्नि जैसे, क्षमा में धरती जैसे।", "Nalkuber tapasvi bhi the aur veer bhi: krodh mein *Agni* jaise, kshama mein *dharti* jaise.", pad=.2),
 L("vinti", "RB", RB, "मुझे जाने दीजिए, राजन! आप सज्जनों का मार्ग अपनाइए।", "Mujhe jaane dijiye, Rajan! Aap *sajjanon* ka maarg *apnaiye.*", pad=.2),
 L("anasuni", "N", N, "पर घमंड में अंधे रावण ने उसकी एक न सुनी...", "Par *ghamand* mein andhe Ravan ne uski ek na *suni...*", pad=.3),
 L("end", "N", N, "अगले भाग में: नलकूबर का वह श्राप, जिसने रावण के अहंकार पर लगाम लगा दी!", "Agle bhaag mein: Nalkuber ka woh *shrap,* jisne Ravan ke ahankaar par *lagaam* laga di!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, padaav=2, chaand=0, van=0, mann=1, rambha=1, rasta=2, ravan=1, bahu=0, beta=2, nalkuber=1, veer=2, vinti=0, anasuni=3, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 262, 330, 349, 392, 440]; r = random.Random(35)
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
    chime = lambda t, g=.25: (au.add(f, t, au.bell(784, 2.0), g), au.add(f, t + .15, au.bell(1046, 1.8), g * .7))
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, boom(1.0), .4)
        if n == "padaav": [au.add(f, s + .3 + i * .5, thump(), .5) for i in range(6)]
        if n in ("van", "mann"): chime(s + .4, .15); chime(s + 1.6, .12)
        if n == "rambha": chime(s + .3, .18)
        if n == "rasta": au.add(f, s + 1.2, boom(.8), .45)
        if n == "beta": au.add(f, s + .2, boom(.6), .3)
        if n == "anasuni": au.add(f, s + .3, boom(1.4), .5)
        if n == "end": chime(s + .3, .22)
if __name__ == "__main__": run("bhaag035", LINES, SH, ("RAMAYAN  |  BHAAG 35", "NALKUBER KA SHRAP"), mus, fx)
