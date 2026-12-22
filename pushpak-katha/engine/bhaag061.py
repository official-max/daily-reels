"""Ramayan bhaag 61 (Baal kaand, sarg 10): Sumantra tells how Rishyasringa was brought to King Lomapada's court. The
ministers propose a plan: the young sage, devoted to study and austerity and unacquainted with pleasure, can be brought
by lovely, beautifully attired women. The king approves. The women camp near the hermitage; one day the youth comes out
and sees them, richly dressed and singing sweetly. They ask: who are you, whose son, why do you live in the dark forest?
He answers: son of Vibhandaka, my name is Rishyasringa; come to my hermitage, and receives them with water, roots and
fruits. They give him sweets, which he takes for fruits; fearing the father's return they leave, and he is dejected.
Next day they take him with them; as the sage enters the city, Indra sends rain on Lomapada's land and the people
rejoice. The king meets him with reverence and arghya and gives him his daughter Shanta in marriage.
Script: scripts/061.md. Rishyashring, Lompad, Dashrath from the cast (unchanged); Shanta is a new cast design. The
minister and the singing women are nameless (factory). 60 fps.
    python engine/bhaag061.py preview   -> out/preview_bhaag061.jpg
    python engine/bhaag061.py           -> out/sample_bhaag061.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front
from bhaag001 import petals, seated
from bhaag034 import hy
from bhaag046 import leaves
from bhaag059 import dust, dim
from bhaag060 import p_tapovan, p_sookha, p_angsabha, drops
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("rishyashring", "Rishyashring"), ("lompad", "Lompad"), ("shanta", "Shanta")): rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("mantri", "sainik", 6101, crown="turban", top="robe", lower="long", cloth=(60, 110, 170), beard="moustache", weapon="none", age="adult")
GIRL = lambda n, sk, hair, crown, cl, eg, jw: dict(name=n, kind="human", sex="f", age="young", skin=sk, hair=hair, hair_rgb=[30, 20, 24], crown=crown, tilak="bindi",
                                                 eyes="kind", top="blouse", lower="saree", cloth=cl, edge=eg, jewel=jw, weapon="none", size=.86)
for k, sp in (("g1", GIRL("g1", [240, 200, 160], "long", "tiara", [230, 60, 90], [250, 210, 90], [250, 200, 70])),
              ("g2", GIRL("g2", [210, 160, 120], "braid", "none", [250, 170, 40], [40, 150, 130], [220, 60, 80])),
              ("g3", GIRL("g3", [228, 184, 140], "long", "none", [40, 160, 170], [250, 120, 170], [250, 220, 120]))):
    rig.CAST[k] = fa.make(sp)

# ---------------- things
G = GY + 40
def notes(c, T, x, y, n=5, seed=1):
    """Little music notes rising from the singers."""
    r = random.Random(seed)
    for i in range(n):
        ph = (T * .35 + r.random()) % 1; a = sin(pi * ph); nx = x + r.uniform(-120, 120) + 30 * sin(T * 2 + i); ny = y - 360 * ph
        rgb = r.choice([(255, 240, 160), (255, 200, 230), (200, 240, 255)])
        c.drawOval(R(nx - 13, ny - 9, nx + 13, ny + 9), fill(rgb, .9 * a)); c.drawLine(nx + 11, ny, nx + 11, ny - 46, line(rgb, 5, .9 * a))
        c.drawLine(nx + 11, ny - 46, nx + 30, ny - 36, line(rgb, 5, .9 * a))
def mithai(c, x, y, k=1.):
    """A leaf plate with sweets (laddoos and yellow pieces)."""
    c.drawOval(R(x - 110 * k, y - 22 * k, x + 110 * k, y + 22 * k), fill((60, 140, 60))); c.drawOval(R(x - 110 * k, y - 22 * k, x + 110 * k, y + 22 * k), line((30, 80, 30), 4))
    for i, (dx, dy, rgb) in enumerate(((-50, -18, (250, 170, 50)), (0, -24, (250, 200, 80)), (48, -16, (250, 170, 50)), (-24, -40, (240, 150, 40)), (26, -42, (255, 220, 120)))):
        shape(c, skia.Path().addCircle(x + dx * k, y + dy * k, 22 * k), rgb, 3)
def clouds(c, T, a):
    """Dark clouds gathering high in the sky (no rain yet)."""
    r = random.Random(6121)
    for i in range(7): x = r.uniform(-300, 1400) + 30 * sin(T * .4 + i); y = r.uniform(-160, 200); [c.drawCircle(x + q * 90, y - abs(q) * 20, 110, fill((80, 84, 110), .8 * a)) for q in range(-2, 3)]

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Anga in drought: the young rishi Rishyashring, big, facing us under the burning sun, hands folding; hot dust."""
    u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 760, 700)); bg(c, "sookha", p_sookha, 30 * u, -20 * u)
    front(c, "rishyashring", 540, y0, 1.12, T, sit=0, arms=("rest", "namaste", ss((t - .3) / .6)), mood="n", shadow=True)
    for i in range(3): dust(c, (T * 320 + i * 560) % 1700 - 300, y0 + 40, T + i, .9)
    vig(c)
def s_sabha(c, t, D, tk, T):
    """Lompad's court: the king, sad, on his throne facing us; a minister walks in and bows; the king looks up."""
    u = ss(t / D); z = 1.12 + .04 * u; cam(c, z, 560, hy(z, G - 720, 610)); bg(c, "ang", p_angsabha, -30 * u)
    seated(c, "lompad", T, x=720, s=.94, arms="knees" if t < D * .6 else "talk", talk=.25 * abs(sin(T * 5)) * (t > D * .6), mood="sad")
    w1 = D * .45
    if t < w1: walk(c, "mantri", -200, 260, t, 0, w1, 1.0, 1, G + 30, A=50, mood="n")
    else: g = ss((t - w1) / .4); stand(c, "mantri", "namaste", 260, T, 1.0, 1, G + 30, weapon=False, mood="n", head=12 * g, lean=8 * g)
    vig(c)
def s_yukti(c, t, D, tk, T):
    """Minister, close, explains the plan; cut: Lompad on the throne listens, nods and smiles."""
    cut = D * .6
    if t < cut:
        u = ss(t / cut); z = 1.4 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, 40 - 20 * u)
        front(c, "mantri", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("MA", 0), mood="n", shadow=True)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.3 + .06 * u; cam(c, z, 720, hy(z, G - 640, 640)); bg(c, "ang", p_angsabha, -20 * u)
        seated(c, "lompad", T, x=720, s=.94, arms="knees" if t2 < .5 else "abhay", mood="happy" if t2 > .3 else "n")
    vig(c)
def s_gaayika(c, t, D, tk, T):
    """The deep forest: three richly dressed women walk in singing; music notes rise; leaves drift."""
    u = ss(t / D); z = 1.1; cam(c, z, 520 + 60 * u, hy(z, G - 720, 610)); bg(c, "tapo", p_tapovan, 40 - 80 * u)
    for who, x0, x1, ph in (("g3", -560, 120, .4), ("g2", -380, 400, .2), ("g1", -200, 680, 0)):
        walk(c, who, x0, x1, t, ph, D * .75 + ph, .98, 1, G + 30, A=44, mood="happy")
    notes(c, T, 420, G - 520, 7, 6131); leaves(c, T, 8, 6132); vig(c)
def s_prashn(c, t, D, tk, T):
    """Rishyashring comes out and sees them for the first time; surprised he steps back; the women ask who he is."""
    u = ss(t / D); z = 1.14; cam(c, z, 540, hy(z, G - 720, 610)); bg(c, "tapo", p_tapovan, -40 * u)
    stand(c, "g2", "stand", 140, T + .7, .94, 1, G + 40, weapon=False, mood="happy", head=6 * sin(T * 1.7), a1u=30, a1f=70)
    stand(c, "g1", "talk", 330, T, .98, 1, G + 30, weapon=False, talk=tk.get("G", 0), mood="happy", a1u=50, a1f=90)
    if t < .8: walk(c, "rishyashring", 1100, 880, t, 0, .8, 1.0, -1, G + 30, A=46, mood="n")
    else: k = ss((t - .8) / .5); stand(c, "rishyashring", "stand", 880 + 30 * k, T, 1.0, -1, G + 30, weapon=False, mood="n", lean=-8 * k, head=-6 * k + 4 * sin(T * 1.5), a1u=20 + 14 * k, a1f=50 + 30 * k)
    notes(c, T, 260, G - 560, 3, 6133); vig(c)
def s_parichay(c, t, D, tk, T):
    """Rishyashring, close, facing us, answers warmly and invites them, his hands folding in welcome."""
    u = ss(t / D); z = 1.45 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "tapo", p_tapovan, 20 - 30 * u)
    arms = ("rest", "talk", ss(t / .4)) if t < D * .6 else ("talk", "namaste", ss((t - D * .6) / .4))
    front(c, "rishyashring", 540, y0, 1.0, T, sit=0, arms=arms, talk=tk.get("RI", 0), mood="happy", shadow=True)
    leaves(c, T, 6, 6134); vig(c)
def s_mithaai(c, t, D, tk, T):
    """At the hut: a woman kneels and offers a leaf plate of sweets; the rishi eats; cut: alone, he looks sad."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.2; cam(c, z, 560, hy(z, G - 640, 640)); bg(c, "tapo", p_tapovan, -60 * u)
        stand(c, "g1", "kneel", 290, T, .94, 1, G + 40, weapon=False, mood="happy", a1u=34, a1f=110, a2u=30, a2f=104, lean=10, head=8 * sin(T * 1.6))
        mithai(c, 560, G + 30, 1.0)
        stand(c, "rishyashring", "kneel", 830, T, .98, -1, G + 40, weapon=False, talk=.4 * abs(sin(T * 7)) * (t > cut * .4), mood="happy",
              head=10 + 8 * abs(sin(T * 2.4)), a1u=40, a1f=120, lean=12)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.3 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 640)); bg(c, "tapo", p_tapovan, 50 - 40 * u)
        dim(c, .25)
        front(c, "rishyashring", 540, y0, 1.04, T, sit=0, arms=("rest", "namaste", .3 + .2 * sin(T * 1.3)), mood="sad", shadow=True)
        leaves(c, T, 10, 6135)
    vig(c)
def s_barish(c, t, D, tk, T):
    """The women lead the rishi out of the forest into dry Anga; as he steps in, clouds roll and rain falls; he looks up."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.08; cam(c, z, 520 + 80 * u, hy(z, G - 720, 610)); bg(c, "sookha", p_sookha, -60 * u)
        walk(c, "g2", -100, 820, t, 0, cut, .94, 1, G + 40, A=44, mood="happy")
        walk(c, "g1", -320, 560, t, .1, cut, .96, 1, G + 30, A=44, mood="happy")
        walk(c, "rishyashring", -560, 260, t, .2, cut, 1.0, 1, G + 30, A=46, mood="n")
        for i in range(2): dust(c, (T * 300 + i * 700) % 1700 - 300, G + 60, T + i, .8)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 760, 620)); bg(c, "sookha", p_sookha, 20 * u)
        k = ss(t2 / .6); dim(c, .45 * k); drops(c, T, k)
        front(c, "rishyashring", 540, y0, 1.1, T, sit=0, arms=("rest", "abhay", ss((t2 - .4) / .5)), mood="happy", shadow=True)
    vig(c)
def s_vivah(c, t, D, tk, T):
    """Court: Lompad bows to the rishi with folded hands; cut: Rishyashring and Shanta side by side, petals fall."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.14; cam(c, z, 560, hy(z, G - 720, 610)); bg(c, "ang", p_angsabha, -30 * u)
        b = ss((t - .3) / .6)
        stand(c, "rishyashring", "stand", 200, T, 1.0, 1, G + 30, weapon=False, mood="happy", head=4 * sin(T * 1.5) + 6 * b, a1u=36, a1f=80)
        stand(c, "lompad", "namaste", 900, T, 1.02, -1, G + 30, weapon=False, mood="happy", head=10 * b, lean=10 * b)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.2 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "ang", p_angsabha, 30 - 40 * u)
        glow(c, 540, y0 - 420, 520, (255, 220, 150), .35)
        front(c, "rishyashring", 330, y0, 1.0, T, sit=0, arms=("rest", "namaste", ss(t2 / .5)), mood="happy", shadow=True)
        front(c, "shanta", 750, y0, 1.04, T + .6, sit=0, arms="namaste", mood="happy", shadow=True)
        petals(c, T, 20, 6141)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 11): King Dashrath walks into Lompad's court; Rishyashring greets him with folded hands."""
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 540, hy(z, G - 720, 620)); bg(c, "ang", p_angsabha, 20 - 30 * u)
    walk(c, "dashrath", -300, 250, t, 0, 2.2, 1.02, 1, G + 40, A=48, mood="happy")
    b = ss((t - 1.6) / .5)
    stand(c, "rishyashring", "namaste" if b > .1 else "stand", 830, T, 1.0, -1, G + 30, weapon=False, mood="happy", head=8 * b, lean=6 * b, a1u=30, a1f=70)
    petals(c, T, 12 * (t > 2), 6142); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "सोचो, एक ऋषि के आते ही सूखे देश में बारिश कैसे होने लगी?", "Socho, ek *rishi* ke aate hi sookhe desh mein *baarish* kaise hone lagi?", pad=.12),
 L("sabha", "N", (S, "+10%", "-2Hz"), "अंग देश में भयंकर सूखा था। राजा लोमपाद के मंत्रियों ने एक युक्ति बताई।", "Ang desh mein bhayankar *sookha* tha. Raja *Lompad* ke mantriyon ne ek *yukti* batayi.", pad=.12),
 L("yukti", "MA", (M, "+4%", "-6Hz"), "राजन, ऋष्यशृंग ने जंगल के बाहर कुछ नहीं देखा। सुंदर स्त्रियाँ उन्हें ले आएँगी!", "Rajan, *Rishyashring* ne jangal ke bahar kuch nahi dekha. Sundar *striyan* unhe le aayengi!", pad=.12),
 L("gaayika", "N", (S, "+6%", "+2Hz"), "रंगीन वस्त्रों में, मीठा गाती स्त्रियाँ जंगल पहुँचीं।", "Rangeen vastron mein, meetha *gaati* striyan *jangal* pahunchin.", pad=.12),
 L("prashn", "G", (S, "+6%", "+12Hz"), "तुम कौन हो? इस घने जंगल में क्यों रहते हो?", "Tum *kaun* ho? Is ghane *jangal* mein kyon rehte ho?", pad=.12),
 L("parichay", "RI", (M, "+0%", "+8Hz"), "मैं विभांडक का पुत्र ऋष्यशृंग हूँ। मेरे आश्रम चलिए!", "Main Vibhandak ka putra *Rishyashring* hoon. Mere *ashram* chaliye!", pad=.12),
 L("mithaai", "N", (S, "-4%", "+0Hz"), "स्त्रियों ने मिठाई दी, ऋषि ने उसे फल समझा! पिता के डर से वे लौट गईं, ऋषि उदास हो गए।", "Striyon ne *mithaai* di, rishi ne use *phal* samjha! Pita ke darr se woh laut gayin, rishi *udaas* ho gaye.", pad=.12),
 L("barish", "N", (S, "-4%", "+2Hz"), "अगले दिन वे ऋषि को अंग नगर ले आईं, और कदम पड़ते ही इंद्र ने बारिश बरसा दी!", "Agle din woh rishi ko *Ang* nagar le aayin, aur kadam padte hi *Indra* ne *baarish* barsa di!", pad=.15, pre=.5),
 L("vivah", "N", (S, "+2%", "+2Hz"), "राजा लोमपाद ने आदर से स्वागत किया, और बेटी शांता का विवाह उनसे कर दिया।", "Raja Lompad ne *aadar* se swagat kiya, aur beti *Shanta* ka *vivah* unse kar diya.", pad=.2),
 L("end", "N", (S, "+10%", "+2Hz"), "अगले भाग में: दशरथ ऋष्यशृंग को अयोध्या कैसे लाएँगे?", "Agle bhaag mein: *Dashrath* Rishyashring ko *Ayodhya* kaise laayenge?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, sabha=1, yukti=1, gaayika=0, prashn=1, parichay=0, mithaai=0, barish=3, vivah=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .18), (110, .12), (146.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(61)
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
        if n == "hook": wh(s + .1, .3, 1.2); au.add(f, s + .5, au.bell(659, 2.0), .18)
        if n == "sabha": au.add(f, s + D * .45, au.bell(523, 1.6), .14)
        if n == "yukti": au.add(f, s + D * .6, au.bell(784, 1.8), .16)
        if n == "gaayika":
            for k in range(4): au.add(f, s + .3 + k * .5, au.bell((587, 740, 880, 740)[k], 1.4), .1)
        if n == "prashn": au.add(f, s + .8, au.bell(988, 1.2), .12)
        if n == "parichay": au.add(f, s + D * .6, au.bell(659, 1.8), .12)
        if n == "mithaai": au.add(f, s + D * .55, au.bell(392, 2.4), .14)
        if n == "barish":
            c0 = s + D * .42; au.add(f, c0, boom(1.2), .5); au.add(f, c0 + .1, thump(), .4)
            au.add(f, c0 + .2, au.band(au.noise(D * .55), 800, 6000) * np.minimum(1, au.tarr(D * .55) / .4), .14)
        if n == "vivah":
            for k in range(3): au.add(f, s + D * .45 + .2 + k * .4, au.bell((784, 988, 1175)[k], 1.8), .1)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag061", LINES, SH, ("RAMAYAN  |  BHAAG 61", "RISHI AUR BAARISH"), mus, fx)
