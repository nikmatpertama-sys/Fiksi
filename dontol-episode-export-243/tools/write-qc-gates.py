#!/usr/bin/env python3
"""Tulis manifest QC Gate 5/6/7/8 + hash input final (episode/qc/qc-gates.json).

Manifest dibaca penjaga fail-closed di merge-final.sh mode final. Hash dihitung
dari file nyata: subtitle ASS, kemasan .b64 di episodes/<ep>/assets/, dan hasil
decode in-memory (sama dengan decode-assets.sh) untuk decoded_sha256.
Verifier gate harus nama berbeda dari implementer (aturan verifier terpisah).
Usage:
  python3 tools/write-qc-gates.py --episode dontol2 \
    --gate5 PASS --gate5-evidence "episode/qc/..." \
    --gate6 UNVERIFIED --gate6-evidence "..." \
    --gate7 PASS --gate7-evidence "..." \
    --implementer freebuff2 --verifier freebuff-qc \
    --out episode/qc/qc-gates.json
"""
import argparse, base64, hashlib, json, pathlib

def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def sha_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", default="dontol2")
    ap.add_argument("--remotion", default="remotion-project")
    ap.add_argument("--implementer", default="freebuff2-session")
    ap.add_argument("--verifier", default="freebuff-fresh-qc-session")
    ap.add_argument("--gate5", required=True, choices=["PASS", "FAIL", "BLOCKED", "UNVERIFIED"])
    ap.add_argument("--gate5-evidence", default="")
    ap.add_argument("--gate6", required=True, choices=["PASS", "FAIL", "BLOCKED", "UNVERIFIED"])
    ap.add_argument("--gate6-evidence", default="")
    ap.add_argument("--gate7", required=True, choices=["PASS", "FAIL", "BLOCKED", "UNVERIFIED"])
    ap.add_argument("--gate7-evidence", default="")
    ap.add_argument("--gate8", default="BLOCKED", choices=["PASS", "FAIL", "BLOCKED", "UNVERIFIED"])
    ap.add_argument("--gate8-evidence", default="")
    ap.add_argument("--notes", default="")
    ap.add_argument("--out", default="episode/qc/qc-gates.json")
    a = ap.parse_args()
    rm = pathlib.Path(a.remotion)
    ep = a.episode
    subs = rm / "episodes" / ep / "subtitles.ass"
    assets = rm / "episodes" / ep / "assets"
    packed = {"vo": "vo.mp3.b64", "sfx": "sfx.ogg.b64", "ambience": "ambience.ogg.b64", "logo": "logo.png.b64"}
    decoded_name = {"vo": "vo.mp3", "sfx": "sfx.ogg", "ambience": "ambience.ogg", "logo": "logo.png"}
    final_inputs = {
        "subtitles": {"path": f"episodes/{ep}/subtitles.ass", "decoded_name": "subtitles.ass",
                      "decoded_sha256": sha_file(subs)},
    }
    for key, fn in packed.items():
        p = assets / fn
        raw = p.read_bytes()
        dec = base64.b64decode(raw)
        final_inputs[key] = {
            "path": f"episodes/{ep}/assets/{fn}",
            "packed_sha256": sha_bytes(raw),
            "decoded_name": decoded_name[key],
            "decoded_sha256": sha_bytes(dec),
            "decoded_bytes": len(dec),
        }
    gates = {
        "gate5": {"status": a.gate5, "implementer": a.implementer, "verifier": a.verifier, "evidence": a.gate5_evidence},
        "gate6": {"status": a.gate6, "implementer": a.implementer, "verifier": a.verifier, "evidence": a.gate6_evidence},
        "gate7": {"status": a.gate7, "implementer": a.implementer, "verifier": a.verifier, "evidence": a.gate7_evidence},
        "gate8": {"status": a.gate8, "implementer": a.implementer, "verifier": a.verifier, "evidence": a.gate8_evidence},
    }
    man = {
        "schema_version": 1,
        "episode": ep,
        "script_sha256": sha_file(pathlib.Path("script/SCRIPT.md")) if pathlib.Path("script/SCRIPT.md").exists() else None,
        "gates": gates,
        "final_inputs": final_inputs,
        "notes": a.notes,
        "final_merge_guard": "merge-final.sh mode final menolak merge bila Gate 5/6/7 bukan PASS, verifier == implementer, manifest hilang, atau SHA256 input tidak cocok",
    }
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", out)

if __name__ == "__main__":
    main()
