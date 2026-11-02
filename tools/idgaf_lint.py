#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Nadav Spiegel
# SPDX-License-Identifier: MIT
"""
idgaf_lint.py: stops private code from being pushed by accident, whether a human or an AI is pushing.

It checks:
  P1  Private paths: files matching [private].paths must never be committed.
  P2  Private markers: content containing any [private].markers string must never be committed.
  L1  Line limits: files matching a [[line_limits]] path may not exceed max_lines.
      (This is your "nothing past line 300" rule. Set any boundary you like per path.)
  Z1  Zone label: every checked file must resolve to an allowed Zone, through an SPDX header
      or a REUSE.toml annotation. Unlabeled files fail, because unlabeled means the PROPRIETARY Zone
      by default, and you should mean that on purpose.
  Z2  Snippet balance: every SPDX-SnippetBegin has a matching SPDX-SnippetEnd.

Usage:
  python3 tools/idgaf_lint.py --staged     # pre-commit hook: checks what is about to be committed
  python3 tools/idgaf_lint.py --all        # CI: checks every tracked file
  python3 tools/idgaf_lint.py --range origin/main..HEAD   # pre-push / PR: files changed in range

Exit code 0 = clean, 1 = violations, 2 = config error. Standard library only (Python 3.11+).
"""
import argparse, fnmatch, re, subprocess, sys, tomllib
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"],
                           capture_output=True, text=True, check=True).stdout.strip())
# REUSE-IgnoreStart
SPDX_RE = re.compile(r"SPDX-License-Identifier:\s*([^\s*/#\-][^\r\n*]*?)\s*(?:\*/|-->)?\s*$", re.M)
# REUSE-IgnoreEnd
SKIP_ZONE_CHECK = ["LICENSES/*", "LICENSE*", "REUSE.toml", ".idgaf-lint.toml", "evidence/*",
                   "*.png", "*.jpg", "*.jpeg", "*.gif", "*.ico", "*.pdf"]
SELF = [".idgaf-lint.toml", "tools/idgaf_lint.py"]   # they name the markers on purpose


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def match(path, patterns):
    return any(fnmatch.fnmatch(path, p) for p in patterns)


def load_config():
    cfg_path = ROOT / ".idgaf-lint.toml"
    if not cfg_path.exists():
        print("idgaf-lint: .idgaf-lint.toml not found at repo root", file=sys.stderr)
        sys.exit(2)
    return tomllib.loads(cfg_path.read_text())


def load_reuse_annotations():
    p = ROOT / "REUSE.toml"
    if not p.exists():
        return []
    out = []
    for ann in tomllib.loads(p.read_text()).get("annotations", []):
        paths = ann.get("path", [])
        out.append(([paths] if isinstance(paths, str) else paths,
                    ann.get("SPDX-License-Identifier", "")))
    return out


def files_and_reader(mode, rng):
    if mode == "staged":
        names = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").decode().split("\0")
        reader = lambda f: git("show", f":{f}")          # the staged blob, not the working copy
    elif mode == "range":
        names = git("diff", "--name-only", "--diff-filter=ACMR", "-z", rng).decode().split("\0")
        end = rng.split("..")[-1] or "HEAD"
        reader = lambda f: git("show", f"{end}:{f}")
    else:
        names = git("ls-files", "-z").decode().split("\0")
        reader = lambda f: (ROOT / f).read_bytes()
    return [n for n in names if n], reader


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--staged", action="store_true")
    g.add_argument("--all", action="store_true")
    g.add_argument("--range")
    a = ap.parse_args()
    mode = "staged" if a.staged else "range" if a.range else "all"

    cfg = load_config()
    priv = cfg.get("private", {})
    priv_paths, markers = priv.get("paths", []), priv.get("markers", [])
    limits = cfg.get("line_limits", [])
    zones = cfg.get("zones", {})
    allowed = set(zones.get("allowed", []))
    require_label = zones.get("require_label", True)
    reuse = load_reuse_annotations()

    files, read = files_and_reader(mode, a.range)
    v = []

    for f in files:
        if match(f, priv_paths):
            v.append(f"P1 {f}: path is PRIVATE and must never be committed")
            continue
        try:
            raw = read(f)
        except subprocess.CalledProcessError:
            continue
        if b"\0" in raw[:8000] or f in SELF:         # binary / self: path rules only
            continue
        text = raw.decode("utf-8", errors="replace")
        lines = text.splitlines()

        for i, line in enumerate(lines, 1):
            for m in markers:
                if m in line:
                    v.append(f"P2 {f}:{i}: private marker '{m}' found")

        for lim in limits:
            if match(f, [lim["path"]]) and len(lines) > lim["max_lines"]:
                v.append(f"L1 {f}: {len(lines)} lines > max {lim['max_lines']} "
                         f"({lim.get('reason', 'line limit')}); lines {lim['max_lines']+1}+ must move out")

        if text.count("SPDX-SnippetBegin") != text.count("SPDX-SnippetEnd"):
            v.append(f"Z2 {f}: unbalanced SPDX-SnippetBegin/End")

        if require_label and not match(f, SKIP_ZONE_CHECK):
            ids = {m.strip() for m in SPDX_RE.findall(text)}
            if not ids:
                ids = {lic for pats, lic in reuse if match(f, pats)}
            if not ids:
                v.append(f"Z1 {f}: no zone label (SPDX header or REUSE.toml) — would default to the PROPRIETARY Zone")
            for lic in ids:
                parts = set(re.split(r"\s+(?:AND|OR|WITH)\s+|[()]", lic)) - {""}
                bad = {p for p in parts if p not in allowed and not p.startswith("LicenseRef-Upstream")}
                # third-party upstream licenses are allowed if listed in [zones].third_party
                bad -= set(zones.get("third_party", []))
                if bad:
                    v.append(f"Z1 {f}: license {sorted(bad)} not in allowed zones")

    if v:
        print("idgaf-lint: BLOCKED. Fix these before pushing:\n")
        print("\n".join("  " + x for x in v))
        print("\nAI agents: do not bypass this (no --no-verify). Report the violations to the human.")
        print("[HUMMUS] It is yours. Keep it that way.")
        sys.exit(1)
    print(f"idgaf-lint: clean ({len(files)} files checked, mode={mode})")


if __name__ == "__main__":
    main()
