#!/usr/bin/env bash
# build_evidence.sh: builds the Evidence Bundle (LICENSE.md §9). An AI can run steps 1-5.
# Step 6 (signing) is human-only: the AI has no key, and must not use yours.
#
# Usage:  REPO=owner/repo tools/build_evidence.sh            # build, stop before signing
#         SIGN=gpg  tools/build_evidence.sh                  # human: build + sign with GPG
#         SIGN=ssh SSH_KEY=~/.ssh/id_ed25519 tools/build_evidence.sh
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
mkdir -p evidence/screenshots

echo "1/6 idgaf-lint (private code, line limits, zone labels)"
python3 tools/idgaf_lint.py --all

echo "2/6 REUSE compliance + SPDX zone map"
reuse lint
reuse spdx -o evidence/reuse.spdx

echo "3/6 License/copyright scan (ScanCode)"
scancode -clpi -n 4 --ignore "evidence/*" --ignore ".git/*" \
  --json-pp evidence/scancode.json --spdx-tv evidence/sbom.spdx .

echo "4/6 AI-Attributed Line map"
python3 tools/ai_blame_map.py > evidence/ai-lines.tsv
echo "    $(($(wc -l < evidence/ai-lines.tsv) - 1)) AI-attributed lines"

echo "5/6 Commit screenshots"
if [[ -n "${REPO:-}" ]]; then python3 tools/screenshot_commit.py "$REPO"
else echo "    skipped (set REPO=owner/repo)"; fi

echo "6/6 Manifest + signature"
{ sha256sum LICENSE.md REUSE.toml PROVENANCE.md robots.txt .idgaf-lint.toml LICENSES/*
  find evidence -type f ! -name 'MANIFEST.sha256*' -print0 | sort -z | xargs -0 sha256sum
  echo "# commit $(git rev-parse HEAD)  built $(date -u +%FT%TZ)"
} > evidence/MANIFEST.sha256

case "${SIGN:-}" in
  gpg) gpg --armor --detach-sign -o evidence/MANIFEST.sha256.sig evidence/MANIFEST.sha256 ;;
  ssh) ssh-keygen -Y sign -f "${SSH_KEY:?set SSH_KEY}" -n file evidence/MANIFEST.sha256 ;;
  *)   echo
       echo "    NOT SIGNED. Human step:"
       echo "      SIGN=gpg tools/build_evidence.sh   (or SIGN=ssh SSH_KEY=...)"
       echo "      git add evidence && git commit -m 'evidence: <version>'"
       echo "      git tag -s <version> -m 'IDGAFv27 evidence bundle'"
       exit 0 ;;
esac
echo "Signed. Now: git add evidence && git commit && git tag -s <version>"
echo "[HUMMUS] With hashes."
