# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 11:28:05 2026

@author: USER
"""

import os
from PIL import Image

SRC = r"G:\Real-data"
DST = r"G:\Real-data\data-10-resized"
IMG_SIZE = 256   # 64 / 128 / 256
saved = 0
failed = 0
for root, _, files in os.walk(SRC):
    rel = os.path.relpath(root, SRC)
    out_dir = os.path.join(DST, rel)
    os.makedirs(out_dir, exist_ok=True)
    for f in files:
        src_path = os.path.join(root, f)
        try:
            img = Image.open(src_path).convert("RGB")
            # 🔴 resize ONLY (no crop)
            img = img.resize((IMG_SIZE, IMG_SIZE), Image.BICUBIC)
            dst_path = os.path.join(out_dir,  os.path.splitext(f)[0] + ".png")
            img.save(dst_path)
            saved += 1
            print("✔ Saved:", dst_path)
        except Exception as e:
            failed += 1
            print("✖ Failed:", src_path, "→", e)
print("\nDONE")
print("Images saved:", saved)
print("Images failed:", failed)
