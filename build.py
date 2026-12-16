"""Build data-only TranslatorLAB language packs. Python 3.10+, no dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def unique(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text("utf-8-sig"), object_pairs_hook=unique)


def slots(text):
    return sorted(re.findall(r"\{[0-9]+(?::[A-Za-z][0-9]*)?\}|[{}]", text))


def checked(path, template, menu=False):
    fields = read(path)
    if not isinstance(fields, dict) or set(fields) != set(template):
        raise ValueError(f"{path.name}: keep the template keys unchanged")
    result = {}
    for key, text in fields.items():
        if text == "":
            continue
        if not isinstance(text, str) or not text.strip() or len(text) > (96 if menu else 4096):
            raise ValueError(f"{path.name}: invalid value for {key}")
        if re.search(r"[\x00-\x09\x0b-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]|https?://|github_pat_|ghp_|@", text):
            raise ValueError(f"{path.name}: unexpected characters for {key}")
        if slots(key) != slots(text) or (menu and re.search(r"[\[\]{}<>%\\\n]", text)):
            raise ValueError(f"{path.name}: unsafe markup or placeholders for {key}")
        result[key] = text
    return result


def main(out=None):
    template = read(ROOT / "interface.json")
    menus = read(ROOT / "menu-keys.json")
    tags = read(ROOT / "languages.json")
    assets = {"menus": {}}
    for tag in tags:
        if not re.fullmatch(r"[a-z]{2,3}|zh-(?:CN|TW)", tag):
            raise ValueError(tag)
        if tag not in ("zh-CN", "zh-TW", "en"):
            fields = checked(ROOT / "locales" / (tag + ".json"), template)
            if "Continue" not in fields:
                raise ValueError(f"{tag}: Continue is required")
            assets[tag] = fields
        if tag != "en":
            values = checked(ROOT / "menus" / (tag + ".json"), menus, True)
            assets["menus"].update({tag + "/" + k: v for k, v in values.items()})
    if out:
        out.mkdir(parents=True, exist_ok=True)
        for tag, values in assets.items():
            data = json.dumps({"Language": tag, "Text": values}, ensure_ascii=False, separators=(",", ":"))
            (out / (tag + ".json")).write_bytes(data.encode())
    print(f"{len(assets)-1} interface packs, {len(assets['menus'])} menu translations")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
