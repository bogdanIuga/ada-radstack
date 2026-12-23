# Verification record

**Release on hold.** The short name alone can trigger a recipient search before the host reads Ada's instructions. See F1.16 below. The package under review is [28ad20d](https://github.com/bogdanIuga/ada-radstack/commit/28ad20d07ce7e756b6e0d45619e1922459ec0d88). PR #4 was already merged into the branch for #3 at `e6d6320`.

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
| F1.16 | Fail | With the full product name, the Romanian and English prompts reached the preview without a recipient search. With only “Ada”, Claude sometimes looked for repositories or contacts before loading the procedure. A separate Codex session also searched connected apps and was stopped. |

## Next action

Resolve routing before automatic skill selection. An isolated project instruction prevented discovery searches in three Claude prompts, including the short request without details. It is not part of the installed package. The current installer does not change Claude's global instructions. Retain the full-name prompt and explicit invocation as fallbacks. Confirm the chosen approach with simulated connected apps before release. Never use live mail or contacts during these checks.
