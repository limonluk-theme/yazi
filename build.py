#!/usr/bin/env python3
"""Build Limonluk theme files from a template.

Every `$name` (or `<prefix>name`) in the template is replaced with that colour from palette.json,
once per variant (limonluk-gece, limonluk-sabah). `$id` becomes the variant's
name, `$name` its display name and `$type` dark or light, `$uuid` a stable id. Inspired by Rosé Pine's @rose-pine/build.

    python3 build.py TEMPLATE [--format hex|hex-ns|rgb-ns] [--out dist] [--ext .kdl] [--prefix @]
"""
import argparse
import json
import re
import uuid
from pathlib import Path

here = Path(__file__).resolve().parent


def fmt(hex_colour: str, style: str) -> str:
    h = hex_colour.lstrip("#")
    if style == "hex":
        return f"#{h}"
    if style == "hex-ns":
        return h
    if style == "rgb-ns":
        return " ".join(str(int(h[i : i + 2], 16)) for i in (0, 2, 4))
    raise SystemExit(f"unknown format: {style}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("template")
    ap.add_argument("--format", default="hex", choices=["hex", "hex-ns", "rgb-ns"])
    ap.add_argument("--out", default="dist")
    ap.add_argument("--ext", default="")
    ap.add_argument("--prefix", default="$", help="variable prefix (default: $)")
    args = ap.parse_args()

    palette = json.loads((here / "palette.json").read_text())
    template = Path(args.template).read_text()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    for variant, colours in palette.items():
        light = variant.endswith("sabah")
        meta = {
            "id": variant,
            "name": "Limonluk " + ("Sabah" if light else "Gece"),
            "type": "light" if light else "dark",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_URL, "https://limonluk.com/" + variant)).upper(),
            "description": "A soft, dusky colour scheme where every ANSI colour is the colour its name says",
        }

        def sub(m: re.Match) -> str:
            name = m.group(1)
            if name in meta:
                return meta[name]
            if name not in colours:
                raise SystemExit(f"{args.template}: unknown variable ${name}")
            return fmt(colours[name], args.format)

        text = re.sub(re.escape(args.prefix) + r"([A-Za-z]+)", sub, template)
        path = out / f"{variant}{args.ext}"
        path.write_text(text)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
