"""Motion test sheet (no voice, no upload): how people walk and talk with the shared rig.
    python engine/motioncheck.py   -> out/motion.jpg
Row 1-2: Ram walks (hanuman.walk), 16 frames over 1.6 s. Row 3: Ravan talks (speech energy from a fake envelope).
Row 4: the same pose without speech, for comparison."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, rig, lab, factory as fa
from PIL import Image
from hanuman import walk, stand, GY

BY = {s["name"]: s for s in fa.load()}
for n in ("Ram", "Ravan"): rig.CAST[n.lower()] = fa.make(BY[n])
W, H = lab.W, lab.H; ZOOM = 1.

def snap(draw):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.Color(200, 214, 232)); c.drawRect(skia.Rect.MakeLTRB(0, GY, W, H), lab.fill((150, 128, 104)))
    c.save(); c.translate(W / 2, GY); c.scale(ZOOM, ZOOM); c.translate(-W / 2, -GY); draw(c); c.restore(); return Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").resize((240, 427))

sheet = Image.new("RGB", (240 * 8, 427 * 4), (0, 0, 0))
for i in range(16):
    T = .2 + i * .1
    sheet.paste(snap(lambda c: walk(c, "ram", 200, 880, T, .2, 2.4, .9)), ((i % 8) * 240, (i // 8) * 427))
ZOOM = 1.9
for i in range(8):
    T = 1 + i * .12; e = abs(math.sin(T * 7)) * (.6 + .4 * math.sin(T * 2.3)); tk = lab.Talk(e); tk.g = .55 + .35 * math.sin(T * 1.7)
    sheet.paste(snap(lambda c: stand(c, "ravan", "talk", 540, T, .9, 1, GY, talk=tk, mood="angry", weapon=False)), (i * 240, 2 * 427))
    sheet.paste(snap(lambda c: stand(c, "ravan", "talk", 540, T, .9, 1, GY, mood="angry", weapon=False)), (i * 240, 3 * 427))
sheet.save(os.path.join(lab.OUT, "motion.jpg"), quality=88); print("out/motion.jpg")
