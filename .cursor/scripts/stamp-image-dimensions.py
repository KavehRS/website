#!/usr/bin/env python3
"""Stamp intrinsic width/height on local blog images for CLS.

GitHub Pages (legacy) does not run custom `_plugins/`, so this pre-build script:

1. Scans `assets/**` for jpg/jpeg/png/gif/webp
2. Writes `_data/image_dims.yml` mapping `/assets/...` → `{width, height}`
3. Rewrites local markdown images in `_blog/*` into `<img … width height loading="lazy" decoding="async">`
4. Stamps existing local HTML `<img>` tags that are missing width/height

Skips http(s) and data: URLs. Leave external images alone.
"""

from __future__ import annotations

import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
BLOG = ROOT / "_blog"
DATA_OUT = ROOT / "_data" / "image_dims.yml"

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}

MD_IMG_RE = re.compile(
    r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)"
)
HTML_IMG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)


def png_dims(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", head[16:24])
    if width > 0 and height > 0:
        return width, height
    return None


def gif_dims(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        head = f.read(10)
    if len(head) < 10 or not head.startswith(b"GIF8"):
        return None
    width, height = struct.unpack("<HH", head[6:10])
    if width > 0 and height > 0:
        return width, height
    return None


def jpeg_dims(path: Path) -> tuple[int, int] | None:
    sof = set(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}
    with path.open("rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            byte = f.read(1)
            if not byte:
                return None
            if byte != b"\xff":
                continue
            while True:
                marker = f.read(1)
                if not marker:
                    return None
                if marker != b"\xff":
                    break
            marker_b = marker[0]
            if marker_b in (0xD8, 0x01) or 0xD0 <= marker_b <= 0xD7:
                continue
            if marker_b == 0xD9:
                return None
            length_bytes = f.read(2)
            if len(length_bytes) < 2:
                return None
            length = struct.unpack(">H", length_bytes)[0]
            if length < 2:
                return None
            if marker_b in sof:
                frame = f.read(5)
                if len(frame) < 5:
                    return None
                _precision, height, width = struct.unpack(">BHH", frame)
                if width > 0 and height > 0:
                    return width, height
                return None
            f.seek(length - 2, 1)


def webp_dims(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        head = f.read(30)
    if len(head) < 16 or head[:4] != b"RIFF" or head[8:12] != b"WEBP":
        return None
    chunk = head[12:16]
    if chunk == b"VP8 " and len(head) >= 30:
        width, height = struct.unpack("<HH", head[26:30])
        return width & 0x3FFF, height & 0x3FFF
    if chunk == b"VP8L":
        with path.open("rb") as f:
            f.seek(21)
            data = f.read(4)
        if len(data) < 4:
            return None
        bits = struct.unpack("<I", data)[0]
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8X":
        with path.open("rb") as f:
            f.seek(24)
            data = f.read(6)
        if len(data) < 6:
            return None
        width = 1 + (data[0] | (data[1] << 8) | (data[2] << 16))
        height = 1 + (data[3] | (data[4] << 8) | (data[5] << 16))
        return width, height
    return None


def read_dims(path: Path) -> tuple[int, int] | None:
    """Read dimensions by sniffing magic bytes (many .jpg assets are actually WebP)."""
    try:
        with path.open("rb") as f:
            head = f.read(16)
        if not head:
            return None
        if head.startswith(b"\x89PNG\r\n\x1a\n"):
            return png_dims(path)
        if head.startswith(b"GIF8"):
            return gif_dims(path)
        if head.startswith(b"\xff\xd8"):
            return jpeg_dims(path)
        if head[:4] == b"RIFF" and len(head) >= 12 and head[8:12] == b"WEBP":
            return webp_dims(path)
        # Fallback to extension if sniff fails (truncated / unusual files)
        ext = path.suffix.lower()
        if ext == ".png":
            return png_dims(path)
        if ext == ".gif":
            return gif_dims(path)
        if ext in {".jpg", ".jpeg"}:
            return jpeg_dims(path)
        if ext == ".webp":
            return webp_dims(path)
    except OSError:
        return None
    return None


def is_remote(src: str) -> bool:
    s = src.strip()
    return (
        s.startswith("http://")
        or s.startswith("https://")
        or s.startswith("//")
        or s.startswith("data:")
    )


def normalize_asset_key(src: str) -> str | None:
    """Map a local src to `/assets/...` key used in image_dims.yml."""
    if is_remote(src):
        return None
    path = src.strip().split("?", 1)[0].split("#", 1)[0]
    if path.startswith("/assets/"):
        return path
    if path.startswith("assets/"):
        return "/" + path
    return None


def collect_dims() -> dict[str, dict[str, int]]:
    dims: dict[str, dict[str, int]] = {}
    for path in sorted(ASSETS.rglob("*")):
        if not path.is_file():
            continue
        if any(part.startswith("_") for part in path.parts):
            continue
        if path.suffix.lower() not in IMAGE_EXTS:
            continue
        size = read_dims(path)
        if not size:
            continue
        rel = "/" + path.relative_to(ROOT).as_posix()
        dims[rel] = {"width": size[0], "height": size[1]}
    return dims


def write_yaml(dims: dict[str, dict[str, int]]) -> None:
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Generated by .cursor/scripts/stamp-image-dimensions.py — do not edit by hand.",
        "# Maps local /assets/... paths to intrinsic pixel dimensions for CLS.",
        "",
    ]
    for key in sorted(dims):
        w = dims[key]["width"]
        h = dims[key]["height"]
        # Quote keys that need it (YAML safe)
        lines.append(f'"{key}":')
        lines.append(f"  width: {w}")
        lines.append(f"  height: {h}")
    DATA_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def html_escape_attr(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def stamp_html_img(tag: str, dims: dict[str, dict[str, int]]) -> str:
    if re.search(r"\bwidth\s*=", tag, re.I) and re.search(r"\bheight\s*=", tag, re.I):
        return tag
    src_m = re.search(r'\bsrc\s*=\s*["\']([^"\']+)["\']', tag, re.I)
    if not src_m:
        return tag
    key = normalize_asset_key(src_m.group(1))
    if not key or key not in dims:
        return tag
    w = dims[key]["width"]
    h = dims[key]["height"]
    attrs = ""
    if not re.search(r"\bwidth\s*=", tag, re.I):
        attrs += f' width="{w}"'
    if not re.search(r"\bheight\s*=", tag, re.I):
        attrs += f' height="{h}"'
    if not attrs:
        return tag
    return re.sub(r"\s*/?>\s*$", attrs + r"\g<0>", tag, count=1)


def rewrite_md_image(match: re.Match[str], dims: dict[str, dict[str, int]]) -> str:
    alt, src = match.group(1), match.group(2)
    if is_remote(src):
        return match.group(0)
    key = normalize_asset_key(src)
    if not key or key not in dims:
        return match.group(0)
    w = dims[key]["width"]
    h = dims[key]["height"]
    # Prefer the original src form (usually absolute /assets/...)
    out_src = src.strip().split("?", 1)[0].split("#", 1)[0]
    return (
        f'<img src="{html_escape_attr(out_src)}" alt="{html_escape_attr(alt)}" '
        f'width="{w}" height="{h}" loading="lazy" decoding="async">'
    )


def process_blog_file(path: Path, dims: dict[str, dict[str, int]]) -> bool:
    original = path.read_text(encoding="utf-8")
    text = MD_IMG_RE.sub(lambda m: rewrite_md_image(m, dims), original)
    text = HTML_IMG_RE.sub(lambda m: stamp_html_img(m.group(0), dims), text)
    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main() -> int:
    if not ASSETS.is_dir():
        print(f"assets directory missing: {ASSETS}", file=sys.stderr)
        return 1
    dims = collect_dims()
    write_yaml(dims)
    print(f"Wrote {len(dims)} entries → {DATA_OUT.relative_to(ROOT)}")

    changed = 0
    for path in sorted(BLOG.iterdir()):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".markdown"}:
            continue
        if process_blog_file(path, dims):
            changed += 1
            print(f"  stamped {path.relative_to(ROOT)}")
    print(f"Updated {changed} blog file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
