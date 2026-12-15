"""Ramayan bhaag 36 (Uttar kaand, sarg 26, second half): Ravan answers Rambha that in Devaloka the Apsaras have no
appointed husbands, and does not listen to her; he wrongs her (only told, never shown). Trembling, her ornaments
scattered, Rambha goes to Nalakuvara and falls at his feet. "What is this, blessed one?" She tells him all: he would not
listen, he assaulted me; this is my only fault, pardon me; there is no equality of strength between man and woman.
Nalakuvara, filled with anger, learns the truth in meditation, takes water in his hand, sprinkles his person and curses
Ravan: if he ever forces a woman who does not love him, his head will split into seven pieces. Celestial drums sound,
flowers fall, the Gods with the Grandsire rejoice. Ravan's hair stands on end and he refrains from forcing women.
Script: scripts/036.md. Ravan, Rambha, Nalkuber, Brahma, Indra from cast/ramayan.json. 60 fps.
    python engine/bhaag036.py preview   -> out/preview_bhaag036.jpg
    python engine/bhaag036.py           -> out/sample_bhaag036.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, moon, stars
import factory as fa
from bhaag001 import petals, pillar, lamp
from bhaag006 import wgrad
from bhaag033 import clouds as cloudrow
from bhaag031 import bl
from bhaag034 import walker, B, hy, p_kailash
from bhaag035 import p_shikhar, p_alaka, blossoms
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Rambha", "Nalkuber", "Brahma", "Indra"): rig.CAST[n.lower()] = fa.make(BY[n])
DEV = []
for i in range(2):
    sp = fa.auto("sainik", 3600 + i, CASTF, f"devsainik36_{i}"); rig.CAST[sp["name"]] = fa.make(sp); DEV.append(sp["name"])

# ---------------- places, painted once (new: the veiled moon, the storm terrace of Alaka, the golden clouds with the
# drums of the gods, the gate of Swarg; the summit, Kailash camp and Nalkuber's palace of bhaag 35 come back because the
# story is really there)
def p_andhera(c):
    """The night of the wrong: a deep red-violet sky, the moon behind a heavy cloud, a bare rock ledge."""
    r = random.Random(3601); wgrad(c, [(0, (16, 6, 30)), (.55, (70, 20, 50)), (1, (20, 8, 26))], -320, H + 320); stars(c, r, 60, 700)
    moon(c, 760, 420, 110)
    for i in range(12): c.drawCircle(420 + i * 70 + r.uniform(-20, 20), 440 + r.uniform(-60, 60), r.uniform(90, 140), fill((24, 10, 30), .92))
    for i in range(30): c.drawCircle(-320 + i * 60, 1120 + r.uniform(-30, 30), r.uniform(50, 90), fill((40, 16, 44)))
    shape(c, poly([(-320, 1300), (0, 1270), (400, 1290), (800, 1268), (1400, 1290), (1400, H + 320), (-320, H + 320)]), (60, 40, 70), 6)
def p_chhat(c):
    """The storm terrace of Alaka: dark green-violet storm clouds, gold balustrade, the far white peak."""
    r = random.Random(3602); wgrad(c, [(0, (20, 16, 50)), (.5, (70, 40, 90)), (1, (30, 40, 50))], -320, H + 320)
    shape(c, poly([(-200, 1180), (300, 760), (420, 660), (560, 780), (1100, 1180)]), (110, 100, 150), 6)
    c.drawPath(poly([(300, 760), (420, 660), (540, 770), (470, 740), (420, 790), (360, 750)]), fill((230, 230, 250)))
    cloudrow(c, r, 8, 260, 640, (60, 40, 80), .7)
    c.drawRect(R(-320, 1180, W + 320, 1310), fill((40, 70, 60)))
    for i in range(18): x = -300 + i * 100; c.drawRect(R(x, 1200, x + 30, 1300), fill((200, 160, 60))); c.drawRect(R(x - 6, 1190, x + 36, 1206), fill((240, 200, 80)))
    c.drawRect(R(-320, 1176, W + 320, 1194), fill((240, 200, 80)))
    c.drawRect(R(-320, 1310, W + 320, H + 320), fill((40, 76, 70)))
    for i in range(14):
        for j in range(8):
            if (i + j) % 2: c.drawRect(R(-320 + i * 140, 1310 + j * 110, -180 + i * 140, 1420 + j * 110), fill((54, 96, 86)))
def p_megh(c):
    """The heavens: golden light, rows of white and pink clouds."""
    r = random.Random(3603); wgrad(c, [(0, (250, 170, 120)), (.45, (255, 220, 160)), (1, (250, 190, 200))], -320, H + 320)
    glow(c, 540, 700, 700, (255, 250, 220), .8)
    for y, rgb in ((900, (255, 236, 240)), (1250, (255, 246, 250)), (1600, (255, 252, 252))):
        for i in range(10): x = -300 + i * 180 + r.uniform(-40, 40); [c.drawCircle(x + q * 70, y - (2 - abs(q)) * 24, 100, fill(rgb, .95)) for q in range(-2, 3)]
    c.drawRect(R(-320, 1640, W + 320, H + 320), fill((255, 250, 252)))
def p_swargdwar(c):
    """The gate of Swarg: a tall golden arch on the clouds, blue-white sky, banners."""
    r = random.Random(3604); wgrad(c, [(0, (90, 140, 230)), (.6, (190, 220, 255)), (1, (240, 240, 255))], -320, H + 320)
    c.drawPath(smooth([(140, 1320), (140, 640), (540, 260), (940, 640), (940, 1320)]), line((255, 210, 80), 60))
    c.drawPath(smooth([(140, 1320), (140, 640), (540, 260), (940, 640), (940, 1320)]), line((200, 140, 40), 14))
    for x in (-60, 1140): pillar(c, x, 300, 1330, 50, (250, 246, 236), (255, 200, 80))
    for x in (60, 1020):
        c.drawLine(x, 260, x, 620, line((150, 110, 60), 8)); c.drawPath(poly([(x, 270), (x + (90 if x < 540 else -90), 300), (x, 340)]), fill((230, 60, 60)))
    for i in range(14): x, y = r.uniform(-300, W + 300), r.uniform(1300, 1900); [c.drawCircle(x + q * 80, y - (2 - abs(q)) * 26, 110, fill((255, 255, 255), .95)) for q in range(-2, 3)]
    c.drawRect(R(-320, 1700, W + 320, H + 320), fill((255, 255, 255)))

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k):
    """A person; returns the hand of the front arm in screen space (for the water)."""
    k.setdefault("weapon", False); J = stand(c, who, n, x, T, s, d, y, **k); h = J["a1"][2]; return (x + h[0] * s * d, y + h[1] * s)
def drops(c, T, hx, hy_, a=1., seed=3610):
    """Water falling from the hand: blue-white drops in short arcs, around the hand only."""
    r = random.Random(seed)
    for i in range(14):
        ph = r.uniform(0, 1); u = (T * 1.4 + ph) % 1; vx = r.uniform(-120, 120)
        x = hx + vx * u; y = hy_ + 20 + 380 * u * u
        c.drawCircle(x, y, 9 - 4 * u, fill((200, 230, 255), .9 * a * (1 - u))); c.drawCircle(x - 2, y - 3, 3, fill((255, 255, 255), .9 * a * (1 - u)))
def kalash(c, x, y, k=1.):
    """A golden water pot on a small stand."""
    c.save(); c.translate(x, y); c.scale(k, k)
    shape(c, poly([(-60, 0), (60, 0), (40, -60), (-40, -60)]), (120, 70, 40), 5)
    shape(c, oval(0, -130, 70), (240, 180, 60), 5); shape(c, poly([(-34, -190), (34, -190), (44, -220), (-44, -220)]), (240, 180, 60), 5)
    for q in (-1, 0, 1): c.drawPath(poly([(q * 26, -220), (q * 26 + 30, -280), (q * 26 + 6, -224)]), fill((60, 140, 70)))
    c.drawLine(-60, -130, 60, -130, line((200, 60, 50), 8)); c.restore()
def broken(c, T, x, y, a=1.):
    """Scattered flowers and pearls of a torn garland, slowly falling and rolling (around her, never on her)."""
    r = random.Random(3611)
    for i in range(22):
        sx = x + r.uniform(-360, 360); y0 = y - r.uniform(200, 700); v = r.uniform(30, 70); yy = min(y + r.uniform(-10, 30), y0 + ((T * v + r.uniform(0, 400)) % 900))
        if abs(sx - x) < 150 and yy < y - 40: sx += 300 * (1 if sx > x else -1)
        rgb = r.choice([(255, 255, 250), (255, 180, 210), (250, 230, 180)])
        c.drawCircle(sx, yy, r.uniform(7, 11), fill(rgb, .85 * a))
def drum(c, x, y, k, hit):
    """A dundubhi: a big barrel drum on the clouds, its skin flashing when struck."""
    c.save(); c.translate(x, y); c.scale(k, k)
    shape(c, smooth([(-110, -60), (-130, 40), (-100, 140), (100, 140), (130, 40), (110, -60)]), (170, 40, 40), 6)
    for q in (-40, 50): c.drawLine(-125, q, 125, q, line((250, 200, 70), 12))
    shape(c, oval(0, -60, 110), mix((250, 230, 190), (255, 255, 255), hit), 5)
    if hit > .05: [c.drawCircle(0, -60, 120 + 80 * (1 - hit) + i * 40, line((255, 240, 180), 6, hit * (1 - i * .4))) for i in range(2)]
    c.restore()
def stick(T, f=1.6): u = (T * f) % 1; return max(0., 1 - u * 4)
def shake(c, t, a=6): c.translate(a * sin(t * 41), a * cos(t * 37))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .25; sx, sy = punchcam(t, [(e, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .1 * u; cam(c, z, 560, hy(z, G - 740, 430)); bg(c, "chhat", p_chhat, -40 * u)
    k = ss(t / .4)
    glow(c, 560, G - 420, 480, (255, 120, 50), .35 + .1 * sin(T * 5))
    h = P_(c, "nalkuber", "stand", 560, T, 1.0, -1, G, mood="angry", head=-8, a1u=40 + 52 * k, a1f=60 + 34 * k, lean=-4)
    drops(c, T, *h, a=k); vig(c)
def s_recap(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 600, hy(z, G - 720, 420)); bg(c, "shikhar", p_shikhar, -50 * u)
    k = ss((t - .3) / .6)
    P_(c, "ravan", "stand", 400 + 30 * u, T, .84, 1, G, mood="angry", head=-4, a1u=40 + 50 * k, a1f=60 + 30 * k)
    P_(c, "rambha", "namaste", 880, T, 1.08, -1, G, mood="sad", head=10 + 4 * sin(T * 6), lean=-6 + 3 * sin(T * 7))
    blossoms(c, T, 12, 3612); vig(c)
def s_niyam(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 520, hy(z, G - 740, 420)); bg(c, "kailash", p_kailash, 30 * u)
    P_(c, "ravan", "talk", 500, T, .92, 1, G, mood="happy", talk=tk.get("RV", 0), a1u=50 + 40 * sin(T * 1.6) ** 2, a1f=100 + 20 * sin(T * 2), head=-8 + 5 * sin(T * 1.3))
    vig(c)
def s_anyay(c, t, D, tk, T):
    u = ss(t / D); z = 1.25 + .08 * u; cam(c, z, 540, hy(z, G - 560, 520)); bg(c, "andhera", p_andhera, -30 * u)
    broken(c, T, 540, G + 10)
    P_(c, "rambha", "kneel", 560, T, 1.05, -1, G, mood="sad", head=30 + 3 * sin(T * 5), lean=20 + 3 * sin(T * 6), a1u=42, a1f=140, a2u=38, a2f=138)
    c.save(); c.resetMatrix(); c.drawPaint(fill((50, 0, 20), .25)); c.restore(); vig(c)
def s_charan(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 580, hy(z, G - 740, 420)); bg(c, "alaka", p_alaka, -30 * u)
    a = ss(t / (D * .55)); g = ss((t - D * .55) / .6)
    P_(c, "nalkuber", "stand", 860, T, 1.0, -1, G, mood="n", head=6 + 10 * g, a1u=30 + 30 * g, a1f=60 + 40 * g)
    if g < .01: walker(c, "rambha", 60 + 240 * a, T, 1.0, 1, G, 5, mood="sad", head=14, a1u=42, a1f=140, a2u=38, a2f=138)
    else: P_(c, "rambha", "namaste", 300, T, 1.0, 1, G, mood="sad", **B("namaste", "kneel", g, head=16 + 10 * g, a1u=42, a1f=140, a2u=38, a2f=138))
    vig(c)
def s_kya(c, t, D, tk, T):
    u = ss(t / D); z = 1.6 + .1 * u; cam(c, z, 600, hy(z, G - 740, 420)); bg(c, "alaka", p_alaka, 20 * u)
    P_(c, "nalkuber", "talk", 640, T, 1.0, -1, G, mood="sad", talk=tk.get("NK", 0), head=12 + 3 * sin(T * 1.5), a1u=60 + 20 * sin(T * 1.7), a1f=120)
    vig(c)
def s_apmaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.75 + .1 * u; cam(c, z, 520, hy(z, G - 560, 520)); bg(c, "alaka", p_alaka, -20 * u)
    P_(c, "rambha", "kneel", 520, T, 1.05, 1, G, mood="sad", talk=tk.get("RB", 0), head=-2 + 4 * sin(T * 6), lean=10 + 3 * sin(T * 7), a1u=42, a1f=140, a2u=38, a2f=138)
    petals(c, T, 6, 3613); vig(c)
def s_dhyaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 540, hy(z, G - 740, 420)); bg(c, "alaka", p_alaka, 30 * u)
    k = ss((t - D * .4) / 1.0)
    glow(c, 540, G - 420, 380 + 80 * k, mix((140, 210, 255), (255, 90, 50), k), .35)
    P_(c, "nalkuber", "namaste", 540, T, 1.0, 1, G, mood="n" if k < .5 else "angry", head=8 - 14 * k, lean=4 + 2 * sin(T * 2))
    vig(c)
def s_jal(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .08 * u; cam(c, z, 560, hy(z, G - 740, 420)); bg(c, "chhat", p_chhat, 40 * u)
    kalash(c, 240, G, 1.1)
    k = ss((t - .4) / .8); p = ss((t - D * .6) / .5)
    h = P_(c, "nalkuber", "stand", 600, T, 1.0, -1, G, mood="angry", head=4 - 10 * p, a1u=40 + 50 * k + 6 * p, a1f=70 + 24 * k + 10 * p)
    drops(c, T, *h, a=k, seed=3614); vig(c)
def s_shrap(c, t, D, tk, T):
    e = .3; sx, sy = punchcam(t, [(e, .7), (D * .6, .6)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.6 + .12 * u; cam(c, z, 560, hy(z, G - 740, 420)); bg(c, "chhat", p_chhat, -30 * u)
    k = ss((t - e) / .4)
    glow(c, 560, G - 430, 460, (255, 110, 40), .3 + .15 * k + .08 * sin(T * 7))
    P_(c, "nalkuber", "point", 560, T, 1.0, -1, G, mood="angry", talk=tk.get("NK", 0), head=-6 + 3 * sin(T * 2), a1u=60 + 34 * k + 4 * sin(T * 3), a1f=80 + 16 * k)
    vig(c)
def s_phool(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 540, hy(z, G - 740, 400)); bg(c, "megh", p_megh, -20 * u)
    drum(c, 230, 1250, .8, stick(T)); drum(c, 870, 1250, .8, stick(T + .3))
    P_(c, "brahma", "talk", 540, T, .95, 1, G - 60, mood="happy", weapon=True, a1u=100 + 20 * sin(T * 2), a1f=150, head=4 * sin(T * 1.3), shadow=False)
    petals(c, T, 26, 3615); blossoms(c, T, 14, 3616); vig(c)
def s_dar(c, t, D, tk, T):
    shake(c, t, 5 * (1 - ss(t / D)) + 1)
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 560, hy(z, G - 740, 420)); bg(c, "kailash", p_kailash, 40 * u)
    k = ss((t - .3) / .7)
    P_(c, "ravan", "stand", 560 - 60 * k, T, .92, 1, G, mood="sad", **B("stand", "block", .8 * k, head=10 + 4 * sin(T * 9)))
    c.save(); c.resetMatrix(); c.drawPaint(fill((20, 0, 40), .2 * k)); c.restore(); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.25 + .08 * u; cam(c, z, 560, hy(z, G - 760, 430)); bg(c, "swargdwar", p_swargdwar, -30 * u)
    k = ss((t - .4) / .8)
    for i, x in enumerate((180, 940)): P_(c, DEV[i], "guard", x, T + i, .78, 1 if x < 540 else -1, G - 20, weapon=True, mood="angry")
    glow(c, 560, G - 420, 420, (255, 230, 150), .25 + .15 * k)
    P_(c, "indra", "hero", 560, T, 1.04, 1, G, weapon=True, mood="angry", **B("hero", "roar", .4 * k, head=-6))
    vig(c)

N, RV, RB, NK = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (S, "-2%", "+6Hz"), (M, "+0%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "कुबेर के बेटे ने रावण को ऐसा श्राप दिया, कि उसका सिर सात टुकड़ों में फट सकता था!", "Kuber ke bete ne Ravan ko aisa *shrap* diya, ki uska sar *saat tukdon* mein phat sakta tha!", pad=.2),
 L("recap", "N", N, "कैलाश की चाँदनी रात में रावण ने रंभा का रास्ता रोका, और रंभा बोली, मैं आपकी बहू हूँ!", "Kailash ki chaandni raat mein Ravan ne Rambha ka rasta roka, aur Rambha boli, main aapki *bahu* hoon!", pad=.2),
 L("niyam", "RV", RV, "बहू? देवलोक का नियम है, अप्सराओं का कोई एक पति नहीं होता!", "Bahu? Devlok ka *niyam* hai, apsaraon ka koi ek *pati* nahi hota!", pad=.2),
 L("anyay", "N", N, "रावण ने उसकी एक न सुनी, और रंभा के साथ घोर अन्याय किया।", "Ravan ne uski ek na suni, aur Rambha ke saath ghor *anyaay* kiya.", pad=.3),
 L("charan", "N", N, "काँपती हुई रंभा नलकूबर के पास पहुँची, और हाथ जोड़कर उनके चरणों में गिर पड़ी।", "Kaanpti hui Rambha *Nalkuber* ke paas pahunchi, aur haath jodkar unke *charnon* mein gir padi.", pad=.2),
 L("kya", "NK", NK, "क्या हुआ, देवी? तुम मेरे चरणों में क्यों गिरी हो?", "Kya hua, devi? Tum mere *charnon* mein kyon giri ho?", pad=.2),
 L("apmaan", "RB", RB, "रावण ने मेरी एक न सुनी, और मेरा अपमान किया। मैं निर्बल थी, मुझे क्षमा कीजिए!", "Ravan ne meri ek na suni, aur mera *apmaan* kiya. Main *nirbal* thi, mujhe kshama kijiye!", pad=.2),
 L("dhyaan", "N", N, "यह सुनकर नलकूबर क्रोध से भर उठे, और ध्यान लगाकर उन्होंने पूरा सच जाना।", "Yeh sunkar Nalkuber *krodh* se bhar uthe, aur dhyaan lagaakar unhone poora *sach* jaana.", pad=.2),
 L("jal", "N", N, "फिर हाथ में जल लेकर उन्होंने अपने शरीर पर छिड़का, और रावण को कठोर श्राप दिया।", "Phir haath mein *jal* lekar unhone apne sharir par chhidka, aur Ravan ko kathor *shrap* diya.", pad=.2),
 L("shrap", "NK", NK, "अब अगर रावण ने किसी स्त्री से उसकी इच्छा के बिना ज़बरदस्ती की, तो उसके सिर के सात टुकड़े हो जाएँगे!", "Ab agar Ravan ne kisi stri se uski *ichha* ke bina zabardasti ki, to uske sar ke *saat tukde* ho jaayenge!", pad=.3),
 L("phool", "N", N, "आकाश में दुंदुभी बजी, फूल बरसे, और ब्रह्मा जी समेत सारे देवता प्रसन्न हुए।", "Aakash mein *dundubhi* baji, phool barse, aur Brahma ji samet saare devta *prasann* hue.", pad=.2),
 L("dar", "N", N, "श्राप सुनकर रावण के रोंगटे खड़े हो गए, और उसने ऐसी ज़बरदस्ती छोड़ दी।", "Shrap sunkar Ravan ke *rongte* khade ho gaye, aur usne aisi zabardasti *chhod* di.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण पहुँचा इंद्रलोक, और छिड़ा देवताओं और राक्षसों का महायुद्ध!", "Agle bhaag mein: Ravan pahuncha *Indralok,* aur chhida devtaon aur rakshason ka *mahayuddh!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, recap=1, niyam=1, anyay=0, charan=0, kya=0, apmaan=0, dhyaan=1, jal=2, shrap=3, phool=1, dar=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 233, 262, 294, 330, 349, 415]; r = random.Random(36)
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
        if n == "hook": au.add(f, s + .25, boom(1.0), .5)
        if n == "anyay": au.add(f, s + .3, boom(1.4), .35)
        if n == "charan": au.add(f, s + D * .55, thump(), .5)
        if n == "jal": chime(s + .5, .15); wh(s + .5, .12, 1.2)
        if n == "shrap": au.add(f, s + .3, boom(1.2), .55); au.add(f, s + D * .6, boom(1.0), .45)
        if n == "phool": [au.add(f, s + .2 + i / 1.6, boom(.5), .3) for i in range(int(D * 1.6))]; chime(s + .4, .2)
        if n == "dar": au.add(f, s + .3, boom(.8), .35)
        if n == "end": au.add(f, s + .3, boom(1.0), .4); chime(s + 1.2, .2)
if __name__ == "__main__": run("bhaag036", LINES, SH, ("RAMAYAN  |  BHAAG 36", "NALKUBER KA SHRAP"), mus, fx)
