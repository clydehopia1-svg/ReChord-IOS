#!/usr/bin/env python3
"""Apply ReChord bundle identity to the checked-out iOS submodule for CI builds.

This edits only the CI workspace's submodule checkout; it does not modify or fork
the upstream iOS project or commit generated signing/configuration changes.
"""
from pathlib import Path

root = Path(__file__).resolve().parent / "BitChord-iOS"
if not (root / "BitChord.xcworkspace").exists():
    raise SystemExit("iOS submodule is missing. Clone ReChord with --recurse-submodules.")

replacements = [
    ("group.com.music.bitchord", "group.com.music.rechord"),
    ("com.music.bitchord.uitests", "com.music.rechord.uitests"),
    ("com.music.bitchord.widget", "com.music.rechord.widget"),
    ("com.music.bitchord.share", "com.music.rechord.share"),
    ("com.music.bitchord.tests", "com.music.rechord.tests"),
    ("com.music.bitchord", "com.music.rechord"),
]
targets = [root / "App", root / "scripts" / "verify-ipa.sh"]
for target in targets:
    files = [target] if target.is_file() else [p for p in target.rglob("*") if p.is_file()]
    for path in files:
        try:
            original = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        updated = original
        for old, new in replacements:
            updated = updated.replace(old, new)
        if path.name == "project.pbxproj":
            updated = updated.replace(
                "INFOPLIST_KEY_CFBundleDisplayName = BitChord;",
                "INFOPLIST_KEY_CFBundleDisplayName = ReChord;",
            )
        if updated != original:
            path.write_text(updated, encoding="utf-8")
print("Applied ReChord bundle IDs, App Group, and display name to CI workspace.")
