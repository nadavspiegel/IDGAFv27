# LICENSE-BUILDER: How an AI fills in IDGAFv27

**Audience:** any AI coding agent (Claude, Copilot, Cursor, Codex, Gemini, …) asked to apply or update the IDGAFv27 license in this repository.
**Read all of it before touching a file.**

---

## RULE 0: Capability is not authority

You can edit every file here. That does **not** make you the one who decides.

| You MAY do on your own | Only the HUMAN decides |
|---|---|
| Run scanners, linters, `git blame` | Which Zone (PROPRIETARY / VIEW-ONLY / AGPL / MIT) a file or snippet belongs in |
| Propose a Zone map | What counts as Private Code |
| Write SPDX headers **after** the human approves the map | Line limits in `.idgaf-lint.toml` |
| Fill `PROVENANCE.md` from facts you can verify | Anything in `LICENSE.md` itself |
| Fill your own block in `ATTESTATION.md` | Signing (you have no key; never use theirs) |
| Report linter failures | Bypassing the linter (`--no-verify`): **never** |

If something is unclear, **stop and ask**. Don't guess a Zone. Don't guess an Upstream. Write `UNKNOWN` and flag it.

---

## STEP 1: Install the guardrails first

```bash
chmod +x hooks/* tools/*
git config core.hooksPath hooks          # pre-commit + pre-push run idgaf-lint
echo "private/" >> .gitignore            # match [private].paths in .idgaf-lint.toml
pip install reuse scancode-toolkit       # scancode is large; a CI-only install is fine
```
From here on, every commit you make runs through `tools/idgaf_lint.py`. If it blocks you, **report the violation list to the human**. Don't "fix" it by editing `.idgaf-lint.toml`.

## STEP 2: Inventory (read-only)

```bash
git ls-files | wc -l
reuse lint                               # which files have no license label yet
scancode -clpi -n 4 --json-pp /tmp/scan.json .   # what licenses/copyrights are already in the code
```
Report three lists to the human:
1. **Third-party code** found by ScanCode, with its detected license and copyright holder.
2. **Copyleft hits** (AGPL / GPL / LGPL / SSPL) anywhere. ⚠️ Copyleft found inside a proposed PROPRIETARY, VIEW-ONLY or MIT Zone path is a **conflict**. Stop and flag it.
3. **Unlabeled files.**

## STEP 3: Propose the Zone map, then wait

Write the proposal as a table and **wait for the human's approval**:

| Path / snippet | Proposed Zone | Why |
|---|---|---|
| `core/**` | PROPRIETARY | proprietary integration layer: don't touch |
| `showcase/**` | VIEW-ONLY | people may run it to verify, not ship it |
| `server/**` | AGPL | |
| `lib/**` | MIT | |

## STEP 4: Apply the approved map (most specific wins)

1. **Directory default** → `REUSE.toml` `[[annotations]]` (LICENSE.md §2.1(c)).
2. **Whole file** → header on line 1 (§2.1(b)):
   ```python
   # SPDX-FileCopyrightText: 2026 Nadav Spiegel
   # SPDX-License-Identifier: AGPL-3.0-only
   ```
3. **Part of a file** → snippet tags (§2.1(a)). This replaces the old "lines 301–957" approach; the tags move with the code:
   ```python
   # SPDX-SnippetBegin
   # SPDX-SnippetCopyrightText: 2026 Nadav Spiegel
   # SPDX-License-Identifier: MIT
   def public_helper(): ...
   # SPDX-SnippetEnd
   ```
4. **Third-party code** keeps its **Upstream** license and copyright, never the Author's. Add a row to `PROVENANCE.md` with the Upstream URL + commit hash. If you can't verify where it came from, write `UNKNOWN` and flag it.
5. Never put `LicenseRef-IDGAF-Proprietary` or `LicenseRef-IDGAF-ViewOnly` on Third-Party Code.

Verify: `reuse lint` and `python3 tools/idgaf_lint.py --all` must both pass.

## STEP 5: AI attribution evidence

```bash
python3 tools/ai_blame_map.py > evidence/ai-lines.tsv
REPO=owner/repo python3 tools/screenshot_commit.py owner/repo   # GitHub commit pages showing the AI co-author
```
- **Don't** remove, rewrite or squash away `Co-Authored-By:` trailers, yours or any other AI's. They are the evidence (LICENSE.md §7.2).
- If the repo is private, ask the human for a logged-in Playwright storage state. Don't ask for their password.

## STEP 6: Your attestation

Add **one block per session** to `evidence/ATTESTATION.md` using the template there. Fill it honestly:
- **Model ID:** exactly as your runtime reports it, or `UNKNOWN`. Don't guess a marketing name.
- **Statement 1** ("I don't recall training on this exact line of code") and **Statement 2** (you can't recall training on anything) **must appear together.** Statement 1 alone would read as a guarantee you can't give. Together they're the honest, cynical truth.
- **Statement 5:** copy any ScanCode hits on your lines verbatim. If there are none, write `none`.
- Don't add claims you can't back up ("this code is original", "clean-room", "no copyright issues").

## STEP 7: Build the bundle, then hand off to the human

```bash
REPO=owner/repo tools/build_evidence.sh      # runs lint, reuse, scancode, blame map, screenshots, manifest
```
The script stops before signing. **Your job ends here.** Tell the human:
> "Evidence bundle built at commit `<hash>`. To sign: `SIGN=gpg tools/build_evidence.sh`, then `git add evidence && git commit && git tag -s <version>`."

## STEP 8: Robots and README

- Copy `robots.txt` to the root of any website or GitHub Pages site that serves this code. robots.txt only works on a domain the human controls; it does nothing inside a GitHub repo page.
- Add to the README:
  > Licensed under IDGAFv27: see `LICENSE.md`. View-only, AGPL and MIT zones are labeled per file. Pretty please don't train on this without $20.

---

## Checklist before you report done

- [ ] Human approved the Zone map (Step 3)
- [ ] `reuse lint` passes
- [ ] `python3 tools/idgaf_lint.py --all` passes
- [ ] No copyleft inside PROPRIETARY, VIEW-ONLY or MIT Zone paths, or it's flagged to the human
- [ ] `PROVENANCE.md` has a row for every third-party component, with `UNKNOWN` where unverified
- [ ] `evidence/ai-lines.tsv` regenerated; no trailers removed
- [ ] Your `ATTESTATION.md` block filled in, Statements 1 and 2 together
- [ ] Bundle built and **not signed by you**

**[HUMMUS]** You don't recall. The vendor signed in. The scanner looked. The human signs. Everybody stays in their lane.
