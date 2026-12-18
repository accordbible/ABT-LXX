#!/usr/bin/env python3
"""Convert Traditional Chinese summaries to Simplified via opencc t2s.

- fixpoint: repeat t2s until a pass changes nothing (max 5)
- override: 茵𫈟 -> 茵陈 (opencc's 𫈟 is Ext-E and may not render)
- skeleton check: non-CJK, non-space characters of each summary must be
  identical before/after conversion

Output: summaries_sc/<book>.json — schema identical to summaries_tc/<book>.json.
"""
import json
import os
import re
import subprocess
import sys

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/section_summaries"
SRC_DIR = f"{BASE}/summaries_tc"
OUT_DIR = f"{BASE}/summaries_sc"

# skeleton = all characters OUTSIDE the unified-ideograph ranges (punctuation,
# Latin, digits, CJK punctuation blocks) — these must survive t2s unchanged
SKELETON_RE = re.compile(r"[㐀-㿿一-鿿]")


def t2s(text):
    cur = text
    for _ in range(5):
        new = subprocess.run(["opencc", "-c", "t2s"], input=cur,
                             capture_output=True, text=True, check=True).stdout
        # opencc quirks: rare-char mappings that don't match the project's
        # own .bible conversions
        new = (new.replace("茵𫈟", "茵陈")
                  .replace("𨅬", "躏")    # opencc t2s of 躝; SC bible uses 蹂躏
                  .replace("䍁", "繸"))   # opencc t2s of 繸; SC bible keeps 繸
        if new == cur:
            break
        cur = new
    return cur


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    skeleton_fail = 0
    for fn in sorted(os.listdir(SRC_DIR)):
        if not fn.endswith(".json"):
            continue
        data = json.load(open(os.path.join(SRC_DIR, fn), encoding="utf-8"))
        out = {"book": data["book"], "sections": []}
        for entry in data["sections"]:
            src = entry["summary"]
            conv = t2s(src)
            sk_src = SKELETON_RE.sub("", src)
            sk_conv = SKELETON_RE.sub("", conv)
            if sk_src != sk_conv:
                skeleton_fail += 1
                print(f"SKELETON MISMATCH {fn} wid {entry['wid']}")
                print(f"  src: {sk_src[:80]}")
                print(f"  out: {sk_conv[:80]}")
            out["sections"].append({"wid": entry["wid"], "summary": conv})
        path = os.path.join(OUT_DIR, fn)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"{fn}: {len(out['sections'])} entries -> {path}")
    print(f"done; skeleton failures: {skeleton_fail}")
    if skeleton_fail:
        sys.exit("skeleton check FAILED")


if __name__ == "__main__":
    main()
