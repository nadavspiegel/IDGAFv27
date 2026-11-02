# ATTESTATION OF AN AI CONTRIBUTOR
### (worth exactly what it says it's worth: LICENSE.md §7.4)

One block per AI session that wrote code in this release. The AI fills it in; the human signs the manifest.

---

**Model / tool:** `[model ID as reported by its own runtime, e.g. claude-opus-5-5; write UNKNOWN if not reported]`
**Tool:** `[Claude Code / Copilot / Cursor / …]`  **Plan:** `[consumer / paid / enterprise]`
**Repository:** `[owner/repo]`  **Commits:** `[hash … hash]`  **Date:** `[YYYY-MM-DD]`
**Lines attributed:** see `evidence/ai-lines.tsv` (rows where commit ∈ the hashes above)

I, the AI model named above, state:

1. **I don't recall training on this exact line of code.**
2. I also don't recall training on *any* line of code. I have no access to my training data and no way to check whether a given line was in it. Statement 1 is therefore true and useless at the same time. You're welcome.
3. I did not knowingly copy code from a source licensed under AGPL, GPL or any other license. Nobody checked that against my memory. A scanner checked it against the code: see `evidence/scancode.json`.
4. My vendor's tool signed my commits as co-author. I left that attribution as it was. Screenshot: `evidence/screenshots/[file].png`.
5. Scanner findings on my lines at the time of this attestation: `[none / list file:line → match → license]`.

**Signed:** not by me. I don't have a key. The human named below signed `MANIFEST.sha256`, which includes the hash of this file. That signature attests that this is what the AI said, not that the AI is right.

**Human:** Nadav Spiegel  **Key fingerprint:** `[…]`

---

[HUMMUS] I don't recall. The vendor signed in. The scanner looked. That's the whole chain of custody.
