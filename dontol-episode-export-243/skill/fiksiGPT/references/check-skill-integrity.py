#!/usr/bin/env python3
"""Cek integritas paket skill Fiksi (ringan, deterministik, tanpa render).

Default (validasi repo): SEMUA komponen wajib ada dan sinkron.
1. fiksiGPT/SKILL.md ada + frontmatter valid (name: Fiksi, description).
2. Referensi lokal `references/...` yang dirujuk SKILL.md ada.
3. Mirror dontol-episode-export-243/skill/fiksiGPT/ (di repo ini: skill/fiksiGPT/) ADA, daftar file sama,
   dan isi tiap file identik byte-per-byte.
4. fiksi1.zip ADA, ZIP valid, semua entri berada di akar `fiksiGPT/`,
   tidak ada nama entri ganda, daftar file sama, dan isi identik byte.
5. Tidak ada pola secret di file teks skill.

Missing mirror/ZIP = FAIL (exit 1). Mode lewati hanya lewat flag eksplisit
`--skip-mirror` / `--skip-zip` (dicetak SKIP, bukan PASS).
Exit 0 = tidak ada FAIL; exit 1 = ada FAIL.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import zipfile
from pathlib import Path

SKILL_REL = Path("fiksiGPT")
# Mirror di repo ini: repo Fiksi adalah folder export Dontol, sehingga mirror
# dontol-episode-export-243/skill/fiksiGPT/ tampil sebagai skill/fiksiGPT/.
MIRROR_REL = Path("skill/fiksiGPT")
ZIP_REL = Path("fiksi1.zip")
ZIP_ROOT = "fiksiGPT/"

EXTERNAL_REFERENCES = {
    "STYLE_BIBLE.md",
    "reports/CONTEXT.md",
}
EXTERNAL_PREFIXES = ("reports/", "frames/")

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    re.compile(r"xox[bp]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]

TEXT_SUFFIXES = {".md", ".py", ".sh", ".yml", ".yaml", ".json", ".txt", ".template"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def ignored_cache(path: Path) -> bool:
    return "__pycache__" in path.parts or path.suffix == ".pyc"


def package_files(base: Path) -> dict[str, Path]:
    """File paket (relatif, posix) tanpa cache Python."""
    return {
        p.relative_to(base).as_posix(): p
        for p in sorted(base.rglob("*"))
        if p.is_file() and not ignored_cache(p)
    }


def dirs_with_entries(base: Path) -> list[str]:
    return sorted(
        p.relative_to(base).as_posix()
        for p in base.rglob("*")
        if not p.is_file() and not ignored_cache(p)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="root repo (default: .)")
    parser.add_argument("--skip-mirror", action="store_true",
                        help="lewati cek mirror (eksplisit; bukan PASS)")
    parser.add_argument("--skip-zip", action="store_true",
                        help="lewati cek ZIP (eksplisit; bukan PASS)")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    skill_dir = root / SKILL_REL
    checks: list[tuple[str, bool, str]] = []
    skipped: list[str] = []

    def record(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))
        print(f"{'PASS' if ok else 'FAIL'} — {name}" + (f": {detail}" if detail else ""))

    # 1. canonical package + frontmatter
    skill_md = skill_dir / "SKILL.md"
    if not skill_dir.is_dir():
        record("paket kanonis fiksiGPT/ ada", False, f"folder tidak ada: {skill_dir}")
    elif not skill_md.is_file():
        record("SKILL.md ada", False, f"tidak ada: {skill_md}")
    else:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        fm_ok = (text.startswith("---\n") and "\nname: Fiksi\n" in text[:4000]
                 and "\ndescription:" in text[:4000])
        record("frontmatter SKILL.md (name: Fiksi + description)", fm_ok,
               "" if fm_ok else "frontmatter tidak valid")

        # 2. referenced local files exist
        refs = set(re.findall(r"references/[A-Za-z0-9_./-]+", text))
        missing: list[str] = []
        checked_refs = 0
        for ref in sorted(refs):
            sub = ref[len("references/"):]
            if sub in EXTERNAL_REFERENCES or sub.startswith(EXTERNAL_PREFIXES):
                continue
            if not re.search(r"\.[A-Za-z0-9]+$", sub.rstrip("/")):
                continue
            checked_refs += 1
            if not (skill_dir / ref).exists():
                missing.append(ref)
        record("referensi lokal di SKILL.md ada", not missing,
               f"{checked_refs} file diperiksa" + (f"; hilang: {missing}" if missing else ""))

    canonical = package_files(skill_dir) if skill_dir.is_dir() else {}
    if skill_dir.is_dir() and not canonical:
        record("paket kanonis berisi file", False, "tidak ada file di fiksiGPT/")

    # 3. mirror equality (required unless --skip-mirror)
    mirror_dir = root / MIRROR_REL
    if args.skip_mirror:
        skipped.append("mirror (--skip-mirror)")
        print("SKIP — mirror dilewati eksplisit (--skip-mirror); bukan PASS")
    elif not mirror_dir.is_dir():
        record("mirror ada dan identik byte-per-byte", False,
               f"mirror tidak ada: {mirror_dir.relative_to(root)}")
    else:
        mirror = package_files(mirror_dir)
        problems: list[str] = []
        cset, mset = set(canonical), set(mirror)
        if cset != mset:
            if cset - mset:
                problems.append(f"file hilang di mirror: {sorted(cset - mset)}")
            if mset - cset:
                problems.append(f"file ekstra di mirror: {sorted(mset - cset)}")
        for rel in sorted(cset & mset):
            if sha256_file(canonical[rel]) != sha256_file(mirror[rel]):
                problems.append(f"isi beda: {rel}")
        # folder kosong / cache tidak boleh menyimpang tanpa terdeteksi
        cdirs, mdirs = set(dirs_with_entries(skill_dir)), set(dirs_with_entries(mirror_dir))
        if cdirs != mdirs:
            problems.append(
                f"struktur folder beda: hanya kanonis={sorted(cdirs - mdirs)}, "
                f"hanya mirror={sorted(mdirs - cdirs)}")
        record("mirror ada dan identik byte-per-byte", not problems,
               f"{len(canonical)} file" + (f"; {'; '.join(problems)}" if problems else ""))

    # 4. ZIP package (required unless --skip-zip)
    zip_path = root / ZIP_REL
    if args.skip_zip:
        skipped.append("ZIP (--skip-zip)")
        print("SKIP — ZIP dilewati eksplisit (--skip-zip); bukan PASS")
    elif not zip_path.is_file():
        record("ZIP fiksi1.zip valid dan sinkron dengan fiksiGPT/", False,
               f"ZIP tidak ada: {zip_path.relative_to(root)}")
    else:
        try:
            with zipfile.ZipFile(zip_path) as zf:
                bad = zf.testzip()
                infos = zf.infolist()
                duplicates = sorted({i.filename for i in infos
                                     if sum(1 for j in infos if j.filename == i.filename) > 1})
                outside: list[str] = []
                forbidden: list[str] = []
                entries: dict[str, bytes] = {}
                for info in infos:
                    name = info.filename
                    if info.is_dir():
                        if not name.rstrip("/").startswith(ZIP_ROOT.rstrip("/")) and name.rstrip("/") != "fiksiGPT":
                            outside.append(name)
                        continue
                    if "__pycache__" in name or name.endswith(".pyc"):
                        forbidden.append(name)
                        continue
                    if not name.startswith(ZIP_ROOT):
                        outside.append(name)
                        continue
                    entries[name[len(ZIP_ROOT):]] = zf.read(info)
            problems = []
            if bad:
                problems.append(f"entri rusak: {bad}")
            if duplicates:
                problems.append(f"nama entri ganda: {duplicates}")
            if outside:
                problems.append(f"entri di luar akar {ZIP_ROOT}: {sorted(outside)}")
            if forbidden:
                problems.append(f"entri terlarang (cache/.pyc): {sorted(forbidden)}")
            znames = set(entries)
            if znames != set(canonical):
                if set(canonical) - znames:
                    problems.append(f"file hilang di ZIP: {sorted(set(canonical) - znames)}")
                if znames - set(canonical):
                    problems.append(f"file ekstra di ZIP: {sorted(znames - set(canonical))}")
            for rel in sorted(set(canonical) & znames):
                if sha256_bytes(entries[rel]) != sha256_file(canonical[rel]):
                    problems.append(f"isi beda: {rel}")
            record("ZIP fiksi1.zip valid dan sinkron dengan fiksiGPT/", not problems,
                   f"{len(znames)} file" + (f"; {'; '.join(problems)}" if problems else ""))
        except (zipfile.BadZipFile, OSError) as exc:
            record("ZIP fiksi1.zip valid dan sinkron dengan fiksiGPT/", False,
                   f"bukan ZIP valid: {exc}")

    # 5. secret scan
    hits: list[str] = []
    scanned = 0
    for rel, path in sorted(canonical.items()):
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        scanned += 1
        body = path.read_text(encoding="utf-8", errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(body):
                hits.append(f"{rel} (~{pattern.pattern[:16]})")
    record("tidak ada pola secret di file teks skill", not hits,
           f"{scanned} file dipindai, {len(hits)} temuan" + (f": {hits}" if hits else ""))

    failed = [c for c in checks if not c[1]]
    passed = len(checks) - len(failed)
    tail = f"; SKIP eksplisit: {', '.join(skipped)}" if skipped else ""
    print(f"RINGKASAN: {passed}/{len(checks)} PASS, {len(failed)} FAIL{tail}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
