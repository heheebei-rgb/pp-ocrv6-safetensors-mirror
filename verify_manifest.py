#!/usr/bin/env python3
"""校验 PP-OCRv6 镜像全部文件完整性。用法: python3 verify_manifest.py（Python3 标准库，无需联网）"""
import hashlib, json, os, sys

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

here = os.path.dirname(os.path.abspath(__file__))
manifest = json.load(open(os.path.join(here, "MANIFEST.json")))
ok = True
for rel, info in sorted(manifest["targets"].items()):
    path = os.path.join(here, rel)
    if not os.path.exists(path):
        print(f"[缺失] {rel}")
        ok = False
        continue
    good = sha256(path) == info["sha256"] and os.path.getsize(path) == info["bytes"]
    print(f"[{'OK' if good else 'FAIL'}] {rel} ({info['bytes']} bytes)")
    ok = ok and good
print("全部校验通过 ✅" if ok else "存在缺失或损坏 ❌")
sys.exit(0 if ok else 1)
