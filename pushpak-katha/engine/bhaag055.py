"""Ramayan bhaag 55 (Uttar kaand, sarg 37f, second half): Ravan, alone on Sveta-dvipa, is met by the women of the white
island; they take his hand, smiling: "Who art you? Who is your sire? Who has sent you?" Ravan, enraged: "I am the son
of the Sage Vishravas and my name is Ravana! I have come to fight but I see no warrior here!" The maidens laugh; one
takes hold of him as one would a child and tosses him to her companions: "See, I have caught an insect ... twenty arms
and its colour resembling a heap of antimony!" They pass him from hand to hand; Ravan, worn out and angry, struggles
(the bite and the nails are only summed up as "struggled"); another rises into the sky with him and drops him; he falls
into the sea like a mountain peak shattered by a thunderbolt. They catch him again and fling him to and fro; Narada,
seeing Ravan's plight, laughs loudly and dances with delight. (Agastya's closing praise of Ram is left out.)
Script: scripts/055.md. Ravan, Narad, Dashrath from the cast (unchanged); the island women are nameless (one-off spec,
as in bhaag 54). 60 fps.
    python engine/bhaag055.py preview   -> out/preview_bhaag055.jpg
    python engine/bhaag055.py           -> out/sample_bhaag055.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, live
import factory as fa
from front import front, turn
import bhaag021                      # registers Narad's veena (fa.WEAPONS["veena"])
from bhaag001 import petals, p_dwar
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag054 import p_tat, cloud
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Narad", "Dashrath"): rig.CAST[n.lower()] = fa.make(BY[n])
for i, (cl, jw) in enumerate((([250, 250, 255], [180, 210, 255]), ([255, 248, 236], [255, 214, 120]), ([244, 246, 255], [255, 170, 200]))):
    rig.CAST[f"stri{i}"] = fa.make(dict(name=f"Shvet-dweep stri {i}", kind="human", sex="f", age="young", skin=[252, 246, 238],
        hair="braid", hair_rgb=[40, 34, 60], crown="tiara", tilak="dot", eyes="kind", top="blouse", lower="saree",
        cloth=cl, edge=[200, 220, 255], jewel=jw, weapon="none", pose="stand", size=1.0)); rig.CAST[f"stri{i}"]["weapon"] = None

# ---------------- places, painted once (tat = the shore of bhaag 54: the story is still there)
def p_upvan(c):
    """Inside Sveta-dvipa: a white marble garden, pale pavilion with gold domes, white trees in bloom, lavender light."""
    r = random.Random(5501); wgrad(c, [(0, (120, 120, 200)), (.45, (220, 214, 246)), (1, (250, 246, 250))], -320, H + 320)
    glow(c, 540, 900, 700, (255, 250, 230), .5)
    for x in (300, 780):
        shape(c, poly([(x - 120, 1300), (x - 120, 820), (x + 120, 820), (x + 120, 1300)]), (250, 250, 255), 5)
        shape(c, smooth([(x - 140, 830), (x - 100, 720), (x, 640), (x + 100, 720), (x + 140, 830)]), (255, 214, 100), 5)
        for k in (-60, 0, 60): c.drawLine(x + k, 860, x + k, 1290, line((214, 214, 236), 6))
    for x in (-160, 60, 1020, 1240):
        c.drawLine(x, 1360, x + 10, 760, line((236, 236, 246), 30))
        for k in range(7): c.drawCircle(x + 10 + r.uniform(-150, 150), 760 + r.uniform(-140, 60), r.uniform(70, 110), fill(mix((246, 240, 255), (255, 214, 236), r.random() * .5), .92))
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((240, 238, 246)))
    for i in range(20): c.drawCircle(r.uniform(-300, 1380), r.uniform(1400, 2300), r.uniform(8, 16), fill((255, 255, 255), .9))
def p_gagan(c):
    """High above the Milky Ocean: deep violet-blue sky, a few bright clouds, the pale sea far below, the island far."""
    r = random.Random(5502); wgrad(c, [(0, (30, 40, 120)), (.45, (110, 130, 210)), (.62, (230, 226, 250)), (1, (196, 206, 236))], -320, H + 320)
    cloudbank(c, r, 6, 500, 760, (255, 255, 255), .5, .7, 1.2)
    c.drawRect(R(-320, 1560, W + 320, H + 320), fill((210, 218, 240)))
    shape(c, smooth([(820, 1575), (900, 1540), (1010, 1530), (1120, 1560), (1180, 1580)]), (255, 255, 255), 3)
    for i in range(30):
        y = r.uniform(1600, 2300); x = r.uniform(-300, 1380); w = r.uniform(40, 150) * (y / 1700)
        c.drawLine(x - w, y, x + w, y, line((255, 255, 255), 5, .8))

# ---------------- things
G = GY + 40
def hand(who, n, x, y, s, d, T, arm="a1", **k):
    """World place of the hand of a person drawn with stand(c, who, n, x, T, s, d, y, **k)."""
    v = live(pose(n, x=x, **k), T); J = solve(v, rig.CAST[who]["bulk"]); return world(J[arm][2], v, y, s, d)
def toy(c, x, y, s, ang, T, n="block", mood="sad", head=0.):
    """Ravan as a tossed toy: the middle of his body at (x, y), turned by ang degrees."""
    c.save(); c.translate(x, y); c.rotate(ang); stand(c, "ravan", n, 0, T, s, 1, 330 * s, weapon=False, mood=mood, head=head, shadow=False); c.restore()
CATCH = dict(a1u=96, a1f=128)                   # arm forward and up, palm open
def toss(c, T, xa, xb, s, per=1.5, ya=0., yb=0., hgt=380, rs=.5, spin=1):
    """Ravan flies to and fro between two hands (xa, ya) and (xb, yb); returns the fraction of the flight."""
    ph = (T / per) % 2; q = ph if ph < 1 else 2 - ph; q = ss(q) * .8 + q * .2
    x = xa + (xb - xa) * q; y = ya + (yb - ya) * q - hgt * sin(pi * q)
    toy(c, x, y - 120 * rs, rs, spin * 360 * q * (1 if ph < 1 else -1), T)
    return q
def splash(c, x, y, k):
    """White water thrown up where Ravan falls (k: 0..1 over about a second)."""
    if k <= 0 or k >= 1: return
    for i in range(14):
        a = pi * (.1 + .8 * i / 13); v = 420 + 140 * sin(i * 2.3)
        px = x + cos(a) * v * k * (1 if i % 2 else -1); py = y - sin(a) * v * k * 1.6 + 900 * k * k
        c.drawCircle(px, py, 18 * (1 - k * .6), fill((255, 255, 255), .95 * (1 - k)))
    c.drawOval(R(x - 260 * k - 40, y - 40, x + 260 * k + 40, y + 40), line((255, 255, 255), 14 * (1 - k), 1 - k))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """The white shore: two tall shining women of the island toss Ravan between their hands like a ball (faces below
    the hook text); he spins, arms up in fright."""
    u = ss(t / D); z = 1.02 + .08 * u; s = 1.25
    cam(c, z, 540, hy(z, G - 690 * s, 690)); bg(c, "tat", p_tat, -30 * u)
    ha = hand("stri1", "stand", 150, G, s, 1, T, **CATCH); hb = hand("stri0", "stand", 930, G, s, -1, T, **CATCH)
    stand(c, "stri1", "stand", 150, T, s, 1, G, weapon=False, mood="happy", head=6 + 4 * sin(T * 2), **CATCH)
    stand(c, "stri0", "stand", 930, T, s, -1, G, weapon=False, mood="happy", head=6 + 4 * sin(T * 2.2), **CATCH)
    toss(c, T + .3, ha[0] + 20, hb[0] - 20, s, 1.3, ha[1], hb[1], 60, .6)
    petals(c, T, 10, 5501)
    vig(c)
def s_pakda(c, t, D, tk, T):
    """On the shore Ravan walks on alone, angry; a tall woman comes up, smiling, and takes his hand; a second follows."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 560 + 60 * u, hy(z, G - 690 * 1.2, 420)); bg(c, "tat", p_tat, 40 - 50 * u)
    k = ss((t - D * .55) / .5)
    walk(c, "ravan", 260, 470, t, 0, D * .45, .66, 1, G + 40, A=40, mood="angry" if k < .5 else "n", head=-4 - 22 * k)
    walk(c, "stri1", 1500, 1000, t, .5, D * .8, 1.15, -1, G + 10, A=34, mood="happy", head=6)
    walk(c, "stri0", 1300, 720, t, 0, D * .5, 1.2, -1, G + 20, A=34, mood="happy", head=8 + 4 * k, a1u=20 + 30 * k, a1f=40 + 20 * k)
    petals(c, T, 12, 5502)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Close on the woman asking, smiling (head bent down to the little stranger); Ravan small in front, looking up."""
    u = ss(t / D); z = 1.32 + .06 * u; cam(c, z, 620, hy(z, G - 690 * 1.2, 430)); bg(c, "upvan", p_upvan, -30 * u)
    stand(c, "stri0", "talk", 780, T, 1.2, -1, G + 20, weapon=False, talk=tk.get("ST0", 0), mood="happy", head=12 + 3 * sin(T * 1.5), a1u=50, a1f=110)
    stand(c, "ravan", "stand", 390, T, .62, 1, G + 40, weapon=False, mood="angry", head=-18 + 4 * sin(T * 1.2), lean=-6 + 2 * sin(T * 2))
    petals(c, T, 8, 5503)
    vig(c)
def s_uttar(c, t, D, tk, T):
    """Close on Ravan, angry, shouting his name and father; behind, the women's bright sarees; he stamps a step forward."""
    u = ss(t / D); z = 1.22 + .08 * u; sx = 6 * sin(T * 21) * ss((t - D * .6) / .3) * (1 - ss((t - D * .8) / .3)); c.translate(sx, 0)
    cam(c, z, 600, hy(z, G - 640, 560)); bg(c, "upvan", p_upvan, 40 - 40 * u)
    stand(c, "stri1", "stand", 1060, T, 1.2, -1, G - 30, weapon=False, mood="happy", head=10 + 6 * sin(T * 1.7))
    k = ss((t - D * .55) / .4)
    stand(c, "ravan", "talk" if k < .5 else "hero", 640 + 30 * k, T, .9, 1, G + 30, weapon=False, talk=tk.get("RV", 0), mood="angry", head=-6 + 3 * sin(T * 1.3), a1u=52 + 20 * k, a1f=110 - 10 * k)
    vig(c)
def s_uchhal(c, t, D, tk, T):
    """The women laugh; one picks Ravan up like a child and throws him across to her friends."""
    u = ss(t / D); z = 1.04 + .04 * u; s = 1.2
    cam(c, z, 540, hy(z, G - 690 * s, 420)); bg(c, "upvan", p_upvan, -40 * u)
    cut = D * .38
    stand(c, "stri1", "stand", 130, T, s, 1, G, weapon=False, mood="happy", head=8 + 6 * sin(T * 6), **CATCH)
    stand(c, "stri2", "stand", 560, T, 1.12, 1, G - 40, weapon=False, mood="happy", head=6 + 6 * sin(T * 5), a1u=40, a1f=90)
    stand(c, "stri0", "stand", 900, T, s, -1, G + 10, weapon=False, mood="happy", head=10 + 6 * sin(T * 6.5), a1u=60 + 58 * ss(t / cut), a1f=100 + 50 * ss(t / cut))
    hb = hand("stri0", "stand", 900, G + 10, s, -1, T, **CATCH); ha = hand("stri1", "stand", 130, G, s, 1, T, **CATCH)
    if t < cut: toy(c, hb[0] - 10, hb[1] - 120 * ss(t / cut) - 20, .5, -20 * sin(T * 3), T, "stand", "angry")
    else: toss(c, t - cut, hb[0] - 20, ha[0] + 20, s, 1.2, hb[1], ha[1], 70, .5, -1)
    vig(c)
def s_keeda(c, t, D, tk, T):
    """Close: a woman holds tiny Ravan up on her palm and spins him with her fingers, laughing as she speaks."""
    u = ss(t / D); z = 1.5 + .08 * u; s = 1.2
    cam(c, z, 640, hy(z, G - 690 * s, 560)); bg(c, "upvan", p_upvan, 30 - 30 * u)
    stand(c, "stri1", "talk", 820, T, s, -1, G, weapon=False, talk=tk.get("ST1", 0), mood="happy", head=4 + 3 * sin(T * 1.5), a1u=70, a1f=160)
    h = hand("stri1", "talk", 820, G, s, -1, T, a1u=70, a1f=160)
    toy(c, h[0], h[1] - 120, .42, 8 * sin(T * 2), T, "block", "sad")
    c.save(); c.translate(h[0], h[1] - 120); c.scale(1, .3)
    for i in range(3): a = T * 5 + i * 2.1; c.drawCircle(cos(a) * 170, sin(a) * 170, 7, fill((255, 255, 255), .8))
    c.restore()
    petals(c, T, 8, 5504)
    vig(c)
def s_gira(c, t, D, tk, T):
    """Ravan struggles in a woman's hands; she rises into the sky with him; he drops and falls into the sea, splash."""
    c1, c2 = D * .28, D * .58
    if t < c1:
        u = ss(t / c1); z = 1.45; s = 1.2; c.translate(8 * sin(T * 25), 0)
        cam(c, z, 600, hy(z, G - 690 * s, 560)); bg(c, "upvan", p_upvan, -20 * u)
        stand(c, "stri0", "stand", 800, T, s, -1, G, weapon=False, mood="n", head=8 + 5 * sin(T * 9), a1u=82, a1f=150)
        h = hand("stri0", "stand", 800, G, s, -1, T, a1u=82, a1f=150)
        toy(c, h[0] + 10, h[1] - 110, .46, 18 * sin(T * 14), T, "block" if sin(T * 9) > 0 else "roar", "angry")
    else:
        u = ss((t - c1) / (D - c1)); z = 1.0; cam(c, z, 540, 880 + 30 * u); bg(c, "gagan", p_gagan, 0, 30 * u)
        if t < c2:
            k = ss((t - c1) / (c2 - c1)); y = G - 100 - 200 * k
            cloud(c, 600, y + 60, .9, .5 * (1 - k))
            stand(c, "stri0", "stand", 600, T, .85, -1, y, weapon=False, mood="n", head=-6, a1u=160, a1f=176, shadow=False)
            h = hand("stri0", "stand", 600, y, .85, -1, T, a1u=160, a1f=176)
            toy(c, h[0], h[1] - 90, .36, 14 * sin(T * 12), T, "roar", "angry")
        else:
            k = (t - c2) / max(.1, D - c2 - .4); f = min(1., k) ** 1.6
            stand(c, "stri0", "stand", 600, T, .85, -1, G - 400 - 40 * ss(k), weapon=False, mood="n", head=-14, a1u=120, a1f=140, shadow=False)
            if k < 1: toy(c, 540 - 80 * f, 760 + 940 * f, .36, 200 * f + 10 * sin(T * 9), T, "hit", "sad")
            splash(c, 460, 1700, (k - 1) / .5 + .02)
    vig(c)
def s_narad(c, t, D, tk, T):
    """The women catch him again and fling him to and fro; then Narad, on a white rock, laughs and dances with joy."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.0; s = 1.1; cam(c, z, 540, hy(z, G - 690 * s, 480)); bg(c, "tat", p_tat, 30 * u)
        ha = hand("stri2", "stand", 170, G, s, 1, T, **CATCH); hb = hand("stri1", "stand", 910, G, s, -1, T, **CATCH)
        stand(c, "stri2", "stand", 170, T, s, 1, G, weapon=False, mood="happy", head=8 + 6 * sin(T * 6), **CATCH)
        stand(c, "stri1", "stand", 910, T, s, -1, G, weapon=False, mood="happy", head=8 + 6 * sin(T * 5), **CATCH)
        toss(c, t, ha[0] + 20, hb[0] - 20, s, .8, ha[1], hb[1], 90, .5)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.22 + .08 * u; cam(c, z, 540, hy(z, G - 760, 470)); bg(c, "upvan", p_upvan, -30 * u)
        b = abs(sin(T * 5)); d = 1 if sin(T * 2.5) > 0 else -1
        shape(c, smooth([(330, G + 30), (380, G - 30), (700, G - 40), (760, G + 30)]), (236, 236, 246), 4)
        stand(c, "narad", "stand", 540 + 30 * sin(T * 2.5), T, 1.08, d, G - 20, weapon=True, mood="happy", talk=.4 + .4 * abs(sin(T * 11)),
              head=10 * sin(T * 5), lean=-6 + 8 * sin(T * 5), a1u=130 + 30 * sin(T * 5), a1f=170, a2u=100 + 40 * sin(T * 5 + 1), a2f=150, j=40 * b, f1y=30 * b, f2x=-40)
        petals(c, T, 22, 5505)
    vig(c)
def s_bhakt(c, t, D, tk, T):
    """Payoff: the shining women of Narayan's island stand tall in a row; Ravan sits dazed on the white sand before them."""
    u = ss(t / D); z = 1.0 + .1 * u; cam(c, z, 540, hy(z, G - 690 * 1.2, 380 + 40 * u)); bg(c, "tat", p_tat, -20 + 40 * u)
    glow(c, 540, G - 520, 620 + 30 * sin(T * 2), (255, 246, 210), .5)
    for i, (x, d) in enumerate(((180, 1), (540, -1), (900, -1))):
        stand(c, f"stri{(i + 1) % 3}", "stand", x, T, 1.2, d, G - 40, weapon=False, mood="happy", head=12 + 3 * sin(T * 1.3 + i), a1u=24, a1f=60 + 10 * sin(T + i))
    stand(c, "ravan", "kneel", 420, T, .62, 1, G + 160, weapon=False, mood="sad", head=-8 + 10 * sin(T * 1.6), lean=10 + 4 * sin(T * 1.6))
    petals(c, T, 14, 5506)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser for the next part (Baal kaand 5): Ayodhya's gate in morning light, King Dashrath, facing us, blesses."""
    u = ss(t / D); z = 1.12 + .1 * u; cam(c, z, 540, hy(z, GY - 70 - 700, 480)); bg(c, "dwar", p_dwar, 20 - 30 * u)
    front(c, "dashrath", 540, GY - 50, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .5) / .6)), mood="happy", shadow=True)
    petals(c, T, 26, 5507)
    vig(c)

N = (S, "+2%", "+0Hz"); RV = (M, "+6%", "-22Hz"); ST0 = (S, "+4%", "+10Hz"); ST1 = (S, "+8%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "बीस भुजाओं वाला रावण, कुछ स्त्रियों के हाथ का खिलौना कैसे बन गया?", "Bees bhujaon wala *Ravan*, kuch striyon ke haath ka *khilona* kaise ban gaya?", pad=.12),
 L("pakda", "N", (S, "+6%", "+0Hz"), "श्वेतद्वीप में अकेले रावण का हाथ, वहाँ की स्त्रियों ने हँसकर पकड़ लिया।", "*Shvet-dweep* mein akele Ravan ka *haath*, wahan ki striyon ne hanskar pakad liya.", pad=.12),
 L("prashn", "ST0", ST0, "तुम कौन हो? तुम्हारे पिता कौन हैं? तुम्हें किसने भेजा?", "Tum *kaun* ho? Tumhare pita kaun hain? Tumhe *kisne* bheja?", pad=.12),
 L("uttar", "RV", RV, "मैं विश्रवा का पुत्र रावण हूँ! लड़ने आया हूँ, पर यहाँ कोई योद्धा नहीं!", "Main *Vishrava* ka putra Ravan hoon! Ladne aaya hoon, par yahan koi *yoddha* nahi!", pad=.12),
 L("uchhal", "N", (S, "+10%", "+2Hz"), "स्त्रियाँ हँस पड़ीं, और एक ने रावण को बच्चे की तरह सखियों की ओर उछाल दिया!", "Striyan *hans* padin, aur ek ne Ravan ko *bachche* ki tarah sakhiyon ki or *uchhaal* diya!", pad=.12),
 L("keeda", "ST1", ST1, "देखो, कैसा अनोखा कीड़ा पकड़ा है! बीस भुजाओं वाला, काजल जैसा काला!", "Dekho, kaisa anokha *keeda* pakda hai! Bees bhujaon wala, *kajal* jaisa kaala!", pad=.12),
 L("gira", "N", (S, "+12%", "+0Hz"), "छटपटाते रावण को एक स्त्री आकाश में ले उड़ी, और वह टूटे पर्वत की तरह समुद्र में जा गिरा!", "Chhatpataate Ravan ko ek stri *aakaash* mein le udi, aur woh toote parvat ki tarah *samudra* mein ja gira!", pad=.12),
 L("narad", "N", (S, "+6%", "+4Hz"), "उसे फिर उछलता देख, देवर्षि नारद ज़ोर से हँसे, और खुशी से नाचने लगे!", "Use phir *uchhalta* dekh, Devarshi *Narad* zor se hanse, aur khushi se naachne lage!", pad=.12),
 L("bhakt", "N", (S, "-8%", "-2Hz"), "यह नारायण के भक्तों का द्वीप था। उनकी शक्ति के आगे, रावण बस एक कीड़ा था।", "Yeh *Narayan* ke bhakton ka dweep tha. Unki shakti ke aage, Ravan bas ek *keeda* tha.", pad=.2, pre=.4),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: राम की कथा शुरू, राजा दशरथ की अयोध्या से!", "Agle bhaag mein: *Ram* ki katha shuru, Raja *Dashrath* ki Ayodhya se!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, pakda=1, prashn=1, uttar=2, uchhal=3, keeda=2, gira=3, narad=2, bhakt=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .18), (98, .12), (130.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(55)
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
        if n == "hook":
            for k in range(3): wh(s + .3 + k * 1.3, .3, .6)
        if n == "pakda": au.add(f, s + D * .55, au.bell(988, 2.0), .14)
        if n == "prashn": au.add(f, s + .2, au.bell(1175, 2.0), .12)
        if n == "uttar": au.add(f, s + D * .6, boom(.5), .35)
        if n == "uchhal":
            for k in range(3): wh(s + D * .38 + k * 1.2, .35, .6)
        if n == "keeda": au.add(f, s + .3, au.bell(1319, 1.6), .12)
        if n == "gira": wh(s + D * .28, .3, 1.2); wh(s + D * .58, .4, 1.4); au.add(f, s + D - .45, boom(1.0), .55); au.add(f, s + D - .4, au.band(au.noise(1.2), 300, 4000) * np.exp(-np.arange(int(1.2 * SR)) / SR * 3), .4)
        if n == "narad":
            for k in range(4): wh(s + k * .8, .25, .5)
            for k in range(6): au.add(f, s + D * .42 + k * .4, au.bell((880, 988, 1175)[k % 3], 1.2), .12)
        if n == "bhakt": au.add(f, s + .4, au.bell(784, 3.0), .2)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag055", LINES, SH, ("RAMAYAN  |  BHAAG 55", "RAVAN BANA KHILONA"), mus, fx)
