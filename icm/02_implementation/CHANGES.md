# Implementation record

## Read-only discovery and project work

Base revision `4d5d13a`. See [the findings](../01_review/REVIEW.md#discovery-follow-up-on-4d5d13a) and [verification scope](../03_verification/check.md#workflow-discovery).

| Findings | Change | Files |
| --- | --- | --- |
| AR-01, AR-05 | Carry the source through selection and report coverage per app and file type. Keep combined totals for compatibility. Counts only bypasses phrase mining and local review. | `scripts/sources.py`, `scripts/learn.py`, `references/learn.md` |
| AR-02, AR-03, O04 | Track fragments, findings and release per dictation. Handle polite edits and new-case cues. Exclude explicit one-off formatting requests. Keep blank templates separate from drafts. | `scripts/learn.py`, `references/dictation.md` |
| AR-07 | Compare the approved label with the initial display after whitespace normalization. Use one decision for the badge, preview and submitted data. | `scripts/patterns.py`, `scripts/review.py` |
| AR-04, AR-06, AR-08, AR-09, O05 | Offer a standalone interview and private summary. Ask about corrections and frequency only when useful. Never interrupt dictation to collect feedback. | `SKILL.md`, `references/discovery.md`, `README.md`, `docs/ro.md`, `docs/personalization.md` |
| O01–O04 | Finish independent work while approval is pending. Preserve literal text, clarify ambiguous edits and leave a self-contained summary for manual transfer. | `references/projects.md`, `references/workspace.md` |
| AR-10 | Retain the single-report rule. No preset or migration change. | `scripts/personalize.py` already contains the rule. |

### Arena decision

Both candidates chose a separate counts-only path and kept draft release distinct from a standing preference. B supplied the base. Its preview drops the historical count on edits without adding a checkbox. Its evidence count also excludes wholly repeated openings. A supplied the top-level incomplete flag and omission of discovery totals for manual picks. Integration retained the host group through selection. The extra confirmation in A could preserve counts after a harmless rename, but it required another decision and more space per suggestion.

| Source assessment, 0 to 2 | A | B |
| --- | --- | --- |
| Consent and privacy | 2 | 2 |
| Correction and release context | 1 | 2 |
| Source accounting | 1 | 2 |
| Label provenance | 2 | 2 |
| Useful workflow without installation | 2 | 2 |
| Ease of maintenance | 2 | 1 |

Scores reflect source inspection. The later Claude Code review covered the integrated change separately. Neither candidate established a clinician's preferred style or earned permission to change it.

### Clinician choice

The dictation procedure accepts custom headings and skips profile lookups for literal transcription, blank templates, targeted edits and checks. The interview follows the supplied description. Project summaries use the requested format. Repetition alone no longer triggers an offer to automate. See [the manual scenarios](../../tests/evaluare.md#libertatea-de-redactare).

### Final review

- In `learn.py`, keep a temporary report separate from the previous case, evaluate findings across turns and recognize a modality immediately after a case switch. A release applies to that draft even if the clinician never says “dictez”.
- In `references/dictation.md`, draft a single supplied observation without asking for details the clinician omitted. Ask for the clinician's wording when a missing conclusion or follow-up was requested. A spoken section cue alone leaves saved headings available.
- The [Claude report rule](../../skills/ada-radstack/assets/report-routing.md) is available on request. The ordinary setup preview stays unchanged. Installation, removal and rollback use the existing personal-rule process, separately from feedback. The conversation runner now uses the packaged rule in place of its prototype.
- See [verification](../03_verification/check.md#workflow-discovery) for remaining host limitations, including late activation in Claude Code and workbook warnings.

## Earlier implementation

Source changes for [R01–R16](../01_review/REVIEW.md), based on public revision d76db58. Nothing was compiled or run during this stage. No host conversation, window or draft was exercised. Record those results in [the verification stage](../03_verification/check.md).

Package paths are relative to `skills/ada-radstack`.

| ID | Change | Files | Remaining work |
| --- | --- | --- | --- |
| R01 | The dictation procedure is complete on its own. The base and generated presets both read it. Presets keep only choices and a short fallback. The current and prior measurement example is included. | `references/dictation.md`, `references/projects.md`, `SKILL.md`, `scripts/personalize.py` | An earlier preset keeps its shorter rules until its update is approved. Check the direct personal route in both hosts. |
| R02 | A new chat per exam is recommended once. A reset carries nothing forward and a later correction needs its source text. | `references/dictation.md`, `docs/ro.md`, `README.md` | Instructions cannot erase earlier turns. Run scenarios 7 and 8. |
| R03 | The interview comes first on mixed accounts. Familiar work starts with a general label. A second local view shows the full exact selection. Capitalized unknown words after the first word exclude a phrase. | `scripts/review.py`, `scripts/patterns.py`, `references/learn.md` | A lowercase or leading surname can still appear locally. The clinician remains the final check. Exercise the window on Windows and macOS. |
| R04 | Regression cases cover the helpers. Twenty Romanian scenarios have expected properties and failure conditions. | `tests/test_workflows.py`, `tests/evaluare.md` | Run both only when authorized. No scenario has a result yet. |
| R05 | `profile.py` accepts `order`, a list of two to six approved headings with at most one per section. It stores names only, never report text. Older profiles stay valid. | `scripts/profile.py`, `references/setup.md`, `references/dictation.md` | Other headings remain one-off instructions. An Ada copy from before this change rejects a profile with `order`. Update both hosts first. |
| R06 | Setup offers immediate drafting or waiting during fragments. The running draft offer is gone. | `references/learn.md`, `scripts/personalize.py` | Run scenarios 5 and 6. |
| R07 | Reports pasted with a clear check, translation, comparison or summary request no longer shape style. The request line can still suggest an activity. | `scripts/learn.py`, `references/dictation.md` | Unusual requests can be missed. An own dictation sent with an edit request can be skipped. Every preference still needs confirmation. |
| R08 | A shared opening of three or more turns counts once. Output and wording refer to files. `files_overlapping` reports the overlap. | `scripts/learn.py`, `references/learn.md`, `docs/personalization.md` | Exports that start later, or change early turns, can still count twice. |
| R09 | “Nu redacta până nu termin” and close variants signal waiting. An exam title with a stated conclusion counts as a complete report. | `scripts/learn.py`, `references/dictation.md` | Inverted forms such as “Până nu termin, nu redacta” are still missed by the reader. The interview remains available. |
| R10 | The runtime choices match in setup and daily use. Exact folder scope and cross-app sharing are explained when saving. A failed lookup is disclosed once after the draft. | `references/dictation.md`, `references/setup.md`, `docs/ro.md` | Subfolders do not inherit by design. Run scenarios 14 and 15. |
| R11 | Excel and literature work use the full shared procedure. A custom skill is proposed only for an approved difference. The existing presets remain available and link to the shared file. | `references/projects.md`, `references/custom.md`, `references/learn.md` | Run scenario 19 with a fictional workbook. |
| R12 | Setup announces the local window, brings it forward once and handles a timeout without another scan. The handoff has one fictional example and an explicit command. | `references/learn.md`, `references/setup.md`, `scripts/review.py`, `INSTALL.md` | Hosts may still hide the window or skip automatic selection. Observe both apps. |
| R13 | Exact earlier presets are recognized from their released text. An update keeps the replaced file outside the skills folder and `--restore` returns it. Edited or unknown files are conflicts. The base has a compare, back up, replace and verify procedure. | `scripts/released.py`, `scripts/personalize.py`, `INSTALL.md`, `references/learn.md` | Only the last replaced preset is kept. The base update is performed by the host, without a dedicated helper. Compare `released.py` with output from the published revisions. |
| R14 | Consent names both purposes, the app and the limit of 32 files. Setup reports files read against files found and asks about monthly work only when useful. | `references/learn.md`, `docs/ro.md`, `docs/personalization.md` | The sample still favors recent files. |
| R15 | The Romanian guide covers privacy, folder scope, limits, updates, removal and host history. Worklist guidance covers hidden sheets, unrelated columns and opaque keys. | `docs/ro.md`, `references/projects.md` | A Romanian clinician should review the wording. |
| R16 | The size change example is replaced with a neutral one. Related skills are labeled as one editor's opinion with links that can change. The README points to the change and verification records. | `README.md`, `references/dictation.md`, `docs/related-skills.md` | The owner decides on a license, CI and a release revision. Links to other projects are not pinned. |

## Integration review

Claude Opus 5.6 at high effort implemented the changes in revision `5935bed`. A separate source review led to the following adjustments.

- R01 · A custom report procedure created through the interview also has to load the shared report rules.
- R03 · The confirmation window scrolls the complete selection to keep the controls reachable on long lists.
- R07 · The formatting counters now use the same filtered requests as workflow discovery. `test_pasted_technique_is_not_a_format_request` covers a technique description beside a request and in a subsequent message.
- R05 and R13 · [Rollback instructions](../../skills/ada-radstack/INSTALL.md#roll-back) cover shared formatting. Before returning to an older helper, the host must verify affected scopes, back up approved profiles and remove only the incompatible field. Unverified scopes stop the rollback. This is a host procedure, pending scenario 18.

## Compatibility

- The existing `profile.py` options and saved files are unchanged. `order` is the only new field. With an order in effect, `show` omits `headings`.
- `personalize.py` keeps its options and adds `--restore`. New statuses are `base-missing` and `no-previous`.
- Generated files now end with a v2 marker. An earlier copy of `personalize.py` treats them as a conflict and leaves them alone.
- The optional Codex routing block is unchanged, so existing approved blocks still match.
- A generated preset now requires the base skill beside it at installation.

## Precise checks in source

[The helper checks](../../tests/test_workflows.py) add these cases.

- `test_heading_order` covers accepted headings, rejected free text, folder precedence and reset.
- `test_presets_use_one_shared_procedure` and `test_missing_shared_procedure_stops_installation` cover the shared route.
- `test_released_preset_upgrade_and_restore` and `test_restore_needs_a_kept_version` use a literal copy of three released presets. Other kinds and combinations have no literal copy.
- `test_romanian_waiting_requests`, `test_short_structured_report` and `test_pasted_reports_are_not_style` cover Romanian signals.
- `test_repeated_openings_count_once` and `test_labels_avoid_found_names` cover counts and labels.

The review window has no automated check. Use scenario 17 in [the manual evaluation](../../tests/evaluare.md).

## F1 Feedback from a conversation

Separate from R01–R16. Instructions and documentation only, with no Python change. Nothing was run and no issue was created.

| Change | Files |
| --- | --- |
| One shared procedure covers recognition, safe text, public preview, approval, duplicate check, one submission and the manual fallback. | `references/projects.md` |
| Separate messages about Ada lead to that section. Drafts carry no feedback offer. | `SKILL.md`, `references/dictation.md` |
| First setup ends with one hint and no added question. The Romanian guide explains the public preview. | `references/setup.md`, `docs/ro.md` |
| [Feedback checks](../../tests/evaluare.md#f1-feedback-despre-ada) sit apart from the original 20 scenarios. | `tests/evaluare.md` |

Generated personal skills already read the shared procedures, so their text and version marker are unchanged. Publication depends on a GitHub write action supplied by the host. F1 builds on [PR #3](https://github.com/bogdanIuga/ada-radstack/pull/3). Recheck the entry points if that change moves. Owner review comes before merge.

## F2 Optional feedback recognition

F1.16 exposed a recipient lookup before skill selection. The new [personal instruction](../../skills/ada-radstack/assets/feedback-routing.md) identifies Ada Radstack at the start of a new chat. It covers feedback only. A mixed message stays with the report. The existing Codex radiology rule remains separate.

The first preview in `references/learn.md` and `references/setup.md` offers one choice per rule. The latter owns the install, conflict and removal checks. `SKILL.md` and `references/projects.md` route direct changes and incomplete suggestions. The skill description includes Romanian cues for dictation, checks, translation, comparison and suggestions. It excludes requests about a person named Ada. The [installer](../../skills/ada-radstack/INSTALL.md) preserves existing instructions on update. See [F2](../../tests/evaluare.md#f2-acord-pentru-recunoașterea-sugestiilor) for the consent and routing scenarios.

## Radiologist workflow probes

The [rounds runner](../../tests/rounds/README.md) pairs fictional tasks with expected outcomes and records observed actions. It runs outside the installable skill. The [evidence](../03_verification/rounds.md) distinguishes the original package, local changes and the temporary Claude prototype.

The local changes clarify ambiguous edits, source checks and notices in `references/dictation.md`. The project procedure preserves text keys and limits handoffs to supplied facts. The feedback instruction checks for a private incident before routing to GitHub. Replacement remains an explicit choice, including for the earlier feedback rule.

## Next step

A maintainer reviews the diff, then follows [the verification contract](../03_verification/CONTEXT.md).
