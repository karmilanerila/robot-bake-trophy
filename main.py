#!/usr/bin/env python3
"""Entry: tiny flour-dusted kitchen robot proudly lifting a lopsided sourdough loaf overhead like a trophy."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
DST = "/output/entry.png"

with open(SRC, "rb") as fh:
    magic = fh.read(3)
assert magic == b"\xff\xd8\xff", "entry.jpg must be a JPEG"
size = os.path.getsize(SRC)
assert 0 < size <= 1_048_576, "entry image must be at most 1 MiB"

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)
assert os.path.getsize(DST) == size
print("wrote", DST, size, "bytes")
