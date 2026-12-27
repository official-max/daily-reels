"""Look test sheet (no voice, no upload): the 2026-12-27 look on one test scene.
    python engine/lookcheck.py   -> out/look.jpg
Row 1: the same scene in mood din / sandhya / raat (instanced pillars, cast shadows, diyas = emissive light, water with
reflection and lotuses, bloom and grade). Row 2: old look (no materials, no cast shadow) / new look close-up / particles."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, rig, lab, lookfx, look, factory as fa
from PIL import Image
from hanuman import stand, cam, GY

BY = {s["name"]: s for s in fa.load()}
for n in ("Ram", "Ravan"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.SOFT = True; W, H = lab.W, lab.H; R = skia.Rect.MakeLTRB; G = GY + 40

def scene(c, T, mood, z=1.0, parts=None):
    look.mood(mood); cam(c, z, 540, 1000 if z == 1 else 900)
    c.drawRect(R(-400, -400, W + 400, G), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, -400), skia.Point(0, G)],
               [lab.col((90, 120, 200)), lab.col((210, 200, 235)), lab.col((250, 230, 220))], [0, .6, 1])))
    look.row(c, look.stambh(), [60, 250, 430], G - 40, 1.0, .55, dy=60)                    # instancing: one model, 6 copies
    look.row(c, look.stambh(), [1020, 830, 650], G - 40, 1.0, .55, dy=60)
    c.drawRect(R(-400, G - 40, W + 400, H + 400), lab.fill((214, 200, 214)))
    for i in range(12): c.drawLine(-400 + i * 160, G - 40, -900 + i * 260, H + 400, lab.line((190, 176, 196), 4))
    stand(c, "ravan", "talk", 330, T, .9, 1, G + 120, mood="angry", weapon=True)
    stand(c, "ram", "stand", 760, T, .9, -1, G + 120, mood="n", weapon=False)
    for i, x in enumerate((90, 230, 850, 990)): look.diya(c, x, G + 170, 1.1, T, i)
    look.water(c, G + 260, G + 120, (14, 60, 76))
    for i, (x, y, s) in enumerate(((120, G + 330, .8), (900, G + 360, .9), (520, G + 480, 1.2), (250, G + 560, 1.3))): look.kamal(c, x, y, s, i)
    if parts: look.particles(c, parts, T, 50, (-100, 300, W + 100, G + 200), 3)

def snap(draw, T=1.3):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorBLACK); lookfx.begin(T); draw(c)
    im = lookfx.post(Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB"))
    return lab.polish(im, .5).resize((360, 640))

sheet = Image.new("RGB", (360 * 3, 640 * 2))
for i, m in enumerate(("din", "sandhya", "raat")): sheet.paste(snap(lambda c: scene(c, 1.3, m)), (i * 360, 0))
rig.MAT, rig.CAST_SHADOW = False, False
sheet.paste(snap(lambda c: scene(c, 1.3, "din", 1.7)), (0, 640))
rig.MAT, rig.CAST_SHADOW = True, True
sheet.paste(snap(lambda c: scene(c, 1.3, "din", 1.7)), (360, 640))
sheet.paste(snap(lambda c: scene(c, 1.3, "sandhya", 1.0, "ember")), (720, 640))
sheet.save(os.path.join(lab.OUT, "look.jpg"), quality=88); print("out/look.jpg")
