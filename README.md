# IDGAFv27: the I Don't Give A Fuck License, v2027 (Micro-Managed Edition)

**A license for people who don't give a fuck, written by someone who gives exactly enough of one to label every line.**

> Software logic belongs to the world. Private architecture belongs to the author.
> Everything in between is labeled, to the letter, because some of you can't read.

---

## The candid premise

Three things are true in 2026, and most licenses pretend none of them are.

### 1. Half your code was co-written by a machine, and the machine signed in

Your AI coding tool puts its name in your git history: `Co-Authored-By: Claude`, `copilot-swe-agent[bot]`, and so on. The vendor set it up that way, by default. Nobody, including the vendor, can tell you which training data a given line came from. When the model says *"I don't recall training on this exact line of code,"* that's true. It also can't recall training on any line of code. Both statements are true and useless.

**IDGAFv27 doesn't pretend otherwise.** It doesn't claim your AI code is clean-room, and it doesn't claim liability magically moves to the AI vendor. A license can't do that, because the vendor never agreed to it. What it does is keep the receipts: which lines the AI wrote, which vendor signed the commit, what a real scanner found, and a signature from the human tying it all together. If someone shows up claiming you copied them, you have evidence instead of vibes.

### 2. AGPL wrappers are a thing

Some projects take mostly MIT and Apache code, add a thin layer of glue, slap AGPL-3.0 on the whole thing, and then threaten anyone whose code looks similar. But:

- AGPL only covers what they actually wrote. The MIT code underneath was never theirs.
- Code taken straight from the **original upstream** stays under its original license, no matter how many wrappers have relabeled it since.
- Short functional glue often gets little or no copyright protection.
- If they stripped the upstream MIT/Apache notices, *they* broke the upstream license.

**IDGAFv27 makes you go upstream and write it down**: URL, commit hash, date. Anyone claiming you copied them has to name exact lines on both sides and prove theirs aren't just MIT code with a new label. *Bring commit hashes or bring nothing.*

### 3. Some of it is yours, some of it is everyone's, and you should be able to say which, precisely

The old IDGAF used line numbers ("lines 0–300 are mine"). Then line 301 moved. We don't talk about it.

Now every piece of code carries its own label, and the label moves with the code: per-file SPDX headers, snippet tags for part of a file, and folder defaults in `REUSE.toml`. These are the same standards the SPDX and REUSE projects use, so standard tooling can read them.

---

## The four zones

| Zone | Means | You may | You may not |
|---|---|---|---|
| **PROPRIETARY** | *"Do not touch it. It is mine."* | Read it. | Copy, run, compile, link, modify, distribute or train. Rights cost $20 per line, by signed agreement. |
| **VIEW-ONLY** | *"Touch, don't take."* | Read it, clone it, run and modify it locally to test, audit or verify it. Quote excerpts in reviews and bug reports. | Ship it in a product or service, redistribute it, train on it. |
| **AGPL** | Real AGPL-3.0. Actually in effect. | Everything the AGPL allows. | Skip §13: if you modify it and serve it over a network, you offer that source. |
| **MIT** | Real MIT. | Anything. Keep the notice. | Nothing. *(Pretty please don't train without $20.)* |

Unlabeled code defaults to **PROPRIETARY**. If I forgot to label it, it's still mine.

Private code (the infrastructure I keep to myself) is not in this repo at all. A linter makes sure it stays out.

---

## The hummus rule

The license is full of attitude. The attitude is tagged **[HUMMUS]**.

- **[HUMMUS]** lines are tone, not terms. They grant nothing, take nothing and bind no one.
- If hummus and a term disagree, **the term wins**. Every time. Don't try it.
- If two hummuses disagree, **the one that soaked the longest prevails**. Soaking time is the line's original commit date per `git blame`. Ties go to whoever brings the pita.

The tagging is how the license gets to be funny without accidentally being enforceable. Courts read ambiguity against whoever wrote the license, so every joke is fenced off where it can't hurt the operative terms.

---

## What's real and what's hummus

Being straight about this is the whole point.

| Claim | Status |
|---|---|
| The PROPRIETARY and VIEW-ONLY zones restrict use | **Real.** No license is granted beyond what's written; copyright does the rest. |
| The AGPL and MIT zones are what they say | **Real.** The official texts are in `LICENSES/` and override `LICENSE.md` for those zones. |
| No training on PROPRIETARY / VIEW-ONLY | **Real.** You don't have a license to do it. |
| No training on AGPL / MIT | **Hummus.** Those licenses don't allow added restrictions, so we ask nicely. $20. |
| `robots.txt` stops AI crawlers | **Polite hummus.** It's a request, it only works on a domain you control, and well-behaved crawlers honor it. |
| AI vendors are liable for their output | **Hummus.** A license can't bind someone who didn't agree to it. The *evidence* naming them is real, and a paid plan with copyright indemnity may be too: check yours. |
| The AI attestation proves the code is clean | **Neither.** It honestly says it can't prove that. The scanner report is the real check. |
| Claim requirements (§10) bind claimants | **Not strictly.** A stranger can still sue. But your standard is on the public record before any dispute starts, and that makes bad-faith claims look as bad as they are. |
| Counter-notices against bogus takedowns | **Real.** Under the US DMCA, content is restored unless the claimant actually files suit. Knowingly false notices create liability under 17 U.S.C. § 512(f). |

---

## What's in the box

```
LICENSE.md                         the license: four zones, hummus-tagged, numbered to the letter
LICENSES/                          official AGPL-3.0 + MIT texts, and the PROPRIETARY + VIEW-ONLY texts
REUSE.toml                         which folders belong to which zone
.idgaf-lint.toml                   private paths, private markers, line limits ("nothing past line 300")
PROVENANCE.md                      where every third-party component really came from
robots.txt                         "pretty please don't train without $20"
LICENSE-BUILDER.md                 step-by-step tutorial for an AI agent applying this license
evidence/ATTESTATION.md            the AI's honest "I don't recall" statement, template
hooks/pre-commit, hooks/pre-push   block private code before it leaves your machine
.github/workflows/idgaf.yml        the same check in CI, which nobody can skip
tools/idgaf_lint.py                the linter
tools/ai_blame_map.py              maps every AI-co-authored line from git history
tools/screenshot_commit.py         screenshots the GitHub commit page showing the AI co-author
tools/build_evidence.sh            builds the signed evidence bundle (the human signs, not the AI)
examples/                          one labeled file per zone, plus a file mixing two zones via snippet tags
```

---

## Use it

```bash
# 1. Copy the kit into your repo, then:
chmod +x hooks/* tools/*
git config core.hooksPath hooks
echo "private/" >> .gitignore
pip install reuse            # scancode-toolkit too, for evidence builds

# 2. Fill in Nadav Spiegel, 2026 in LICENSE.md and LICENSES/*.txt
# 3. Edit REUSE.toml and .idgaf-lint.toml to match your folders
# 4. Check:
python3 tools/idgaf_lint.py --all && reuse lint

# 5. At release time:
REPO=owner/repo tools/build_evidence.sh      # builds the evidence bundle
SIGN=gpg tools/build_evidence.sh             # you sign it
git add evidence && git commit -m "evidence: v1.0" && git tag -s v1.0
```

Make the `idgaf-lint` CI check required on your main branch. Hooks can be skipped. Required checks can't.

**Using an AI agent to set this up?** Point it at `LICENSE-BUILDER.md`. Rule 0 says: *capability is not authority*. The AI can scan, map and propose. You decide the zones, what's private, and you sign.

---

## Disclaimer that isn't hummus

I'm not a lawyer, and neither is the AI that helped write this. This is a well-labeled starting point, not legal advice. If real money or a real dispute is involved, have an IP lawyer in your jurisdiction have their AI review it. Section 12.3 (governing law) is deliberately left for that conversation.

**[HUMMUS]** The author is not a lawyer. Whether the author has a law degree is a separate question, and the author is not answering it.

---

**[HUMMUS]** I don't give a fuck. Precisely. In writing. With hashes.
