#!/usr/bin/env python3
"""Fail if the repository contains Blizzard client files or extracted client data.

Scans every tracked file (git ls-files) by extension, by folder name and by the
file's leading bytes, so a renamed file is caught too. See BLIZZARD_IP_POLICY.md.
Usage: check_no_blizzard_ip.py [repo_dir]

A repository can list files that match a rule but are not Blizzard's (for example an
addon's own textures saved as .blp) in .blizzard-ip-allow, one per line:
    path/to/file.blp    # reason: where it comes from and its license
Every entry needs a reason, and changes to that file need a maintainer's review.
"""
import os
import subprocess
import sys

EXTENSIONS = {
    ".dbc", ".db2", ".adb", ".wdb",                      # client tables and caches
    ".adt", ".wdt", ".wdl", ".wmo", ".m2", ".mdx", ".skin", ".anim",
    ".bone", ".phys", ".skel", ".blp", ".tex",           # world, models, textures
    ".mpq", ".casc", ".idx", ".blte",                    # client archives
    ".map", ".vmtree", ".vmtile", ".vmo", ".mmap", ".mmtile",    # extracted vmaps and mmaps
    ".bik", ".avi",                                      # client video
    ".exe", ".dll", ".pdb",                              # client or launcher binaries
}
# Folders the extractors write. A binary file inside one is extracted client data
# (source code in folders such as src/server/game/Maps/ is fine).
FOLDERS = {"dbc", "maps", "vmaps", "mmaps", "cameras", "gt", "buildings"}
MAGIC = [
    (b"WDBC", "DBC table"), (b"WDB2", "DB2 table"), (b"WDB3", "DB2 table"), (b"WDB4", "DB2 table"),
    (b"WDB5", "DB2 table"), (b"WDB6", "DB2 table"), (b"WDC1", "DB2 table"), (b"WDC2", "DB2 table"),
    (b"WDC3", "DB2 table"), (b"WDC4", "DB2 table"), (b"WDC5", "DB2 table"), (b"CLS1", "DB2 table"),
    (b"MPQ\x1a", "MPQ archive"), (b"BLTE", "CASC data"), (b"BLP1", "BLP texture"), (b"BLP2", "BLP texture"),
    (b"MD20", "M2 model"), (b"MD21", "M2 model"), (b"REVM", "ADT/WDT/WMO chunk file"),
    (b"VMAP", "extracted vmap"), (b"PAMM", "extracted mmap tile"), (b"BIK", "Bink video"),
    (b"MZ", "Windows executable"),
]
ALLOW_FILE = ".blizzard-ip-allow"


def load_allow(root: str):
    allow, errors = set(), []
    path = os.path.join(root, ALLOW_FILE)
    if not os.path.isfile(path):
        return allow, errors
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            entry, _, reason = line.partition("#")
            entry = entry.strip()
            if not reason.strip():
                errors.append(f"{ALLOW_FILE}:{n}: '{entry}' has no reason (add '# where it comes from, license')")
            elif any(c in entry for c in "*?["):
                errors.append(f"{ALLOW_FILE}:{n}: '{entry}' must name one file, not a pattern")
            else:
                allow.add(entry)
    return allow, errors


def main(root: str) -> int:
    allow, errors = load_allow(root)
    if errors:
        print("No Blizzard IP check FAILED: bad allowlist.\n")
        print("\n".join("  " + e for e in errors))
        return 1
    files = subprocess.run(["git", "-C", root, "ls-files", "-z"], check=True,
                           capture_output=True).stdout.decode().split("\0")
    bad = []
    for rel in filter(None, files):
        if rel in allow:
            continue
        low = rel.lower()
        ext = os.path.splitext(low)[1]
        parts = low.split("/")[:-1]
        if ext in EXTENSIONS:
            bad.append((rel, f"client file type {ext}"))
            continue
        path = os.path.join(root, rel)
        if os.path.islink(path) or not os.path.isfile(path):
            continue
        with open(path, "rb") as f:
            head = f.read(8192)
        kind = next((k for m, k in MAGIC if head.startswith(m)), None)
        if kind:
            bad.append((rel, f"bytes look like a {kind}"))
            continue
        hit = next((p for p in parts if p in FOLDERS), None)
        if hit and b"\0" in head:
            bad.append((rel, f"binary file inside an extracted-data folder '{hit}/'"))
    if bad:
        print("No Blizzard IP check FAILED. These files look like Blizzard client files or extracted client data:\n")
        for rel, why in bad:
            print(f"  {rel}: {why}")
            if os.environ.get("GITHUB_ACTIONS"):
                print(f"::error file={rel}::Blizzard IP: {why}. See BLIZZARD_IP_POLICY.md")
        print("\nThis is a hard rule: https://github.com/ForeverCoreProject/.github/blob/main/BLIZZARD_IP_POLICY.md")
        print("Remove the files (and purge them from history if they were ever pushed).")
        return 1
    note = f", {len(allow)} allowlisted in {ALLOW_FILE}" if allow else ""
    print(f"No Blizzard IP check passed ({len([f for f in files if f])} tracked files scanned{note}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
