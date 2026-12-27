"""Ramayan bhaag 83 (Baal kaand, sarg 32): on the bank of the Shona, Vishvamitra tells Ram of his forefathers. King
Kusha had four sons; he told them: "protect and nourish your subjects". They founded four cities: Kaushambi, Mahodaya,
Dharmaranya and Girivraj (Basumati), ringed by five peaks, the Shona/Magadhi winding through like a garland.
Kushanabha wed the apsara Ghritachi and had a hundred lovely daughters; one day, singing and dancing in the garden,
they were seen by Vayu: "be wedded to me, I will make you immortal, beautiful for ever". They refused: "we shall not
choose husbands without our father; he is as a god to us, we wed whom he chooses". Vayu, enraged, entered their
bodies and twisted them; in tears they came to their father, who asked: "who, disregarding justice, has done this?"
Script: scripts/083.md. Ram, Lakshman, Vishvamitra, Vayu from the cast (unchanged); Kush and Kushnabh are new in the
cast. Kush's sons and the princesses are nameless.
    python engine/bhaag083.py preview   -> out/preview_bhaag083.jpg
    python engine/bhaag083.py           -> out/sample_bhaag083.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, stars, moon
import factory as fa
from front import front, turn
from bhaag001 import throne, seated, pillar, arch
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag076 import fire
from bhaag082 import p_shona_raat, rock
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Vayu", "Kush", "Kushnabh"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["vayu"]["weapon"] = None
for i, (cl, jw) in enumerate((((200, 120, 40), (240, 200, 70)), ((40, 90, 150), (230, 230, 240)), ((150, 40, 90), (250, 200, 80)), ((90, 120, 60), (240, 170, 60)))):
    sp = fa.auto("sainik", 8301 + i, CASTF, f"Kush ka putra {i + 1}")
    sp.update(crown="low", top="uttariya", cloth=list(cl), jewel=list(jw), weapon="none", beard="moustache" if i < 2 else "none")
    rig.CAST[f"putra{i + 1}"] = fa.make(sp)
def woman(key, **k):
    sp = dict(name=key, kind="human", sex="f", age="young", hair="braid", hair_rgb=[24, 14, 22], crown="tiara", tilak="bindi",
              eyes="kind", top="blouse", lower="saree", weapon="none", skin=[238, 200, 160], edge=[250, 206, 90]); sp.update(k); rig.CAST[key] = fa.make(sp)
woman("kanya1", cloth=[220, 50, 90], jewel=[250, 210, 80])                        # the one who answers Vayu
woman("kanya2", cloth=[250, 160, 40], jewel=[200, 40, 60], skin=[226, 180, 136])
woman("kanya3", cloth=[60, 150, 190], jewel=[250, 230, 120], skin=[244, 212, 176])
woman("kanya4", cloth=[140, 70, 170], jewel=[250, 220, 100], skin=[230, 190, 146])
woman("kanya5", cloth=[40, 150, 100], jewel=[250, 120, 150], skin=[240, 204, 166])

# ---------------- places, painted once
G = GY + 40
def p_kush(c):
    """Kush's hall: deep green walls with gold arches, white pillars, a green-gold floor with a long carpet."""
    wgrad(c, [(0, (16, 40, 30)), (.45, (40, 100, 70)), (.7, (120, 150, 90)), (1, (60, 80, 50))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, (230, 200, 110))
    glow(c, 540, 820, 600, (255, 240, 200), .45)
    throne(c)
    for x in (-40, 210, 870, 1120): pillar(c, x, 360, 1320, 46, (236, 232, 214), (230, 190, 70))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((70, 96, 60))); c.drawPath(poly([(380, 1260), (700, 1260), (1150, H + 320), (-70, H + 320)]), fill((40, 120, 80)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((50, 70, 44), 3, .5))
    for i in range(14): x = -60 + i * 90; c.drawPath(smooth([(x, 300), (x + 45, 360), (x + 90, 300)], False), line((250, 210, 80), 18)); c.drawCircle(x + 45, 372, 10, fill((40, 160, 90)))
def city(c, x, y, s, rgb):
    """A small walled city seen from far: wall, a few towers and domes with gold tops."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (dx, h, w) in enumerate(((-120, 150, 50), (-40, 230, 60), (50, 190, 55), (130, 140, 45))):
        shape(c, poly([(dx - w, 0), (dx - w, -h), (dx + w, -h), (dx + w, 0)]), mix(rgb, (255, 255, 255), .15 * (k % 2)), 4)
        shape(c, smooth([(dx - w, -h), (dx - w * .7, -h - w * .9), (dx, -h - w * 1.5), (dx + w * .7, -h - w * .9), (dx + w, -h)]), (240, 196, 80), 4)
    shape(c, poly([(-190, 0), (-190, -70), (190, -70), (190, 0)]), mix(rgb, (60, 30, 30), .2), 4)
    for k in range(-180, 190, 40): c.drawRect(R(k, -90, k + 20, -70), fill(mix(rgb, (60, 30, 30), .2)))
    c.restore()
def p_desh(c):
    """The land from high up: a clear sky, five green peaks in a ring around the city Girivraj in the middle, the river
    winding through the hills like a garland; three far cities on the plain."""
    r = random.Random(8302); wgrad(c, [(0, (110, 170, 230)), (.4, (200, 226, 240)), (.5, (180, 210, 160)), (1, (90, 140, 70))], -320, H + 320)
    cloudbank(c, r, 5, 250, 600, (255, 255, 255), .7, .7, 1.2)
    for x, y, h in ((-100, 1150, 520), (200, 1050, 600), (540, 980, 640), (880, 1050, 600), (1180, 1150, 520)):
        shape(c, smooth([(x - 300, y + 300), (x - 120, y - h * .5), (x, y - h), (x + 120, y - h * .5), (x + 300, y + 300)]), mix((80, 130, 70), (40, 60, 40), r.random() * .3), 6)
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((110, 160, 80)))
    pts = [(-320, 1500), (60, 1420), (300, 1560), (560, 1460), (800, 1600), (1050, 1480), (1400, 1560)]
    c.drawPath(smooth(pts, False), line((70, 130, 190), 80)); c.drawPath(smooth(pts, False), line((150, 200, 240), 30, .6))
def p_udyan(c):
    """Kushnabh's garden: soft pink-blue sky, flowering trees, a hedge with blossoms, flower beds, green lawn."""
    r = random.Random(8303); wgrad(c, [(0, (120, 160, 220)), (.45, (250, 210, 220)), (.62, (230, 236, 200)), (1, (100, 160, 90))], -320, H + 320)
    cloudbank(c, r, 4, 400, 700, (255, 240, 245), .6, .7, 1.1)
    for x in range(-300, 1400, 120): c.drawOval(R(x - 90, 1120, x + 90, 1260), fill((80, 140, 80))); c.drawCircle(x + 20, 1150, 12, fill((250, 140, 170)))
    for x, h, lf in ((-220, 1080, (230, 120, 160)), (40, 820, (90, 150, 80)), (1050, 860, (240, 150, 180)), (1300, 1060, (90, 150, 80))): tree(c, x, 1260, h, r, lf, (90, 60, 50))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((120, 180, 100)))
    for i in range(70):
        x, y = r.uniform(-300, 1380), r.uniform(1250, 1330); c.drawCircle(x, y, r.uniform(10, 18), fill(r.choice([(250, 120, 160), (255, 220, 80), (250, 250, 250), (240, 90, 80)])))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1400, 2200); c.drawLine(x, y, x + 30, y - 14, line((96, 150, 80), 4))
def p_mahal(c):
    """Kushnabh's palace room: white marble with blue inlay, tall arched windows with a pale sky, a blue floor."""
    r = random.Random(8304); wgrad(c, [(0, (40, 50, 100)), (.4, (190, 200, 230)), (.7, (236, 236, 244)), (1, (150, 160, 200))], -320, H + 320)
    for x in (100, 540, 980):
        shape(c, poly(arch_pts(x, 1120, 140, 560)), (200, 220, 250), 5)
    for x in (-60, 320, 760, 1140): pillar(c, x, 300, 1320, 44, (244, 244, 250), (90, 120, 200))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((70, 90, 150)))
    for i in range(9): c.drawLine(-320 + i * 220, 1290, -1200 + i * 420, H + 320, line((60, 78, 132), 4))
    for x in (320, 760): look.diya(c, x, 1300, 1.0, 0, x)
def arch_pts(x, y, w, h):
    return [(x - w, y), (x - w, y - h * .65)] + [(x - cos(a) * w, y - h * .65 - sin(a) * h * .35) for a in np.linspace(0, pi, 13)[1:-1]] + [(x + w, y - h * .65), (x + w, y)]

# ---------------- things
def winds(c, T, n=12, a=.5, seed=1, d=1):
    """White wind streaks rushing across."""
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(300, 1700); l = r.uniform(160, 380); k = r.uniform(700, 1300); x = (r.uniform(0, 2200) + T * k) % 2200 - 500
        if d < 0: x = W - x
        c.drawPath(smooth([(x, y), (x + l * .5 * d, y - 14 * sin(T * 3 + i)), (x + l * d, y)], False), line((255, 255, 255), 5, a))
def swirl(c, x, y, T, a=1., rr=300, ry=.55):
    """A whirl of wind around a person or group (Vayu's power)."""
    if a <= 0: return
    for i in range(6):
        q = T * 2.4 + i * pi / 3; r0 = rr * (.8 + .2 * sin(T * 2 + i))
        pts = [(x + cos(q + k * .12) * r0 * (1 + k * .02), y + sin(q + k * .12) * r0 * ry) for k in range(9)]
        c.drawPath(smooth(pts, False), line((240, 250, 255), 9, .7 * a))
def leaves(c, T, n=10, seed=2, a=1.):
    r = random.Random(seed)
    for i in range(n):
        k = r.uniform(400, 800); x = (r.uniform(0, 2000) + T * k) % 2000 - 400; y = r.uniform(400, 1600) + 60 * sin(T * 2 + i)
        c.save(); c.translate(x, y); c.rotate(T * 200 + i * 40); c.drawOval(R(-14, -6, 14, 6), fill(r.choice([(250, 120, 160), (110, 170, 70)]), a)); c.restore()
def dance(c, who, x, T, s, d, y, ph=0.):
    """A princess dancing: arms waving up and down in turn, a sway of the body, a small step."""
    q = T * 2.6 + ph; a = sin(q); b = sin(q + 1.8)
    stand(c, who, "stand", x + 16 * sin(q * .5), T, s, d, y, weapon=False, mood="happy",
          a1u=90 + 50 * a, a1f=130 + 30 * a, a2u=60 + 50 * b, a2f=110 + 30 * b, lean=2 + 6 * sin(q * .5), head=-6 + 8 * b,
          f1x=48 + 20 * max(0, a), f2x=-52)
def bent(c, who, x, T, s, d, y, k=1., talk=0):
    """A princess twisted by the wind: bent forward, arms drawn in, head low, sad."""
    stand(c, who, "stand", x, T, s, d, y, weapon=False, mood="sad", talk=talk, h=282 - 70 * k, lean=4 + 40 * k, head=10 + 20 * k,
          a1u=20 + 30 * k, a1f=50 + 80 * k, a2u=-12 + 40 * k, a2f=14 + 110 * k, f1x=48 + 20 * k, f2x=-52 - 10 * k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: in a flowering garden Vayu stands big, facing us, wind whirling round him; a princess before him lifts her
    hand and says no (face below the hook question)."""
    u = ss(t / D); z = 1.2 + .1 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 960, 640)); bg(c, "udyan", p_udyan, -30 * u, 10)
    winds(c, T, 10, .35, 8311)
    front(c, "vayu", 800, y0, 1.12, T, sit=0, arms=("rest", "abhay", .3 + .3 * sin(T * 1.6)), mood="happy" if t < D * .6 else "angry", shadow=False)
    swirl(c, 800, y0 - 520, T, .8, 330)
    no = ss((t - .5) / .4)
    stand(c, "kanya1", "talk", 250, T, 1.02, 1, y0 + 30, weapon=False, mood="angry", a1u=30 + 30 * no, a1f=60 + 100 * no, lean=-6 * no, head=-6 + 4 * sin(T * 2))
    leaves(c, T, 8, 8312); vig(c)
def s_katha(c, t, D, tk, T):
    """Night by the Shona, the sacred fire burns; Vishvamitra, seated on a rock and facing us, tells; Ram and Lakshman
    listen with joined palms."""
    look.mood("raat"); u = ss(t / D); z = 1.14 + .1 * u; y0 = G; cam(c, z, 590, hy(z, y0 - 760, 560)); bg(c, "shona_raat", p_shona_raat, 20 * u, 10)
    rock(c, 830, y0, 190, 150)
    front(c, "vishvamitra", 830, y0, 1.0, T, sit=1, arms=("knees", "talk", .5 + .5 * sin(T * 1.6)), talk=.3 * abs(sin(T * 6)), mood="happy", shadow=False)
    stand(c, "lakshman", "namaste", 270, T + .5, .9, 1, y0 + 10, weapon=False, mood="n", head=14 + 4 * sin(T * 1.3))
    stand(c, "ram", "namaste", 430, T, .94, 1, y0 + 10, weapon=False, mood="happy", head=14 + 5 * sin(T * 1.1))
    fire(c, 640, y0 + 60, T, .9); look.light(c, 640, y0 - 20, (255, 150, 60), 520, 1.2)
    vig(c)
def s_kush(c, t, D, tk, T):
    """King Kush on his throne, facing us, speaks to his four sons who stand two by two with joined palms; the camera
    moves in to the king."""
    u = ss(t / D); z = 1.0 + .45 * ss((t - D * .35) / (D * .6)); cam(c, z, 540, 960 - 60 * ss((t - D * .35) / (D * .6))); bg(c, "kush", p_kush, 0, 10)
    seated(c, "kush", T, x=540, s=.94, arms="talk", talk=.35 * abs(sin(T * 5)) * (t > .4), mood="n")
    for i, (x, d, y, s) in enumerate(((250, 1, G - 90, .7), (830, -1, G - 90, .7), (50, 1, G + 60, .86), (1030, -1, G + 60, .86))):
        b = ss((t - .2 - .15 * i) / .6)
        stand(c, f"putra{i + 1}", "namaste", x, T + i * .7, s, d, y, weapon=False, mood="happy", lean=8 + 10 * b, head=12 + 6 * b)
    vig(c)
def s_nagar(c, t, D, tk, T):
    """The land from high up: one by one four cities rise (three on the plain, Girivraj in the ring of five peaks with
    the river round it); the camera glides down to Girivraj."""
    u = ss(t / D); z = 1.0 + .3 * u; cam(c, z, 540, 1100 + 80 * u); bg(c, "desh", p_desh, 0, 0)
    for i, (x, y, s, rgb) in enumerate(((150, 1330, .55, (236, 210, 170)), (930, 1330, .55, (230, 200, 190)), (300, 1700, .7, (240, 220, 200)), (560, 1260, .85, (246, 230, 210)))):
        k = ss((t - .3 - D * .2 * i) / .5)
        if k > 0: city(c, x, y, s * (.6 + .4 * k), rgb); k < 1 and glow(c, x, y - 100 * s, 260 * s, (255, 240, 200), .5 * (1 - k))
    vig(c)
def s_betiyan(c, t, D, tk, T):
    """The hundred daughters dance and sing in the garden: three in front, two behind, arms waving."""
    u = ss(t / D); z = 1.04 + .08 * u; y0 = G; cam(c, z, 540 + 40 * sin(t * .6), hy(z, y0 - 900, 520)); bg(c, "udyan", p_udyan, 30 * u, 10)
    dance(c, "kanya4", 345, T, .74, 1, y0 - 130, 1.0); dance(c, "kanya5", 735, T, .74, -1, y0 - 130, 2.4)
    dance(c, "kanya2", 150, T, .92, 1, y0, .3); dance(c, "kanya1", 540, T, .96, -1, y0 + 10, 1.7); dance(c, "kanya3", 930, T, .92, -1, y0, 3.1)
    leaves(c, T, 6, 8331, .8); vig(c)
def s_vayu(c, t, D, tk, T):
    """Vayu, close, facing us, his hand held out: marry me, I will make you immortal; wind whirls round him."""
    u = ss(t / D); z = 1.45 + .1 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 1000, 520)); bg(c, "udyan", p_udyan, -40 * u, 10)
    winds(c, T, 8, .3, 8341)
    front(c, "vayu", 560, y0, 1.1, T, sit=0, arms=("rest", "talk", .5 + .5 * sin(T * 1.4)), talk=tk.get("VY", 0), mood="happy", shadow=False)
    swirl(c, 560, y0 - 560, T, .7, 340)
    vig(c)
def s_inkaar(c, t, D, tk, T):
    """The princess, close, answers Vayu firmly; her sister behind her nods; Vayu at the right listens, his face hardens."""
    u = ss(t / D); z = 1.2 + .08 * u; y0 = G; cam(c, z, 500, hy(z, y0 - 920, 560)); bg(c, "udyan", p_udyan, 20 * u, 10)
    stand(c, "kanya2", "namaste", 110, T + .4, .94, 1, y0, weapon=False, mood="n", head=14 + 7 * sin(T * 2.2))
    stand(c, "kanya1", "talk", 400, T, 1.02, 1, y0, weapon=False, mood="n", talk=tk.get("KN", 0), a1u=50, a1f=118, lean=-2, head=-4)
    stand(c, "vayu", "stand", 820, T, 1.1, -1, y0, weapon=False, mood="angry" if t > D * .7 else "n", head=-4 + 6 * ss((t - D * .7) / .4))
    vig(c)
def s_krodh(c, t, D, tk, T):
    """Payoff: Vayu, angry, points; his wind whirls round the princesses and they bend, twisted, weeping."""
    look.mood("sandhya"); u = ss(t / D); z = 1.08 + .08 * u; y0 = G; sx, sy = punchcam(t, [(.3, .6)], amp=12); c.translate(sx, sy)
    cam(c, z, 530, hy(z, y0 - 920, 560)); bg(c, "udyan", p_udyan, -20 * u, 10)
    c.drawRect(R(-400, -400, W + 400, H + 400), fill((40, 40, 70), .25 * ss(t / .8)))
    winds(c, T, 14, .5, 8351, -1)
    k = ss((t - .6) / 1.2)
    stand(c, "vayu", "point", 880, T, 1.0, -1, y0, weapon=False, mood="angry", a1u=82, a1f=92, lean=8)
    for i, (who, x) in enumerate((("kanya2", 110), ("kanya1", 400))): bent(c, who, x, T + i * .6, .98, 1, y0 + 20 * i, k * (.9 + .1 * sin(T * 3 + i)))
    swirl(c, 270, y0 - 360, T * 1.4, .9 * (1 - .6 * ss((t - D * .7) / .5)), 380, .7)
    leaves(c, T * 1.6, 10, 8352); vig(c)
def s_pita(c, t, D, tk, T):
    """Kushnabh, facing us in his white palace, grieved, asks who did this; his bent daughters stand before him."""
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G; cam(c, z, 600, hy(z, y0 - 960, 540)); bg(c, "mahal", p_mahal, 20 * u, 10)
    front(c, "kushnabh", 800, y0, 1.08, T, sit=0, arms=("rest", "talk", .5 + .5 * sin(T * 1.5)), talk=tk.get("KB", 0), mood="sad", shadow=False)
    bent(c, "kanya2", 90, T + .5, .88, 1, y0 + 10, .85); bent(c, "kanya1", 410, T, .92, 1, y0 + 20, .85)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser: Kushnabh raises his hand in blessing over his bent daughters; a soft golden light grows around them."""
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 960, 520)); bg(c, "mahal", p_mahal, -20 * u, 10)
    glow(c, 400, y0 - 400, 520 + 30 * sin(T * 2), (255, 220, 150), .3 * ss((t - .5) / 1.2))
    front(c, "kushnabh", 850, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .6)), mood="n", shadow=False)
    for i, (who, x, s) in enumerate((("kanya3", 70, .8), ("kanya2", 310, .84), ("kanya1", 550, .88))): bent(c, who, x, T + i * .5, s, 1, y0 + 10 * i, .8 - .1 * ss((t - 1) / 1.5))
    vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "सौ राजकुमारियों ने खुद पवन देव को ना कह दिया! आखिर क्यों?", "Sau rajkumariyon ne khud *Pawan Dev* ko *\"na\"* keh diya! Aakhir kyon?", pad=.1),
 L("katha", "N", (S, "+2%", "+0Hz"), "शोण किनारे, विश्वामित्र ने राम को अपने पूर्वजों की कथा सुनाई।", "Shona kinare, *Vishwamitra* ne Ram ko apne *poorvajon* ki katha sunayi.", pad=.1),
 L("kush", "VM", (M, "-6%", "-18Hz"), "राम, मेरे पूर्वज राजा कुश ने चार पुत्रों से कहा, प्रजा की रक्षा करो!", "Ram, mere poorvaj *Raja Kush* ne chaar putron se kaha, *praja ki raksha* karo!", pad=.1),
 L("nagar", "N", (S, "+8%", "+2Hz"), "चारों ने चार नगर बसाए: कौशाम्बी, महोदय, धर्मारण्य और गिरिव्रज!", "Chaaron ne chaar *nagar* basaaye: Kaushambi, Mahodaya, Dharmaranya aur *Girivraj*!", pad=.15),
 L("betiyan", "VM", (M, "+2%", "-16Hz"), "कुश के पुत्र कुशनाभ की सौ सुंदर बेटियाँ बाग़ में नाच-गा रही थीं।", "Kush ke putra *Kushnabh* ki *sau sundar betiyan* baag mein naach-gaa rahi thi.", pad=.1),
 L("vayu", "VY", (M, "+4%", "-6Hz"), "मुझसे विवाह कर लो! मैं तुम्हें अमर बना दूँगा, तुम सदा सुंदर रहोगी!", "Mujhse vivah kar lo! Main tumhe *amar* bana dunga, tum *sada sundar* rahogi!", pad=.2),
 L("inkaar", "KN", (S, "-2%", "+8Hz"), "पवन देव, हम पिता की आज्ञा के बिना विवाह नहीं करेंगी। वो हमारे देवता हैं!", "Pawan Dev, hum *pita ki aagya* ke bina vivah nahi karengi. Woh hamare *devta* hain!", pad=.15, pre=.3),
 L("krodh", "N", (S, "+10%", "-2Hz"), "क्रोधित वायु ने उनके शरीर टेढ़े कर दिए! रोती हुई बेटियाँ पिता के पास पहुँचीं।", "Krodhit Vayu ne unke *shareer tedhe* kar diye! Rote hue betiyan *pita* ke paas pahunchin.", pad=.2, pre=.4),
 L("pita", "KB", (M, "-6%", "-8Hz"), "किसने धर्म भूलकर तुम्हारा यह हाल किया? मुझे सब बताओ!", "Kisne *dharm* bhoolkar tumhara yeh haal kiya? Mujhe sab *batao*!", pad=.15),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: क्या कुशनाभ अपनी सौ बेटियों का दुख दूर कर पाएँगे?", "Agle bhaag mein: kya Kushnabh apni *sau betiyon* ka dukh door kar paayenge?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, katha=0, kush=1, nagar=1, betiyan=1, vayu=1, inkaar=0, krodh=2, pita=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .11), (98.0, .07), (130.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(83)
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
        if n == "hook": au.add(f, s + .02, boom(1.0), .3); wh(s + .1, .3, 2.4)
        if n == "vayu": wh(s + .1, .25, 2.2)
        if n == "krodh": au.add(f, s + .3, thump(50, .6, 7), .5); wh(s + .2, .4, 2.6); wh(s + D * .5, .3, 2.0)
        if n == "kush": au.add(f, s + .3, au.bell(392, 2.4), .12)
        if n == "nagar":
            for i in range(4): au.add(f, s + .3 + D * .2 * i, au.bell(523 + 60 * i, 1.6), .08)
        if n == "agle": au.add(f, s + .5, au.bell(587, 3.0), .14)
if __name__ == "__main__": run("bhaag083", LINES, SH, ("RAMAYAN  |  BHAAG 83", "KUSH KA VANSH"), mus, fx)
