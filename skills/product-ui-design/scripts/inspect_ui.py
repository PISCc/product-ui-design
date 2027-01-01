"""Offline, stdlib-only measurements. Findings are review leads, never a certification."""
from argparse import ArgumentParser
from pathlib import Path
from xml.etree import ElementTree
import json
import re


def rgb(value):
    value = value.removeprefix("#")
    if not re.fullmatch(r"(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value):
        raise ValueError("Use opaque sRGB #RGB or #RRGGBB. Resolve alpha against its real background first.")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    return tuple(int(value[k:k + 2], 16) / 255 for k in (0, 2, 4))


def luminance(value):
    def linear(x):
        return x / 12.92 if x <= 0.04045 else ((x + .055) / 1.055) ** 2.4
    return sum(c * linear(x) for c, x in zip((.2126, .7152, .0722), rgb(value)))


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    ratio = (high + .05) / (low + .05)
    return dict(colors=[a, b], ratio=ratio, meets={str(v): ratio >= v for v in [3, 4.5, 7]},
                scope="Opaque flat colors only. Choose the applicable threshold and exceptions manually.")


def flag(node, key):
    return node.get(key, "").strip().casefold() == "true"


def inspect_android(path, dpi):
    if dpi <= 0 or dpi > 5000:
        raise ValueError("Supply the logical density in dpi for this capture, not screen pixels or hardware ppi.")
    if path.stat().st_size > 10_000_000:
        raise ValueError("XML over 10 MB. Export a single view first.")
    raw = path.read_bytes().decode("utf-8-sig")
    if re.search(r"<!\s*(DOCTYPE|ENTITY)\b", raw, re.I):
        raise ValueError("Use plain UTF-8 UIAutomator XML without DTDs.")
    root = ElementTree.fromstring(raw)
    if root.tag != "hierarchy" or next(root.iter("node"), None) is None:
        raise ValueError("Expected UIAutomator hierarchy with node elements.")
    issues, skipped, examined = [], 0, 0
    for index, node in enumerate(root.iter("node"), 1):
        if not any(flag(node, a) for a in ("clickable", "long-clickable", "checkable")):
            continue
        if any(node.get(a) == "false" for a in ("enabled", "visible-to-user")):
            skipped += 1
            continue
        examined += 1
        out = {"index": index, "class": node.get("class", "").rsplit(".", 1)[-1], "review": []}
        match = re.fullmatch(r"\[(-?\d+),(-?\d+)\]\[(-?\d+),(-?\d+)\]", node.get("bounds", ""))
        if match:
            x, y, r, b = map(int, match.groups())
            w, h = (r - x) * 160 / dpi, (b - y) * 160 / dpi
            out.update(px=[x, y, r, b], dp=[round(w, 2), round(h, 2)])
            if min(w, h) <= 0:
                out["review"].append("empty-or-invalid-bounds")
            elif min(w, h) < 48:
                out["review"].append("bounds-under-48dp-verify-hit-area")
        else:
            out["review"].append("no-usable-bounds")
        if not any(el.get(attr, "").strip() for el in node.iter("node")
                   for attr in ("text", "content-desc", "hint")):
            out["review"].append("verify-accessible-name")
        if out["review"]:
            issues.append(out)
    return dict(logical_dpi=dpi, examined=examined, skipped=skipped, candidates=issues,
                scope="Visible XML bounds may be clipped, merged or smaller than the hit area. Verify touch and TalkBack. No text exported.")


def main():
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="cmd", required=True)
    c = modes.add_parser("contrast")
    c.add_argument("foreground")
    c.add_argument("background")
    d = modes.add_parser("android")
    d.add_argument("xml", type=Path)
    d.add_argument("--dpi", type=int, required=True)
    args = parser.parse_args()
    try:
        result = (contrast(args.foreground, args.background) if args.cmd == "contrast"
                  else inspect_android(args.xml, args.dpi))
    except (OSError, ValueError, ElementTree.ParseError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
