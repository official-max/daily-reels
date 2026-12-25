"""Ramayan bhaag 76 (Baal kaand, sarg 25): Ram asks how a yakshini, of little power, has the strength of a thousand
elephants. Vishvamitra: the childless, virtuous yaksha Suketu pleased Brahma by his austerities; Brahma gave him a
daughter, Tadka, with the strength of a thousand elephants (but no son). Grown up and beautiful, she was married to
Sunda, son of Jambha, and bore Marich. When Agastya's curse killed Sunda, Tadka and her son ran to devour the sage;
Agastya cursed Marich to become a rakshas and Tadka to lose her beauty and become a terrible rakshasi. In her anger
she ravages this land, where Agastya did his austerities. "Protecting the people is a prince's duty, even by hard
deeds; Indra slew Manthara, daughter of Virochana; slay this yakshini without hesitation."
Script: scripts/076.md. Vishvamitra, Ram, Lakshman, Indra, Marich, Tadka, Agastya, Brahma from the cast (unchanged).
Young Tadka (before the curse), Suketu and Sunda appear only in this part: specs here, not in the cast.
    python engine/bhaag076.py preview   -> out/preview_bhaag076.jpg
    python engine/bhaag076.py           -> out/sample_bhaag076.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, live
import factory as fa
from front import front, turn
from bhaag001 import petals, shadow_of
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import drops, flash
from bhaag075 import p_van, leaves, birds, eyes_dark, fade_bg
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Indra", "Marich", "Tadka", "Agastya", "Brahma"):
    rig.CAST[n.lower()] = fa.make(BY[n])
# Tadka before Agastya's curse: a beautiful young yakshini; same purple saree and green jewels as her cursed form.
rig.CAST["kanya"] = fa.make(dict(name="Tadka (yakshini)", kind="human", sex="f", age="young", build="normal", skin=[236, 186, 140],
    hair="braid", hair_rgb=[34, 24, 30], beard="none", crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree",
    cloth=[150, 56, 132], edge=[255, 206, 80], jewel=[140, 210, 60], weapon="none", size=.96))
rig.CAST["suketu"] = fa.make(dict(name="Suketu", kind="human", age="adult", build="strong", skin=[214, 160, 110], hair="long",
    hair_rgb=[40, 30, 30], beard="short", crown="low", tilak="dot", eyes="calm", top="uttariya", lower="dhoti",
    cloth=[40, 130, 100], edge=[255, 206, 80], jewel=[240, 80, 80], weapon="none", size=1.0))
rig.CAST["sund"] = fa.make(dict(name="Sunda", kind="human", age="young", build="strong", skin=[180, 120, 84], hair="short",
    hair_rgb=[30, 22, 26], beard="moustache", crown="turban", tilak="u", eyes="calm", top="kavach", lower="dhoti",
    cloth=[210, 100, 40], edge=[255, 220, 120], jewel=[60, 160, 220], weapon="none", size=1.02))

# ---------------- places, painted once
def p_tap(c):
    """Suketu's austerity: a lonely rocky hilltop at dusk, purple sky, far peaks, a flat stone to sit on."""
    r = random.Random(7611); wgrad(c, [(0, (40, 30, 80)), (.5, (200, 120, 130)), (1, (110, 70, 80))], -320, H + 320)
    mountains(c, r, 1000, 360, (90, 70, 110), (230, 210, 230), 8)
    mountains(c, r, 1150, 240, (70, 54, 80), (200, 180, 200), 10)
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((86, 70, 70)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1240, 2200); c.drawOval(R(x - 60, y - 20, x + 60, y + 20), fill((70, 56, 58)))
def p_yaksh(c):
    """The yaksha home of Tadka's youth: a bright garden with a lotus pond, flowering trees and a golden pavilion."""
    r = random.Random(7612); wgrad(c, [(0, (110, 170, 240)), (.5, (255, 232, 200)), (1, (240, 200, 170))], -320, H + 320)
    cloudbank(c, r, 5, 240, 600, (255, 250, 240), .55, .7, 1.3)
    for x in (-120, 1200):
        for k in range(3): c.drawRect(R(x - 40 + k * 0, 640, x + 40, 1180), fill((240, 210, 140)))
    c.drawPath(poly([(-200, 640), (540, 420), (1280, 640)]), fill((230, 170, 60)))
    c.drawRect(R(-320, 1160, W + 320, H + 320), fill((120, 176, 90)))
    for i in range(12): tree(c, -300 + i * 150, 1170, r.uniform(150, 220), r, r.choice([(240, 140, 170), (250, 200, 90), (110, 170, 90)]))
    c.drawOval(R(-200, 1500, 1280, 1900), fill((110, 180, 210)))
    for i in range(14): x, y = r.uniform(-120, 1200), r.uniform(1560, 1840); c.drawOval(R(x - 40, y - 12, x + 40, y + 12), fill((70, 150, 80))); c.drawCircle(x, y - 14, 14, fill((250, 150, 190)))
def p_ashram(c):
    """Agastya's ashram, long ago, in this same land: green and calm, a hut, a sacred fire altar, tall trees."""
    r = random.Random(7613); wgrad(c, [(0, (130, 180, 230)), (.5, (240, 236, 200)), (1, (200, 210, 150))], -320, H + 320)
    for i in range(14): tree(c, -320 + i * 120, 1080, r.uniform(160, 240), r, (70, 130, 70))
    c.drawRect(R(-320, 1080, W + 320, H + 320), fill((150, 180, 100)))
    c.drawPath(poly([(-120, 1100), (60, 880), (240, 1100)]), fill((170, 130, 80))); c.drawRect(R(-90, 1100, 210, 1260), fill((200, 170, 120)))
    c.drawRect(R(20, 1150, 100, 1260), fill((90, 60, 40)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((160, 190, 110)))
def p_swarg(c):
    """Indra's sky: high clouds lit gold, deep blue above (for the old story of Manthara)."""
    r = random.Random(7614); wgrad(c, [(0, (20, 40, 110)), (.5, (110, 140, 220)), (1, (250, 220, 170))], -320, H + 320)
    for k in range(3): cloudbank(c, r, 6, 700 + k * 360, 1100 + k * 360, mix((200, 210, 240), (255, 236, 200), k / 2), .7, .8, 1.4)

# ---------------- things
G = GY + 40
def fire(c, x, y, T, s=1.):
    """A small sacred fire on a stone altar (Agastya's ashram)."""
    c.drawRect(R(x - 70 * s, y - 40 * s, x + 70 * s, y), fill((150, 120, 100)))
    for i in range(5):
        f = sin(T * 9 + i * 1.7); h = (90 + 30 * f) * s; w = (26 - i * 3) * s; xx = x + (i - 2) * 18 * s
        c.drawPath(smooth([(xx - w, y - 40 * s), (xx, y - 40 * s - h), (xx + w, y - 40 * s)]), fill(mix((255, 220, 80), (240, 90, 30), i % 2), .9))
def sparks(c, T, x, y, n, a, seed, rgb=(255, 230, 150), r0=260):
    """Small sparks circling around a person (never on the face)."""
    r = random.Random(seed)
    for i in range(n):
        q = T * r.uniform(.4, .8) + r.random() * 6.3; rr = r0 * r.uniform(.8, 1.2)
        c.drawCircle(x + cos(q) * rr, y + sin(q) * rr * .9, r.uniform(4, 9), fill(rgb, a * (.5 + .5 * sin(T * 3 + i))))
def fade(c, a, draw):
    """Draw something at alpha a (for the change of Tadka's form)."""
    if a <= 0: return
    if a >= 1: draw(); return
    c.saveLayerAlpha(None, int(255 * a)); draw(); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the young, beautiful Tadka, big, facing us; behind her a giant dark shadow of the monster she became rises."""
    u = ss(t / D); z = 1.42 + .12 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 330))
    bg(c, "yaksh", p_yaksh, 30 * u); k = ss((t - .3) / 1.6); fade_bg(c, k * .85, "van", p_van, 30 * u)
    c.drawPaint(fill((90, 10, 20), .25 * k))
    sh = .35 + .65 * ss((t - .2) / 1.2)
    if sh > 0:
        fade(c, sh, lambda: shadow_of(c, lambda: stand(c, "tadka", "roar", 700, T, 1.3 + .08 * sh, -1, y0 + 260, weapon=False, mood="angry",
                                                       a1u=-70 + 10 * sin(T * 4), a2u=-60 + 8 * sin(T * 3.4)), rim=(255, 70, 40)))
    front(c, "kanya", 540 + 4 * sin(T * 1.2), y0, 1.04, T, sit=0, arms=("rest", "namaste", .6 * (1 - k)), mood="happy" if k < .5 else "sad", shadow=False)
    petals(c, T, int(18 * (1 - k)), 7601); leaves(c, T, int(14 * k), k, 7602); vig(c)
def s_prashn(c, t, D, tk, T):
    """In the dark forest Ram turns to Vishvamitra and asks; the sage listens, nods."""
    u = ss(t / D); z = 1.36 + .08 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "van", p_van, -30 * u, 10)
    eyes_dark(c, T, .6, 7611, 4)
    stand(c, "vishvamitra", "stand", 860, T, 1.04, -1, y0, weapon=True, mood="n", head=6 + 6 * ss((t - D * .6) / .4) * sin(T * 3))
    turn(c, 330, ss((t - .5) / .3),
         lambda: front(c, "ram", 330, y0, 1.02, T, sit=0, arms="rest", mood="n", shadow=False),
         lambda: stand(c, "ram", "talk", 330, T, 1.02, 1, y0, weapon=True, talk=tk.get("RM", 0), mood="sad", a1u=50, a1f=110))
    leaves(c, T, 10, .7, 7612); vig(c)
def s_tap(c, t, D, tk, T):
    """Suketu sits in austerity on the hilltop; cut: Brahma appears in golden light and blesses him with a daughter."""
    cut = D * .4
    if t < cut:
        u = ss(t / cut); z = 1.36 + .1 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 860, 640)); bg(c, "tap", p_tap, -20 * u)
        c.drawOval(R(380, y0 - 40, 700, y0 + 20), fill((110, 96, 96)))
        front(c, "suketu", 540, y0 - 10, 1.04, T, sit=1, arms="namaste", mood="sad", shadow=False)
        sparks(c, T, 540, y0 - 300, 10, .6 * ss(t / 1.), 7621, r0=300)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.12 + .06 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 880, 660)); bg(c, "tap", p_tap, 20 * u)
        flash(c, q, .03, .35, (255, 240, 200)); k = ss(q / .6)
        glow(c, 760, y0 - 520, 520, (255, 220, 140), .45 * k)
        stand(c, "suketu", "namaste", 260, T, .98, 1, y0, weapon=False, mood="happy", head=12 + 6 * ss((q - .8) / .4), lean=10 + 6 * ss((q - .8) / .4))
        fade(c, k, lambda: front(c, "brahma", 760, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((q - .4) / .5)), talk=0, mood="happy", shadow=False))
        petals(c, T, int(24 * k), 7622)
    vig(c)
def s_vivah(c, t, D, tk, T):
    """Grown up and beautiful, Tadka is married to Sunda in the yaksha garden; petals rain; she smiles, he bows."""
    u = ss(t / D); z = 1.26 + .1 * u; y0 = G + 30; cam(c, z, 540 + 30 * sin(u * pi), hy(z, y0 - 900, 650)); bg(c, "yaksh", p_yaksh, 40 * u)
    glow(c, 540, y0 - 500, 560, (255, 230, 190), .25)
    stand(c, "sund", "namaste", 330, T, 1.02, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.6))
    stand(c, "kanya", "namaste", 760, T + .5, 1.0, -1, y0, weapon=False, mood="happy", head=10 + 5 * sin(T * 1.4), lean=8)
    petals(c, T, 40, 7631); vig(c)
def s_daud(c, t, D, tk, T):
    """At Agastya's ashram: the sage stands calm by his fire; Tadka and Marich, furious, run at him from the right."""
    sx, sy = punchcam(t, [(D * .7, .5)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.14 + .08 * u; y0 = G + 50; cam(c, z, 540, hy(z, y0 - 880, 680)); bg(c, "ashram", p_ashram, -30 * u)
    fire(c, 330, y0 - 10, T, .9)
    stand(c, "agastya", "stand", 170, T, 1.08, 1, y0, weapon=True, mood="n" if t < D * .6 else "angry", head=-4 * ss((t - D * .5) / .4))
    k = ss(t / (D * .8)); bob = abs(sin(T * 9)) * 14
    stand(c, "marich", "run", 1380 - 420 * k, T, .98, -1, y0 - bob, weapon=False, mood="angry")
    stand(c, "kanya", "run", 1000 - 380 * k, T + .3, 1.0, -1, y0 - abs(sin(T * 9 + 1)) * 14, weapon=False, mood="angry", a1u=60, a1f=90)
    vig(c)
def s_shrap(c, t, D, tk, T):
    """The payoff: Agastya, close, raises his hand and curses; cut: in a flash the beautiful Tadka becomes the rakshasi."""
    cut = D * .45
    if t < cut:
        sx, sy = punchcam(t, [(.4, .4)], amp=10); c.translate(sx, sy)
        u = ss(t / cut); z = 1.44 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "ashram", p_ashram, -20 * u, 10)
        glow(c, 540, y0 - 480, 480 + 20 * sin(T * 5), (255, 190, 90), .4 * ss((t - .3) / .4))
        front(c, "agastya", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .4)), mood="angry", shadow=False)
    else:
        q = t - cut; sx, sy = punchcam(q, [(.5, .6)], amp=16); c.translate(sx, sy)
        u = ss(q / (D - cut)); z = 1.4 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 920, 640))
        bg(c, "ashram", p_ashram, 20 * u); k = ss((q - .4) / .5); fade_bg(c, k, "van", p_van, 20 * u)
        c.drawPaint(fill((90, 10, 20), .3 * k)); flash(c, q, .45, .7, (255, 240, 220))
        if k > 0: glow(c, 540, y0 - 560, 560 + 40 * sin(T * 4), (220, 60, 30), .35 * k)
        fade(c, 1 - k, lambda: front(c, "kanya", 540, y0, 1.04, T, sit=0, arms="rest", mood="sad", shadow=False))
        fade(c, k, lambda: front(c, "tadka", 540, y0 + 10, .98, T, sit=0, arms=("rest", "abhay", ss((q - .7) / .4)), talk=.6 * ss((q - .7) / .3) * abs(sin(T * 6)), mood="angry", shadow=False))
        leaves(c, T, int(20 * k), k, 7641)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """In her anger Tadka ravages Agastya's land: the green ashram withers into the dark forest, she roars, birds flee."""
    sx, sy = punchcam(t, [(.4, .6), (D * .6, .4)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.18 + .12 * u; y0 = G + 60; cam(c, z, 600, hy(z, y0 - 1000, 640))
    bg(c, "ashram", p_ashram, 20 * u, 8 * sin(T * 9) * ss((t - .4) / .2)); k = ss((t - .3) / 1.6); fade_bg(c, k, "van", p_van, 20 * u)
    c.drawPaint(fill((90, 10, 10), .25 * k))
    x = 860 - 200 * ss(t / 1.2); a = ss((t - .3) / .4)
    stand(c, "tadka", "roar", x, T, 1.1, -1, y0, weapon=False, mood="angry", head=-2 * a, lean=6 + 6 * a, a1u=30 + (100 + 10 * sin(T * 5)) * a, a1f=60 + 110 * a, a2u=30 + 85 * a, a2f=60 + 90 * a)
    leaves(c, T, 22, .9, 7651); birds(c, T, t, .8, 7652, 8); vig(c)
def s_dharm(c, t, D, tk, T):
    """Vishvamitra, close and firm: protecting the people is a prince's duty; cut: Ram listens, thinks, nods."""
    cut = D * .62
    if t < cut:
        u = ss(t / cut); z = 1.46 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "van", p_van, -20 * u, 10)
        front(c, "vishvamitra", 540 + 5 * sin(T * .8), y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="n", shadow=False)
        leaves(c, T, 8, .6, 7661)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.44 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "van", p_van, 20 * u, 10)
        front(c, "ram", 540 + 4 * sin(T * .9), y0, 1.04, T, sit=0, arms="rest", mood="sad" if q < .8 else "n", shadow=False)
        leaves(c, T, 8, .6, 7662)
    vig(c)
def s_indra(c, t, D, tk, T):
    """Even Indra once struck down the wicked Manthara: Indra, big, raises his vajra in the clouds; cut: Ram takes his bow."""
    cut = D * .5
    if t < cut:
        sx, sy = punchcam(t, [(.5, .5)], amp=12); c.translate(sx, sy)
        u = ss(t / cut); z = 1.24 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "swarg", p_swarg, -30 * u)
        flash(c, t, .5, .5, (220, 230, 255))
        a = ss((t - .1) / .4); stand(c, "indra", "hero", 500, T, 1.06, 1, y0, weapon=True, mood="angry", a1u=52 + 46 * a, a1f=98 + 10 * a)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.38 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "van", p_van, 20 * u, 10)
        flash(c, q, .03, .3, (255, 230, 180))
        if q > .3: glow(c, 540, y0 - 480, 440, (255, 210, 120), .3 * ss((q - .3) / .4))
        stand(c, "ram", "hero", 520, T, 1.06, 1, y0, weapon=True, mood="n", head=-4 + 8 * ss((q - .4) / .3) - 8 * ss((q - .8) / .3))
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 26, Tadka vadh): in the dark forest Ram stands ready with his bow; Tadka storms at him, roaring."""
    sx, sy = punchcam(t, [(1.0, .5)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.1 + .06 * u; y0 = G + 50; cam(c, z, 540, hy(z, y0 - 920, 660)); bg(c, "van", p_van, -30 * u)
    c.drawPaint(fill((80, 10, 10), .2))
    stand(c, "ram", "hero", 290, T, 1.02, 1, y0, weapon=True, mood="angry", head=-3 * sin(T * 1.5))
    x = 990 - 110 * ss(t / 1.2); a = ss((t - .6) / .4)
    stand(c, "tadka", "roar", x, T, 1.08, -1, y0, weapon=False, mood="angry", lean=6 + 6 * a, a1u=30 + 110 * a, a1f=60 + 110 * a, a2u=30 + 85 * a, a2f=60 + 90 * a)
    leaves(c, T, 14, .8, 7681); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+6%", "+6Hz"), "क्या आप जानते हैं, भयानक ताड़का कभी एक सुंदर कन्या थी?", "Kya aap jaante hain, bhayanak *Tadka* kabhi ek *sundar kanya* thi?", pad=.12),
 L("prashn", "RM", (M, "+4%", "+8Hz"), "भगवन, यक्षिणी में तो कम बल होता है। ताड़का में हज़ार हाथियों का बल कैसे?", "Bhagwan, yakshini mein to kam bal hota hai. Tadka mein *hazaar haathiyon* ka bal *kaise*?", pad=.15),
 L("tap", "VM", (M, "-6%", "-18Hz"), "राम, निःसंतान यक्ष सुकेतु के तप से प्रसन्न होकर ब्रह्मा ने उसे बेटी दी, हज़ार हाथियों के बल वाली।", "Ram, nisantaan yaksh *Suketu* ke tap se prasann hokar *Brahma* ne use beti di, hazaar haathiyon ke bal waali.", pad=.15),
 L("vivah", "VM", (M, "+0%", "-18Hz"), "बड़ी होकर सुंदर ताड़का का विवाह सुंद से हुआ, और उनका बेटा हुआ, मारीच।", "Badi hokar sundar Tadka ka *vivah* Sund se hua, aur unka beta hua, *Marich*.", pad=.15),
 L("daud", "VM", (M, "+10%", "-18Hz"), "जब अगस्त्य मुनि के शाप से सुंद मारा गया, तो ताड़का और मारीच मुनि को खाने दौड़े!", "Jab *Agastya muni* ke shrap se Sund maara gaya, to Tadka aur Marich muni ko *khaane daude*!", pad=.15),
 L("shrap", "VM", (M, "+2%", "-22Hz"), "अगस्त्य ने शाप दिया: मारीच राक्षस बन जाए, और ताड़का का सुंदर रूप भयानक हो जाए!", "Agastya ne *shrap* diya: Marich rakshas ban jaaye, aur Tadka ka sundar roop *bhayanak* ho jaaye!", pad=.2, pre=.5),
 L("krodh", "N", (S, "+6%", "-4Hz"), "उसी क्रोध में ताड़का, अगस्त्य की इस तपोभूमि को उजाड़ती रहती है।", "Usi *krodh* mein Tadka, Agastya ki is *tapobhumi* ko ujaadti rehti hai.", pad=.15),
 L("dharm", "VM", (M, "-4%", "-18Hz"), "राम, प्रजा की रक्षा के लिए कठोर काम करना भी क्षत्रिय का धर्म है।", "Ram, *praja ki raksha* ke liye kathor kaam karna bhi kshatriya ka *dharm* hai.", pad=.15),
 L("indra", "VM", (M, "+6%", "-20Hz"), "इंद्र ने भी विरोचन की दुष्ट बेटी मंथरा को मारा था। संकोच छोड़ो, ताड़का को मारो!", "Indra ne bhi Virochan ki dusht beti *Manthara* ko maara tha. *Sankoch* chhodo, Tadka ko maaro!", pad=.25),
 L("end", "N", (S, "+8%", "+6Hz"), "अगले भाग में: राम और ताड़का आमने-सामने! कौन जीतेगा?", "Agle bhaag mein: *Ram aur Tadka* aamne-saamne! Kaun *jeetega*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, prashn=1, tap=0, vivah=0, daud=2, shrap=2, krodh=2, dharm=1, indra=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .13), (73.4, .09), (98, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [196, 220, 233, 294, 311, 392]; r = random.Random(76)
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
        if n == "hook": au.add(f, s + .3, au.bell(440, 2.4), .14); au.add(f, s + 1.0, boom(1.2), .28)
        if n == "prashn": wh(s + .5, .15, .4)
        if n == "tap": au.add(f, s + D * .4, au.bell(523, 3.0), .16)
        if n == "vivah": au.add(f, s + .2, au.bell(659, 2.6), .12); au.add(f, s + 1.4, au.bell(784, 2.6), .1)
        if n == "daud": rush(s + .2, .3, D * .8); au.add(f, s + D * .7, boom(1.0), .26)
        if n == "shrap": au.add(f, s + .4, au.bell(330, 2.4), .16); au.add(f, s + D * .45 + .45, boom(1.4), .42)
        if n == "krodh": au.add(f, s + .4, boom(1.4), .38); au.add(f, s + .4, au.band(au.noise(1.6), 60, 700) * np.exp(-au.tarr(1.6) * 2), .35)
        if n == "dharm": au.add(f, s + D * .62, au.bell(392, 2.4), .1)
        if n == "indra": au.add(f, s + .5, boom(1.2), .34); au.add(f, s + D * .5, au.bell(330, 2.4), .16)
        if n == "end": au.add(f, s + .2, boom(1.0), .22); au.add(f, s + 1.0, boom(1.0), .2)
if __name__ == "__main__": run("bhaag076", LINES, SH, ("RAMAYAN  |  BHAAG 76", "TADKA KA RAHASYA"), mus, fx)
