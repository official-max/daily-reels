"""Ramayan bhaag 75 (Baal kaand, sarg 24): at dawn the ascetics give Vishvamitra and the princes a boat; in mid-stream
the brothers hear a roar. The sage: the Sarayu rises in the Manasa lake that Brahma made by thought on Kailash, flows
past Ayodhya and here meets the Ganga; salute them. On the southern bank a dark, terrible forest (lions, tigers,
boars, elephants). The sage: once the prosperous lands Malada and Karusha stood here; Indra, sinful after slaying
Vritra, was bathed clean here by gods and sages and blessed the land. Later the yakshini Tadka, strong as a thousand
elephants, wife of Sunda, and her son Marich ravaged it; nobody dares come, so it became a wilderness. "By my command
slay her and free the land."
Script: scripts/075.md. Vishvamitra, Ram, Lakshman, Indra, Marich from the cast (unchanged); Tadka new in the cast.
    python engine/bhaag075.py preview   -> out/preview_bhaag075.jpg
    python engine/bhaag075.py           -> out/sample_bhaag075.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, live
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag069 import nagari
from bhaag073 import drops, flash
from bhaag074 import boat
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Indra", "Marich", "Tadka"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["rishi1"] = fa.make(fa.auto("rishi", 751, CASTF, "Ganga rishi 1"))
rig.CAST["rishi2"] = fa.make(fa.auto("rishi", 752, CASTF, "Ganga rishi 2"))

# ---------------- places, painted once
def p_ganga(c):
    """Mid-stream on the wide Ganga in the morning: far low banks with trees, broad pale water, a few birds."""
    r = random.Random(7511); wgrad(c, [(0, (120, 170, 230)), (.45, (250, 226, 190)), (1, (240, 210, 170))], -320, H + 320)
    cloudbank(c, r, 5, 260, 640, (255, 250, 240), .55, .7, 1.3)
    for i in range(16): tree(c, -320 + i * 110, 900, r.uniform(80, 140), r, (90, 130, 90))
    c.drawRect(R(-320, 890, W + 320, 920), fill((180, 170, 120)))
    c.drawRect(R(-320, 915, W + 320, H + 320), fill((150, 196, 216)))
    for y in range(930, 2200, 26): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((235, 250, 255), 3 + (y - 900) / 300, .4))
def p_milan(c):
    """Where the two rivers meet: the pale Ganga and the blue Sarayu clash in white foam under a bright sky."""
    r = random.Random(7512); wgrad(c, [(0, (100, 150, 220)), (.5, (230, 230, 220)), (1, (220, 220, 210))], -320, H + 320)
    for i in range(14): tree(c, -320 + i * 120, 860, r.uniform(90, 150), r, (80, 120, 90))
    c.drawPath(poly([(-320, 880), (W + 320, 880), (W + 320, H + 320), (-320, H + 320)]), fill((200, 220, 230)))
    c.drawPath(poly([(560, 880), (W + 320, 880), (W + 320, H + 320), (700, H + 320)]), fill((60, 120, 186)))
    for i in range(70):
        y = r.uniform(900, 2200); x = 560 + (y - 880) * .1 + r.uniform(-90, 90); rr = r.uniform(18, 60) * (y / 1200)
        c.drawCircle(x, y, rr, fill((255, 255, 255), r.uniform(.4, .8)))
def p_van(c):
    """The dark, dreadful forest of Tadka: twisted black trunks, thorny branches, a sick green-grey sky, mist."""
    r = random.Random(7513); wgrad(c, [(0, (16, 22, 24)), (.55, (64, 78, 64)), (1, (34, 40, 34))], -320, H + 320)
    for layer, (k, n) in enumerate((((58, 66, 58), 12), ((36, 40, 38), 16))):
        for i in range(n):
            x = -320 + i * (1700 / n) + r.uniform(-30, 30); h = r.uniform(700, 1200) - layer * 120; w = 22 + layer * 14
            c.drawPath(poly([(x - w, 1320), (x - w * .4, 1320 - h), (x + w * .4, 1320 - h), (x + w, 1320)]), fill(k))
            for j in range(5):
                y = 1320 - h * r.uniform(.35, .98); d = r.choice([-1, 1])
                c.drawPath(smooth([(x, y), (x + d * 90, y - 70), (x + d * 170, y - 40), (x + d * 210, y - 90)], False), line(k, 10 - j))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((30, 36, 30)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawPath(poly([(x - 30, y), (x, y - r.uniform(40, 90)), (x + 30, y)]), fill((22, 30, 24)))
    for i in range(14): c.drawOval(R(-400 + i * 120, 1240 + 20 * (i % 3), -400 + i * 120 + 420, 1330 + 20 * (i % 3)), fill((150, 170, 160), .14))
def p_nagar(c):
    """Long ago: the rich lands of Malada and Karusha, white palaces with golden domes among green fields."""
    r = random.Random(7514); wgrad(c, [(0, (90, 150, 230)), (.5, (255, 226, 170)), (1, (250, 200, 120))], -320, H + 320)
    cloudbank(c, r, 6, 220, 620, (255, 250, 236), .6, .7, 1.3)
    nagari(c, r, 1060, 1.1)
    c.drawRect(R(-320, 1100, W + 320, H + 320), fill((130, 170, 80)))
    for i in range(50):
        x, y = r.uniform(-300, 1380), r.uniform(1120, 2200); w = r.uniform(80, 200) * (y / 1400)
        c.drawRect(R(x, y, x + w, y + w * .3), fill(r.choice([(150, 180, 80), (200, 180, 70), (110, 150, 70)])))
def p_snaan(c):
    """The Ganga bank where gods and sages bathed Indra: bright holy morning, a stone ghat, the river behind."""
    r = random.Random(7515); wgrad(c, [(0, (150, 190, 240)), (.5, (255, 240, 210)), (1, (230, 210, 180))], -320, H + 320)
    glow(c, 540, 700, 600, (255, 250, 220), .5)
    c.drawRect(R(-320, 960, W + 320, 1260), fill((170, 206, 226)))
    for y in range(976, 1250, 20): c.drawLine(r.uniform(-300, 500), y, r.uniform(500, 1380), y, line((255, 255, 255), 3, .45))
    for k in range(4): c.drawRect(R(-320, 1250 + k * 50, W + 320, 1300 + k * 50), fill(mix((220, 200, 170), (180, 160, 130), k / 4)))
    c.drawRect(R(-320, 1450, W + 320, H + 320), fill((176, 156, 126)))

# ---------------- things
G = GY + 40
def fade_bg(c, a, key, draw, dx=0., dy=0.):
    """Cross-fade to a second painting (the rich land turning into the dark forest, or back)."""
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * min(1., a))); bg(c, key, draw, dx, dy); c.restore()
def eyes_dark(c, T, a, seed, n=6):
    """Pairs of yellow eyes of beasts blinking deep in the dark trees (never near the people)."""
    r = random.Random(seed)
    for i in range(n):
        x = r.choice([r.uniform(-200, 220), r.uniform(860, 1280)]); y = r.uniform(780, 1150); on = max(0., sin(T * r.uniform(.6, 1.1) + i * 2))
        for dx in (-16, 16): c.drawOval(R(x + dx - 9, y - 5, x + dx + 9, y + 5), fill((255, 210, 60), a * on))
def birds(c, T, t, a, seed, n=9):
    """Dark birds scared up out of the trees, flying away."""
    r = random.Random(seed)
    for i in range(n):
        k = t * r.uniform(.25, .4); x = r.uniform(100, 980) + 900 * k * r.choice([-1, 1]); y = r.uniform(500, 800) - 700 * k; f = 18 * sin(T * 14 + i)
        c.drawPath(smooth([(x - 30, y - f), (x, y), (x + 30, y - f)], False), line((20, 20, 24), 6, a))
def leaves(c, T, n, a, seed, rgb=(90, 80, 50)):
    """Dry leaves drifting down."""
    r = random.Random(seed)
    for i in range(n):
        q = (T * r.uniform(.1, .18) + r.random()) % 1; x = r.uniform(-100, 1180) + 80 * sin(T + i); y = 200 + 1600 * q
        c.save(); c.translate(x, y); c.rotate(T * 60 + i * 30); c.drawOval(R(-14, -6, 14, 6), fill(rgb, a * sin(pi * q))); c.restore()
def foam(c, T, x, y, w, n, a, seed):
    """White spray jumping up where the rivers clash (beside the boat)."""
    r = random.Random(seed)
    for i in range(n):
        q = (T * r.uniform(.8, 1.3) + r.random()) % 1; px = x + r.uniform(-w, w); py = y - 260 * sin(pi * q) * r.uniform(.4, 1)
        c.drawCircle(px, py, r.uniform(6, 14), fill((255, 255, 255), a * (1 - q)))
def water(c, y, T, a=.85, rgb=(150, 196, 216)):
    """River water over the legs (people standing in the boat or in the river)."""
    c.drawRect(R(-300, y, 1400, y + 500), fill(rgb, a))
    for i in range(4): c.drawPath(smooth([(x, y + 20 + 30 * i + 10 * sin(x / 80 + T * 3 + i)) for x in range(-300, 1420, 110)], False), line((240, 250, 255), 7 - i, .6))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram, big, facing us, stands in a rich golden land that darkens into a dreadful forest around him."""
    u = ss(t / D); z = 1.42 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 650))
    bg(c, "nagar", p_nagar, 30 * u, -10 * u); k = ss((t - .5) / 1.4); fade_bg(c, k, "van", p_van, 30 * u, -10 * u)
    front(c, "ram", 540 + 4 * sin(T * 1.2), y0, 1.04, T, sit=0, arms=("rest", "abhay", .3 * ss((t - .2) / .5)), mood="happy" if k < .4 else "n", shadow=False)
    petals(c, T, int(18 * (1 - k)), 7501); leaves(c, T, int(16 * k), k, 7502)
    eyes_dark(c, T, k, 7503); vig(c)
def s_naav(c, t, D, tk, T):
    """Morning: the boat in mid-Ganga; Vishvamitra, Ram and Lakshman stand in it; then the water grows wild."""
    u = ss(t / D); z = 1.14 + .06 * u; y0 = G + 40; sx, sy = punchcam(t, [(D * .65, .6)], amp=10); c.translate(sx, sy)
    cam(c, z, 540, hy(z, y0 - 860, 600)); bg(c, "ganga", p_ganga, -60 * u)
    bob = 8 * sin(T * 2) + 14 * ss((t - D * .6) / .3) * sin(T * 7); bx = 500 + 100 * u
    for x, who, s in ((bx - 300, "lakshman", .94), (bx, "ram", .98), (bx + 300, "vishvamitra", 1.0)):
        stand(c, who, "stand", x, T, s, 1, y0 + bob, weapon=True, mood="n", head=-8 * ss((t - D * .65) / .3) if who != "vishvamitra" else 0)
    boat(c, bx, y0 - 60 + bob, T); water(c, y0 - 20 + bob, T)
    foam(c, T, 540, y0 - 20, 600, int(30 * ss((t - D * .55) / .4)), .9, 7511); vig(c)
def s_milan(c, t, D, tk, T):
    """Vishvamitra explains (close); cut: the two rivers clash in foam and the brothers bow to them in the boat."""
    cut = D * .48
    if t < cut:
        u = ss(t / cut); z = 1.46 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "ganga", p_ganga, -20 * u, 10)
        front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="happy", shadow=False)
        foam(c, T, 540, y0 + 60, 600, 14, .7, 7521)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.1 + .06 * u; y0 = G + 40; cam(c, z, 500, hy(z, y0 - 860, 640)); bg(c, "milan", p_milan, 40 * u)
        flash(c, q, .03, .3, (255, 255, 255)); bob = 10 * sin(T * 3)
        for x, who, k in ((150, "lakshman", .5), (650, "ram", .2)):
            stand(c, who, "namaste", x, T + k, .98, 1, y0 + bob, weapon=False, mood="happy", head=14 + 4 * ss((q - k) / .5), lean=10 + 8 * ss((q - k) / .5))
        boat(c, 400, y0 - 60 + bob, T); water(c, y0 - 20 + bob, T, .8, (180, 210, 225))
        foam(c, T, 900, y0 - 10, 500, 40, .9, 7522)
    vig(c)
def s_van(c, t, D, tk, T):
    """On the southern bank they walk into the dark forest; Ram, close, looks around: beasts' eyes, birds fly up."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.08 + .05 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 860, 760)); bg(c, "van", p_van, -40 * u)
        walk(c, "lakshman", -320, 160, t, 0., cut, .96, 1, y0, A=44, mood="n", weapon=True)
        walk(c, "ram", -80, 420, t, 0., cut, 1.0, 1, y0 + 10, A=44, mood="n", weapon=True)
        walk(c, "vishvamitra", 180, 700, t, 0., cut, 1.0, 1, y0 - 5, A=42, mood="n", weapon=True)
        eyes_dark(c, T, .8, 7531)
    else:
        q = t - cut; sx, sy = punchcam(q, [(.5, .5)], amp=12); c.translate(sx, sy)
        u = ss(q / (D - cut)); z = 1.44 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "van", p_van, 20 * u, 10)
        eyes_dark(c, T, 1., 7532, 8)
        front(c, "ram", 540 + 6 * sin(T * .8), y0, 1.04, T, sit=0, arms=("rest", "talk", ss(q / .4)), talk=tk.get("RM", 0), mood="sad", shadow=False)
        birds(c, T, q, .9, 7533); leaves(c, T, 10, .8, 7534)
    vig(c)
def s_indra(c, t, D, tk, T):
    """Long ago: Indra, sad with the sin of slaying Vritra, stands in the Ganga; holy water rains around him; he brightens."""
    u = ss(t / D); z = 1.2 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "snaan", p_snaan, -20 * u)
    k = ss((t - D * .5) / .8)
    if k > 0: glow(c, 540, y0 - 480, 460, (255, 240, 190), .4 * k)
    stand(c, "rishi1", "namaste", 150, T, .9, 1, y0 + 30, weapon=False, mood="happy", head=10 + 4 * sin(T * 2))
    stand(c, "rishi2", "namaste", 930, T + .6, .9, -1, y0 + 30, weapon=False, mood="happy", head=10 + 4 * sin(T * 2.2))
    front(c, "indra", 540, y0, 1.0, T, sit=0, arms=("rest", "namaste", ss((t - D * .5) / .5)), mood="sad" if k < .5 else "happy", shadow=False)
    drops(c, T, 300, 400, y0 - 900, y0 - 100, 14, .9, 7541); drops(c, T, 680, 780, y0 - 900, y0 - 100, 14, .9, 7542)
    water(c, y0 - 260, T, .7, (170, 206, 226)); vig(c)
def s_nagar(c, t, D, tk, T):
    """Indra blesses the land; Malada and Karusha shine like cities of the gods; petals fall."""
    u = ss(t / D); z = 1.3 + .08 * u; y0 = G + 20; cam(c, z, 540 + 30 * sin(u * pi), hy(z, y0 - 900, 640)); bg(c, "nagar", p_nagar, 50 * u, -20 * u)
    flash(c, t, .03, .3, (255, 250, 220))
    front(c, "indra", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), mood="happy", shadow=False)
    petals(c, T, 30, 7551); vig(c)
def s_tadka(c, t, D, tk, T):
    """The payoff begins: Tadka, huge, steps out of the dark forest and roars; the trees shake, a red glow behind her."""
    sx, sy = punchcam(t, [(.5, .6), (D * .6, .4)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.2 + .14 * u; y0 = G + 60; cam(c, z, 600, hy(z, y0 - 1000, 620)); bg(c, "van", p_van, 20 * u, 10 * sin(T * 9) * ss((t - .5) / .2) * (1 - ss((t - 1.5) / .5)))
    c.drawPaint(fill((90, 10, 10), .3 * ss(t / .5)))
    glow(c, 620, y0 - 560, 560 + 40 * sin(T * 4), (220, 60, 30), .4 * ss((t - .3) / .4))
    x = 820 - 200 * ss(t / 1.)
    k = ss((t - .4) / .4); stand(c, "tadka", "roar", x, T, 1.08, -1, y0, weapon=False, mood="angry", head=-2 * k, lean=6 + 6 * k, a1u=30 + (100 + 10 * sin(T * 5)) * k, a1f=60 + 110 * k, a2u=30 + 85 * k, a2f=60 + 90 * k)
    leaves(c, T, 20, .9, 7561); birds(c, T, t, .8, 7562, 7); vig(c)
def s_ujda(c, t, D, tk, T):
    """Her son Marich roars over the land; then the bright land turns, before our eyes, into the dark forest."""
    cut = D * .42
    if t < cut:
        sx, sy = punchcam(t, [(.3, .5)], amp=12); c.translate(sx, sy)
        u = ss(t / cut); z = 1.2 + .08 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 960, 620)); bg(c, "nagar", p_nagar, -20 * u)
        c.drawPaint(fill((60, 10, 30), .45))
        stand(c, "marich", "roar", 560, T, 1.04, -1, y0, weapon=True, mood="angry", a1u=-70 + 8 * sin(T * 4))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.02 + .1 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 900, 820))
        bg(c, "nagar", p_nagar, 30 * u); k = ss((q - .2) / 1.8); fade_bg(c, k, "van", p_van, 30 * u)
        leaves(c, T, int(24 * k), k, 7571); eyes_dark(c, T, k, 7572)
    vig(c)
def s_aagya(c, t, D, tk, T):
    """Vishvamitra, close and stern: 'By my command slay her'; cut: Ram grips his bow and nods, ready."""
    cut = D * .6
    if t < cut:
        u = ss(t / cut); z = 1.46 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "van", p_van, -20 * u, 10)
        front(c, "vishvamitra", 540, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss(t / .4)), talk=tk.get("VM", 0), mood="angry", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.4 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "van", p_van, 20 * u, 10)
        flash(c, q, .03, .3, (255, 230, 180))
        if q > .3: glow(c, 540, y0 - 480, 440, (255, 210, 120), .3 * ss((q - .3) / .4))
        stand(c, "ram", "hero", 520, T, 1.06, 1, y0, weapon=True, mood="n", head=-4 + 8 * ss((q - .4) / .3) - 8 * ss((q - .8) / .3))
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 25): in the dark forest Ram, thoughtful, asks; Vishvamitra explains to him."""
    u = ss(t / D); z = 1.08 + .05 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "van", p_van, -30 * u)
    stand(c, "ram", "stand", 240, T, 1.02, 1, y0, weapon=False, mood="sad", head=6 + 6 * sin(T * 1.2))
    stand(c, "vishvamitra", "talk", 860, T, 1.04, -1, y0, weapon=False, mood="n", a1u=50 + 18 * sin(T * 3), a1f=110, lean=6)
    leaves(c, T, 10, .7, 7581); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "देवताओं के नगर जैसा देश, भयानक जंगल कैसे बना?", "*Devtaon* ke nagar jaisa desh, *bhayanak jungle* kaise bana?", pad=.12),
 L("naav", "N", (S, "+10%", "+0Hz"), "सुबह नाव से गंगा पार करते हुए, बीच धारा में राम ने भयंकर गर्जना सुनी।", "Subah *naav* se Ganga paar karte hue, beech dhaara mein Ram ne bhayankar *garjana* suni.", pad=.12),
 L("milan", "VM", VM, "राम, मानसरोवर से आई सरयू यहाँ गंगा से मिलती है। यह उसी का शोर है!", "Ram, *Mansarovar* se aayi Sarayu yahan *Ganga* se milti hai. Yeh usi ka shor hai!", pad=.15),
 L("van", "RM", (M, "+6%", "+8Hz"), "भगवन, यह वन कितना डरावना है! शेर, बाघ, हाथी गरज रहे हैं!", "Bhagwan, yeh *van* kitna daraavna hai! Sher, baagh, haathi *garaj* rahe hain!", pad=.15),
 L("indra", "VM", (M, "-6%", "-18Hz"), "कभी वृत्रासुर को मारकर इंद्र को जो पाप लगा, वह यहीं गंगाजल से धुला था।", "Kabhi *Vritrasur* ko maarkar Indra ko jo *paap* laga, woh yahin Gangajal se dhula tha.", pad=.12),
 L("nagar", "VM", (M, "+0%", "-18Hz"), "प्रसन्न इंद्र के वरदान से मलद और करूष, देवताओं के नगरों जैसे समृद्ध हो गए।", "Prasann Indra ke *vardaan* se Malad aur Karush, *devtaon* ke nagaron jaise samriddh ho gaye.", pad=.15),
 L("tadka", "N", (S, "+4%", "-6Hz"), "फिर यहाँ जन्मी ताड़का, एक यक्षिणी, जिसमें हज़ार हाथियों का बल था!", "Phir yahan janmi *Tadka*, ek yakshini, jismein *hazaar haathiyon* ka bal tha!", pad=.2, pre=.45),
 L("ujda", "N", (S, "-6%", "-2Hz"), "उसका बेटा मारीच लोगों को मारता रहा। डर से यह देश उजड़कर जंगल बन गया।", "Uska beta *Marich* logon ko maarta raha. Darr se yeh desh ujadkar *jungle* ban gaya.", pad=.2),
 L("aagya", "VM", (M, "+6%", "-20Hz"), "राम, मेरी आज्ञा से उस दुष्ट ताड़का को मारो, और इस देश को मुक्त करो!", "Ram, meri *aagya* se us dusht Tadka ko maaro, aur is desh ko *mukt* karo!", pad=.25),
 L("end", "N", (S, "+8%", "+6Hz"), "अगले भाग में: एक स्त्री पर बाण? विश्वामित्र ने राम को क्या समझाया?", "Agle bhaag mein: ek *stri* par baan? Vishwamitra ne Ram ko kya *samjhaya*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, naav=1, milan=1, van=2, indra=0, nagar=1, tadka=2, ujda=1, aagya=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .13), (73.4, .09), (98, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [196, 220, 233, 294, 311, 392]; r = random.Random(75)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .5 if k % 8 == 0 else .38)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 480 * x) * np.exp(-x * 50), .16)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    rush = lambda t, g, d: au.add(f, t, au.band(au.noise(d), 120, 1800) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .3, au.bell(440, 2.4), .14); au.add(f, s + 1.2, boom(1.0), .24)
        if n == "naav": rush(s + D * .5, .35, D * .5 + .6); au.add(f, s + D * .65, boom(1.0), .22)
        if n == "milan": rush(s + D * .48, .3, D * .52)
        if n == "van": au.add(f, s + D * .4 + .5, boom(1.2), .3); wh(s + D * .6, .2, .8)
        if n == "indra": au.add(f, s + .3, au.bell(523, 2.6), .14); au.add(f, s + D * .5, au.bell(659, 2.6), .12)
        if n == "nagar": au.add(f, s + .2, au.bell(392, 3.0), .14)
        if n == "tadka": au.add(f, s + .5, boom(1.4), .4); au.add(f, s + .5, au.band(au.noise(1.6), 60, 700) * np.exp(-au.tarr(1.6) * 2), .35)
        if n == "ujda": au.add(f, s + .3, boom(1.0), .28); wh(s + D * .5, .2, 1.4)
        if n == "aagya": au.add(f, s + D * .6, au.bell(330, 2.4), .16)
        if n == "end": au.add(f, s + .2, boom(1.0), .22)
if __name__ == "__main__": run("bhaag075", LINES, SH, ("RAMAYAN  |  BHAAG 75", "TADKA KA VAN"), mus, fx)
