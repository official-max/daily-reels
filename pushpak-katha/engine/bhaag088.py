"""Ramayan bhaag 88 (Baal kaand, sarg 37): while Mahadeva practised austerity with Uma, the devas led by Agni went to
Brahma: "you made Mahadeva our leader, but he has retired to the Himalaya; do what ought to be done." Brahma: "the curse
of Uma is irrevocable, but Agni will cause Ganga to bear a son who will destroy the enemies of the gods; Uma will look on
her sister's son as her own." The gods circled Kailash and begged Agni; Agni went to Ganga: "let us beget a son, it is the
wish of the gods." Ganga received his splendour, then said: "I cannot bear this ever-increasing splendour; my body burns
like fire, my mind is agitated, I am afraid." Agni: "place it near the Himalaya." Falling on the earth it became the
purest gold; things near it became silver, the far ones copper, the baser parts zinc and lead; the mountains, forests,
grass and creepers near by became gold - that is why gold (jatarupa) shines like fire. From that splendour Kumara was
born. The devas engaged the Krittikas to nurse him; they named him Kartikeya; with six mouths he drank the milk of the six
nurses; still an infant, he challenged the demons, and the gods made him their commander-in-chief.
Family-safe telling: only "tej" (divine energy), as in the script.
Script: scripts/088.md. Vishvamitra, Brahma, Indra, Agni, Ganga, Kartikeya from the cast (unchanged); Sagar is new in the
cast (teaser; he leads sarg 38-44). The six Krittikas are nameless nurses (defined here, not in the cast).
    python engine/bhaag088.py preview   -> out/preview_bhaag088.jpg
    python engine/bhaag088.py           -> out/sample_bhaag088.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front
from bhaag001 import throne, seated, p_sabha
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag085 import p_himgiri, faded
from bhaag087 import p_brahmalok, p_swarn, lotus, sway
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Brahma", "Indra", "Agni", "Ganga", "Kartikeya", "Sagar"):
    rig.CAST[n.lower()] = fa.make(BY[n])
KR = [(220, 50, 90), (240, 150, 40), (90, 60, 170), (40, 150, 120), (230, 90, 50), (200, 60, 160)]
for i, k in enumerate(KR):
    rig.CAST[f"krittika{i}"] = fa.make(dict(name=f"Krittika {i + 1}", kind="human", sex="f", age="young", skin=[236, 190, 150], hair="braid",
                                            hair_rgb=[30, 20, 24], crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=list(k),
                                            edge=[250, 210, 90], jewel=[250, 240, 220], weapon="none", pose="namaste", size=.88))

# ---------------- places, painted once
G = GY + 40
def p_divya(c):
    """The heavenly Ganga: a rose-gold sky, white cloud hills on both sides, a broad shining river of light-blue water
    running back between them (the water is drawn per shot with look.water)."""
    r = random.Random(8811); wgrad(c, [(0, (90, 90, 180)), (.35, (240, 180, 200)), (.55, (255, 226, 200)), (1, (230, 200, 190))], -320, H + 320)
    glow(c, 540, 820, 520, (255, 246, 226), .55)
    cloudbank(c, r, 6, 280, 700, (255, 240, 246), .5, .7, 1.3)
    for i in range(12):
        x = r.choice([r.uniform(-300, 200), r.uniform(880, 1380)]); y = r.uniform(900, 1150); k = r.uniform(110, 200)
        c.drawCircle(x, y, k, fill(mix((255, 250, 252), (236, 226, 240), r.random())))
    c.drawRect(R(-320, 1080, W + 320, H + 320), fill((236, 220, 226)))
def p_dhatu(c):
    """The land where the energy fell: gold mountains far back, then hills of copper, and in front rocks and ground of
    silver, all shining."""
    r = random.Random(8812); wgrad(c, [(0, (150, 70, 50)), (.4, (250, 180, 90)), (.6, (255, 220, 150)), (1, (200, 200, 210))], -320, H + 320)
    glow(c, 540, 780, 480, (255, 240, 190), .5)
    mountains(c, r, 960, 440, (230, 170, 50), (255, 236, 150), 6)
    mountains(c, r, 1140, 240, (190, 100, 60), (236, 150, 100), 9)
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((196, 200, 212)))
    for i in range(26):
        x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); w = r.uniform(40, 110) * (.6 + (y - 1250) / 900)
        c.drawPath(smooth([(x - w, y), (x - w * .7, y - w * .7), (x + w * .2, y - w * .9), (x + w, y)]), fill(mix((226, 230, 240), (170, 176, 190), r.random())))
        c.drawLine(x - w * .4, y - w * .6, x, y - w * .8, line((255, 255, 255), 4, .8))

# ---------------- things
def orb(c, x, y, rr, T, a=1.):
    """The divine energy: a ball of golden fire with a soft glow (the one glow of the shot)."""
    if a <= 0: return
    glow(c, x, y, rr * 3, (255, 190, 80), .55 * a)
    c.drawCircle(x, y, rr * (1 + .08 * sin(T * 9)), fill((255, 214, 100), a)); c.drawCircle(x, y, rr * .6, fill((255, 250, 220), a))
def shimmer(c, T, y0, y1, a=1.):
    """A slow band of light sweeping across shining metal."""
    x = -400 + ((T * 260) % 1900)
    c.drawPath(poly([(x, y0), (x + 120, y0), (x - 80, y1), (x - 200, y1)]), fill((255, 255, 255), .16 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ganga, big, facing us over the heavenly river, her kamandal in hand; a golden fire-light swells around her
    (why does gold shine like fire?)."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .06 * u; y0 = G - 140; cam(c, z, 540, y0 - 470 / z); bg(c, "divya", p_divya, -20 * u, -100)
    glow(c, 540, y0 - 400, 400 + 120 * u + 30 * sin(T * 5), (255, 160, 50), .5 + .25 * u)
    front(c, "ganga", 540, y0, 1.14, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .6)), mood="sad" if t > D * .6 else "n", shadow=False)
    look.water(c, y0 + 30, y0, (60, 120, 170))
    flash(c, t, .05, .3, (255, 220, 160)); vig(c)
def s_sharan(c, t, D, tk, T):
    """Brahmalok: Brahma sits on his lotus, facing us; Indra and Agni walk in and join their palms before him."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .06 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 760, 600)); bg(c, "brahmalok", p_brahmalok, 20 * u, 0)
    lotus(c, 820, y0 - 10, 220)
    front(c, "brahma", 820, y0 - 30, 1.0, T, sit=1, arms=("knees", "abhay", ss((t - D * .75) / .5)), mood="n", shadow=False)
    walk(c, "agni", -200, 170, t, 0., 1.6, .92, 1, y0 + 20, n="namaste", mood="sad", weapon=False)
    walk(c, "indra", -20, 430, t, .1, 1.8, .96, 1, y0 + 30, n="namaste", mood="sad", weapon=False)
    vig(c)
def s_var(c, t, D, tk, T):
    """Close on Brahma: he raises his hand and promises a son who will destroy the enemies of the gods."""
    look.sun(a=0); u = ss(t / D); z = 1.4 + .1 * u; y0 = G + 20; cam(c, z, 540 + 20 * sin(u * pi), hy(z, y0 - 800, 620)); bg(c, "brahmalok", p_brahmalok, -20 * u, 20)
    glow(c, 540, y0 - 460, 420 + 20 * sin(T * 2), (255, 236, 190), .4)
    lotus(c, 540, y0 + 20, 260)
    front(c, "brahma", 540, y0, 1.02, T, sit=1, arms=("knees", "abhay", ss((t - .2) / .5)), talk=tk.get("BR", 0), mood="happy", shadow=False)
    vig(c)
def s_saunp(c, t, D, tk, T):
    """The heavenly river: Agni walks up to Ganga; at the request of the gods a ball of golden energy floats from his
    hands to her, and the light settles around her."""
    look.sun(a=0); u = ss(t / D); z = 1.04 + .05 * u; y0 = G - 60; cam(c, z, 560, hy(z, y0 - 760, 600)); bg(c, "divya", p_divya, -20 * u, -40)
    k = ss((t - 1.6) / 1.4)
    stand(c, "ganga", "namaste", 850, T, .96, -1, y0, weapon=False, mood="n" if k < .9 else "sad", head=4 * sin(T * 1.2) + 8 * k)
    walk(c, "agni", -260, 250, t, 0., 1.5, 1.0, 1, y0 + 10, n="namaste", mood="n", weapon=False)
    look.water(c, y0 + 30, y0, (60, 120, 170))
    if 0 < k < 1: orb(c, 340 + 420 * k, y0 - 520 - 60 * sin(k * pi), 26, T)
    if k >= 1: glow(c, 850, y0 - 420, 330 + 30 * sin(T * 4), (255, 180, 70), .4)
    vig(c)
def s_dard(c, t, D, tk, T):
    """Close on Ganga, afraid: the fire-light around her grows and trembles; she cannot bear the energy."""
    look.sun(a=0); sx, sy = 5 * sin(T * 31), 4 * sin(T * 27); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .1 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 780, 620)); bg(c, "divya", p_divya, 20 * u, 30)
    c.drawPaint(fill((200, 80, 20), .12 + .1 * u))
    glow(c, 540, y0 - 430, 420 + 80 * u + 40 * sin(T * 7), (255, 140, 40), .45 + .15 * u)
    front(c, "ganga", 540, y0, 1.06, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("GA", 0), mood="sad", shadow=False)
    vig(c)
def s_sona(c, t, D, tk, T):
    """Agni, close, tells her to place it near the Himalaya; cut: the ball of energy comes down onto the snowy mountain
    and where it lands everything turns to gold, spreading out in a ring."""
    cut = D * .34
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.36 + .06 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 800, 620)); bg(c, "divya", p_divya, -10 * u, 30)
        front(c, "agni", 540, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss(t / .4)), mood="n", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.0 + .08 * u; cam(c, z, 540, 1040); bg(c, "himgiri", p_himgiri, 0, -20 * u)
        land = .9; k = ss((q - land) / 1.6)
        if k > 0:
            c.save(); p = skia.Path(); p.addCircle(540, 1290, 30 + 1500 * k); c.clipPath(p, doAntiAlias=True); bg(c, "swarn", p_swarn, 0, 0); c.restore()
        if q < land: orb(c, 540, -200 + 1490 * ss(q / land), 40, T)
        else: glow(c, 540, 1290, 260 + 200 * k, (255, 220, 120), .6 * (1 - .6 * k))
        flash(c, q, land, .45, (255, 236, 180))
    vig(c)
def s_dhatu(c, t, D, tk, T):
    """Pan over the changed land: silver rocks close by, copper hills behind, gold mountains far back; golden grass and
    reeds sway; a band of light sweeps over the metal."""
    look.sun(a=0); u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 480 + 140 * u, 1080); bg(c, "dhatu", p_dhatu, -60 + 120 * u, 0)
    shimmer(c, T, 700, 1500)
    look.particles(c, "dust", T, 24, (-100, 300, 1180, 1500), 881); vig(c)
def s_kumar(c, t, D, tk, T):
    """Payoff: the golden mountains glow like fire (that is why gold shines like fire); in the light the young Kumar
    Kartikeya appears, facing us, and raises his hand."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.06 + .14 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 700, 620 + 60 * (1 - u))); bg(c, "swarn", p_swarn, 20 * u, 10)
    shimmer(c, T * .8, 300, 1300)
    k = ss((t - D * .45) / .8)
    glow(c, 540, y0 - 380, 380 + 40 * sin(T * 2.4), (255, 200, 90), .3 + .35 * k)
    faded(c, k, lambda: front(c, "kartikeya", 540, y0, 1.2, T, sit=0, arms=("rest", "abhay", ss((t - D * .65) / .5)), mood="happy", shadow=False))
    flash(c, t, D * .45, .35, (255, 240, 200)); vig(c)
def s_senapati(c, t, D, tk, T):
    """The six Krittikas stand around the little Kartikeya with joined palms and bend to him; cut: Kartikeya, big, with
    his staff, raises his hand while Indra and Agni bow to him as their commander."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.0 + .06 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 700, 640)); bg(c, "divya", p_divya, 20 * u, -10)
        glow(c, 540, y0 - 220, 230 + 20 * sin(T * 3), (255, 220, 140), .45)
        for i, x in enumerate((-30, 120, 270)):
            b = .5 + .5 * sin(T * 1.4 + i); stand(c, f"krittika{i}", "namaste", x, T + i * .5, .78 + .04 * i, 1, y0 - 20 + i * 14, weapon=False, mood="happy", lean=4 + 6 * b, head=6 + 8 * b)
        for i, x in enumerate((1110, 960, 810)):
            b = .5 + .5 * sin(T * 1.4 + i + 2); stand(c, f"krittika{i + 3}", "namaste", x, T + i * .6, .78 + .04 * i, -1, y0 - 20 + i * 14, weapon=False, mood="happy", lean=4 + 6 * b, head=6 + 8 * b)
        front(c, "kartikeya", 540, y0 + 20, .62, T, sit=0, arms=("rest", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.02 + .08 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 800, 600)); bg(c, "brahmalok", p_brahmalok, -20 * u, 0)
        look.sun(a=0); flash(c, q, .03, .3, (255, 240, 220))
        glow(c, 540, y0 - 440, 400 + 30 * sin(T * 2), (255, 220, 150), .4)
        b = ss(q / .8)
        stand(c, "agni", "namaste", 175, T + .6, .86, 1, y0 + 10, weapon=False, mood="happy", lean=4 + 8 * b, head=6 + 14 * b)
        stand(c, "indra", "namaste", 910, T, .9, -1, y0 + 20, weapon=False, mood="happy", lean=4 + 8 * b, head=6 + 14 * b)
        front(c, "kartikeya", 540, y0, 1.02, T, sit=0, arms=("rest", "abhay", ss((q - .3) / .5)), mood="happy", shadow=False)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 38): Ayodhya's court; King Sagar, Ram's ancestor, sits on the throne facing us, thoughtful."""
    u = ss(t / D); z = 1.06 + .12 * u; cam(c, z, 540, 1010 - 20 * u); bg(c, "sabha", p_sabha)
    seated(c, "sagar", T, 540, .96, arms=("knees", "abhay", ss((t - .8) / .6)), mood="n")
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-6%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "सोना आग जैसा क्यों चमकता है? इसका राज़ एक देवी के पास था!", "*Sona* aag jaisa kyon chamakta hai? Iska *raaz* ek devi ke paas tha!", pad=.1),
 L("sharan", "VM", VM, "राम, उमा के श्राप से देवता संतानहीन थे, तो वे ब्रह्मा जी की शरण गए।", "Ram, Uma ke *shraap* se devta santaanheen the, to woh *Brahma* ji ki sharan gaye.", pad=.1),
 L("var", "BR", (M, "-8%", "-14Hz"), "अग्नि, गंगा से एक पुत्र पाएँगे, जो देवताओं के शत्रुओं का नाश करेगा!", "*Agni*, Ganga se ek putra paayenge, jo devtaon ke *shatruon* ka naash karega!", pad=.15),
 L("saunp", "N", (S, "+6%", "+2Hz"), "देवताओं की विनती पर अग्नि ने अपना तेज गंगा देवी को सौंप दिया।", "Devtaon ki vinti par Agni ne apna *tej* *Ganga* Devi ko saunp diya.", pad=.1),
 L("dard", "GA", (S, "+10%", "+4Hz"), "देव, यह बढ़ता तेज मैं सह नहीं पा रही! मेरा शरीर आग जैसा जल रहा है!", "Dev, yeh badhta *tej* main sah nahi pa rahi! Mera sharir *aag* jaisa jal raha hai!", pad=.15),
 L("sona", "N", (S, "+8%", "+2Hz"), "अग्नि के कहने पर गंगा ने तेज हिमालय के पास रखा, और वह बन गया शुद्ध सोना!", "Agni ke kehne par Ganga ne tej *Himalaya* ke paas rakha, aur woh ban gaya shuddh *sona*!", pad=.15),
 L("dhatu", "N", (S, "+4%", "+2Hz"), "पास की चीज़ें चाँदी बनीं, दूर की ताँबा, और घास, बेलें, पहाड़ सब सोने के हो गए!", "Paas ki cheezein *chaandi* baneen, door ki *taamba*, aur ghaas, belen, pahaad sab sone ke ho gaye!", pad=.1),
 L("kumar", "N", (S, "-6%", "+0Hz"), "इसीलिए सोना आग जैसा चमकता है! और उसी तेज से जन्मे कुमार कार्तिकेय।", "Isiliye sona *aag jaisa* chamakta hai! Aur usi tej se janme *Kumar Kartikeya*.", pad=.2, pre=.4),
 L("senapati", "N", (S, "+6%", "+3Hz"), "छह कृत्तिकाओं ने उन्हें पाला, और बचपन में ही वे देवताओं के सेनापति बन गए!", "Chhah *Krittikaon* ne unhe paala, aur bachpan mein hi woh devtaon ke *senapati* ban gaye!", pad=.2),
 L("agle", "N", (S, "+4%", "+6Hz"), "अगले भाग में: राम के पूर्वज राजा सगर को साठ हज़ार पुत्र कैसे मिले?", "Agle bhaag mein: Ram ke purvaj Raja *Sagar* ko *saath hazaar* putra kaise mile?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, sharan=0, var=1, saunp=1, dard=2, sona=2, dhatu=1, kumar=2, senapati=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(88)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3)
        if n == "var": au.add(f, s + .3, au.bell(392, 2.4), .12)
        if n == "saunp": wh(s + 1.6, .2, 1.2)
        if n == "dard": wh(s + .1, .2, 1.4)
        if n == "sona": au.add(f, s + D * .34 + .9, boom(1.0), .3); au.add(f, s + D * .34 + 1.0, au.bell(523, 3.0), .14)
        if n == "dhatu": au.add(f, s + .3, au.bell(659, 2.4), .1)
        if n == "kumar": au.add(f, s + D * .45, boom(1.0), .22); au.add(f, s + D * .5, au.bell(784, 3.0), .14)
        if n == "senapati": au.add(f, s + D * .5, au.bell(392, 2.4), .12)
        if n == "agle": au.add(f, s + .4, au.bell(330, 3.0), .14)
if __name__ == "__main__": run("bhaag088", LINES, SH, ("RAMAYAN  |  BHAAG 88", "SONE KA JANM"), mus, fx)
