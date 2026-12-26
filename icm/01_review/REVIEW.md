# Ada Radstack | Independent review and improvement plan

## Discovery follow-up on 4d5d13a

Both exploratory reports lacked local history and a completed clinician interview. Their common evidence concerns the investigation itself. Neither establishes a clinical preference, a failure rate or a need for a new integration. Keep the private reports outside the package.

| Findings | Evidence in the baseline | Acceptance |
| --- | --- | --- |
| AR-01, AR-05 | `sources.py` counts discoveries by group. `learn.py` combines processed files and mines phrases even when labels are unnecessary. | Distinguish files found, selected, processed, skipped and contributing usable turns. Counts alone require consent and return no candidate text. |
| AR-02, AR-03, O04 | `dictation_style` matches only some edits at the start of a message. The live procedure already recognizes case switches. | Separate corrections, additions, case changes, release and one-off directions. Maintain the pasted-report exclusion. |
| AR-07 | `review.py` assigns the matched file count to a changed label. | Preview and share the edited proposal without the original label or count. |
| AR-04, AR-06, AR-08, AR-09, O01–O03, O05 | An interview exists within setup. Both investigations needed a private result without setup or publication. | Support an interview without installation, voluntary correction context, reported frequency, manual work and a portable partial result. Pending decisions stay with the user. |
| AR-10 | The review preset and shared procedure already accept a single report for internal checks. | Preserve the existing single-report scenario. |

## Published review

**Goal**  A radiologist can install Ada from one GitHub link, dictate in their own style, correct one fact, and start a clean case without managing files or commands.

**Baseline**  [Public revision d76db58](https://github.com/bogdanIuga/ada-radstack/tree/d76db58f2c4055cd27c3464361677e98c2f1c1d3) after PRs 1 and 2. A fresh Codex GPT-6.3 Astra High session and a separate Claude Opus 5.6 High session reviewed the same 26 files independently. Both read the source. Neither performed a clinical evaluation. This file records the baseline and the acceptance criteria. The changes that follow do not retroactively alter the findings.

## Decision

Both reviewers support a supervised pilot with fictional reports. Address the shared editing rules and saved layout first. A clinician must compare each draft with its source. Wider use with real records needs separate institutional approval of the environment and stronger evidence about actual drafts.

**Most consequential gap**  A personal skill can be selected on its own. At the baseline it can miss instructions that protect prior measurements, remove sample findings and update the same fact in the conclusion. This is a demonstrated difference between instruction sets. The probability of a wrong report has not been measured.

## Findings and acceptance criteria

Paths below are relative to the [installed package at the review revision](https://github.com/bogdanIuga/ada-radstack/tree/d76db58f2c4055cd27c3464361677e98c2f1c1d3/skills/ada-radstack), unless a root path is named. “Risk” describes an outcome that depends on the host or model.

### Priority 1 · Reliability and privacy

| ID | Evidence and impact | What would resolve it |
| --- | --- | --- |
| R01 · Both | `SKILL.md` 28, `scripts/personalize.py` 12–39 and 75–98, `references/dictation.md` 5–27. The personal routes shorten important editing and review rules. | Both entry points read one shared procedure without recursion. “5 mm, anterior 5 mm” corrected to a current 4,5 mm updates the description and conclusion only. A single report suffices for internal consistency. |
| R02 · Both | “Caz nou” directs the model to stop using earlier material. Earlier turns remain in the chat. The Romanian guide makes the stronger separation option easy to miss. | Recommend a new chat per exam. After a reset, a correction with no new source must prompt for that source. Never carry fragments, clinical facts or one-off instructions forward. |
| R03 · Codex | `scripts/patterns.py` 11–18 and 103–131, `scripts/review.py` 79–108. A label with a single surname can pass. A field displaying about 68 characters accepts up to 90. Checking content after it enters chat is too late. | Offer the interview first on mixed accounts. Keep choices unchecked, use generic labels for known work and show the full exact selection locally before sending. Preserve cancellation and skipping. A filter cannot ensure de-identification. |
| R04 · Both | The five tests in `tests/test_workflows.py` cover helpers. Their success does not measure actual drafting, activation or separation between cases. | Keep automated helper checks. Add 15–20 fictional Romanian scenarios with input, expected properties and failure conditions. Record results for each host and entry point separately. |

### Priority 2 · Personalization that persists

| ID | Evidence and impact | What would resolve it |
| --- | --- | --- |
| R05 · Claude | `scripts/profile.py` 11–17, `references/setup.md` 5–12. A clinician can supply a format, but the normal path saves only fixed fields. A free-form interview can sometimes retain more. | Support an ordered, clinician-approved blank layout such as “Aspect CT / Concluzii / Recomandări”. Keep reusable headings separate from case prose. Omit empty sections. Never infer normal findings. Confirm terminology preferences only when they cannot change meaning. |
| R06 · Codex | `references/learn.md` 33 offers a running draft. `scripts/personalize.py` 27–28 supports drafting complete input or waiting. | Offer only behaviors the preset supports. Draft complete input directly, or wait on request during fragments. No mandatory word. Keep one-off instructions stronger than defaults. |
| R07 · Claude | `scripts/learn.py` 280–324 can learn the format of a pasted report submitted for checking, translation or comparison. | Exclude clear third-party task requests from behavioral style inference while retaining the workflow request. Confirm any proposed preference. |
| R08 · Both | `scripts/learn.py` 328–364 and `scripts/patterns.py` 183–209 count files. Different exports of one conversation can vote twice. Related phrases may be grouped. | Report files and similar wording accurately. Suppress obvious repeated turn sequences when possible. Never claim independent conversations, case counts or certainty. |
| R09 · Both | `scripts/learn.py` 131–132, 179–180, 264–325. “Nu redacta până nu termin” can be missed. “CT cranian. Fără hemoragie. Concluzie, fără hemoragie.” can be missed too. | Handle the Romanian double negative and common unambiguous report structure. Confirm timing. A missed pattern must leave interview and normal drafting available. |
| R10 · Claude | `references/learn.md` 15 probes several Python launchers. `SKILL.md` 30 names only one for daily use. Exact folder keys exclude subfolders and moved paths. | Use the same trusted runtime choices. Explain exact folder scope and cross-app profile sharing when saving. If lookup fails, disclose once and keep drafting. |
| R11 · Claude | `scripts/personalize.py` 41–56. The Excel and literature presets have one option each. Their generated text can omit base checks. | Use the full base procedure. Create a personal procedure only for an approved variation such as row unit, column mapping, blank output layout or evidence fields. Preserve existing presets and custom edits. |

### Priority 3 · First use, upgrades and reach

| ID | Evidence and impact | What would resolve it |
| --- | --- | --- |
| R12 · Both | `INSTALL.md` 3–16 and `references/setup.md` 43–47. An installed file or a catalog listing cannot establish automatic use. A hidden or timed-out review window can interrupt setup. | Keep the one-message install, distinguish installed from visible, announce local selection when needed, and offer one optional fictional example with an explicit invocation fallback. No repeat setup during dictation. |
| R13 · Both | `INSTALL.md` 14 and `scripts/personalize.py` 173–186. An earlier generated file can look edited after template changes. An update is offered without a full rollback path. | Compare with known originals, preview, back up, replace only approved unchanged files, verify, and preserve a rollback route. Refuse ambiguous, edited or conflicting files. Preserve custom skills and routing consent. |
| R14 · Claude | `references/learn.md` 9 and `scripts/learn.py` 15. Consent describes dictation but discovery also seeks recurring activities. A recent sample of up to 32 files can miss monthly work. | Describe both purposes and scope before reading. Report actual coverage. Ask about missing activities only when helpful. Keep memory and the other host separate. |
| R15 · Claude | `docs/ro.md` links to English limits and removal information. Worklists can include identifiers in hidden sheets or unrelated columns. | Explain privacy, limits, folder inheritance, removal and history retention in Romanian. Use fictional exports, opaque keys and only approved material. Include no real personal data in examples or persistent project files. |
| R16 · Claude | The README example uses a small change in size with a clinician-supplied interpretation. The public skill references moving branches. No release notes, CI configuration or distribution license were present. | Choose a neutral fictional example with no implied clinical threshold. Record revisions and verification status. Keep a license decision with the owner. Treat the related-skills ranking as editorial. |

## Keep the design small

- One public package and a Romanian installation message. A bare link alone grants no permission.
- Local opt-in discovery and a short interview with no history. No resident service, new model, microphone, image interpretation or hospital-system connection.
- One shared rule set. A personal skill stores approved presentation choices and procedures. Folder settings resolve separately. A direct request takes precedence.
- Excel reconciliation separates rows from unique examinations, preserves leading zeros and displays unresolved matches. Evidence tables point to primary records and flag abstract-only sources.
- A project map is useful for repeating work. Routine dictation creates no project scaffold. Templates contain no patient examples or default clinical facts.

## Evidence and recommended order

The earlier installation checks compared 18 package files. Five automated checks passed before the final wording change. An isolated Codex CLI session applied saved formatting after a file-read approval issue. Other conversations were simulations. The prior review also exercised hidden Tk controls. None of that establishes reliability for a signed-in clinician in both desktop applications. Claude's source review is separate from using the skill in Claude Code.

1. Unify editing rules, keep cases separate and preview labels before sharing.
2. Save approved blank formats, improve Romanian signals and exclude obvious pasted review material.
3. Clarify setup, activation, folders and non-destructive updates.
4. Preserve full project checks and personalize only real variations.
5. Exercise the fictional scenarios in both hosts. Record setup assistance, permission prompts, misses, changed facts, case carryover and preference retention. Stop the pilot for any carryover or unflagged change to side, negation or measurement.

**Decision criteria**  Experience First prioritizes the first draft and the next patient. Model the Domain keeps a reusable heading separate from clinical text. Prove It Works distinguishes an observed response from intended behavior.
