#!/usr/bin/env python3
# Copyright (c) 2026 Imagery Business Systems, LLC.
"""Put a signed Studio DMG on the page: copies it into downloads/ and writes its button, size and SHA-256 into index.html.
    python3 tools/set_download.py ~/path/Imagery-LogicBank-Studio-0.9.0.dmg --version 0.9.0 --mac "Apple Silicon"
"""
import argparse, hashlib, html, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT = 100 * 1024 * 1024      # GitHub refuses a larger file


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dmg", type=pathlib.Path)
    p.add_argument("--version", required=True)
    p.add_argument("--mac", required=True, choices=["Apple Silicon", "Intel", "Apple Silicon and Intel"], help="the kind of Mac the DMG was built for")
    a = p.parse_args()
    dmg = a.dmg.expanduser().resolve()
    if dmg.suffix != ".dmg" or not dmg.is_file():
        sys.exit(f"not a DMG: {dmg}")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", dmg.name):
        sys.exit("the file's name may hold only letters, digits, dots, dashes and underscores")
    size = dmg.stat().st_size
    if size >= LIMIT:
        sys.exit(f"{size / 1048576:.0f} MB: GitHub takes files under 100 MB. Put it in a GitHub release instead.")
    page = ROOT / "index.html"
    text = page.read_text(encoding="utf-8")
    block = re.compile(r"(<!-- download:start.*?-->\n).*?(\n *<!-- download:end -->)", re.S)
    if len(block.findall(text)) != 1:
        sys.exit("index.html: the download:start and download:end marks were not found once")
    target = ROOT / "downloads" / dmg.name
    if target.resolve() != dmg:
        shutil.copyfile(dmg, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    version = html.escape(a.version)
    new = (f'    <p><a class="btn-main" href="downloads/{dmg.name}">Download Studio {version} (DMG, {max(1, round(size / 1e6))} MB)</a></p>\n'
           f'    <p class="soft">For {a.mac} Macs. SHA-256: <code>{digest}</code></p>')
    page.write_text(block.sub(lambda m: m.group(1) + new + m.group(2), text), encoding="utf-8")
    print(f"index.html now offers downloads/{dmg.name}\nSHA-256 {digest}")


if __name__ == "__main__":
    main()
