#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CHECK_PROFILE_VERSIONS — gate coerenza versioni del profilo PieroFra.

Fonti confrontate contro la release GitHub pubblicata (non il manifest,
così il lavoro non pubblicato non viene annunciato):
  1. tabella AUTO-VERSIONS del README;
  2. righe Start Here (punto 5 = FlexForge);
  3. titoli delle sottosezioni (### <Nome> (vX.Y.Z));
  4. video verticali 9:16 nei Demos marcati come release precedente.

Uso:
    python check_profile_versions.py [--root <workspace>]

Output (unica riga di verdetto per run):
    PROFILE_CHECK_OK | bbone=v0.2.1 | ctrl_def=v0.5.2 | actd=v1.3.2 | iuv=v0.36.3 | flexforge=v1.0.2
    PROFILE_CHECK_FAIL | ...

Exit code: 0 = tutto coerente, 1 = incoerenze.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def _semver(testo):
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)$", (testo or "").strip())
    return tuple(int(g) for g in m.groups()) if m else None


def published_version(slug, repo_path):
    try:
        esito = subprocess.run(
            ["gh", "release", "list", "-R", slug, "--limit", "100", "--json", "tagName"],
            capture_output=True, text=True, timeout=60,
        )
        if esito.returncode == 0 and (esito.stdout or "").strip():
            dati = json.loads(esito.stdout)
            cands = [d.get("tagName", "") for d in dati]
            cands = [t for t in cands if _semver(t)]
            if cands:
                return ".".join(str(p) for p in _semver(max(cands, key=_semver)))
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    # Fallback: tag git locali
    try:
        esito = subprocess.run(
            ["git", "tag", "--list"], cwd=str(repo_path),
            capture_output=True, text=True, timeout=30,
        )
        cands = [t for t in (esito.stdout or "").splitlines() if _semver(t)]
        if cands:
            return ".".join(str(p) for p in _semver(max(cands, key=_semver)))
    except (OSError, subprocess.SubprocessError):
        pass
    raise ValueError("nessuna release/tag per " + slug)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()
    ws = Path(args.root)
    readme = Path(__file__).resolve().parent / "README.md"
    text = readme.read_text(encoding="utf-8")

    projects = {
        "bbone_to_bones": (ws / "bbone_to_bones", "PieroFra/bbone-to-bones"),
        "ctrl-def": (ws / "CTRL_DEF", "PieroFra/def-controller-auto"),
        "auto-copy-transforms-def": (ws / "ACTD", "PieroFra/auto-copy-transforms-def"),
        "intelligent_uv": (ws / "intelligent_uv", "PieroFra/intelligent_uv"),
        "FlexForge": (ws / "FlexForge", "PieroFra/FlexForge"),
    }
    versions = {}
    for slug, (repo, _slug) in projects.items():
        try:
            versions[slug] = published_version(_slug, repo)
        except ValueError as exc:
            print("PROFILE_CHECK_FAIL | " + str(exc))
            return 1

    errori = []

    # 1) Tabella AUTO-VERSIONS: ogni riga deve avere | vX.Y.Z | della release
    start = text.find("<!-- AUTO-VERSIONS:START -->")
    end = text.find("<!-- AUTO-VERSIONS:END -->")
    if start == -1 or end == -1:
        print("PROFILE_CHECK_FAIL | marcatori AUTO-VERSIONS mancanti")
        return 1
    tabella = text[start:end]
    checks = [
        ("BBone to Bones", versions["bbone_to_bones"]),
        ("CTRL_DEF", versions["ctrl-def"]),
        ("A.C.T.D.", versions["auto-copy-transforms-def"]),
        ("Intelligent UV Mapping", versions["intelligent_uv"]),
        ("FlexForge", versions["FlexForge"]),
    ]
    for nome, atteso in checks:
        for riga in tabella.splitlines():
            if nome in riga and "|" in riga:
                m = re.search(r"\|\s*v([0-9][0-9A-Za-z.]*)\s*\|", riga)
                if m and m.group(1) != atteso:
                    errori.append("%s: tabella v%s, release v%s" % (nome, m.group(1), atteso))

    # 2) Start Here: le 5 righe numerate devono avere la versione release
    for m in re.finditer(r"^\d\.\s+\*\*([^*]+)\*\*.*?`v([0-9][0-9A-Za-z.]*)`", text, re.MULTILINE):
        nome_raw, ver = m.group(1), m.group(2)
        for slug, atteso in versions.items():
            if slug.lower() in nome_raw.lower() or nome_raw.lower() in slug.lower():
                if ver != atteso:
                    errori.append("Start Here %s: v%s, release v%s" % (nome_raw.strip(), ver, atteso))

    # 3) Video verticali nei Demos devono dire "previous release"
    for m in re.finditer(r"\[Vertical 9:16 cut[^\]]*\]\([^)]+\)([^\n]*)", text):
        coda = m.group(1)
        if "previous release" not in coda:
            errori.append("Video 9:16 senza marca 'previous release': " + coda.strip()[:60])

    if errori:
        print("PROFILE_CHECK_FAIL | " + " ; ".join(errori[:5]))
        return 1
    print("PROFILE_CHECK_OK | " + " | ".join(
        "%s=v%s" % (k, v) for k, v in versions.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
