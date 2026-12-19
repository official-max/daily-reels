"""Ramayan bhaag 51 (Uttar kaand, sarg 37c): Agastya begins the tale of why Ravan carried Sita away. In the Golden Age
Ravan bowed to Sanatkumar, the son of Brahma, shining like the sun in his hermitage, and asked: who among the gods is the
bravest and mightiest, by whose aid the gods overcome their foes? Sanatkumar: Narayana, from whose navel Brahma sprang,
ever victorious over Daityas, Danavas and Rakshasas. Ravan: what happens to those slain by Hari, and why does he slay them?
Sanatkumar: those slain by the gods go to Svarga and are born again; those slain by Hari, the wielder of the discus, go to
His realm, for even His wrath is a boon. Ravan, filled with delight and wonder, began to think how he might fight the Lord.
(Next, sarg 37d: Sanatkumar describes Vishnu's form.)
Script: scripts/051.md. Sanatkumar: new design in cast/ramayan.json. Ravan, Vishnu from the cast (unchanged). 60 fps.
    python engine/bhaag051.py preview   -> out/preview_bhaag051.jpg
    python engine/bhaag051.py           -> out/sample_bhaag051.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, embers, GY
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank, chakra
from bhaag034 import hy
from bhaag046 import leaves
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Vishnu", "Sanatkumar"): rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once (all new)
def p_shikhar(c):
    """A dark-red cliff top at stormy dusk (hook and Ravan's resolve)."""
    r = random.Random(5101); wgrad(c, [(0, (40, 14, 30)), (.45, (150, 40, 40)), (.75, (240, 120, 60)), (1, (120, 50, 40))], -320, H + 320)
    cloudbank(c, r, 9, 200, 700, (90, 30, 50), .7, .8, 1.5)
    mountains(c, r, 1150, 360, (70, 30, 40), False); mountains(c, r, 1320, 200, (50, 22, 30), False)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((60, 34, 36)))
    for i in range(12): shape(c, oval(r.uniform(-300, 1380), r.uniform(1470, 2200), r.uniform(40, 110), r.uniform(14, 30)), (80, 46, 44), 3)
def p_van(c):
    """The bright forest path to the hermitage: tall trees, sun shafts, flowers."""
    r = random.Random(5102); wgrad(c, [(0, (250, 220, 150)), (.6, (240, 236, 190)), (1, (150, 170, 100))], -320, H + 320)
    for i in range(10):
        a = pi / 2 + (i - 4.5) * .2; c.drawPath(poly([(760, -200), (760 + cos(a - .04) * 2600, -200 + sin(a - .04) * 2600), (760 + cos(a + .04) * 2600, -200 + sin(a + .04) * 2600)]), fill((255, 250, 220), .12))
    for i in range(7):
        x = -260 + i * 270 + r.uniform(-60, 60); c.drawLine(x, 1420, x, 500, line((100, 72, 50), 46))
        for q in range(6): c.drawCircle(x + r.uniform(-170, 170), r.uniform(300, 560), r.uniform(110, 160), fill(mix((60, 130, 70), (110, 170, 80), r.random())))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((120, 160, 80)))
    shape(c, poly([(300, 1400), (780, 1400), (1100, H + 320), (-60, H + 320)]), (210, 190, 140), 0)
    for i in range(18): c.drawCircle(r.uniform(-300, 1380), r.uniform(1440, 2200), r.uniform(7, 13), fill(r.choice([(255, 250, 250), (250, 200, 220), (255, 220, 90)])))
SEAT = 1180     # top of Sanatkumar's stone seat
def p_ashram(c):
    """Sanatkumar's hermitage: a thatched hut behind, a sacred fire altar, a stone seat with a deer skin, warm light."""
    r = random.Random(5103); wgrad(c, [(0, (250, 200, 120)), (.55, (255, 232, 180)), (1, (200, 160, 100))], -320, H + 320)
    for x in (-180, 1260): c.drawLine(x, 1420, x, 400, line((100, 72, 50), 50)); [c.drawCircle(x + (q - 2) * 90, 400 - (2 - abs(q - 2)) * 60, 150, fill((90, 140, 80))) for q in range(5)]
    shape(c, poly([(180, 760), (540, 420), (900, 760)]), (200, 150, 80), 6); c.drawRect(R(240, 760, 840, 1420), fill((190, 150, 100)))
    for i in range(8): c.drawLine(250 + i * 80, 770, 250 + i * 80, 1410, line((160, 120, 80), 5))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((180, 150, 100)))
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(30, 80), r.uniform(10, 22)), (160, 130, 86), 3)
def p_vaikunth(c):
    """Narayana's glory: deep blue heavens, golden light from above, white clouds below."""
    r = random.Random(5104); wgrad(c, [(0, (16, 24, 80)), (.5, (50, 80, 170)), (.8, (220, 200, 150)), (1, (250, 230, 180))], -320, H + 320)
    for i in range(140): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 900), r.uniform(1.5, 4), fill((255, 248, 220), r.uniform(.4, 1)))
    for i in range(14):
        a = pi / 2 + (i - 6.5) * .16; c.drawPath(poly([(540, -300), (540 + cos(a - .03) * 2600, -300 + sin(a - .03) * 2600), (540 + cos(a + .03) * 2600, -300 + sin(a + .03) * 2600)]), fill((255, 236, 180), .08))
    cloudbank(c, r, 12, 1380, 1560, (255, 255, 255), .9, 1., 1.8)
    c.drawRect(R(-320, 1520, W + 320, H + 320), fill((250, 246, 240)))
def p_lok(c):
    """Hari's realm: a golden gate high in the clouds, steps of light leading up."""
    r = random.Random(5105); wgrad(c, [(0, (120, 150, 230)), (.5, (250, 230, 200)), (1, (255, 246, 230))], -320, H + 320)
    cloudbank(c, r, 10, 900, 1300, (255, 255, 255), .8, .9, 1.6)
    for i in range(9): w = 520 - i * 40; y = 1500 - i * 70; c.drawRect(R(540 - w, y, 540 + w, y + 50), fill(mix((250, 220, 150), (255, 250, 230), i / 8)))
    for x in (300, 780):
        c.drawRect(R(x - 46, 360, x + 46, 880), fill((250, 200, 80))); c.drawRect(R(x - 46, 360, x - 18, 880), fill((220, 160, 50)))
    shape(c, smooth([(230, 380), (300, 230), (540, 140), (780, 230), (850, 380), (780, 360), (540, 260), (300, 360)]), (250, 200, 80), 6)
    c.drawRect(R(346, 380, 734, 880), fill((255, 250, 225)))
    cloudbank(c, r, 12, 1540, 1700, (255, 255, 255), .9, 1., 1.8)
    c.drawRect(R(-320, 1640, W + 320, H + 320), fill((255, 252, 246)))
def p_sagar(c):
    """Teaser: the endless milky ocean under a dawn sky, a great lotus rising."""
    r = random.Random(5106); wgrad(c, [(0, (40, 40, 110)), (.5, (200, 150, 190)), (.72, (255, 220, 190)), (1, (230, 240, 250))], -320, H + 320)
    cloudbank(c, r, 8, 300, 700, (255, 220, 230), .5, .8, 1.4)
    wgrad(c, [(0, (230, 236, 250)), (1, (160, 180, 220))], 1240, H + 320)
    for i in range(24): y = r.uniform(1270, 2200); x = r.uniform(-300, 1380); c.drawLine(x, y, x + r.uniform(80, 260), y, line((255, 255, 255), 5, .6))

# ---------------- things
G = GY + 40
def stone_seat(c, x, y, k=1.):
    """A flat stone seat with a deer skin, top at y."""
    shape(c, smooth([(x - 230 * k, y + 220 * k), (x - 250 * k, y + 20 * k), (x - 120 * k, y - 10 * k), (x + 120 * k, y - 10 * k), (x + 250 * k, y + 20 * k), (x + 230 * k, y + 220 * k)]), (150, 140, 130), 6)
    shape(c, smooth([(x - 190 * k, y + 40 * k), (x - 200 * k, y - 4 * k), (x + 200 * k, y - 4 * k), (x + 190 * k, y + 40 * k)]), (200, 150, 90), 4)
    for i in range(5): c.drawCircle(x - 140 * k + i * 70 * k, y + 16 * k, 8 * k, fill((250, 236, 210)))
def vedi(c, x, y, T, k=1.):
    """A small fire altar with a living flame (y = ground)."""
    c.drawRect(R(x - 70 * k, y - 60 * k, x + 70 * k, y), fill((170, 90, 60))); c.drawRect(R(x - 80 * k, y - 76 * k, x + 80 * k, y - 56 * k), fill((200, 120, 80)))
    for i in range(5):
        hh = (70 + 40 * abs(sin(T * 6 + i * 1.7))) * k; px = x + (i - 2) * 22 * k
        c.drawPath(smooth([(px - 22 * k, y - 76 * k), (px + 8 * sin(T * 8 + i) * k, y - 76 * k - hh), (px + 22 * k, y - 76 * k)]), fill(mix((255, 90, 30), (255, 220, 90), i % 2), .9))
def sanat_seated(c, T, x, s, arms="knees", talk=0., mood="n", seat=SEAT):
    stone_seat(c, x, seat, s)
    front(c, "sanatkumar", x, seat + 150 * s, s, T, sit=1, arms=arms, talk=talk, mood=mood, shadow=False)
def souls(c, T, x, y0, y1, n=10, a=1.):
    """Small soft lights drifting up a path (no rings)."""
    r = random.Random(5107)
    for i in range(n):
        q = (T * .22 + i / n) % 1; xx = x + r.uniform(-240, 240) * (1 - q * .7) + 20 * sin(T * 2 + i); yy = y0 + (y1 - y0) * q
        c.drawCircle(xx, yy, 40 * (1 - q * .5), fill((255, 150, 40), .45 * a * sin(pi * q))); c.drawCircle(xx, yy, 16 * (1 - q * .5), fill((255, 200, 70), 1. * a * sin(pi * q)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Ravan big on the stormy cliff, facing us, fists ready; embers fly. (The question: why fight Vishnu himself?)"""
    u = ss(t / D); z = 1.0 + .12 * u; sx, sy = punchcam(t, [(.15, .5)], 10); c.translate(sx, sy)
    cam(c, z, 540, hy(z, G - 780, 680)); bg(c, "shikhar", p_shikhar, 0, -40 * u)
    glow(c, 540, G - 460, 520 + 30 * sin(T * 2), (255, 120, 60), .35)
    front(c, "ravan", 540, G, 1.1, T, sit=0, arms=("rest", "abhay", .3 + .4 * ss(t / 1.2)), mood="angry")
    embers(c, T, 30)
    vig(c)
def s_ashram(c, t, D, tk, T):
    """Ravan walks the bright forest path; then in the hermitage he kneels before the radiant Sanatkumar."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.1 + .05 * u; cam(c, z, 560, hy(z, G - 800, 560)); bg(c, "van", p_van, -60 * u)
        leaves(c, T, 10, 5101)
        walk(c, "ravan", 400, 760, t, .05, cut, .95, 1, G + 20, weapon=False, mood="n", head=-4 + 3 * sin(T * 1.3))
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.0 + .05 * u; cam(c, z, 550, hy(z, G - 720, 620)); bg(c, "ashram", p_ashram, 0, -30 * u)
        glow(c, 900, SEAT - 300, 400 + 20 * sin(T * 2), (255, 240, 190), .55)
        sanat_seated(c, T, 900, .9, arms=("knees", "abhay", ss((t2 - .6) / .5)), mood="happy")
        k = ss(t2 / .7)
        stand(c, "ravan", "namaste" if k < 1 else "kneel", 220, T, .86, 1, G + 20, weapon=False, mood="n",
              **({} if k < 1 else dict(head=18 + 4 * sin(T * 1.6), a1u=42, a1f=140, a2u=38, a2f=138, lean=14)))
        vedi(c, 600, G + 90, T, .7)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Close-up: Ravan, kneeling, asks with a gesture who is the mightiest of the gods."""
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 500, hy(z, G - 600, 640)); bg(c, "ashram", p_ashram, -120, -30 * u)
    glow(c, 900, SEAT - 300, 380, (255, 240, 190), .45)
    stand(c, "ravan", "kneel", 480, T, 1.0, 1, G + 20, weapon=False, talk=tk.get("RV", 0), mood="n", head=6 + 3 * sin(T * 1.2), a1u=55, a1f=110, a2u=30, a2f=80, lean=8)
    vig(c)
def s_narayan(c, t, D, tk, T):
    """Sanatkumar close, calm, speaks; then the vision: Narayana in the blue heavens, mace in hand, the discus at his side."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.6 + .08 * u; cam(c, z, 540, SEAT - 200); bg(c, "ashram", p_ashram, 60, -30 * u)
        glow(c, 540, SEAT - 300, 380, (255, 240, 190), .5)
        sanat_seated(c, T, 540, 1.0, arms="talk", talk=tk.get("SK", 0), mood="happy")
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12 + .08 * u; cam(c, z, 560, hy(z, G - 800, 600)); bg(c, "vaikunth", p_vaikunth, 0, -40 * u)
        a = ss(t2 / .6); g = ss((t2 - .4) / .6)
        c.saveLayer(None, skia.Paint(Alphaf=a))
        stand(c, "vishnu", "hero", 600, T, 1.12, -1, G + 20 + 8 * sin(T * 1.6), weapon=True, mood="n", head=-4 + 3 * sin(T * 1.2), shadow=False, a2u=40 + 80 * g, a2f=60 + 100 * g)
        chakra(c, 600 + 290, G - 660 + 14 * sin(T * 2), .9 * g, T, g)
        c.restore()
    vig(c)
def s_hari(c, t, D, tk, T):
    """Two-shot: Ravan, bowing, asks what becomes of those Hari slays; Sanatkumar listens, nods."""
    u = ss(t / D); z = 1.02 + .05 * u; cam(c, z, 550, hy(z, G - 720, 620)); bg(c, "ashram", p_ashram, -40, -30 * u)
    glow(c, 900, SEAT - 300, 360, (255, 240, 190), .45)
    sanat_seated(c, T, 900, .9, arms="knees", mood="n")
    stand(c, "ravan", "kneel", 220, T, .86, 1, G + 20, weapon=False, talk=tk.get("RV", 0), mood="n", head=4 + 3 * sin(T * 1.4), a1u=58, a1f=112, a2u=30, a2f=80, lean=10)
    vig(c)
def s_lok(c, t, D, tk, T):
    """Sanatkumar answers (close); then Hari's realm: soft lights rise up the steps of light into the golden gate."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.55 + .1 * u; cam(c, z, 540, SEAT - 190); bg(c, "ashram", p_ashram, -60, -30 * u)
        glow(c, 540, SEAT - 300, 380, (255, 240, 190), .5)
        sanat_seated(c, T, 540, 1.0, arms="talk", talk=tk.get("SK", 0), mood="n")
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.0 + .08 * u; cam(c, z, 540, 1040 - 80 * u); bg(c, "lok", p_lok, 0, -30 * u)
        glow(c, 540, 640, 380 + 30 * sin(T * 2), (255, 236, 170), .6)
        souls(c, T * 1.6, 540, 1600, 700, 16)
    vig(c)
def s_vardaan(c, t, D, tk, T):
    """Close on Vishnu in the heavens, calm and kind, raised hand; the discus spins beside it."""
    u = ss(t / D); z = 1.4 + .08 * u; cam(c, z, 600, hy(z, G - 800, 640)); bg(c, "vaikunth", p_vaikunth, -80, -40 * u)
    stand(c, "vishnu", "hero", 600, T, 1.12, -1, G + 20 + 8 * sin(T * 1.6), weapon=True, mood="happy", head=-4 + 3 * sin(T * 1.2), shadow=False, a2u=120, a2f=160)
    chakra(c, 890, G - 660 + 14 * sin(T * 2), .9, T, 1.)
    petals(c, T, 16, 5108)
    vig(c)
def s_khushi(c, t, D, tk, T):
    """Ravan rises from his bow, delighted and amazed, and turns to go."""
    u = ss(t / D); z = 1.02 + .05 * u; cam(c, z, 550, hy(z, G - 720, 620)); bg(c, "ashram", p_ashram, -40, -30 * u)
    glow(c, 900, SEAT - 300, 340, (255, 240, 190), .4)
    sanat_seated(c, T, 900, .9, arms=("knees", "abhay", ss((t - .4) / .6)), mood="n")
    k = ss((t - .3) / .8)
    if k < .5: stand(c, "ravan", "kneel", 220, T, .86, 1, G + 20, weapon=False, mood="happy", head=10 - 10 * k, a1u=40, a1f=90, lean=10)
    elif t < D * .6: stand(c, "ravan", "stand", 220, T, .86, 1, G + 20, weapon=False, mood="happy", head=-8 + 4 * sin(T * 2), a1u=40 + 20 * sin(T * 2.5), a1f=100)
    else: walk(c, "ravan", 220, -20, t, D * .6, D, .86, -1, G + 20, weapon=False, mood="happy", head=-6)
    vig(c)
def s_sankalp(c, t, D, tk, T):
    """Back on the stormy cliff: Ravan close, grinning, thinking: how can I fight Vishnu? Embers swirl."""
    u = ss(t / D); z = 1.35 + .1 * u; cam(c, z, 540, hy(z, G - 780, 640)); bg(c, "shikhar", p_shikhar, -80, -40 * u)
    glow(c, 540, G - 460, 480 + 30 * sin(T * 2), (255, 140, 60), .35)
    front(c, "ravan", 540, G, 1.1, T, sit=0, arms=("rest", "abhay", .5 + .3 * sin(T * 1.4)), mood="happy" if t < D * .45 else "angry")
    embers(c, T, 34)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Vishnu rises on a great lotus out of the milky ocean, facing us, blessing hand."""
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 540, hy(z, G - 840, 620)); bg(c, "sagar", p_sagar, 0, -30 * u)
    up = ss(t / 1.4)
    glow(c, 540, G - 480, 480 + 20 * sin(T * 2), (255, 230, 170), .5 * up)
    for i in range(9):
        q = (i - 4) / 4; shape(c, smooth([(540 + q * 220 - 60, G + 140), (540 + q * 260, G - 30 + abs(q) * 50), (540 + q * 220 + 60, G + 140)]), mix((250, 180, 210), (240, 120, 170), abs(q)), 4)
    c.save(); c.clipRect(R(-400, -400, 1500, G + 60))
    front(c, "vishnu", 540, G + 40 + 300 * (1 - up), 1.06, T, sit=0, arms=("rest", "abhay", ss((t - 1.0) / .5)), mood="happy", shadow=False)
    c.restore()
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "सोचो, रावण ख़ुद भगवान विष्णु से ही युद्ध क्यों करना चाहता था?", "Socho, Ravan khud Bhagwan *Vishnu* se hi *yuddh* kyon karna chahta tha?", pad=.12),
 L("ashram", "N", (S, "+4%", "+0Hz"), "सतयुग में रावण, सूरज जैसे तेजस्वी ऋषि सनत्कुमार के आश्रम पहुँचा।", "Satyug mein Ravan, *suraj* jaise tejasvi rishi *Sanatkumar* ke aashram pahuncha.", pad=.12),
 L("prashn", "RV", (M, "+4%", "-22Hz"), "प्रभु, देवताओं में सबसे बलवान कौन है, जिसके बल से देवता जीतते हैं?", "Prabhu, devtaon mein sabse *balwaan* kaun hai, jiske bal se devta *jeette* hain?", pad=.12),
 L("narayan", "SK", (M, "-6%", "+6Hz"), "पुत्र, वे हैं नारायण! जिनकी नाभि से ब्रह्मा जी जन्मे, जो युद्ध में सदा विजयी हैं।", "Putra, woh hain *Narayan!* Jinki naabhi se Brahma ji janme, jo yuddh mein sada *vijayi* hain.", pad=.12, pre=.3),
 L("hari", "RV", (M, "+2%", "-20Hz"), "जिन राक्षसों को हरि मारते हैं, उनका क्या होता है? और हरि उन्हें क्यों मारते हैं?", "Jin *rakshason* ko Hari maarte hain, unka kya hota hai? Aur Hari unhe *kyon* maarte hain?", pad=.12),
 L("lok", "SK", (M, "-8%", "+6Hz"), "देवताओं के हाथों मरे, स्वर्ग जाकर फिर जन्म लेते हैं। पर हरि के हाथों मरे, हरि के लोक जाते हैं!", "Devtaon ke haathon mare, *swarg* jaakar phir janm lete hain. Par Hari ke haathon mare, *Hari ke lok* jaate hain!", pad=.12, pre=.3),
 L("vardaan", "SK", (M, "-10%", "+4Hz"), "क्योंकि हरि का क्रोध भी एक वरदान है, राजन!", "Kyonki Hari ka *krodh* bhi ek *vardaan* hai, Rajan!", pad=.15, pre=.3),
 L("khushi", "N", (S, "+4%", "+2Hz"), "यह सुनकर रावण ख़ुशी और अचरज से भर गया।", "Yeh sunkar Ravan *khushi* aur *achraj* se bhar gaya.", pad=.1),
 L("sankalp", "N", (S, "-4%", "-2Hz"), "अब वह बस यही सोचने लगा, विष्णु से युद्ध कैसे करूँ?", "Ab woh bas yahi sochne laga: *Vishnu se yuddh* kaise karoon?", pad=.2, pre=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: सनत्कुमार ने बताया, विष्णु जी का रूप कैसा है!", "Agle bhaag mein: Sanatkumar ne bataya, *Vishnu ji* ka roop kaisa hai!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, ashram=1, prashn=2, narayan=2, hari=1, lok=2, vardaan=1, khushi=1, sankalp=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(51)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .15, boom(.8), .55)
        if n == "ashram": au.add(f, s + D * .42 + .3, au.bell(660, 2.4), .18)
        if n == "narayan": au.add(f, s + D * .4 + .2, au.bell(880, 2.6), .22); au.add(f, s + D * .4 + .4, boom(.6), .3)
        if n == "lok": au.add(f, s + D * .45 + .2, au.bell(784, 2.6), .2)
        if n == "vardaan": au.add(f, s + .3, au.bell(523, 3.0), .18)
        if n == "khushi": wh(s + D * .6, .2, .5)
        if n == "sankalp": au.add(f, s + .3, boom(.7), .45)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag051", LINES, SH, ("RAMAYAN  |  BHAAG 51", "RAVAN AUR SANATKUMAR"), mus, fx)
