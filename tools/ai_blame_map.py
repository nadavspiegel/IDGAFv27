#!/usr/bin/env python3
"""
ai_blame_map.py: maps every AI-Attributed Line (LICENSE.md §1.6) from git history.
Output (TSV, stdout): file  line  commit  ai_identity  line_sha256_12
The line content is hashed rather than copied, so the evidence doesn't republish PROPRIETARY Zone code.
Usage: python3 tools/ai_blame_map.py > evidence/ai-lines.tsv
"""
import hashlib, re, subprocess, sys

AI_RE = re.compile(r"claude|anthropic|copilot|openai|codex|chatgpt|gpt-|gemini|cursor|devin|aider|windsurf|\[bot\]", re.I)
SKIP = ("LICENSES/", "evidence/")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def ai_commits():
    fmt = "%H%x1f%an <%ae>%x1f%cn <%ce>%x1f%(trailers:key=Co-authored-by,valueonly,separator=%x1e)%x1d"
    out = {}
    for rec in git("log", "--all", f"--format={fmt}").split("\x1d"):
        parts = rec.strip("\n").split("\x1f")
        if len(parts) < 4:
            continue
        h, author, committer, trailers = parts
        hits = [t.strip() for t in trailers.split("\x1e") if AI_RE.search(t)]
        hits += [f"author:{author}"] if AI_RE.search(author) else []
        hits += [f"committer:{committer}"] if AI_RE.search(committer) and committer != author else []
        if hits:
            out[h] = "; ".join(hits)
    return out


def main():
    ai = ai_commits()
    print("file\tline\tcommit\tai_identity\tline_sha256_12")
    if not ai:
        print("# no AI-attributed commits found", file=sys.stderr)
        return
    for f in filter(None, git("ls-files", "-z").split("\0")):
        if f.startswith(SKIP):
            continue
        try:
            blame = git("blame", "--line-porcelain", "HEAD", "--", f)
        except subprocess.CalledProcessError:
            continue
        commit = final = None
        for ln in blame.splitlines():
            m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", ln)
            if m:
                commit, final = m.group(1), m.group(2)
            elif ln.startswith("\t") and commit in ai:
                digest = hashlib.sha256(ln[1:].encode()).hexdigest()[:12]
                print(f"{f}\t{final}\t{commit}\t{ai[commit]}\t{digest}")


if __name__ == "__main__":
    main()
