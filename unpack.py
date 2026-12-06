#!/usr/bin/env python3
"""unpack.py - decode every sprite in sprites.snp to PNG.   python3 unpack.py [sprites.snp] [outdir]"""
import sys, os
from PIL import Image
import pack                                   # pack.py must sit next to this file
snp = sys.argv[1] if len(sys.argv) > 1 else "sprites.snp"
out = sys.argv[2] if len(sys.argv) > 2 else "unpacked"
os.makedirs(out, exist_ok=True)
for name, (w, h, rgba) in pack.decode(open(snp, "rb").read()).items():
    im = Image.new("RGBA", (w, h)); im.putdata(rgba)
    im.save(os.path.join(out, name + ".png")); print(name, w, h)
