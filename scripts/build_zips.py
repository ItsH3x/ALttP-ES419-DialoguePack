#!/usr/bin/env python3
"""Packages every <locale>/ directory in this repo into a ready-to-drop .zip for Multi-Language Localization."""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    for manifest_path in sorted(ROOT.glob("*/manifest.json")):
        locale_dir = manifest_path.parent
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        code = manifest["code"]
        version = manifest.get("version", "1.0.0")
        out_zip = ROOT / f"ALttP-{code}-DialoguePack-{version}.zip"
        with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for f in sorted(locale_dir.glob("*.json")):
                zf.write(f, f"{code}/{f.name}")
        print(f"Built {out_zip.name} ({out_zip.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
