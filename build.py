"""Build the FLASHIFT / Ero SSF set from editable layouts and original images.
Design by ero fride. Python 3.9+ standard library only.
"""
from pathlib import Path
from configparser import ConfigParser
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
HERE = Path(__file__).resolve().parent

def build(layout, output):
    text = layout.read_text(encoding="utf-8-sig")
    ini = ConfigParser(interpolation=None, strict=True)
    ini.read_string(text)
    if not {"General", "Display", "StatusBar", "Scheme_H1", "Scheme_V1"} <= set(ini.sections()):
        raise ValueError("Incomplete layout")
    refs = set(re.findall(r"[\w.-]+\.(?:png|bmp)", text, re.I))
    images = layout.with_suffix(".art.zip")
    with ZipFile(images) as z:
        if len(z.namelist()) != len(refs) or set(z.namelist()) != refs:
            raise ValueError("Unexpected or missing artwork in " + images.name)
        data = {}
        for key in sorted(refs):
            payload = z.read(key)
            if not payload.startswith((b"\x89PNG\r\n\x1a\n", b"BM")):
                raise ValueError("Invalid image " + key)
            data[key] = payload
    target = output / (layout.stem + ".ssf")
    with ZipFile(target, "w", ZIP_DEFLATED) as z:
        contents = {"skin.ini": b"\xff\xfe"+text.replace("\n","\r\n").encode("utf-16-le"), **data}
        for name, value in contents.items():
            item = ZipInfo(name, (2026, 12, 20, 0, 0, 0))
            item.create_system = 0
            item.external_attr = 32
            item.compress_type = ZIP_DEFLATED
            z.writestr(item, value)
    with ZipFile(target) as z:
        if z.testzip() or set(z.namelist()) != set(contents):
            raise ValueError("Archive verification failed")
    print(target.name, len(refs), "images")

if __name__ == "__main__":
    out = HERE / "dist"
    out.mkdir(exist_ok=True)
    layouts = sorted((HERE / "skins").glob("*.ini"))
    if not layouts:
        raise SystemExit("No layouts in skins/")
    for path in layouts:
        build(path, out)
