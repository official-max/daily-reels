"""Ramayan bhaag 45 (Uttar kaand, sarg 34): released by Arjun, Ravan roams the earth seeking the strong. He comes to
Kishkindha and challenges Vali of the golden diadem; Sugriv (with Tara and Sushena) answers: Vali has gone to the four
oceans for the Sandhya; if you are in haste to die, go to the southern sea. Ravan goes there in the Pushpak and finds
Vali, like a mountain of gold, absorbed in the Sandhya. He steals up silently to seize him; Vali sees him but stays
unmoved: "This is Ravan ... I shall hang him on my girdle and go to the three other oceans". Hearing his steps, Vali,
his back turned, seizes him like Garuda a serpent, hooks him to his girdle and springs into the sky; he performs the
Sandhya at the western, northern and eastern seas and returns, weary, to a wood near Kishkindha, unhooks Ravan and,
laughing, asks where he comes from. Ravan: "only the mind, the wind and Suparna could do this ... before the fire I
wish to make friendship with you". Lighting a fire they become brothers, enter Kishkindha together, and Ravan stays a
month. (Next, sarg 35: Hanuman's childhood.)
Script: scripts/045.md. Ravan, Vali, Sugriv, Hanuman from cast/ramayan.json (unchanged). 60 fps.
    python engine/bhaag045.py preview   -> out/preview_bhaag045.jpg
    python engine/bhaag045.py           -> out/sample_bhaag045.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front
from bhaag003 import pushpak
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag042 import P_
from bhaag044 import flame
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Vali", "Sugriv"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["hanuman45"] = fa.make(BY["Hanuman"])

# ---------------- places, painted once (all new)
def p_dakshin(c):
    """The southern sea at dawn (the Sandhya): a golden path on the water, a dark rocky shore."""
    r = random.Random(4501); wgrad(c, [(0, (60, 50, 120)), (.38, (240, 140, 110)), (.52, (255, 210, 140)), (1, (60, 90, 130))], -320, H + 320)
    c.drawCircle(860, 1030, 120, fill((255, 240, 190), .95)); glow(c, 860, 1030, 300, (255, 200, 120), .5)
    c.drawRect(R(-320, 1060, W + 320, 1420), fill((50, 80, 140)))
    c.drawPath(poly([(800, 1062), (920, 1062), (1100, 1420), (620, 1420)]), fill((255, 214, 140), .45))
    for i in range(22): y = 1070 + i * 16; x = r.uniform(-300, 1300); c.drawLine(x, y, x + r.uniform(120, 300), y, line((255, 236, 200), 4, .45))
    c.drawPath(smooth([(-320, 1420), (300, 1396), (800, 1410), (1400, 1390), (1400, H + 320), (-320, H + 320)]), fill((120, 96, 92)))
    for i in range(9): shape(c, oval(r.uniform(-300, 1300), r.uniform(1560, 2150), r.uniform(60, 130), r.uniform(28, 56)), (96, 78, 82), 5)
def p_kishk(c):
    """Kishkindha: red-brown rock hills with cave mouths, green trees, a bright morning."""
    r = random.Random(4502); wgrad(c, [(0, (120, 180, 230)), (.55, (230, 236, 210)), (1, (170, 150, 110))], -320, H + 320)
    mountains(c, r, 900, 260, (190, 120, 90), False)
    for x, y, w in ((100, 1240, 120), (560, 1180, 150), (980, 1250, 110)):
        c.drawPath(smooth([(x - w, y + 160), (x - w, y), (x, y - w * .9), (x + w, y), (x + w, y + 160)]), fill((60, 34, 40)))
    for x in (-200, 300, 760, 1260):
        c.drawLine(x, 1420, x, 1050, line((100, 70, 50), 34))
        for q in range(5): c.drawCircle(x + (q - 2) * 70, 1000 - (2 - abs(q - 2)) * 40, 110, fill((60, 140, 70)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((170, 130, 90)))
    for i in range(16): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(30, 80), r.uniform(16, 34)), (140, 100, 76), 4)
def sky(name, stops, sun):
    def p(c):
        r = random.Random(hash(name) % 999); wgrad(c, stops, -320, H + 320)
        if sun: c.drawCircle(sun[0], sun[1], 110, fill(sun[2], .9))
        cloudbank(c, r, 9, 200, 900, (255, 255, 255), .5, .9, 1.6)
        c.drawRect(R(-320, 1700, W + 320, H + 320), fill(mix(stops[-1][1], (20, 40, 90), .3)))
        for i in range(30): y = 1710 + i * 14; x = r.uniform(-300, 1300); c.drawLine(x, y, x + r.uniform(100, 260), y, line((255, 255, 255), 4, .35))
    return p
p_west = sky("west", [(0, (90, 50, 110)), (.5, (250, 120, 80)), (.85, (255, 190, 110)), (1, (60, 70, 130))], (300, 1500, (255, 170, 90)))
p_north = sky("north", [(0, (40, 70, 130)), (.5, (150, 200, 240)), (.85, (220, 240, 255)), (1, (60, 110, 150))], None)
p_east = sky("east", [(0, (60, 40, 110)), (.5, (220, 120, 170)), (.85, (255, 200, 200)), (1, (70, 70, 140))], (820, 1450, (255, 230, 200)))
def p_van(c):
    """A wood near Kishkindha at dusk: tall dark trunks, orange light between them."""
    r = random.Random(4504); wgrad(c, [(0, (60, 40, 90)), (.5, (220, 120, 80)), (.7, (250, 180, 100)), (1, (80, 60, 50))], -320, H + 320)
    for x in range(-280, 1400, 210):
        w = r.uniform(30, 50); c.drawRect(R(x - w, 300, x + w, 1420), fill((60, 40, 46)))
        for q in range(4): c.drawCircle(x + r.uniform(-140, 140), r.uniform(250, 600), r.uniform(120, 190), fill((40, 70, 50), .9))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((110, 80, 60)))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1430, 2200), r.uniform(5, 10), fill((240, 150, 50), .6))
def p_raat(c):
    """Night clearing at Kishkindha: stars, dark hills, the fire altar."""
    r = random.Random(4505); wgrad(c, [(0, (10, 14, 40)), (.6, (40, 40, 80)), (1, (40, 30, 40))], -320, H + 320)
    for i in range(80): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 1000), r.uniform(1.5, 4), fill((255, 255, 230), r.uniform(.4, 1)))
    mountains(c, r, 1180, 200, (40, 30, 50), False)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((70, 50, 50)))
    shape(c, poly([(470, 1440), (490, 1330), (690, 1330), (710, 1440)]), (150, 100, 80), 6)
def p_surya(c):
    """Teaser: the sun rising like a red flower over the mountain Sumeru."""
    r = random.Random(4506); wgrad(c, [(0, (70, 40, 110)), (.4, (240, 110, 90)), (.6, (255, 190, 120)), (1, (90, 60, 70))], -320, H + 320)
    glow(c, 760, 760, 520, (255, 140, 80), .6); c.drawCircle(760, 760, 220, fill((240, 60, 40))); c.drawCircle(760, 760, 180, fill((255, 110, 60)))
    mountains(c, r, 1300, 240, (120, 70, 80), False)
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((90, 60, 70)))

# ---------------- things
G = GY + 40
def winds(c, T, n=12, a=.45, rgb=(255, 255, 255), dir=1):
    for i in range(n):
        q = (T * 1.4 + i * .083) % 1; yy = 300 + i * 130; xx = 1400 - 2100 * q
        c.drawLine(xx, yy + dir * 0, xx + 320, yy, line(rgb, 10, a * sin(pi * q)))
def hung(c, x, y, s, T, sw=1., mood="angry", ang=52.):
    """Ravan hooked by his waist to the girdle at (x, y): body slanted away, legs kicking, swinging."""
    c.drawLine(x - 70 * s, y, x, y, line((255, 206, 60), 18 * s))
    c.save(); c.translate(x, y); c.rotate(ang + 7 * sin(T * 2.6) * sw)
    front(c, "ravan", 0, 282 * s, s, T, sit=0, arms="rest", mood=mood, step=T * 8 * sw, shadow=False); c.restore()
    c.drawCircle(x, y, 16 * s, fill((255, 206, 60))); c.drawCircle(x, y, 16 * s, line(INK, 4))
def vali_carry(c, x, y, s, T, arms="rest", mood="n", rot=0., sw=1., shadow=False):
    """Vali facing the camera with Ravan hanging from his girdle (on his left side, screen right)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    hung(c, x + 170 * s, y - 270 * s, .78 * s, T, sw, mood="sad" if sw < .6 else "angry")
    front(c, "vali", x, y, s, T, sit=0, arms=arms, mood=mood, shadow=shadow)
    c.restore()
def clouds_by(c, T, sp=900, y0=1300, y1=1900, seed=4590, n=6):
    r = random.Random(seed)
    for i in range(n):
        cx = (r.uniform(0, 1900) - T * sp) % 1900 - 400; cy = r.uniform(y0, y1)
        for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), .8))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """At the southern sea Vali stands in prayer facing the water; behind him Ravan creeps up, hand reaching out."""
    u = ss(t / D); z = 1.14 + .1 * u; cam(c, z, 520 + 40 * u, hy(z, G - 880, 650)); bg(c, "dakshin", p_dakshin, -40 * u)
    glow(c, 760, G - 520, 360, (255, 220, 140), .35 + .08 * sin(T * 2))
    P_(c, "vali", "namaste", 800, T, 1.1, 1, G, mood="n", head=4 + 2 * sin(T * 1.2))
    walk(c, "ravan", 60, 300, t, 0, D * .7, 1.02, 1, G + 30, n="point", A=40, mood="angry", head=6, a1u=84, a1f=86)
    vig(c)
def s_kishk(c, t, D, tk, T):
    """Ravan strides into rocky Kishkindha and roars his challenge; Sugriv watches from the cave."""
    u = ss(t / D); z = 1.1 + .08 * u; cam(c, z, 560, hy(z, G - 900, 620)); bg(c, "kishk", p_kishk, 30 * u)
    look = ss((t - 1.0) / .6)
    P_(c, "sugriv", "stand", 890, T, 1.02, -1, G - 10, mood="n" if t < 2 else "angry", head=-6 * look + 3 * sin(T * 1.4), a1u=30, a1f=60)
    if t < D * .6: walk(c, "ravan", -120, 330, t, 0, D * .6, 1.08, 1, G + 30, A=60, mood="angry", head=-4)
    else: P_(c, "ravan", "roar", 330, T, 1.08, 1, G + 30, mood="roar", head=-12)
    vig(c)
def s_sugriv(c, t, D, tk, T):
    """Close on Sugriv: Vali is away at the four oceans; if you want to die soon, go to the southern sea!"""
    u = ss(t / D); z = 1.1 + .08 * u; cam(c, z, 540, hy(z, G - 880, 620)); bg(c, "kishk", p_kishk, -40 * u)
    P_(c, "ravan", "stand", 250, T, 1.04, 1, G + 30, mood="angry", head=-4 + 4 * sin(T * 1.1), a1u=20, a1f=40)
    pt = t > D * .62
    P_(c, "sugriv", "point" if pt else "talk", 860, T, 1.06, -1 if not pt else 1, G, talk=tk.get("SG", 0), mood="n", a1u=82 if pt else 55, a1f=92 if pt else 110, head=-4)
    vig(c)
def s_chupke(c, t, D, tk, T):
    """The Pushpak comes down over the southern sea; then Ravan creeps up behind Vali, who prays facing the water."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.0; cam(c, z, 540, 1000); bg(c, "dakshin", p_dakshin, -60 * u, 60 * u)
        pushpak(c, 600 - 80 * u, 1150 + 260 * u, 1.0, T, tilt=-6 * (1 - u)); winds(c, T, 8, .3)
    else:
        t2 = t - cut; D2 = D - cut; u = ss(t2 / D2); z = 1.12 + .08 * u; cam(c, z, 560, hy(z, G - 880, 640)); bg(c, "dakshin", p_dakshin, 40 * u)
        P_(c, "vali", "namaste", 820, T, 1.1, 1, G, mood="n", head=4 + 2 * sin(T * 1.2))
        walk(c, "ravan", -160, 330, t2, .1, D2, 1.02, 1, G + 30, A=36, mood="angry", head=8)
    vig(c)
def s_soch(c, t, D, tk, T):
    """Close on Vali, calm, palms joined: he has seen Ravan and will hang him on his girdle; Ravan creeps behind."""
    u = ss(t / D); z = 1.22 + .1 * u; cam(c, z, 540, hy(z, G - 860, 640)); bg(c, "dakshin", p_dakshin, 30 * u, -20 * u)
    walk(c, "ravan", 40, 230, t, 0, D, .7, 1, G - 140, A=34, mood="angry", head=8)
    glow(c, 660, G - 520, 380, (255, 220, 150), .3 + .08 * sin(T * 2))
    front(c, "vali", 660, G + 30, 1.14, T, sit=0, arms=("namaste", "talk", ss((t - D * .5) / .5)), talk=tk.get("VA", 0), mood="n" if t < D * .5 else "angry")
    vig(c)
def s_pakda(c, t, D, tk, T):
    """Ravan reaches out, a flash: Vali has him without turning, hangs him on his girdle and springs into the sky."""
    hit = .9
    if t < hit:
        z = 1.14 + .1 * ss(t / hit); cam(c, z, 600, hy(z, G - 880, 640)); bg(c, "dakshin", p_dakshin, 40)
        P_(c, "vali", "namaste", 760, T, 1.1, 1, G, mood="n", head=4)
        P_(c, "ravan", "point", 380 + 120 * ss(t / hit), T, 1.02, 1, G + 30, mood="angry", a1u=92 + 10 * ss(t / hit), a1f=90)
    else:
        t2 = t - hit; sx, sy = punchcam(t2, [(0, 1.0), (1.3, .7)], 16); c.translate(sx, sy)
        k = ss((t2 - 1.3) / 1.6); y = G + 30 - 1300 * k
        c.drawPaint(fill((60, 50, 120)))
        z = 1.08; cam(c, z, 560, hy(z, G - 860, 640) - 1000 * k); bg(c, "dakshin", p_dakshin, 0, 0)
        if k > .05:
            winds(c, T, 10, .5 * k); c.save(); c.resetMatrix(); r = random.Random(4580)
            for i in range(7):
                cx = r.uniform(-100, 1180); cy = (r.uniform(0, 2400) + t2 * 1500) % 2400 - 300
                for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), .75 * k))
            c.restore()
        crouch = 30 * ss((t2 - .8) / .5) * (1 - k)
        vali_carry(c, 470, y + crouch, 1.08, T, arms=("rest", "abhay", ss((t2 - .2) / .4)), mood="angry", sw=1.)
        dust(c, 470, G + 30, t2 - 1.3, 14, 320, seed=45)
        burst(c, 640, G - 480, t2, 200)
    vig(c)
def s_samudra(c, t, D, tk, T):
    """Vali flies over the western, northern and eastern seas, palms joined for each Sandhya, Ravan dangling."""
    k = min(2, int(t / (D / 3))); tt = t - k * D / 3; d3 = D / 3; u = ss(tt / d3)
    key, paint = (("west", p_west), ("north", p_north), ("east", p_east))[k]
    z = 1.06 + .05 * u; cam(c, z, 540, 1000); bg(c, key, paint, -60 * u + 30 * k, 0)
    winds(c, T, 12, .5)
    x = 430 + 40 * sin(T * .9); y = 1500 + 26 * sin(T * 1.6)
    vali_carry(c, x, y, 1.0, T, arms=("rest", "namaste", ss((tt - .3) / .4)), mood="n", rot=-6 + 3 * sin(T * 1.3), sw=.8)
    clouds_by(c, T, 1100, 1650, 2000, 4590 + k)
    c.save(); c.resetMatrix(); c.drawRect(R(0, 0, W, H), fill((255, 255, 255), max(0., 1 - tt / .25) * .6 if k else 0)); c.restore()
    vig(c)
def s_mitra(c, t, D, tk, T):
    """In a wood near Kishkindha at dusk: the weary Ravan, unhooked, asks for friendship; Vali laughs."""
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 530, hy(z, G - 900, 620)); bg(c, "van", p_van, -40 * u)
    P_(c, "ravan", "talk", 200, T, 1.06, 1, G + 30, talk=tk.get("RV", 0), mood="sad", a1u=55, a1f=112, lean=12, head=10 + 3 * sin(T * 1.2))
    P_(c, "vali", "hero", 860, T, 1.08, -1, G, mood="happy", head=-10 + 5 * sin(T * 5) * (1 - ss((t - 1.4) / .5)))
    vig(c)
def s_bhai(c, t, D, tk, T):
    """Before the fire, monkey and rakshas join palms and become brothers; then they walk into Kishkindha together."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.0 + .06 * u; cam(c, z, 580, hy(z, G - 980, 560)); bg(c, "raat", p_raat, 30 * u)
        glow(c, 590, G - 160, 300, (255, 180, 80), .45 + .1 * sin(T * 5)); flame(c, 590, G - 70, T, .9 * ss(t / .5))
        P_(c, "ravan", "namaste", 250, T, 1.0, 1, G + 40, mood="happy", head=6 + 2 * sin(T * 1.5))
        P_(c, "vali", "namaste", 930, T, 1.02, -1, G + 40, mood="happy", head=6 + 2 * sin(T * 1.3 + 1))
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.08 + .04 * u; cam(c, z, 560, hy(z, G - 900, 620)); bg(c, "kishk", p_kishk, -30 * u)
        walk(c, "ravan", -260, 360, t2, 0, D - cut, .98, 1, G - 10, A=56, mood="happy")
        walk(c, "vali", 300, 900, t2, 0, D - cut, 1.06, 1, G + 40, A=58, mood="happy")
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: the red rising sun, and the young Hanuman leaping up towards it."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 560, 1000); bg(c, "surya", p_surya, -30 * u)
    k = ss(t / 2.2); x = 360 + 140 * k; y = G + 60 - 340 * k + 14 * sin(T * 2)
    c.save(); c.translate(x, y); c.rotate(14 * k); c.translate(-x, -y)
    front(c, "hanuman45", x, y, .98, T, sit=0, arms=("rest", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False); c.restore()
    if k < 1: winds(c, T, 6, .3 * (1 - k))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "रावण ने पूजा करते वाली को पीछे से पकड़ना चाहा... फिर क्या हुआ?", "Ravan ne pooja karte *Vali* ko *peeche se* pakadna chaha... phir kya hua?", pad=.15),
 L("kishk", "N", (S, "+14%", "+0Hz"), "अर्जुन से छूटकर रावण, वानर-राज वाली को ललकारने किष्किंधा पहुँचा!", "Arjun se chhootkar Ravan, vanar-raja *Vali* ko lalkaarne *Kishkindha* pahuncha!", pad=.12),
 L("sugriv", "SG", (M, "+8%", "+8Hz"), "वाली संध्या करने समुद्र पर गए हैं। जल्दी मरना है, तो दक्षिण समुद्र जाओ!", "Vali *sandhya* karne samudra par gaye hain. Jaldi marna hai, to *dakshin samudra* jao!", pad=.15),
 L("chupke", "N", (S, "+0%", "-2Hz"), "पुष्पक से रावण वहाँ पहुँचा, और दबे पाँव पीछे से बढ़ा।", "*Pushpak* se Ravan wahan pahuncha, aur *dabe paanv* peeche se badha.", pad=.12),
 L("soch", "VA", (M, "-4%", "-8Hz"), "यह रावण है! इसे कमर में लटकाकर, बाकी तीनों समुद्र घुमाऊँगा!", "Yeh *Ravan* hai! Ise *kamar* mein latkaakar, baaki teenon samudra ghumaaunga!", pad=.15),
 L("pakda", "N", (S, "+14%", "+2Hz"), "आहट सुनते ही, वाली ने बिना मुड़े रावण को पकड़ा, कमर में लटकाया, और आकाश में छलाँग लगा दी!", "Aahat sunte hi, Vali ne *bina mude* Ravan ko pakda, *kamar* mein latkaya, aur aakaash mein chhalaang laga di!", pad=.15, pre=.4),
 L("samudra", "N", (S, "+8%", "+0Hz"), "पश्चिम, उत्तर, पूरब... हर समुद्र पर संध्या हुई, और रावण लटका रहा!", "Pashchim, uttar, poorab... har samudra par *sandhya* hui, aur Ravan *latka* raha!", pad=.15),
 L("mitra", "RV", (M, "-6%", "-20Hz"), "ऐसी शक्ति सिर्फ़ मन, हवा और गरुड़ में है! मुझसे मित्रता करो!", "Aisi *shakti* sirf man, hawa aur *Garud* mein hai! Mujhse *mitrata* karo!", pad=.15, pre=.3),
 L("bhai", "N", (S, "-4%", "+2Hz"), "आग जलाकर दोनों भाई बने, और रावण एक महीना किष्किंधा में रहा!", "Aag jalaakar dono *bhai* bane, aur Ravan *ek mahina* Kishkindha mein raha!", pad=.2),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: नन्हे हनुमान, जिन्होंने उगते सूरज को फल समझा!", "Agle bhaag mein: nanhe *Hanuman*, jinhone ugte *sooraj* ko phal samjha!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, kishk=2, sugriv=1, chupke=2, soch=1, pakda=3, samudra=2, mitra=0, bhai=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(45)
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
        if n == "hook": au.add(f, s + .1, boom(.8), .5)
        if n == "kishk": au.add(f, s + D * .6, boom(.6), .35)
        if n == "chupke": wh(s + .1, .4, 1.6); au.add(f, s + D * .4, au.bell(523, 2.0), .2)
        if n == "soch": au.add(f, s + .2, au.bell(440, 2.6), .22)
        if n == "pakda": au.add(f, s + .9, boom(.7), .55); wh(s + 2.1, .45, 1.4)
        if n == "samudra":
            for k in range(3): wh(s + k * D / 3, .35, 1.0); au.add(f, s + k * D / 3 + .4, au.bell(660 + 110 * k, 2.0), .18)
        if n == "bhai": au.add(f, s + .3, au.bell(880, 2.4), .25)
        if n == "end": au.add(f, s + .3, boom(.9), .45); wh(s + .2, .3, 1.4)
if __name__ == "__main__": run("bhaag045", LINES, SH, ("RAMAYAN  |  BHAAG 45", "VALI KA BANDI RAVAN"), mus, fx)
