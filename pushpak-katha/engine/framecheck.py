"""Draw every frame of a part once (no video, no sound) and stop at the first crash, with the time and the traceback.
    python engine/framecheck.py 7          # every 2nd frame of bhaag 7
    python engine/framecheck.py 7 1        # every frame
Much faster to find a crash than a full render; used by the runner's repair step.
"""
import os, sys, importlib, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
n = int(sys.argv[1]); step = int(sys.argv[2]) if len(sys.argv) > 2 else 2
m = importlib.import_module(f"bhaag{n:03d}")
import lab
tl, _ = lab.build(f"bhaag{n:03d}", m.LINES); lab.init(tl, m.SH, ("", "")); total = int(tl["total"] * lab.FPS)
for fi in range(0, total, step):
    try: lab.frame(fi / lab.FPS)
    except Exception:
        print(f"CRASH at frame {fi} (t = {fi / lab.FPS:.2f} s)"); traceback.print_exc(); sys.exit(1)
print(f"all {len(range(0, total, step))} frames drawn without a crash ({tl['total']:.1f} s)")
