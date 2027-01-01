"""Ramayan bhaag 105 (Baal kaand, sarg 54): Vasishtha will not give Shabala, so King Vishvamitra resolves to carry her
away by force. Dragged off by the king's attendants, Shabala grieves: has the sage abandoned me, what fault have I
committed? She shakes off their hands, runs back and lays her head at Vasishtha's feet, weeping: why are they taking
me by force? Vasishtha: it is not my will, you have done no wrong; the king, drunk with desire, takes you by force; he
is a warrior, lord of the earth, with horses, elephants and chariots, mightier than I, I cannot defend you. Shabala:
the power of a warrior is nothing before a sage's; your strength is divine, born of spiritual discipline, limitless;
let me destroy the power and pride of this wicked king. Vasishtha: be it so, create an army. Lowing loudly, she brings
forth hundreds of warriors, who begin to destroy the king's army while he looks on.
Left out (next part, sarg 55 / end of 54): the king on his chariot, the shakas in yellow armour, the yogic weapons.
Script: scripts/105.md. Vasishtha and Raja Vishvamitra from the cast (unchanged); Shabala by shabala() of bhaag103.
    python engine/bhaag105.py preview   -> out/preview_bhaag105.jpg
    python engine/bhaag105.py           -> out/sample_bhaag105.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, live
import factory as fa
from front import front, turn
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag101 import tent, smoke
from bhaag103 import shabala, p_tapovan
from bhaag102 import hut
from bhaag021 import chariot
from bhaag056 import flag, birds
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (set after the imports, so nothing imported can change them)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
rig.CAST["vasishtha"] = fa.make(BY["Vasishtha"])
rig.CAST["raja"] = fa.make(BY["Raja Vishvamitra"])
for i, (seed, cl) in enumerate(((10501, (200, 60, 50)), (10502, (230, 150, 40)))):          # the king's attendants
    sp = fa.auto("sainik", seed, CASTF, f"Vishvamitra sevak {i}"); sp.update(weapon="none", cloth=cl, crown="turban"); rig.CAST[f"sevak{i}"] = fa.make(sp)
for i, (seed, cl, wpn) in enumerate(((10511, (40, 110, 120), "khadga"), (10512, (110, 60, 130), "bow"), (10513, (40, 90, 60), "danda"))):   # Shabala's warriors
    sp = fa.auto("sainik", seed, CASTF, f"Shabala yoddha {i}"); sp.update(weapon=wpn, cloth=cl, crown="helmet"); rig.CAST[f"yoddha{i}"] = fa.make(sp)

G = GY + 40

# ---------------- helpers
def hand(who, n, x, y, s, d, T, arm="a1", **k):
    """World place of the hand of a person drawn with stand(c, who, n, x, T, s, d, y, **k)."""
    v = live(pose(n, x=x, **k), T); J = solve(v, rig.CAST[who]["bulk"]); return world(J[arm][2], v, y, s, d)
def neck(x, y, k, d, bow=0.):
    """World place of the rope loop on Shabala's neck (just behind her head)."""
    return (x + d * (205 + 20 * bow) * k, y - (315 - 30 * bow) * k)
def rope(c, a, b, sag=40, a_=1.):
    p = smooth([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag), b], False)
    c.drawPath(p, line(INK, 12, a_)); c.drawPath(p, line((190, 150, 90), 7, a_))
def puller(c, who, x, T, s, d, y, tug, mood="angry"):
    """An attendant pulling a rope: body leaning back, both hands forward on the rope; returns the front hand."""
    k = dict(lean=-10 - 6 * tug, a1u=78, a1f=84, a2u=70, a2f=80, f1x=70, f2x=-90)
    stand(c, who, "stand", x, T, s, d, y, weapon=False, mood=mood, **k)
    return hand(who, "stand", x, y, s, d, T, **k)
def fade_in(c, a, draw):
    if a <= 0: return
    c.saveLayer(None, skia.Paint(Alphaf=min(1., a))); draw(); c.restore()

# ---------------- places
def p_dwaar(c):
    """The edge of Vasishtha's hermitage: a bamboo fence and a simple wooden gate, a dusty path leading out between
    tall trees to the open plain, where the king's tents stand far away."""
    r = random.Random(10521); wgrad(c, [(0, (104, 164, 224)), (.44, (230, 238, 230)), (.6, (246, 230, 186)), (1, (170, 150, 100))], -320, H + 320)
    cloudbank(c, r, 4, 160, 460, (255, 255, 255), .5, .8, 1.1)
    for i in range(9): tent(c, 380 + i * 120, 1090, 50, 90, ((236, 150, 30), (200, 50, 50), (240, 220, 180))[i % 3])
    c.drawRect(R(-320, 1080, W + 320, H + 320), fill((160, 166, 100)))
    for x, h in ((-220, 980), (40, 760), (1180, 1000), (1400, 820)): tree(c, x, 1200, h, r, (44, 116, 60), (86, 60, 42))
    c.drawPath(poly([(440, 1100), (640, 1100), (1100, H + 320), (-100, H + 320)]), fill((200, 176, 124)))
    for i in range(22):                                   # bamboo fence on both sides of the path
        x = -300 + i * 44 if i < 11 else 760 + (i - 11) * 56
        if -300 <= x <= 1400: c.drawRect(R(x - 9, 1040, x + 9, 1230), fill((176, 150, 80))); c.drawRect(R(x - 9, 1040, x + 9, 1230), line(INK, 3))
    for yy in (1090, 1170): c.drawLine(-300, yy, 180, yy, line((150, 120, 60), 8)); c.drawLine(760, yy, 1400, yy, line((150, 120, 60), 8))
    for x in (200, 740): c.drawRect(R(x - 20, 900, x + 20, 1240), fill((120, 80, 50))); c.drawRect(R(x - 20, 900, x + 20, 1240), line(INK, 5))
    shape(c, poly([(160, 900), (470, 830), (780, 900), (780, 930), (160, 930)]), (190, 160, 96), 5)
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1250, 2200); c.drawLine(x, y, x + r.uniform(-8, 8), y - 24, line((120, 150, 76), 4))

def p_kutir(c):
    """In front of Vasishtha's own leaf hut: the doorway with a hanging mat, a raised mud platform, water pots, a deer
    skin seat, banana plants and flowering creepers; soft late-morning light through the leaves."""
    r = random.Random(10522); wgrad(c, [(0, (120, 176, 214)), (.4, (226, 236, 214)), (.6, (236, 220, 176)), (1, (140, 120, 80))], -320, H + 320)
    for i in range(7): tree(c, -320 + i * 280 + r.uniform(-40, 40), 1160, r.uniform(760, 960), r, (38, 104, 58), (80, 56, 40))
    hut(c, 540, 1180, 1.5)
    c.drawRect(R(-320, 1170, W + 320, H + 320), fill((150, 130, 88)))
    shape(c, poly([(-320, 1170), (1400, 1170), (1400, 1210), (-320, 1210)]), (190, 160, 110), 4)
    for x in (-120, 1200):                                # banana plants
        c.drawRect(R(x - 18, 820, x + 18, 1180), fill((110, 150, 70)))
        for s_ in (-1, 1):
            for j in range(2): c.drawPath(smooth([(x, 840 + j * 90), (x + s_ * 120, 760 + j * 90), (x + s_ * 260, 820 + j * 100), (x + s_ * 120, 870 + j * 90)]), fill((70, 150, 70)))
    for x in (120, 960):
        shape(c, smooth([(x - 50, 1200), (x - 62, 1140), (x, 1104), (x + 62, 1140), (x + 50, 1200)]), (186, 100, 60), 4)
    for i in range(34):
        x = r.uniform(-300, 1380); y = r.uniform(1150, 1210); c.drawCircle(x, y, r.uniform(7, 11), fill(r.choice([(250, 160, 190), (255, 230, 120), (255, 255, 255)]), .9))
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1260, 2200); c.drawLine(x, y, x + 30, y, line((126, 106, 70), 4))

def p_maidaan(c):
    """The open plain outside the hermitage: the king's great army camp on the horizon (tents, flags), dust in the
    air, the hermitage trees at the side, a wide empty field in front."""
    r = random.Random(10523); wgrad(c, [(0, (140, 150, 190)), (.44, (230, 214, 190)), (.6, (236, 200, 150)), (1, (170, 140, 96))], -320, H + 320)
    pts = [(-320, 1020)]; x = -320
    while x < W + 320: x += r.uniform(160, 260); pts.append((x, 1020 - r.uniform(100, 240)))
    pts.append((W + 320, 1020)); c.drawPath(poly(pts), fill((150, 150, 170)))
    for i in range(16): tent(c, -280 + i * 110, 1050 + (i % 2) * 20, 46, 80, ((236, 150, 30), (200, 50, 50), (240, 220, 180))[i % 3])
    c.drawRect(R(-320, 1060, W + 320, H + 320), fill((186, 160, 110)))
    for x, h in ((-260, 900), (1340, 860)): tree(c, x, 1180, h, r, (44, 110, 60), (86, 60, 42))
    for i in range(70): x, y = r.uniform(-300, 1380), r.uniform(1120, 2200); c.drawLine(x, y, x + 34, y, line((156, 130, 86), 4))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Shabala, big, a rope on her neck, is dragged off by two of the king's attendants at the left; she digs in
    and throws her head back; the camera pushes in."""
    look.sun(.4, .12, .3); u = ss(t / D); z = .9 + .08 * u; y0 = G + 40
    cam(c, z, 590, hy(z, y0 - 700, 720)); bg(c, "dwaar", p_dwaar, -30 * u, 0)
    tug = .5 + .5 * sin(T * 4.2); sx = 880 - 30 * tug
    b = -.35 + .2 * sin(T * 4.2 + 1)
    shabala(c, sx, y0 + 10, 1.15, T, -1, step=.35 * sin(T * 4.2), bow=b, halo=0)
    nk = neck(sx, y0 + 10, 1.15, -1, b)
    h1 = puller(c, "sevak1", 130, T + .4, .98, 1, y0 - 20, tug)
    h0 = puller(c, "sevak0", 300, T, 1.04, 1, y0, tug)
    rope(c, h1, h0, 20); rope(c, h0, nk, 30 - 20 * tug)
    vig(c)
def s_hukm(c, t, D, tk, T):
    """King Vishvamitra, close, refused and angry, points at the cow: take her by force! Then his two attendants
    stride past towards the hermitage."""
    look.sun(.4, .12, .2); cut = D * .55; y0 = G + 40
    if t < cut:
        u = ss(t / cut); z = 1.35 + .12 * u
        cam(c, z, 470, hy(z, y0 - 960, 640)); bg(c, "tapovan", p_tapovan, -30 * u, 0)
        k = ss((t - .3) / .5)
        stand(c, "raja", "point" if k > .5 else "stand", 420, T, 1.08, 1, y0, weapon=False, mood="angry", head=-6 * k, lean=4 + 6 * k)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.0 + .04 * v
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "dwaar", p_dwaar, 20 * v, 0)
    walk(c, "sevak0", 120, 720, q, 0, D - cut, 1.04, 1, y0, mood="angry")
    walk(c, "sevak1", -80, 480, q, .15, D - cut, .96, 1, y0 - 20, mood="angry")
    vig(c)
def s_vilaap(c, t, D, tk, T):
    """Shabala, close on her head and neck, being pulled along, grieving: has the sage abandoned me? The rope runs
    off to the left; her head droops and lifts again."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.25 + .1 * u; y0 = G + 40
    sx = 760 - 80 * u
    cam(c, z, sx - 260, hy(z, y0 - 700, 660)); bg(c, "dwaar", p_dwaar, -30 * u, 0)
    b = .55 + .25 * sin(T * 1.4)
    shabala(c, sx, y0, 1.25, T, -1, step=u * 6, bow=b, halo=0)
    nk = neck(sx, y0, 1.25, -1, b); tug = .5 + .5 * sin(T * 3)
    h0 = puller(c, "sevak0", sx - 780, T, 1.04, 1, y0 - 10, tug)
    rope(c, h0, nk, 40)
    vig(c)
def s_charan(c, t, D, tk, T):
    """Shabala shakes off the attendants (the rope falls, they stagger), runs back into the hermitage and lays her
    head at Vasishtha's feet; the sage looks down at her, grieved."""
    look.sun(.4, .12, .3); y0 = G + 40; cut = D * .3
    if t < cut:
        u = ss(t / cut); z = 1.0 + .04 * u
        cam(c, z, 560, hy(z, y0 - 860, 660)); bg(c, "dwaar", p_dwaar, 0, 0)
        j = ss((t - .15) / .35); sx = 760 + 60 * j
        shabala(c, sx, y0 + 10, 1.1, T, 1, step=T * 5 * j, bow=-.3 * (1 - j), halo=0)
        stand(c, "sevak0", "stagger" if j > .3 else "stand", 330 - 90 * j, T, 1.02, 1, y0, weapon=False, mood="shock", lean=-14 - 12 * j, a1u=60 - 50 * j, a1f=80)
        stand(c, "sevak1", "stand", 110 - 60 * j, T + .3, .98, 1, y0 - 20, weapon=False, mood="shock", lean=-10 - 10 * j, a1u=60, a1f=80)
        if j < .9: rope(c, (330 - 90 * j + 90, y0 - 330), (sx + 236, y0 - 300 + 260 * j), 60, 1 - j)
        vig(c); return
    q = t - cut; w = ss(q / ((D - cut) * .5)); z = 1.02 + .06 * ss(q / (D - cut))
    cam(c, z, 600, hy(z, y0 - 900, 640)); bg(c, "tapovan", p_tapovan, -20 * w, 0)
    sx = -200 + 600 * w; bw = ss((q - (D - cut) * .5) / .5)
    stand(c, "vasishtha", "stand", 930, T, 1.06, -1, y0 + 10, weapon=False, mood="sad", a1u=20 + 30 * bw, a1f=60 + 30 * bw, head=4 + 10 * bw)
    shabala(c, sx, y0 + 20, 1.05, T, 1, step=(sx * .03 if w < 1 else 0.), bow=bw, halo=0)
    vig(c)
def s_vivash(c, t, D, tk, T):
    """Vasishtha, close, facing us at his hut, sad and gentle: it is not my will; the king, with his army of horses,
    elephants and chariots, is mightier than I."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.5 + .14 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "kutir", p_kutir, 30 - 40 * u, 0)
    front(c, "vasishtha", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), talk=tk.get("VS", 0), mood="sad", shadow=True)
    vig(c)
def s_tapobal(c, t, D, tk, T):
    """Shabala lifts her head to the sage and speaks: a sage's power is far greater than a warrior's; Vasishtha at
    the left listens and slowly nods; a soft light around her."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.02 + .07 * u; y0 = G + 30
    cam(c, z, 600, hy(z, y0 - 900, 640)); bg(c, "kutir", p_kutir, -30 * u, 0)
    nod = 6 * ss((t - D * .5) / .4) * sin(T * 4)
    stand(c, "vasishtha", "stand", 400, T, 1.04, 1, y0, weapon=False, mood="sad" if t < D * .5 else "n", a1u=20, a1f=60, head=6 + nod)
    shabala(c, 900, y0 + 10, 1.0, T, -1, bow=-.15 - .1 * sin(T * 1.5), halo=.2 + .15 * ss(t / D))
    vig(c)
def s_ghamand(c, t, D, tk, T):
    """Payoff: Shabala, big, stands firm facing the far camp of the king's army: let me break this king's pride;
    her head rises, she stamps a hoof."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.05 + .1 * u; y0 = G + 40
    cam(c, z, 600, hy(z, y0 - 780, 640)); bg(c, "maidaan", p_maidaan, -40 * u, 0)
    for i, x in enumerate((120, 420, 760)): flag(c, x, y0 - 420, T + i, .45, ((236, 150, 30), (200, 40, 50))[i % 2])
    st = ss((t - D * .4) / .2) * (1 - ss((t - D * .6) / .2))
    shabala(c, 640, y0 + 20, 1.35, T, -1, step=st * 1.2, bow=-.2 - .3 * ss(t / (D * .6)), halo=.25 + .15 * u)
    vig(c)
def s_aagya(c, t, D, tk, T):
    """Vasishtha, facing us, raises his hand: be it so! create an army by your power; Shabala at the side bows."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.06 + .08 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "kutir", p_kutir, 20 - 30 * u, 0)
    shabala(c, 800, y0 + 20, .95, T, -1, bow=.3 * ss((t - D * .5) / .5), halo=0)
    front(c, "vasishtha", 290, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), talk=tk.get("VS", 0), mood="n", shadow=True)
    vig(c)
def s_hunkaar(c, t, D, tk, T):
    """Shabala throws her head up and lows; in her light warriors rise out of the plain, one after the other, and
    stride towards the king's camp."""
    look.mood("sandhya"); look.sun(.5, .14, .3); u = ss(t / D); z = 1.02 + .08 * u; y0 = G + 40
    cam(c, z, 500, hy(z, y0 - 640, 640)); bg(c, "maidaan", p_maidaan, -30 * u, 0)
    lo = ss(t / .5) * (1 - .4 * ss((t - 1.6) / .5))
    for i in range(4):                                     # far row first, then near
        row = 0 if i < 2 else 1; j = i % 2; a = ss((t - .5 - .35 * i) / .5)
        x0 = ((110, 310), (30, 240))[row][j]; s = (.74, .92)[row]; yy = y0 - (110, 0)[row]
        fade_in(c, a, lambda x0=x0, s=s, yy=yy, i=i: walk(c, f"yoddha{i % 3}", x0, x0 - 60, t, 1.2 + .3 * i, D + .5, s, -1, yy, weapon=True, mood="angry"))
    shabala(c, 840, y0 + 40, 1.12, T, -1, bow=-.7 * lo, halo=.2 + .4 * lo)
    look.particles(c, "dust", T, 24, (-200, 900, 1280, 1500), 105)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 55): evening, embers in the air; the king, furious, rides out on his golden chariot and raises his
    sword against Shabala's warriors."""
    look.mood("sandhya"); look.sun(.5, .14, .3); u = ss(t / D); z = 1.0 + .08 * u; y0 = G + 60
    cam(c, z, 560, hy(z, y0 - 940, 680)); bg(c, "maidaan", p_maidaan, -40 * u, 0)
    k = ss((t - .4) / .5); cx = 360 + 60 * u; kc = 1.9
    rider = lambda c: stand(c, "raja", "point" if k > .5 else "guard", cx - 30 * kc, T, .92, 1, y0 - 185 * kc, weapon=True, mood="angry", head=-6 * k, shadow=False)
    chariot(c, cx, y0, kc, T, rider=rider)
    look.particles(c, "ember", T, 30, (-200, 300, 1280, 1800), 1051)
    vig(c)

N = (S, "+2%", "+0Hz"); VS = (M, "-6%", "-14Hz"); RV = (M, "+0%", "-6Hz"); SB = (S, "-4%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "राजा के सेवक जिस गाय को घसीट ले गए, उसने ऋषि से क्या माँगा?", "Raja ke sevak jis gaay ko *ghaseet* le gaye, usne rishi se kya *maanga*?", pad=.1),
 L("hukm", "N", (S, "+10%", "+0Hz"), "वसिष्ठ नहीं माने, तो राजा विश्वामित्र ने शबला को ज़बरदस्ती ले जाने की ठान ली।", "Vasishtha nahi maane, to Raja Vishvamitra ne Shabala ko *zabardasti* le jaane ki thaan li.", pad=.1),
 L("vilaap", "SB", (S, "-10%", "-2Hz"), "क्या ऋषि ने मुझे त्याग दिया? मैंने क्या अपराध किया है?", "Kya rishi ne mujhe *tyaag* diya? Maine kya *aparaadh* kiya hai?", pad=.1),
 L("charan", "N", (S, "+8%", "+2Hz"), "सेवकों के हाथ झटककर, शबला दौड़ी, और वसिष्ठ के चरणों में सिर रख दिया।", "Sevakon ke haath *jhatakkar*, Shabala daudi, aur Vasishtha ke *charnon* mein sir rakh diya.", pad=.1),
 L("vivash", "VS", (M, "-10%", "-16Hz"), "शबला, यह मेरी इच्छा नहीं। हाथी, रथ, घोड़ों वाला वह राजा मुझसे बलवान है।", "Shabala, yeh meri *ichchha* nahi. Haathi, rath, ghodon wala woh raja mujhse *balwaan* hai.", pad=.1),
 L("tapobal", "SB", (S, "+0%", "+0Hz"), "नहीं भगवन! ऋषि का तपोबल, क्षत्रिय के बल से कहीं बड़ा है।", "Nahi Bhagvan! Rishi ka *tapobal*, kshatriya ke bal se kahin *bada* hai.", pad=.1),
 L("ghamand", "SB", (S, "+8%", "-6Hz"), "मुझे आज्ञा दीजिए, मैं इस दुष्ट राजा का बल और घमंड तोड़ दूँ!", "Mujhe *aagya* dijiye, main is dusht raja ka bal aur *ghamand* tod doon!", pad=.15, pre=.4),
 L("aagya", "VS", (M, "-2%", "-14Hz"), "ऐसा ही हो! अपने तप से एक सेना रच दो!", "Aisa hi ho! Apne tap se ek *sena* rach do!", pad=.1),
 L("hunkaar", "N", (S, "+12%", "+2Hz"), "शबला ने ज़ोर से हुंकार भरी, और सैकड़ों योद्धा प्रकट हो गए!", "Shabala ne zor se *hunkaar* bhari, aur saikdon *yoddha* prakat ho gaye!", pad=.1, pre=.3),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: शबला की सेना ने राजा विश्वामित्र की सेना का क्या हाल किया?", "Agle bhaag mein: Shabala ki sena ne Raja Vishvamitra ki sena ka kya *haal* kiya?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, hukm=2, vilaap=0, charan=2, vivash=0, tapobal=1, ghamand=2, aagya=1, hunkaar=2, agle=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .11), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(105)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .25 if h >= 2 else .3
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .28 if k % 8 == 0 else .16)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 480 * x) * np.exp(-x * 50), .05)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def moo(d=1.4):
    x = au.tarr(d); f = 120 + 40 * np.minimum(1, x / .3) - 30 * np.maximum(0, x - .8)
    ph = 2 * pi * np.cumsum(f) / SR; return (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * np.minimum(1, x / .15) * np.exp(-np.maximum(0, x - 1.0) * 5)
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); au.add(f, s + .6, moo(1.2), .06)
        if n == "hukm": au.add(f, s + .4, boom(.8), .12)
        if n == "charan": wh(s + .3, .25, .4); au.add(f, s + D * .8, au.bell(659, 3.0), .08)
        if n == "ghamand": au.add(f, s + D * .45, thump(), .3); au.add(f, s, boom(1.0), .12)
        if n == "aagya": au.add(f, s + .2, au.bell(784, 3.0), .1)
        if n == "hunkaar":
            au.add(f, s, moo(1.8), .1); au.add(f, s + .3, boom(1.2), .18)
            for k in range(6): au.add(f, s + .9 + .3 * k, thump(), .14)
        if n == "agle": au.add(f, s + .2, boom(.9), .14)
if __name__ == "__main__": run("bhaag105", LINES, SH, ("RAMAYAN  |  BHAAG 105", "SHABALA PAR ZOR"), mus, fx)
