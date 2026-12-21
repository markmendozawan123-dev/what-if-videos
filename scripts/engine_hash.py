#!/usr/bin/env python3
"""Record/verify engine file hashes for a render (engine-freeze rule, SKILL.md 2026-12-21).

Usage:
  python3 scripts/engine_hash.py <object>           # write shorts/<object>/out/engine-hashes.json
  python3 scripts/engine_hash.py <object> --check   # exit 1 if any recorded hash changed

Each render chunk reloads engine/*.js from disk, so an edit mid-render changes later
chunks. Hash before rendering; check before resuming/posting.
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def hashes(obj):
    files = sorted((ROOT / "engine").glob("*.js")) + sorted((ROOT / "engine").glob("*.html"))
    extra = [ROOT / "shorts" / obj / "look.js", ROOT / "shorts" / obj / "timing.js"]
    out = {}
    for f in files + [e for e in extra if e.exists()]:
        out[str(f.relative_to(ROOT))] = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
    return out

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    obj = sys.argv[1]
    manifest = ROOT / "shorts" / obj / "out" / "engine-hashes.json"
    current = hashes(obj)
    if "--check" in sys.argv[2:]:
        if not manifest.exists():
            print(f"NO MANIFEST {manifest}"); return 1
        recorded = json.loads(manifest.read_text())
        changed = [k for k in sorted(set(recorded) | set(current)) if recorded.get(k) != current.get(k)]
        if changed:
            print("ENGINE CHANGED since render start:"); [print(" ", c) for c in changed]; return 1
        print(f"OK engine unchanged ({len(current)} files)"); return 0
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(current, indent=1, sort_keys=True) + "\n")
    print(f"wrote {manifest} ({len(current)} files)"); return 0

if __name__ == "__main__":
    sys.exit(main())
