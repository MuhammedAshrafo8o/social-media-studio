"""Build a standalone visual proof from trusted local PNG exports."""
import argparse
import base64
import hashlib
import html
from pathlib import Path
import struct

def build(paths):
    first, seen, cards = None, {}, []
    for i, path in enumerate(paths, 1):
        data = path.read_bytes()
        if (data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR"
                or len(data) < 45 or data[-8:-4] != b"IEND"):
            raise ValueError(f"Expected a complete PNG export: {path.name}")
        size = struct.unpack(">II", data[16:24])
        first = first or size
        key = hashlib.sha256(data).digest()
        flags = []
        if size != first:
            flags.append("Different dimensions from card 1")
        if key in seen:
            flags.append(f"Same file content as card {seen[key]}")
        seen.setdefault(key, i)
        src = base64.b64encode(data).decode("ascii")
        name = html.escape(path.name)
        cards.append(f"""<figure><figcaption>{i:02} · <bdi>{name}</bdi> · {size[0]} × {size[1]}</figcaption>
<details><summary><img alt="Card {i}" src="data:image/png;base64,{src}"></summary></details>
<strong>{' · '.join(flags)}</strong></figure>""")
    return """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Visual proof</title><style>
body{margin:4vw;background:#f4f2ec;color:#183833;font:16px system-ui}
main{display:flex;gap:24px;flex-wrap:wrap;align-items:start}
figure{margin:0;width:min(320px,100%)}figcaption{margin-bottom:10px;overflow-wrap:anywhere}
summary{display:block;cursor:zoom-in}img{width:100%;display:block}
details[open] summary{position:fixed;inset:0;background:#152522ed;overflow:auto;cursor:zoom-out}
details[open] img{width:auto;margin:auto}strong{color:#a12e14}
</style><h1>Visual proof</h1><p>Select a card for full size. Select again to return.</p><main>""" + "".join(cards) + "</main>"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("images", nargs="+", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".html":
        parser.error("Choose a new .html output file")
    page = build(args.images)
    with args.output.open("x", encoding="utf-8") as out:
        out.write(page)
