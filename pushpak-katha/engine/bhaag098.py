"""Ramayan bhaag 98 (Baal kaand, sarg 47): Diti, seeing the unborn child divided into seven, tells Indra: "This came
to pass through my own fault; you are not guilty. Let these seven become the guardians of the winds: one in the
region of Brahma, one in the region of Indra, one in space, the other four going wherever you send them; let them be
called Maruts, the name you gave them." Indra, with joined palms: "It shall be as you desire; your sons shall wander
as devas." Reconciled and content, mother and son go up to heaven. Vishvamitra: "This is that Tapovana where Indra
served Diti. Here Vishala, son of Ikshvaku and Alambusha, founded a great city" (the line of kings down to Pramati,
the present ruler). "Let us spend the night here; tomorrow we shall meet Janaka." King Pramati hears of the sage's
coming, goes out with his preceptor and his kin, worships him with joined palms and asks after his welfare:
"O Muni, today I am fortunate; none is more blessed than I."
Left out (length): the names of the kings between Vishala and Pramati, Alambusha, the night's halt and Janaka.
Script: scripts/098.md. Indra, Diti, Vishvamitra, Ram from the cast (unchanged); Pramati (new king of
Vishala, comes back in bhaag 99) added to the cast. The Maruts, the preceptor and the kinsman are made here.
    python engine/bhaag098.py preview   -> out/preview_bhaag098.jpg
    python engine/bhaag098.py           -> out/sample_bhaag098.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import gate_arc
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag080 import rock
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Indra", "Diti", "Vishvamitra", "Ram", "Pramati"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, (cl, ed) in enumerate((((120, 190, 240), (250, 250, 255)), ((236, 246, 250), (90, 170, 230)), ((70, 150, 210), (250, 220, 120)))):
    sp = fa.auto("sainik", 9801 + i, CASTF, f"Marut {i + 1}")
    sp.update(weapon="none", top="uttariya", crown="tall", beard="none", age="young", cloth=list(cl), edge=list(ed), skin=[246, 222, 196])
    rig.CAST[f"marut{i}"] = fa.make(sp)
sp = fa.auto("rishi", 9811, CASTF, "Raj-guru"); sp.update(weapon="kamandal", cloth=[240, 236, 220]); rig.CAST["guru"] = fa.make(sp)
sp = fa.auto("sainik", 9812, CASTF, "Rajkumar"); sp.update(weapon="none", crown="turban", top="uttariya", cloth=[200, 120, 160]); rig.CAST["kin"] = fa.make(sp)

# ---------------- places
G = GY + 40
SEAT = G - 260                       # top of the stone on which Diti sits
def p_tapovan(c):
    """The Tapovana (Kushaplava forest) late in the day: tall trees, soft golden light through them, kusha grass."""
    r = random.Random(9801); wgrad(c, [(0, (100, 140, 200)), (.4, (236, 220, 190)), (.6, (250, 206, 140)), (1, (150, 120, 70))], -320, H + 320)
    glow(c, 820, 860, 420, (255, 236, 180), .55)
    for x, h in ((-220, 1160), (40, 880), (250, 720), (840, 760), (1060, 960), (1310, 1160)): tree(c, x, 1300, h, r, (70, 110, 60), (84, 60, 44))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((170, 150, 90)))
    for i in range(120):
        x, y = r.uniform(-300, 1380), r.uniform(1290, 2200); c.drawLine(x, y, x + r.uniform(-14, 14), y - r.uniform(30, 70), line((206, 186, 110), 4, .8))
def p_akash(c):
    """High heaven: a deep blue-gold sky above a sea of clouds lit from below."""
    r = random.Random(9802); wgrad(c, [(0, (40, 60, 140)), (.45, (130, 150, 220)), (.7, (255, 224, 180)), (1, (255, 240, 220))], -320, H + 320)
    glow(c, 540, 1000, 560, (255, 236, 200), .5)
    cloudbank(c, r, 6, 300, 700, (255, 250, 245), .35, .7, 1.2)
    cloudbank(c, r, 12, 1350, 1800, (255, 246, 236), .9, 1.1, 1.9)
def p_vsanjh(c):
    """Evening by Vishala: the white-gold towers of the city against an orange-pink sky, a garden in front."""
    r = random.Random(9803); wgrad(c, [(0, (70, 60, 130)), (.42, (230, 130, 110)), (.6, (255, 200, 130)), (1, (200, 170, 120))], -320, H + 320)
    glow(c, 860, 1060, 360, (255, 220, 150), .55)
    for i in range(13):
        x = -200 + i * 115 + r.uniform(-20, 20); h = r.uniform(220, 440) * (1.2 if 4 < i < 9 else .9)
        c.drawRect(R(x, 1180 - h, x + 90, 1180), fill((240, 220, 206))); c.drawRect(R(x, 1180 - h, x + 90, 1180), line((180, 130, 110), 4))
        c.drawPath(poly([(x - 10, 1180 - h), (x + 45, 1180 - h - 100), (x + 100, 1180 - h)]), fill((236, 170, 60)))
        for k in range(3): c.drawRect(R(x + 30, 1180 - h + 60 + k * 70, x + 60, 1180 - h + 100 + k * 70), fill((255, 200, 110)))
    for i in range(18): x = r.uniform(-300, 1380); c.drawCircle(x, 1190, r.uniform(40, 80), fill((70, 110, 80)))
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((150, 150, 100)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1300, 2200); c.drawLine(x, y, x + 40, y, line((120, 130, 80), 4))
def p_vdwar(c):
    """The great gate of Vishala at dusk: a tall white wall with a carved golden arch, flags, a paved approach."""
    r = random.Random(9804); wgrad(c, [(0, (60, 50, 110)), (.45, (220, 120, 100)), (.62, (255, 196, 130)), (1, (180, 140, 110))], -320, H + 320)
    c.drawRect(R(-320, 560, W + 320, 1300), fill((236, 222, 200))); c.drawRect(R(-320, 560, W + 320, 600), fill((210, 160, 80)))
    for x in range(-300, W + 320, 90): c.drawRect(R(x, 520, x + 50, 560), fill((236, 222, 200)))
    shape(c, poly(gate_arc(250, 640, 540, 980, 1300)), (150, 80, 50), 7); shape(c, poly(gate_arc(210, 690, 540, 990, 1300)), (60, 30, 30), 6)
    c.drawPath(poly(gate_arc(210, 690, 540, 990, 1300)), fill((255, 190, 110), .25))
    for x in (240, 840):
        c.drawRect(R(x - 50, 620, x + 50, 1300), fill((246, 236, 218))); c.drawRect(R(x - 50, 620, x + 50, 1300), line((200, 150, 80), 5))
        c.drawLine(x, 620, x, 420, line((120, 80, 40), 7)); c.drawPath(poly([(x, 420), (x + 110, 450), (x, 480)]), fill((255, 120, 30)))
    for i in range(12): x = 340 + i * 36; c.drawPath(smooth([(x, 700), (x + 18, 730), (x + 36, 700)], False), line((90, 170, 60), 10))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((206, 180, 140)))
    for k in range(8): c.drawLine(-320, 1340 + k * 90, W + 320, 1340 + k * 90, line((180, 150, 110), 4))
def p_suna(c):
    """Teaser: a deserted hermitage at dawn: grey mist, dry bare trees, a broken hut, wild grass."""
    r = random.Random(9805); wgrad(c, [(0, (110, 120, 150)), (.5, (200, 196, 190)), (.62, (226, 210, 180)), (1, (130, 120, 96))], -320, H + 320)
    for x, h in ((-150, 900), (120, 760), (980, 820), (1240, 960)):
        c.drawLine(x, 1300, x, 1300 - h, line((80, 70, 66), 26))
        for k in range(5): a = r.uniform(-1.2, 1.2); y = 1300 - h * r.uniform(.5, .95); c.drawLine(x, y, x + 220 * sin(a), y - 160 * abs(cos(a)), line((80, 70, 66), 9))
    hx = 600
    c.drawPath(poly([(hx - 160, 1290), (hx - 160, 1120), (hx + 120, 1150), (hx + 150, 1290)]), fill((150, 120, 90)))
    c.drawPath(poly([(hx - 210, 1140), (hx - 20, 980), (hx + 90, 1060), (hx + 190, 1170)]), fill((170, 150, 110)))
    c.drawPath(poly([(hx - 20, 980), (hx + 40, 1040), (hx - 40, 1060)]), fill((120, 110, 100)))
    c.drawRect(R(hx - 40, 1190, hx + 30, 1290), fill((60, 46, 40)))
    c.drawRect(R(-320, 1280, W + 320, H + 320), fill((140, 130, 90)))
    for i in range(160): x, y = r.uniform(-300, 1380), r.uniform(1240, 2200); c.drawLine(x, y, x + r.uniform(-20, 20), y - r.uniform(40, 110), line((170, 160, 100), 5, .8))
    c.drawRect(R(-320, 1000, W + 320, 1300), fill((240, 240, 236), .25))

# ---------------- things
def diti_seat(c, x, T, s=1., arms="knees", talk=0., mood="n", up=0.):
    """Diti on a flat stone facing us; up 0..1 = she rises and stands in front of it."""
    rock(c, x, SEAT, 210 * s, G + 40)
    y0 = SEAT + 150 * s + (G + 60 - SEAT - 150 * s) * up
    front(c, "diti", x, y0, s, T, sit=1 - up, arms=arms, talk=talk, mood=mood, shadow=up > .5)
def maruts(c, T, x, y, u, spread=0., seed=9807):
    """Seven soft lights (the seven Maruts) around a person, each with a short trail of wind; spread 0..1 = they fly
    out (one up, one left, one right, four round about)."""
    r = random.Random(seed)
    for i in range(7):
        a = -pi / 2 + (i - 3) * .45 + .2 * sin(T * 1.3 + i)
        d = (250 + 30 * sin(T * 2 + i)) * (1 + 1.6 * spread * r.uniform(.6, 1.2))
        pts = []
        for k in range(10):
            aa = a - k * .09; dd = d - k * 8
            pts.append((x + cos(aa) * dd * 1.15, y + sin(aa) * dd - 240 * spread * (i % 3)))
        c.drawPath(smooth(pts, False), line((230, 245, 255), 10, .55 * u))
        px, py = pts[0]
        c.drawCircle(px, py, 30, fill((200, 230, 255), .35 * u, 16)); c.drawCircle(px, py, 12, fill((250, 252, 255), .9 * u))
def cloud_front(c, y, T, a=.95):
    """A soft row of clouds that hides the feet of people standing in heaven."""
    for i in range(14):
        x = -260 + i * 120 + 20 * sin(T * .7 + i); c.drawCircle(x, y + 30 * sin(i * 1.7), 110, fill((255, 248, 240), a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: in the Tapovana, Indra, big, with his vajra, stands troubled, head bowed; behind him Diti sits grieving on
    her stone; the camera pushes in on Indra; he slowly lifts his head and looks towards her."""
    look.sun(.3, .1, .3); u = ss(t / D); z = 1.34 + .14 * u; y0 = G + 60; s = 1.08
    cam(c, z, 520, hy(z, y0 - 900 * s, 660)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
    diti_seat(c, 790, T, .74, arms="knees", mood="sad")
    stand(c, "indra", "stand", 420, T, s, 1, y0, weapon=True, mood="sad", head=14 - 18 * ss((t - .9) / 1.2), a1u=20, a1f=50, lean=4 - 4 * u)
    vig(c)
def s_dukh(c, t, D, tk, T):
    """Diti, close, facing us, grieving on her stone, rocking a little; Indra kneels at the left, hands joined, head low."""
    u = ss(t / D); z = 1.3 + .08 * u
    cam(c, z, 570, hy(z, SEAT - 690, 640)); bg(c, "tapovan", p_tapovan, 10 * u, 0)
    diti_seat(c, 780 + 6 * sin(T * 1.4), T, 1.0, arms="knees", mood="sad")
    stand(c, "indra", "kneel", 300, T, .95, 1, G + 40, weapon=False, mood="sad", head=16 + 4 * sin(T * 1.6), a1u=70, a1f=110, lean=14)
    vig(c)
def s_bhool(c, t, D, tk, T):
    """Diti, close, speaks gently: it was her own fault; then Indra, close, lifts his head in surprise, hands still joined."""
    cut = D * .62
    if t < cut:
        u = ss(t / cut); z = 1.6 + .08 * u
        cam(c, z, 560, hy(z, SEAT - 690, 640)); bg(c, "tapovan", p_tapovan, -10 * u, 0)
        diti_seat(c, 560, T, 1.04, arms=("knees", "talk", ss((t - .2) / .5)), talk=tk.get("DITI", 0), mood="sad")
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.62 + .08 * v; y0 = G + 40; s = 1.0
    cam(c, z, 470, hy(z, y0 - 900 * s, 640)); bg(c, "tapovan", p_tapovan, 20 * v, 0)
    k = ss(q / .5)
    stand(c, "indra", "namaste", 470, T, s, 1, y0, weapon=False, mood="shock" if k > .4 else "sad", head=16 - 26 * k, lean=10 - 10 * k)
    vig(c)
def s_marut(c, t, D, tk, T):
    """Diti rises from her stone and raises her blessing hand: seven soft lights gather round her with wind trails;
    then the lights fly out into the sky over the forest (one up, the others round about)."""
    cut = D * .62
    if t < cut:
        u = ss(t / cut); z = 1.3 - .06 * u
        up = ss((t - .2) / 1.0)
        cam(c, z, 560, hy(z, SEAT - 690 - 120 * up, 640)); bg(c, "tapovan", p_tapovan, -10 * u, 0)
        maruts(c, T, 560, SEAT - 250, ss((t - .8) / 1.2))
        diti_seat(c, 560, T, 1.0, arms=("knees", "abhay", ss((t - .6) / .5)), talk=tk.get("DITI", 0), mood="happy", up=up)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.26 + .05 * v
    look.sun(a=0); cam(c, z, 540, 960 - 60 * v); bg(c, "tapovan", p_tapovan, 0, 30 * v)
    maruts(c, T, 540, 820, 1., .3 + .7 * v)
    diti_seat(c, 540, T, .95, arms="abhay", talk=tk.get("DITI", 0), mood="happy", up=1)
    vig(c)
def s_indra(c, t, D, tk, T):
    """Indra, close, facing us, joins his palms and promises; he nods gravely, then smiles."""
    u = ss(t / D); z = 1.52 + .1 * u; y0 = G + 40; s = 1.0
    look.sun(a=0); cam(c, z, 540, hy(z, y0 - 900 * s - 40, 640)); bg(c, "tapovan", p_tapovan, 20 * u, 0)
    front(c, "indra", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss((t - .1) / .4)), talk=tk.get("INDRA", 0), mood="happy" if t > D * .5 else "n", shadow=True)
    vig(c)
def s_swarg(c, t, D, tk, T):
    """Payoff: in heaven, the Maruts stand as shining young devas on the clouds; then Diti and Indra, reconciled, rise up
    together on a cloud, side by side, glad, hands joined."""
    look.sun(a=0); cut = D * .48
    if t < cut:
        u = ss(t / cut); z = 1.12 + .08 * u; y0 = G + 20
        cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "akash", p_akash, -20 * u, 0)
        look.light(c, 540, y0 - 520, (220, 236, 255), 560, .4)
        for i, (x, s, dd) in enumerate(((200, .7, 1), (880, .7, -1))):
            stand(c, f"marut{i + 1}", "stand", x, T + i, s, dd, y0 - 160, weapon=False, mood="happy", shadow=False, a1u=20, a1f=40, head=4 * sin(T * 1.3 + i))
        front(c, "marut0", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="happy", shadow=False)
        cloud_front(c, y0 - 20, T)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.16 + .06 * v; y0 = G + 40 - 140 * v
    cam(c, z, 540, hy(z, G + 40 - 900, 660)); bg(c, "akash", p_akash, 10 * v, 40 * v)
    stand(c, "indra", "namaste", 290, T, 1.0, 1, y0, weapon=False, mood="happy", head=8 + 4 * sin(T * 1.4), shadow=False)
    stand(c, "diti", "stand", 800, T, .96, -1, y0 + 4, weapon=False, mood="happy", shadow=False, a1u=40, a1f=80, head=4 * sin(T * 1.2))
    cloud_front(c, y0 - 10, T)
    vig(c)
def s_tapovan(c, t, D, tk, T):
    """Evening by Vishala: Vishvamitra, close, tells Ram this is that Tapovana and Vishala founded the city here;
    Ram at the left listens and nods, then looks towards the city."""
    look.mood("sandhya"); u = ss(t / D); z = 1.28 + .08 * u; y0 = G + 40; s = 1.0
    cam(c, z, 560, hy(z, y0 - 900 * s, 640)); bg(c, "vsanjh", p_vsanjh, -20 * u, 0)
    stand(c, "ram", "stand", 250, T, .98, 1, y0, weapon=True, mood="n", head=6 * sin(T * 1.8) - 8 * ss((t - D * .6) / .5), a1u=20, a1f=60)
    stand(c, "vishvamitra", "stand", 850, T, 1.04, -1, y0 + 8, weapon=False, mood="happy", talk=tk.get("VM", 0), a1u=40, a1f=100)
    vig(c)
def s_aagman(c, t, D, tk, T):
    """Dusk at the gate of Vishala, lamps lit: King Pramati comes out of the gate, his preceptor and a kinsman walking
    behind him, on his way to welcome the sage; at the end he joins his hands."""
    look.mood("sandhya"); u = ss(t / D); z = 1.04 + .08 * u; y0 = G + 40
    cam(c, z, 520 + 40 * u, hy(z, y0 - 900, 620)); bg(c, "vdwar", p_vdwar, -20 * u, 0)
    for i, x in enumerate((90, 990)): look.diya(c, x, 1290, 1.3, T, i)
    walk(c, "kin", 60, 190, t, .5, D * .8, .78, 1, y0 - 70, mood="n")
    walk(c, "guru", 250, 400, t, .3, D * .75, .84, 1, y0 - 40, weapon=True, mood="n")
    walk(c, "pramati", 480, 720, t, .1, D * .65, 1.0, 1, y0, n="namaste", mood="happy")
    vig(c)
def s_dhanya(c, t, D, tk, T):
    """Pramati, close, bows with joined hands, then speaks with joy; Vishvamitra at the right raises his blessing hand."""
    look.mood("sandhya"); u = ss(t / D); z = 1.28 + .08 * u; y0 = G + 40; s = 1.02
    cam(c, z, 570, hy(z, y0 - 900 * s, 640)); bg(c, "vdwar", p_vdwar, 20 * u, 0)
    look.diya(c, 170, 1290, 1.3, T, 3)
    nm = t < .9
    stand(c, "pramati", "namaste" if nm else "stand", 300, T, s, 1, y0, weapon=False, mood="happy", talk=0 if nm else tk.get("PR", 0), head=14 * (1 - ss((t - .6) / .4)), lean=8 * (1 - ss((t - .6) / .4)), a1u=30, a1f=100)
    b = ss((t - D * .55) / .5)
    stand(c, "vishvamitra", "stand", 880, T, 1.04, -1, y0 + 8, weapon=False, mood="happy", a1u=30 + 100 * b, a1f=70 + 60 * b, head=-4)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 48): at a misty dawn Ram and Vishvamitra walk up to a deserted hermitage near Mithila; Ram stops and
    looks round, wondering."""
    look.sun(.3, .1, .2); u = ss(t / D); z = 1.2 - .06 * u; y0 = G + 50
    cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "suna", p_suna, -20 * u, 0)
    walk(c, "vishvamitra", -80, 220, t, 0, 1.6, 1.0, 1, y0, mood="n")
    walk(c, "ram", 200, 600, t, 0, 1.4, .98, 1, y0 + 10, weapon=True, mood="n", head=-10 * ss((t - 1.6) / .5) + 6 * sin(T))
    vig(c)

N = (S, "+2%", "+0Hz"); DT = (S, "+0%", "+0Hz"); IN = (M, "-4%", "-4Hz"); VMV = (M, "-2%", "-18Hz"); PR = (M, "+2%", "-10Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "इंद्र को मारने वाला बेटा, देवता कैसे बन गया?", "Indra ko *maarne* wala beta, *devta* kaise ban gaya?", pad=.1),
 L("dukh", "N", (S, "+8%", "-2Hz"), "इंद्र ने दिति के गर्भ के सात भाग कर दिए! दिति व्याकुल थीं।", "Indra ne Diti ke garbh ke *saat bhaag* kar diye! Diti *vyakul* thin.", pad=.1),
 L("bhool", "DITI", (S, "-4%", "-2Hz"), "इंद्र, यह मेरी ही भूल थी। तुम्हारा कोई दोष नहीं!", "Indra, yeh meri hi *bhool* thi. Tumhara koi *dosh* nahi!", pad=.1, pre=.2),
 L("marut", "DITI", (S, "+6%", "+4Hz"), "मेरे ये सात बेटे हवाओं के रक्षक मरुत बनें! एक ब्रह्मलोक में, एक इंद्रलोक में, एक आकाश में।", "Mere yeh saat bete *hawaon* ke rakshak *Marut* banein! Ek Brahmlok mein, ek Indralok mein, ek aakaash mein.", pad=.1),
 L("indra", "INDRA", IN, "देवी, ऐसा ही होगा! आपके पुत्र देवता बनकर विचरेंगे।", "Devi, aisa hi hoga! Aapke putra *devta* bankar vicharenge.", pad=.1),
 L("swarg", "N", (S, "-6%", "+2Hz"), "और वे सात बेटे मरुत देवता बन गए! दिति और इंद्र, मन मिलाकर स्वर्ग चले गए।", "Aur woh saat bete *Marut devta* ban gaye! Diti aur Indra, *man milaakar* swarg chale gaye.", pad=.15, pre=.4),
 L("tapovan", "VM", VMV, "राम, यही वह तपोवन है, जहाँ इक्ष्वाकु के पुत्र विशाल ने यह नगरी बसाई।", "Ram, yahi woh *tapovan* hai, jahan Ikshvaku ke putra *Vishal* ne yeh nagri basaayi.", pad=.1),
 L("aagman", "N", (S, "+8%", "+0Hz"), "राजा प्रमति गुरु और परिवार के साथ मुनि का स्वागत करने आए!", "Raja *Pramati* guru aur parivaar ke saath muni ka *swagat* karne aaye!", pad=.1),
 L("dhanya", "PR", PR, "मुनिवर, आज मैं धन्य हो गया! मुझसे भाग्यशाली कोई नहीं।", "Munivar, aaj main *dhanya* ho gaya! Mujhse *bhaagyashaali* koi nahi.", pad=.2),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: मिथिला के पास एक सूना आश्रम, और उसका रहस्य!", "Agle bhaag mein: Mithila ke paas ek *soona ashram*, aur uska *rahasya*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, dukh=1, bhool=0, marut=1, indra=0, swarg=2, tapovan=0, aagman=1, dhanya=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(98)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .27
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .32 if k % 8 == 0 else .2)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 500 * x) * np.exp(-x * 50), .07)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    wind = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 300, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16)
        if n == "marut": au.add(f, s + .8, au.bell(659, 3.0), .1); wind(s + D * .5, D * .5, .16)
        if n == "indra": au.add(f, s + .2, au.bell(392, 3.0), .1)
        if n == "swarg": au.add(f, s + .4, au.bell(523, 3.0), .14); au.add(f, s + D * .5, au.bell(784, 3.0), .1); wind(s, D, .06)
        if n == "aagman": au.add(f, s + D * .6, au.bell(440, 2.5), .1)
        if n == "dhanya": au.add(f, s + .3, au.bell(587, 3.0), .1)
        if n == "agle": au.add(f, s + .3, boom(.8), .1); wind(s, 2.5, .08)
if __name__ == "__main__": run("bhaag098", LINES, SH, ("RAMAYAN  |  BHAAG 98", "MARUT DEVTA KA JANM"), mus, fx)
