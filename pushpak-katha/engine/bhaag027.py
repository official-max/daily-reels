"""Ramayan bhaag 27 (Uttar kaand, sarg 23b, second half): Ravan and King Bali. Bali asks Ravana to take up the shining,
jewelled disc lying there and come to his side; then he will tell about his bonds. Ravana, proud of his strength, cannot
move it; ashamed, he tries again, lifts it a little and falls senseless like a felled sala tree. His counsellors in
Pushpaka cry "Alas!". He rises, head bowed in shame. Bali: this is the ear-ring of one of my forbears; the other fell on
a mountain peak, the crown before an altar. (He tells of Hiranyakashipu and Nrsingha - left out here.) Ravana: I have
seen Kritanta (Death) and felt no fear; who is the one at the door? Bali: he is Hari, Narayana, protector of the three
worlds, dark as a blue cloud, bearer of discus and mace; he creates, preserves and destroys as Time; who remembers him is
freed from sin. Ravana, eyes red with anger, rushes out with raised weapons. Hari, mace in hand, thinks: in deference to
Brahma I shall not slay this sinner yet, and becomes invisible. Ravana finds no one, roars with joy and goes back the
way he came.
Script: scripts/027.md. Ravan, Prahasta, Bali and Vishnu from cast/ramayan.json (the being at the door is now shown in
full colour). 60 fps.
    python engine/bhaag027.py preview   -> out/preview_bhaag027.jpg
    python engine/bhaag027.py           -> out/sample_bhaag027.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, pillar, arch, lamp, throne, shadow_of
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank, chakra as sudarshan
from bhaag023 import deck, flash
from bhaag024 import fade, fy
from bhaag026 import p_sabha, p_dwaar, p_kaksh, p_mahal, chakra, guard, DX0, GOLDC, EMER
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- places, painted once (new for this part: the mountain peak, the altar, Hari's sky, the sun)
def kundal(c, x, y, r, a=1.):
    """The second jewelled ear-ring of Bali's forbear."""
    c.drawCircle(x, y, r, line((90, 50, 10), r * .42, a)); c.drawCircle(x, y, r, line(GOLDC, r * .3, a))
    for i in range(10): q = i / 10 * 2 * pi; c.drawCircle(x + cos(q) * r, y + sin(q) * r, r * .1, fill(((220, 30, 60), (40, 200, 140))[i % 2], a))
    c.drawPath(poly([(x, y + r * 1.1), (x + r * .25, y + r * 1.45), (x, y + r * 1.8), (x - r * .25, y + r * 1.45)]), fill((220, 30, 60), a))
def p_parvat(c):
    """A lonely mountain peak at dusk; the second ear-ring lies on its top."""
    r = random.Random(2701); wgrad(c, [(0, (30, 30, 80)), (.5, (200, 110, 110)), (.75, (250, 190, 120)), (1, (60, 40, 60))], -320, H + 320)
    cloudbank(c, r, 8, 300, 900, (240, 170, 160), .35)
    mountains(c, r, 1250, 260, (90, 70, 110), (230, 220, 240), 7)
    shape(c, poly([(-120, H + 320), (380, 900), (540, 820), (700, 900), (1200, H + 320)]), (110, 84, 110), 6)
    c.drawPath(poly([(440, 860), (540, 820), (640, 860), (580, 900), (500, 890)]), fill((240, 236, 250)))
    glow(c, 540, 700, 260, (255, 230, 150), .5); kundal(c, 540, 690, 100)
def p_vedi(c):
    """A stone altar in a ruined court; the fallen crown lies before it."""
    r = random.Random(2702); wgrad(c, [(0, (40, 24, 50)), (.6, (150, 90, 80)), (1, (50, 30, 40))], -320, H + 320)
    for x in (60, 1020): pillar(c, x, 300, 1300, 44, (140, 110, 110), (200, 160, 90))
    shape(c, poly([(-320, 520), (W + 320, 520), (W + 320, 560), (-320, 560)]), (120, 90, 90), 5)
    for k, (w, h) in enumerate(((330, 70), (260, 70), (190, 260))):
        y = 1300 - 70 * k - (0 if k < 2 else 190); shape(c, poly([(540 - w, y + (70 if k < 2 else 260)), (540 - w, y), (540 + w, y), (540 + w, y + (70 if k < 2 else 260))]), (170, 140, 130), 5)
    glow(c, 540, 920, 200, (255, 150, 60), .5); c.drawPath(smooth([(500, 970), (540, 880), (580, 970)]), fill((255, 170, 60)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((80, 60, 66)))
    for i in range(10): x = r.uniform(-300, W + 300); y = r.uniform(1340, 1800); shape(c, oval(x, y, r.uniform(30, 60), r.uniform(12, 22)), (70, 52, 58), 3)
def mukut(c, x, y, k):
    """The fallen golden crown, tipped on its side."""
    c.save(); c.translate(x, y); c.rotate(-14); c.scale(k, k)
    shape(c, poly([(-120, 0), (-130, -150), (-70, -90), (-40, -200), (0, -110), (40, -200), (70, -90), (130, -150), (120, 0)]), GOLDC, 7)
    shape(c, poly([(-124, 0), (-124, -40), (124, -40), (124, 0)]), (230, 160, 40), 5)
    for i, g in enumerate(((220, 30, 60), (40, 200, 140), (220, 30, 60))): c.drawCircle(-70 + i * 70, -20, 13, fill(g))
    c.restore()
def p_hari(c):
    """Hari's own sky: deep blue, stars, slow clouds, a band of dawn light below."""
    r = random.Random(2703); wgrad(c, [(0, (8, 10, 40)), (.55, (30, 50, 130)), (.85, (120, 120, 200)), (1, (30, 30, 80))], -320, H + 320)
    for i in range(140): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 1000), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    cloudbank(c, r, 10, 1150, 1500, (190, 200, 250), .5); cloudbank(c, r, 10, 1350, 1700, (230, 236, 255), .8)
def p_surya(c):
    """Teaser: the open sky in front of the blazing sun."""
    r = random.Random(2704); wgrad(c, [(0, (250, 120, 40)), (.5, (255, 190, 90)), (1, (200, 80, 40))], -320, H + 320)
    for i in range(24):
        q = i / 24 * 2 * pi; c.drawPath(poly([(380 + cos(q - .05) * 300, 560 + sin(q - .05) * 300), (380 + cos(q) * 760, 560 + sin(q) * 760), (380 + cos(q + .05) * 300, 560 + sin(q + .05) * 300)]), fill((255, 240, 160), .35))
    glow(c, 380, 560, 520, (255, 250, 200), .8); c.drawCircle(380, 560, 240, fill((255, 236, 140))); c.drawCircle(380, 560, 240, line((255, 160, 40), 10))
    cloudbank(c, r, 10, 1300, 1800, (255, 200, 150), .8)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def ravan_pull(c, x, T, k, y=GY + 30, s=1.04):
    """Ravan bent over the disc, both hands on it, straining (k = how hard)."""
    stand(c, "ravan", "crouch", x + 5 * k * sin(T * 40), T, s, -1, y, weapon=False, mood="angry", a1u=40 + 10 * k, a1f=70, a2u=50 + 10 * k, a2f=80, head=-10 * k)
def slump(c, x, T, k):
    """Ravan collapsed senseless on his knees, bent forward, arms hanging (k: 0 staggering -> 1 down)."""
    if k < .4: stand(c, "ravan", "stagger", x + 30 * k, T, 1.04, -1, GY + 30, weapon=False, mood="sad")
    else: stand(c, "ravan", "kneel", x + 40, 0., 1.04, -1, GY + 30, weapon=False, mood="sad", lean=46, head=36, a1u=-6, a1f=0, a2u=-4, a2f=0)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D - .6, 1.2)], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.24 + .08 * u; cam(c, z, 520, fy(z) - 150); bg(c, "sabha", p_sabha, -30 * u)
    fall = ss((t - (D - .8)) / .5); lift = 30 * ss((t - .6) / (D - 1.6)) * (1 - fall)
    chakra(c, 330, GY - 160 - lift, 170, T)
    if fall <= 0: ravan_pull(c, 640, T, 1)
    else: slump(c, 640, T, fall)
    flash(c, t, D - .6, .4); vig(c)
def s_chunauti(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .08 * u; cam(c, z, 520, fy(z) - 190); bg(c, "sabha", p_sabha, 40 - 30 * u)
    pt = ss((t - D * .35) / .4)
    stand(c, "bali", "talk" if pt < .5 else "point", 420, T, 1.04, 1, GY + 30, weapon=False, mood="happy", talk=tk.get("BL", 0), a1u=60 + 30 * pt + 20 * sin(T * 1.8) * (1 - pt), a1f=110 - 20 * pt, head=3 * sin(T * 1.3))
    chakra(c, 860, GY - 150, 150, T)
    petals(c, T, 10, 2701); vig(c)
def s_koshish(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 560, fy(z) - 150); bg(c, "sabha", p_sabha, -20 * u)
    walk = ss(t / 1.2); k = ss((t - 1.2) / .4)
    chakra(c, 330, GY - 160, 170, T)
    if walk < 1: stand(c, "ravan", "run", 900 - 260 * walk, T * 1.3, 1.04, -1, GY + 30, weapon=False, mood="happy")
    else: ravan_pull(c, 640, T, k)
    embers(c, T, 10, (255, 200, 120)); vig(c)
def s_girna(c, t, D, tk, T):
    e = D * .62; sx, sy = punchcam(t, [(e + .3, 1.3)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.26 - .1 * u; cam(c, z, 560, fy(z) - 150); bg(c, "sabha", p_sabha, 20 * u)
    lift = 70 * ss((t - .8) / (e - .8)); fall = ss((t - e) / .5)
    chakra(c, 330, GY - 160 - lift * (1 - fall), 170, T)
    if fall <= 0: stand(c, "ravan", "crouch", 640 + 7 * sin(T * 44), T, 1.04, -1, GY + 30 - lift * .4, weapon=False, mood="angry", a1u=60 + lift * .8, a1f=80, a2u=70 + lift * .8, a2f=90, head=-12)
    else: slump(c, 640, T, fall)
    flash(c, t, e + .3, .5); vig(c)
def s_mantri(c, t, D, tk, T):
    h = D * .5
    if t < h:
        q = ss(t / h); z = 1.25 + .06 * q; cam(c, z, 540, fy(z) - 220); bg(c, "mahal", p_mahal, -30 * q)
        deck(c, 540, 1060, 1.0, T, "roar", 0, 1, who="prahasta", mood="sad", head=-10)
    else:
        q = ss((t - h) / (D - h)); z = 1.35; cam(c, z, 600, fy(z) - 160); bg(c, "sabha", p_sabha, 20 - 20 * q)
        chakra(c, 380, GY - 160, 170, T)
        up = ss((t - h - .2) / .9)
        stand(c, "ravan", "kneel" if up < .5 else "stand", 760, T, 1.04, -1, GY + 30, weapon=False, mood="sad", head=26)
    vig(c)
def s_kundal(c, t, D, tk, T):
    h = D * .5
    if t < h:
        q = ss(t / h); z = 1.05 + .2 * q; cam(c, z, 540, 760 + 40 * q); bg(c, "parvat", p_parvat, -20 * q)
        sparkle(c, T, 10, 2705, 380, 700, 540, 860)
    else:
        q = ss((t - h) / (D - h)); z = 1.1 + .12 * q; cam(c, z, 540, 1000); bg(c, "vedi", p_vedi, 20 - 30 * q)
        mukut(c, 540 + 20 * sin(T), 1360, 1.2); sparkle(c, T, 8, 2706, 340, 740, 1100, 1300)
    vig(c)
def s_prashn(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 620, fy(z) - 190); bg(c, "sabha", p_sabha, -60 + 30 * u)
    k = ss((t - D * .55) / .4)
    stand(c, "ravan", "hero" if k < .5 else "point", 680, T, 1.04, -1, GY + 30, weapon=False, mood="angry" if k < .5 else "n", talk=tk.get("RV", 0), head=-6 + 4 * sin(T * 1.4))
    embers(c, T, 12, (255, 200, 120)); vig(c)
def s_hari(c, t, D, tk, T):
    u = ss(t / D); z = 1.06 + .3 * u; cam(c, z, DX0 - 40, fy(z) - 220 * u); bg(c, "dwaar", p_dwaar, -20 * u)
    k = ss((t - .4) / 1.4)
    if k < 1: guard(c, DX0 + 30, GY + 30, 1.32, T, n="hero")
    fade(c, k, lambda: stand(c, "vishnu", "hero", DX0 + 30, T, 1.32, -1, GY + 30, weapon=True, mood="n", talk=0, head=-4))
    sparkle(c, T, 10, 2707, DX0 - 320, DX0 + 320, 300, 700); vig(c)
def s_mahima(c, t, D, tk, T):
    u = ss(t / D); z = 1.34 + .08 * u; cam(c, z, 500, fy(z) - 200); bg(c, "hari", p_hari, -30 * u, 10 * u)
    stand(c, "vishnu", "hero", 560, T, 1.12, 1, GY + 30 + 8 * sin(T * 1.6), weapon=True, mood="n", shadow=False, a2u=150, a2f=170)
    sudarshan(c, 560 - 250 * 1.12, GY + 30 - 700 * 1.12 + 10 * sin(T * 2), .9, T)
    vig(c)
def s_krodh(c, t, D, tk, T):
    u = ss(t / D); z = 1.22; cam(c, z, 540, fy(z) - 130); bg(c, "kaksh", p_kaksh, 160 - 320 * u)
    stand(c, "ravan", "wind" if t < .9 else "run", 640 - 200 * ss((t - .9) / (D - .9)), T * 1.6, 1.06, 1, GY + 30, weapon=True, mood="angry")
    embers(c, T, 16, (255, 140, 60)); vig(c)
def s_antardhan(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, DX0 - 120, fy(z) - 160); bg(c, "dwaar", p_dwaar, -10 * u)
    gone = ss((t - D * .55) / (D * .35))
    if gone < 1: fade(c, 1 - gone, lambda: stand(c, "vishnu", "stand", DX0 + 130, T, 1.28, -1, GY + 30, weapon=True, mood="n", head=-6))
    sparkle(c, T, 8 + int(16 * gone * (1 - gone) * 4), 2708, DX0 - 200, DX0 + 300, 300 + 400 * gone, 1200)
    rin = ss((t - .3) / 1.6)
    stand(c, "ravan", "run" if rin < 1 else "guard", -300 + 320 * rin, T * 1.5, 1.04, 1, GY + 30, weapon=True, mood="angry")
    vig(c)
def s_laut(c, t, D, tk, T):
    h = D * .45
    if t < h:
        sx, sy = punchcam(t, [(.3, 1.)], amp=14); c.translate(sx, sy)
        q = ss(t / h); z = 1.3 + .08 * q; cam(c, z, DX0 - 180, fy(z) - 180); bg(c, "dwaar", p_dwaar, 10 * q)
        stand(c, "ravan", "roar", DX0 - 80, T, 1.06, 1, GY + 30, weapon=True, mood="happy")
    else:
        q = ss((t - h) / (D - h)); z = 1.0; cam(c, z, 540, 960); bg(c, "mahal", p_mahal, -40 * q)
        deck(c, 520 + 360 * q, 1360 - 160 * q, .85 - .25 * q, T, "hero", 0, 1, mood="happy", tilt=-6 * q)
        sparkle(c, T, 10, 2709, 100, 980, 300, 1200)
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 960); bg(c, "surya", p_surya, 0, -20 * u)
    deck(c, 720, 1420 - 40 * u, .92, T, "roar", 0, -1, mood="angry", tilt=2)
    vig(c)

N, RV, BL = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-10%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "एक कुंडल उठाने गया रावण, और बेहोश होकर गिर पड़ा!", "Ek *kundal* uthaane gaya Ravan, aur *behosh* hokar gir pada!", pad=.2),
 L("chunauti", "BL", BL, "यह चमकता चक्र उठाओ, और मेरे पास आओ। फिर मैं तुम्हें अपने बंधन की बात बताऊँगा!", "Ye *chamakta chakra* uthao, aur mere paas aao. Phir main tumhe apne *bandhan* ki baat bataunga!", pad=.2),
 L("koshish", "N", N, "बल के घमंड में रावण ने चक्र पकड़ा, पर वह हिला तक नहीं!", "Bal ke *ghamand* mein Ravan ne chakra pakda, par wah *hila tak nahi!*", pad=.2),
 L("girna", "N", N, "शर्म से उसने फिर ज़ोर लगाया। चक्र ज़रा उठा, और रावण कटे पेड़ की तरह बेहोश गिर पड़ा!", "Sharm se usne phir zor lagaaya. Chakra zara utha, aur Ravan *kate ped* ki tarah behosh gir pada!", pad=.2),
 L("mantri", "N", N, "पुष्पक में बैठे मंत्री चिल्लाए, हाय हाय! होश आने पर रावण सिर झुकाए उठा।", "Pushpak mein baithe mantri chillaaye, *haay haay!* Hosh aane par Ravan *sir jhukaaye* utha.", pad=.2),
 L("kundal", "BL", BL, "यह मेरे पूर्वज का कुंडल है। दूसरा पर्वत की चोटी पर गिरा, और मुकुट वेदी के आगे!", "Ye mere *poorvaj* ka kundal hai. Doosra *parvat* ki choti par gira, aur *mukut* vedi ke aage!", pad=.2),
 L("prashn", "RV", RV, "मैंने यमराज को भी देखा, मुझे डर नहीं लगा। पर द्वार पर खड़ा वह कौन है?", "Maine *Yamraj* ko bhi dekha, mujhe dar nahi laga. Par dwaar par khada wo *kaun hai?*", pad=.2),
 L("hari", "BL", BL, "वे श्री हरि नारायण हैं, तीनों लोकों के रक्षक! नीले मेघ जैसे श्याम, चक्र और गदा धारी।", "Ve *Shri Hari Narayan* hain, teeno lokon ke *rakshak!* Neele megh jaise shyam, chakra aur gada dhaari.", pad=.2),
 L("mahima", "N", N, "वही सृष्टि रचते, पालते और मिटाते हैं। उनका स्मरण पाप मिटा देता है।", "Wahi srishti *rachte, paalte* aur mitaate hain. Unka *smaran* paap mita deta hai.", pad=.2),
 L("krodh", "N", N, "पर रावण की आँखें क्रोध से लाल हो गईं, और वह हथियार उठाकर बाहर दौड़ा!", "Par Ravan ki aankhen *krodh* se laal ho gayin, aur wah *hathiyaar* uthaakar bahar dauda!", pad=.2),
 L("antardhan", "N", N, "हरि ने सोचा, ब्रह्मा जी के मान के लिए अभी इसे नहीं मारूँगा, और वे अंतर्धान हो गए।", "Hari ne socha, *Brahma ji* ke maan ke liye abhi ise nahi maarunga, aur ve *antardhaan* ho gaye.", pad=.2),
 L("laut", "N", N, "खाली द्वार देखकर रावण खुशी से गरजा, और जिस रास्ते आया था, उसी से लौट गया।", "*Khaali dwaar* dekhkar Ravan khushi se *garja*, aur jis raaste aaya tha, usi se laut gaya.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण ने सूर्य देव को ललकारा!", "Agle bhaag mein: Ravan ne *Surya dev* ko *lalkaara!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, chunauti=1, koshish=2, girna=3, mantri=1, kundal=0, prashn=1, hari=2, mahima=0, krodh=3, antardhan=2, laut=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .24), (73.5, .15), (98, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .11 * q + f))
    sc = [196, 220, 247, 294, 330, 392]; r = random.Random(27)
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
        if n == "hook": au.add(f, s + D - .6, boom(1.2), .6); [au.add(f, s + .4 + i * .4, thump(50, .4, 8), .3) for i in range(int((D - 1) / .4))]
        if n == "chunauti": chime(s + .3, .2)
        if n == "koshish": [au.add(f, s + 1.3 + i * .4, thump(50, .4, 8), .3) for i in range(int((D - 1.4) / .4))]
        if n == "girna": au.add(f, s + D * .62 + .3, boom(1.4), .7)
        if n == "mantri": wh(s + .1, .2, .8)
        if n == "kundal": chime(s + .3, .2); chime(s + D * .5, .15)
        if n == "hari": chime(s + .4, .25); au.add(f, s + .4, boom(1.5), .25)
        if n == "mahima": [au.add(f, s + .5 + i * 1.2, au.bell(1568, 1.2), .08) for i in range(int(D / 1.2))]
        if n == "krodh": au.add(f, s + .8, clang(), .25)
        if n == "antardhan": wh(s + D * .55, .3, 1.5); chime(s + D * .6, .2)
        if n == "laut": au.add(f, s + .3, boom(1.2), .5); wh(s + D * .45, .35, 1.6)
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + .6, boom(1.4), .4)
if __name__ == "__main__": run("bhaag027", LINES, SH, ("RAMAYAN  |  BHAAG 27", "BALI KI CHUNAUTI"), mus, fx)
