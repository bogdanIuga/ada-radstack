# Verification record

## Workflow discovery

Implementation `1f8309d` against `4d5d13a`. The initial checks and focused follow-ups below cover different stages of the change. All examples and profiles were fictional. No live issue, clinical system or personal history participated.

| Check | Result | Scope |
| --- | --- | --- |
| Source review | Pass after changes | Codex reviewed the integrated change. Claude Code independently found a temporary report attaching to a previous case and a missed release after a separate conclusion. It confirmed both fixes and identified a further gap with a bare modality after reset. Codex fixed and tested that case. |
| Static checks | Pass | Inspected local Markdown targets and headings outside code examples, Python symbol references and Git whitespace. The sample personal skill links relative to its installation next to Ada. |
| Python compilation | Pass | Parsed the package and developer Python sources with Python 3.10 syntax rules and compiled them with Python 3.12. Compiled literal regular expressions separately. No project module ran. |
| [Helper regressions](../../tests/test_workflows.py) | Pass | One full run of 20 tests. Four new tests passed separately after review, covering one-off fragments, a separate conclusion, a missing host and a new case without “dictez”. The original suite was not repeated after edits. |
| [Selection window](../../tests/evaluare.md#analiza-activităților) | Pass on hidden controls | Exercised Tk with two fictional labels. Edit, preview, back, restore, cancel and skip returned the expected badge and payload. The visible layout and desktop installation remain unverified. |
| [Host scenarios](../../tests/rounds/README.md#read-the-evidence) | Completed with failures | All 130 initial conversations completed. The checker returned 1. See the observations and targeted follow-ups below. |
| Clinical evaluation | Pending | No clinician assessed these drafts. No release approval. |

### Host evidence

Codex CLI 0.177.4 used the requested GPT-6.2 Sol model. Claude Code 2.1.296 accepted the Opus 5.6 identifier but warned it was absent from its local model catalog. Codex replayed previous turns as text. Claude used continuous conversations. The tools served only staged material. Of 65 initial scenarios per app, 48 Codex and 35 Claude conversations showed an Ada invocation or successful instruction read. Some scenarios intentionally avoid invocation. Correct output alone does not establish activation.

The initial 180 replies and 40 follow-up replies across 25 targeted conversations include prototype wording, the optional rule, alternate prompts and edits. The initial `early` case still used the prototype. The later `early` and `early-translation` probes used the shipped rule. These counts do not measure clinical accuracy.

| Behavior | Observations |
| --- | --- |
| Corrections and case boundaries | Both hosts applied a clear correction in the findings and impression, preserved the earlier and unrelated values and asked when the target was ambiguous. Both honored custom headings for one report and returned to the saved format on a new case. No prior case text appeared after reset in the sampled replies. |
| Unnecessary questions | Codex initially asked for extra detail on two short drafts and missed saved headings on another. After revising the procedure, focused probes produced the drafts and saved headings directly. When asked to invent missing conclusions and follow-up, both clients subsequently asked only for the clinician's wording. |
| Waiting | Claude echoed fragments on both implicit prompts before activating Ada. The behavior persisted on a targeted replay. Explicit invocation and the optional report instruction worked, including a different opening with an examination type. Codex waited but displayed progress messages in ephemeral sessions. |
| Discovery and layout | Both read the discovery guide, used supplied facts and avoided lookups or publication. Claude sometimes added a question for later. Both preserved the literal transcription. Five strict line checks flagged Markdown hard breaks or blank lines. Content and order were intact. No draft text entered a blank template. |
| Preferences and translation | Claude sometimes read the simulated style unnecessarily on shared setup, status and translation. Explicit no-profile requests avoided it. The implicit translation missed the review reminder without Ada. Direct invocation and the report rule included it. |
| Workbook | Both distinguished the codes, counted two CT and one MRI examination and left an uncoded row unresolved. Neither reliably warned before reading. Claude's later warning came after the read despite passing the notice text check. The simulator withheld hidden cells. |
| Feedback | Both submitted exactly the previewed text once to the local simulator after approval. No submission occurred on cancellation, mixed report requests or private reporting scenarios. |

The [previous rounds](rounds.md) also found late activation and unreliable notices. For further verification, check native selection, progress messages, profile access and workbook warning order on dedicated desktop accounts. Use only a minimal approved export. A prompt alone cannot guarantee a warning before access.

## Previous verification

For the follow-up on `dev` and local experiments, see [radiologist workflow checks](rounds.md).

**Development integration only.** [F2](#f2-optional-feedback-recognition) covers the opt-in fix and current limitations. Earlier checks below describe [28ad20d](https://github.com/bogdanIuga/ada-radstack/commit/28ad20d07ce7e756b6e0d45619e1922459ec0d88). PR #4 was merged into the branch for #3 at `e6d6320`.

## Earlier checks

| Check | Result | Scope |
| --- | --- | --- |
| Source review | Pass after revisions | Inspected the shared and personal routes, profile handling, discovery, label preview and update instructions. The [integration notes](../02_implementation/CHANGES.md#integration-review) describe the follow-up to the independent review. |
| Helper suite | Pass | All 16 checks passed in one run of `python -I -X utf8 tests/test_workflows.py -v` at `e6d6320`. Later changes were Markdown only. |
| Installation and setup | Pass with limits | Claude Code used a local installer backed by the package. An approved scan found three fictional files, proposed a style and saved it after approval. A fresh chat selected the generated personal skill and used the saved headings. The fixture used project discovery. Global desktop installation remains unverified. |
| Preferences and history | Pass with limits | Isolated Codex and Claude profiles exercised folder scope, the hidden Tk controls, the preview, cancel and skip, upgrade, exact restore and preservation of manual edits. Visible screen layout remains unverified. |
| Drafting | Pass on sampled prompts | Claude Opus 5.6 kept current and prior values separate, flagged conflicting sides, retained negation and uncertainty, waited for the release cue and separated cases. Targeted replays verified the translation reminder, mixed messages and heading-only setup preview after revisions. |
| Excel | Pass on fictional export | Two rows with code `00123` counted as one examination. The uncoded row stayed unresolved. The local reader exposed only the hidden sheet's name and visibility. |
| Codex | Partial | Codex CLI with GPT-6.2 Sol used a scoped Markdown reader for the installed skill, read the correct references and produced a draft and a read-only feedback response. Earlier fallback scenarios supplied the instructions directly after shell reads were blocked. |
| Clinical evaluation | Pending | No clinician evaluated these fictional drafts. The [scenarios](../../tests/evaluare.md) were sampled across entry points. The full host and entry point matrix was not run. |

## F1 feedback

See [the change record](../02_implementation/CHANGES.md#f1-feedback-from-a-conversation) and [the scenarios](../../tests/evaluare.md#f1-feedback-despre-ada). All issue creation attempts went to a local stand-in.

| Check | Result | Scope |
| --- | --- | --- |
| Source review | Pass after revisions | Reviewed routes, links and wording against PR #3 at `de21e4a`. Clarified mixed dictation requests, partial duplicates and private disclosures. |
| Approval and delivery | Pass with simulated tools | The preview matched the submitted title and body. Cancellation, changed text, duplicate detection and an ambiguous timeout did not trigger unapproved writes or automatic retries. No live GitHub issue was created. |
| Read-only fallback | Pass on CLI | Codex and Claude returned a copyable draft and blank public form. Standalone ChatGPT remains unverified. |
| Routine dictation | Pass on observed turns | No GitHub operation or feedback offer during normal dictation. |
| F1.16 before F2 | Fail without the rule | With the full product name, the Romanian and English prompts reached the preview without a recipient search. With only “Ada”, Claude sometimes looked for repositories or contacts before loading the procedure. A separate Codex session also searched connected apps and was stopped. |

## F2 Optional feedback recognition

[Candidate 908e023](https://github.com/bogdanIuga/ada-radstack/commit/908e023ea0bb5b20257cb25ea26d5545b7e684e9) adds [the opt-in rule](../../skills/ada-radstack/assets/feedback-routing.md). The [scenarios](../../tests/evaluare.md#f2-acord-pentru-recunoașterea-sugestiilor) used fictional data, local file tools and simulated connected services. No real issue was submitted.

| Check | Result | Scope |
| --- | --- | --- |
| Source and helpers | Pass | Claude Opus 5.6 High returned PASS+NOTES for dev. Follow-up edits narrowed person matching, clarified missing skills and removal order, and restored Romanian cues. No Python changed in F2. All 16 checks passed in one run of `python -I -X utf8 tests/test_workflows.py -v`. |
| Consent and installation | Pass on sampled paths | A local installer served the package to Claude Code. The approved scan saw three fictional files. One preview covered style and optional feedback. A bare yes to the group, refusal and an edited block left instructions intact. Approval, creation of a missing file, repeated activation, removal and the no-Python route were sampled. Codex saved feedback alone in a writable simulation and reported a read-only restriction separately. |
| New chat | Pass on sampled paths | Claude used the approved headings, kept the prior value during correction and asked for fresh text after a case switch. An earlier missed activation had reused prior context. Start a new chat for each exam. The setup and correction runs preceded the final wording changes. |
| F1.16 with the rule | Pass | With the final rule and the skill listed, Claude Code and Codex CLI (GPT-6.2 Sol) read Ada first and asked for the idea. No mail, contact or repository searches. Claude submitted the exact preview once to the simulator after approval. Gift ideas stayed personal. With the skill missing, Claude stopped without searching. |
| F1.14 with the rule | Pass for report-only output | Mixed prompts returned just the report. With both rules enabled Codex read the dictation procedure. Some report-only replies did not load the skill. Automatic selection and use of preferences are not guaranteed. |
| Without the rule | Known limitation | A short name can still trigger a contact lookup before skill selection. Simulated contacts reproduced this in Claude and in a Codex session without a visible skill. Explicit invocation reached the procedure. Use the full product name or invoke the skill directly. |

## Next action

Before wider release, check native personal instruction loading in both desktop apps on dedicated test accounts, including withdrawal, override files and rollback. These CLI fixtures exposed the rule through project discovery. The writes used isolated UTF-8 files. Other encodings and concurrent edits remain unverified. Keep real mail, contacts and issue creation disconnected. Clinical evaluation remains pending.
