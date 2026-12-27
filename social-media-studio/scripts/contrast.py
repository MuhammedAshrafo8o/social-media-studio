"""Check a solid color pair or revise a trusted HTML master with simple CSS tokens."""
import argparse
from pathlib import Path
import re

HEX = r"#[0-9A-Fa-f]{6}"

def luminance(color):
    if not re.fullmatch(HEX, color):
        raise ValueError("Use six-digit hexadecimal colors including #")
    channels = [int(color[i:i+2], 16)/255 for i in (1,3,5)]
    return sum(w * (v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4)
               for w,v in zip((.2126,.7152,.0722), channels))

def ratio(a,b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi+.05)/(lo+.05)

def revise(source, choices, minimum):
    def token(name):
        matches = list(re.finditer(r"--"+name+r"\s*:\s*("+HEX+r")\s*;", source))
        if len(matches)!=1:
            raise ValueError("Expected one simple declaration for --"+name)
        return matches[0]
    ink = token("ink")
    paper = token("paper").group(1)
    before = ratio(ink.group(1), paper)
    if before >= minimum:
        return source, before, before
    for color in choices:
        after = ratio(color, paper)
        if after >= minimum:
            return source[:ink.start(1)]+color+source[ink.end(1):], before, after
    raise ValueError("No approved ink passes. Choose another background or layout.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("values", nargs="+")
    p.add_argument("--minimum", type=float, default=4.5)
    p.add_argument("--revise", nargs=2, metavar=("INPUT","OUTPUT"), type=Path)
    a = p.parse_args()
    if not 1 <= a.minimum <= 21:
        p.error("Threshold must be 1 to 21")
    try:
        if a.revise:
            src, dest = a.revise
            if dest.suffix.lower() != ".html":
                p.error("Choose a new HTML output")
            revised, old, new = revise(src.read_text(encoding="utf-8"),a.values,a.minimum)
            if old == new:
                print(f"Pass {old:.3f}:1. No revision written.")
            else:
                with dest.open("x", encoding="utf-8") as f:
                    f.write(revised)
                print(f"{old:.3f}:1 -> {new:.3f}:1. Inspect rendered output.")
        else:
            if len(a.values)!=2:
                p.error("Supply foreground and background")
            value = ratio(*a.values)
            print(f"{value:.3f}:1", "PASS" if value >= a.minimum else "FAIL")
            raise SystemExit(int(value < a.minimum))
    except (ValueError, OSError) as error:
        p.error(str(error))
