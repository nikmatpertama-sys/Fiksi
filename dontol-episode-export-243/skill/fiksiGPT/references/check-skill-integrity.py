#!/usr/bin/env python3
"""Cek integritas paket skill Fiksi (ringan, deterministik, tanpa render).

Memeriksa:
1. frontmatter SKILL.md (name: Fiksi, description ada)
2. semua file lokal di references/ yang dirujuk SKILL.md benar-benar ada
3. mirror dontol-episode-export-243/skill/fiksiGPT/ identik byte-per-byte
4. paket fiksi1.zip (bila ada) memuat file yang sama persis dengan fiksiGPT/
5. pola secret sederhana di file teks skill

Exit 0 = semua PASS; exit 1 = ada FAIL.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path

SKILL_REL = Path("fiksiGPT")
MIRROR_REL = Path("dontol-episode-export-243/skill/fiksiGPT")
ZIP_REL = Path("fiksi1.zip")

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


def is_package_file(path: Path) -> bool:
    return path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="root repo (default: .)")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    skill_dir = root / SKILL_REL
    checks: list[tuple[str, bool, str]] = []

    def record(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))
        print(f"{'PASS' if ok else 'FAIL'} — {name}" + (f": {detail}" if detail else ""))

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        record("SKILL.md ada", False, str(skill_md))
        return 1

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm_ok = text.startswith("---\n") and "\nname: Fiksi\n" in text[:4000] and "\ndescription:" in text[:4000]
    record("frontmatter SKILL.md (name: Fiksi + description)", fm_ok)

    # 2. referenced local files exist
    refs = set(re.findall(r"references/[A-Za-z0-9_./-]+", text))
    missing: list[str] = []
    checked_refs = 0
    for ref in sorted(refs):
        sub = ref[len("references/"):].rstrip("/")
        if ref.endswith("/"):
            sub += "/"
        if sub in EXTERNAL_REFERENCES or sub.startswith(EXTERNAL_PREFIXES):
            continue
        if not re.search(r"\.[A-Za-z0-9]+$", sub.rstrip("/")):
            continue
        checked_refs += 1
        target = skill_dir / ref.rstrip("/")
        if not target.exists():
            missing.append(ref)
    record("referensi lokal di SKILL.md ada", not missing,
           f"{checked_refs} file diperiksa" + (f"; hilang: {missing}" if missing else ""))

    # 3. mirror equality
    mirror_dir = root / MIRROR_REL
    if mirror_dir.exists():
        canonical = sorted(p.relative_to(skill_dir).as_posix()
                           for p in skill_dir.rglob("*") if is_package_file(p))
        mirror_files = sorted(p.relative_to(mirror_dir).as_posix()
                              for p in mirror_dir.rglob("*") if is_package_file(p))
        problems: list[str] = []
        if canonical != mirror_files:
            problems.append(
                f"daftar file beda: hanya kanonis={sorted(set(canonical)-set(mirror_files))}, "
                f"hanya mirror={sorted(set(mirror_files)-set(canonical))}")
        for rel in sorted(set(canonical) & set(mirror_files)):
            if sha256_file(skill_dir / rel) != sha256_file(mirror_dir / rel):
                problems.append(f"isi beda: {rel}")
        record("mirror identik byte-per-byte", not problems,
               f"{len(canonical)} file" + (f"; {problems}" if problems else ""))
    else:
        record("mirror identik byte-per-byte", True, "mirror tidak ada di root ini; dilewati")

    # 4. zip package
    zip_path = root / ZIP_REL
    if zip_path.exists():
        canonical = {p.relative_to(skill_dir).as_posix(): p
                     for p in skill_dir.rglob("*") if is_package_file(p)}
        try:
            with zipfile.ZipFile(zip_path) as zf:
                bad = zf.testzip()
                entries: dict[str, bytes] = {}
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    name = info.filename
                    if "__pycache__" in name or name.endswith(".pyc"):
                        continue
                    if not name.startswith("fiksiGPT/"):
                        entries[f"__luar__:{name}"] = b""
                        continue
                    entries[name[len("fiksiGPT/"):]] = zf.read(info)
            problems = []
            if bad:
                problems.append(f"entri rusak: {bad}")
            outside = [k for k in entries if k.startswith("__luar__:")]
            if outside:
                problems.append(f"entri di luar fiksiGPT/: {outside}")
            znames = set(entries)
            if znames != set(canonical):
                problems.append(
                    f"daftar file beda: kurang={sorted(set(canonical)-znames)}, "
                    f"lebih={sorted(znames-set(canonical))}")
            for rel in sorted(set(canonical) & znames):
                if sha256_bytes(entries[rel]) != sha256_file(canonical[rel]):
                    problems.append(f"isi beda: {rel}")
            record("ZIP fiksi1.zip sinkron dengan fiksiGPT/", not problems,
                   f"{len(znames)} file" + (f"; {problems}" if problems else ""))
        except zipfile.BadZipFile as exc:
            record("ZIP fiksi1.zip sinkron dengan fiksiGPT/", False, f"bukan ZIP valid: {exc}")
    else:
        record("ZIP fiksi1.zip sinkron dengan fiksiGPT/", True, "ZIP tidak ada; dilewati")

    # 5. secret scan
    hits: list[str] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        body = path.read_text(encoding="utf-8", errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(body):
                hits.append(f"{path.relative_to(skill_dir)} (~{pattern.pattern[:16]})")
    record("tidak ada pola secret di file teks skill", not hits,
           f"{len(hits)} temuan" + (f": {hits}" if hits else ""))

    failed = [c for c in checks if not c[1]]
    print(f"RINGKASAN: {len(checks) - len(failed)}/{len(checks)} PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
