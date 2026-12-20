import os
import sys

candidates = []
if getattr(sys, "frozen", False):
    exe_dir = os.path.dirname(os.path.abspath(sys.executable))
    meipass = getattr(sys, "_MEIPASS", "")
    candidates = [
        exe_dir,
        os.path.join(exe_dir, "_internal"),
        meipass,
        os.path.join(meipass, "database") if meipass else "",
    ]
else:
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [here, os.path.join(here, "database")]

for p in candidates:
    if p and os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)

import main  # noqa: E402
