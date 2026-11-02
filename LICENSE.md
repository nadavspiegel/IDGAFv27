# IDGAFv27 — I Don't Give A Fuck License, v2027 (Micro-Managed Edition)

```
SPDX-License-Identifier: LicenseRef-IDGAF-Proprietary AND LicenseRef-IDGAF-ViewOnly AND AGPL-3.0-only AND MIT
Copyright (c) 2026 Nadav Spiegel
```

**PREMISE [HUMMUS]:** Software logic belongs to the world. Private architecture belongs to the author. Everything in between is labeled below, to the letter, because some of you can't read.

## THE ZONES AT A GLANCE

| Zone | SPDX identifier | You may | You may not |
|---|---|---|---|
| **PROPRIETARY ZONE** | `LicenseRef-IDGAF-Proprietary` | Read it. Fork it on GitHub (GitHub ToS). | Copy, run, compile, link, modify, distribute or train. $20/line for a signed deal. |
| **VIEW-ONLY ZONE** | `LicenseRef-IDGAF-ViewOnly` | Read it, clone it, run it locally to evaluate, audit or verify it. Quote excerpts in reviews and bug reports. | Use it in production or in any product or service, redistribute it or train on it. |
| **AGPL ZONE** | `AGPL-3.0-only` | Everything the AGPL-3.0 allows. | Skip §13: modify it and serve it over a network, you offer that source. |
| **MIT ZONE** | `MIT` | Anything. Keep the notice. | Nothing. (Pretty please don't train without $20.) |
| *Private* | not in this repo | Nothing. It isn't here. | If it shows up by accident, it's PROPRIETARY (§2.6). |

**[HUMMUS]** Unlabeled? PROPRIETARY. If I forgot to label it, it's still mine.

---

## 0. HOW TO READ THIS

- **0.1** Text marked **[HUMMUS]** is attitude, not terms. It grants nothing, takes nothing and binds no one. All other text is binding.
- **0.2** Capitalized words are defined in Section 1.
- **0.3** If a [HUMMUS] line and a term disagree, the term wins. Every time. Don't try it.
- **0.4 [HUMMUS]** If two [HUMMUS] lines disagree with each other, the hummus that soaked the longest prevails. Soaking time runs from the line's original commit date, per `git blame`. Ties go to whoever brings the pita.

## 1. DEFINITIONS

- **1.1 "Repository":** the git repository containing this file, including its full commit history.
- **1.2 "Author":** Nadav Spiegel, the copyright holder of all code in the Repository that is not Third-Party Code.
- **1.3 "Zone":** The PROPRIETARY Zone, the VIEW-ONLY Zone, the AGPL Zone or the MIT Zone, as assigned under Section 2.
- **1.4 "Third-Party Code":** code whose copyright is held by someone other than the Author.
- **1.5 "Upstream":** the original publication of Third-Party Code by its own authors.
- **1.6 "AI-Attributed Line":** a line whose most recent change, according to `git blame`, came from a commit that either:
  - (a) carries a trailer naming an AI system (for example `Co-Authored-By: Claude`, `Co-Authored-By: GitHub Copilot`); or
  - (b) was authored or committed by an AI agent account.
- **1.7 "Train":** to use content to create, train, fine-tune, evaluate or distill a machine-learning model, or to collect or scrape content into a dataset for that purpose.
- **1.8 "Evidence Bundle":** the contents of `/evidence` at a release tag signed by the Author.
- **1.9 "Signed Tag":** a git tag signed with the Author's key, published in `/evidence/SIGNING-KEY.txt`.

## 2. ZONE ASSIGNMENT (the micro-management)

- **2.1** Each line's Zone is decided by the **first** of these rules that matches:
  - **(a)** the SPDX snippet tags (`SPDX-SnippetBegin` / `SPDX-SnippetEnd`) that enclose the line;
  - **(b)** the `SPDX-License-Identifier` header of the file the line is in;
  - **(c)** the matching annotation in `REUSE.toml`;
  - **(d)** if none of these matches, **PROPRIETARY Zone**.
- **2.2** The identifiers map to Zones as follows:

  | Identifier | Zone |
  |---|---|
  | `LicenseRef-IDGAF-Proprietary` | PROPRIETARY Zone |
  | `LicenseRef-IDGAF-ViewOnly` | VIEW-ONLY Zone |
  | `AGPL-3.0-only` | AGPL Zone |
  | `MIT` | MIT Zone |

- **2.3** Line numbers are never used. The labels move with the code. **[HUMMUS]** The last version used line numbers. Line 301 moved. We don't talk about it.
- **2.4** Rule 2.1(d) never applies to Third-Party Code. Section 6 governs Third-Party Code.
- **2.5** The output of `reuse lint` and `reuse spdx` at a Signed Tag is the official Zone map for that release.
- **2.6 Private Code.** Code the Author keeps to himself is not part of the Repository and is not licensed by this file. This includes paths, markers and line limits declared in `.idgaf-lint.toml`. If Private Code ever appears in the Repository by accident, including in its history, it falls in the PROPRIETARY Zone. Its appearance grants nothing, and the Author may remove it at any time without notice.
- **2.7** `tools/idgaf_lint.py` enforces 2.1–2.6 at commit, at push and in CI. The linter is a guardrail and is not the definition: if the linter and this file disagree, this file wins.
- **2.8 [HUMMUS]** The linter doesn't care who you are, human or AI. Neither do I.

## 3. PROPRIETARY ZONE (`LicenseRef-IDGAF-Proprietary`)

- **3.1** All rights reserved. No license is granted to copy, modify, distribute, run, compile, link, sublicense or Train on the PROPRIETARY Zone.
- **3.2** You may read the PROPRIETARY Zone. Where the Repository is hosted on GitHub, you also get exactly what GitHub's Terms of Service require for public repositories (viewing, and forking within GitHub), and nothing more.
- **3.3** Publishing the PROPRIETARY Zone in a public repository is not a license, an abandonment or an invitation.
- **3.4** Rights to the PROPRIETARY Zone, including training rights, are available only through a written agreement signed by the Author, at **USD 20 per line**. Nothing else grants them.
- **3.5 [HUMMUS]** Do not touch it. It is mine. Look with your eyes, not your compiler.

## 3A. VIEW-ONLY ZONE (`LicenseRef-IDGAF-ViewOnly`)

- **3A.1 You may:**
  - **(a)** read the VIEW-ONLY Zone;
  - **(b)** clone or download copies of it, solely for the purposes in (c) and (d);
  - **(c)** compile, run and modify it locally, on hardware you control, solely to evaluate, test, audit or verify it. This includes producing the proof in 5.2 and checking any claim made under Section 10;
  - **(d)** quote reasonable excerpts, with attribution to the Author, in reviews, security reports, bug reports, academic work or criticism.
- **3A.2 You may not:**
  - **(a)** use it, or anything modified from it, in production or in any product or service, including a hosted or network service;
  - **(b)** distribute, publish or sublicense it or any modification of it, except excerpts under 3A.1(d);
  - **(c)** Train on it;
  - **(d)** remove or alter any copyright, license or SPDX notice in it.
- **3A.3** Modifications made under 3A.1(c) stay on your machine. Copies made under 3A.1 must be deleted when you stop using them for those purposes.
- **3A.4 Security research:** Good-faith security research within 3A.1 is welcome. Report findings to the Author through the Repository on GitHub: a private security advisory where that is offered, otherwise an issue. The Author will not pursue claims against researchers who stay within 3A.1 and report privately first.
- **3A.5** Any other rights to the VIEW-ONLY Zone are available only through a written agreement signed by the Author.
- **3A.6** The VIEW-ONLY Zone grants no rights in the PROPRIETARY Zone.
- **3A.7 [HUMMUS]** Look, poke, test, prove it. Then put it back where you found it. The PROPRIETARY Zone is "don't touch". This one is "touch, don't take".

## 4. AGPL ZONE — AGPL-3.0-only (actually in effect)

- **4.1** The AGPL Zone is licensed under the GNU Affero General Public License v3.0 only. The full text is in `LICENSES/AGPL-3.0-only.txt`. This file adds nothing to those terms for the AGPL Zone, removes nothing and modifies nothing.
- **4.2** Receiving the AGPL Zone grants no rights in the PROPRIETARY Zone, even where the AGPL Zone calls, links to or depends on the PROPRIETARY Zone. As copyright holder of both Zones, the Author is not bound by the AGPL as to the Author's own code.
- **4.3 [HUMMUS]** Yes, it's real AGPL this time. Use it, fork it, sell it. If you modify it and let users interact with it over a network, §13 says you offer *them* your source. Of *that program*. Not your infrastructure, not your soul. I didn't write the AGPL. I just picked it.

## 5. MIT ZONE

- **5.1** The MIT Zone is licensed under the MIT License. The full text is in `LICENSES/MIT.txt`. This file adds no conditions to it.
- **5.2 [HUMMUS] The Pudding:** If you can make the MIT Zone work without the PROPRIETARY Zone, you win. You don't have to prove you went there. The proof is in the pudding. If you can't make it work, pay $20 via signed mail or let the weirdos weird.

## 6. THIRD-PARTY CODE & UPSTREAM PROVENANCE

- **6.1** Third-Party Code is governed only by its Upstream license, as recorded in its SPDX header and in `PROVENANCE.md` (Upstream URL and commit hash).
- **6.2** Third-Party Code was obtained from Upstream, not from a downstream redistribution or relicensed fork, unless `PROVENANCE.md` says otherwise for that component.
- **6.3** Permissive stays permissive. If code licensed MIT, Apache-2.0, BSD or similar also appears in a project distributed under AGPL-3.0 or another copyleft license, that doesn't change the terms under which the Author received it from Upstream.
- **6.4** Functional resemblance between the Repository and another project may come from a shared Upstream, a shared specification or a standard pattern. Resemblance alone is not evidence of copying.
- **6.5 [HUMMUS]** To the AGPL wrappers: your glue is yours. The MIT code under it was never yours. I went upstream. Bring commit hashes or bring nothing.

## 7. AI-ATTRIBUTED LINES

- **7.1** AI-Attributed Lines are identified from the commit history under 1.6. Each Signed Tag lists them in `evidence/ai-lines.tsv`.
- **7.2** The vendors of the AI tools set those tools to sign the commit history as co-authors. The Author kept that attribution exactly as given.
- **7.3** An AI-Attributed Line belongs to the Zone it sits in. The Author makes no assertion that AI-Attributed Lines are copyrightable, original or clean-room.
- **7.4** Attestations in `evidence/ATTESTATION.md` are informational. Each one is exactly as reliable as it says it is.
- **7.5 [HUMMUS]** If a court decides nobody owns a line because a machine wrote it, then nobody owns it, including you, so don't get excited. If one of those lines turns out to be somebody else's code, the evidence names the vendor that signed the commit. They have the data. They have the money. Talk to them.

## 8. TRAINING

- **8.1** Training on the PROPRIETARY Zone or the VIEW-ONLY Zone is prohibited (Sections 3 and 3A).
- **8.2** This file does not and cannot add restrictions to the AGPL Zone (AGPL-3.0 §10 forbids it) or to the MIT Zone.
- **8.3 [HUMMUS]** So, for the AGPL and MIT Zones: pretty please don't train on this without sending $20. `robots.txt` says the same to your crawler, more politely than it deserves.

## 9. EVIDENCE BUNDLE

- **9.1** Each Signed Tag includes in `/evidence`:
  - a license scan and SBOM (`scancode.json`, `sbom.spdx`, `reuse.spdx`);
  - the AI-Attributed Line map (`ai-lines.tsv`);
  - commit screenshots showing AI co-author attribution (`screenshots/`);
  - AI attestations (`ATTESTATION.md`);
  - a hash manifest (`MANIFEST.sha256`) and the Author's signature over it (`MANIFEST.sha256.sig`).
- **9.2** The Author's signature attests only that the Evidence Bundle is what the Author's tooling produced at that commit. It does not attest that the scanner caught everything, or that an AI remembers anything.

## 10. CLAIMS

- **10.1** The Author will review a claim that the Repository infringes someone's work if the claim:
  - **(a)** names the exact files and lines in the Repository;
  - **(b)** names the claimant's corresponding lines, with a commit showing the claimant authored them and the date;
  - **(c)** shows those lines are not themselves taken from a permissive Upstream; and
  - **(d)** is filed as an issue in the Repository on GitHub.
- **10.2** A claim that meets 10.1 will get a response within 30 days. A claim that doesn't will be answered by reference to this Section.
- **10.3** If a claim is verified, the Author will remove or re-implement the affected lines. This is a remedy, not an admission of the claimant's ownership.
- **10.4** A takedown notice that ignores Sections 6 and 9 will be answered with a formal counter-notice. The Author reserves all remedies for knowingly false notices, including under 17 U.S.C. § 512(f).
- **10.5 [HUMMUS]** Internet bullies: see 10.4. Everyone else: let the weirdos weird.

## 11. NO WARRANTY

THE REPOSITORY, IN EVERY ZONE, IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NON-INFRINGEMENT. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE REPOSITORY OR THE USE OF OR OTHER DEALINGS IN IT. FOR THE AGPL ZONE, SECTIONS 15 AND 16 OF THE AGPL-3.0 ALSO APPLY.

**[HUMMUS]** If it breaks your system, or an internet bully DDoSes your router, see Section 1. Not 1.1. Just the vibe of it.

## 12. MISCELLANEOUS

- **12.1 Precedence:** For the AGPL and MIT Zones, the license text in `LICENSES/` overrides this file. For everything else, this file governs.
- **12.2 Severability:** If any term is held unenforceable, the rest remain in effect.
- **12.3 Governing law:** [TO BE SET WITH COUNSEL, e.g. the laws of the State of Israel, courts of Tel Aviv-Jaffa].
- **12.4 Contact:** the issue tracker of the Repository on GitHub.

---

**[HUMMUS]** I don't give a fuck. Precisely. In writing. With hashes.
