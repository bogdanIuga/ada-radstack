# How Ada learns a workflow

The public skill contains general methods for working with AI, organizing projects and checking outputs. The reader groups requests on the clinician's computer during each scan. Only the skills and settings the clinician approves persist in Ada.

## Start with the repository link

Ask Codex or Claude Code to [install and configure Ada](../README.md). If already installed, say “Configurează Ada”. The earlier `setup` and `learn` commands still work. The [guided procedure](../skills/ada-radstack/references/learn.md) asks once about the current app's recent conversations across projects. A second host and memory notes are separate options. If this account mixes work and personal chats, start with the interview.

Ada locates the files automatically. It does not retrieve cloud conversations, change memory settings or run in the background. Use the interview if your chats are remote, missing or outside your approved environment.

## How dictation style is proposed

For a [read-only walkthrough](../skills/ada-radstack/references/discovery.md), describe a recent task without opening history. If you request an authorized counts-only scan, the installed reader uses `--counts-only`. It skips phrase mining and the review window. The host can still process the counts remotely. Neither path changes your settings.

The local reader separates explicit instructions in `signals` from patterns in `dictation_style`. Only user turns in supported conversation logs contribute to observed style. Each file contributes at most one vote per pattern. Assistant replies and memory notes are not examples of how a clinician dictates.

A report pasted with a clear request to check, translate, compare or summarize it does not count toward your style. The request itself can still suggest an activity. An unclear request can be missed, so Ada confirms each preference.

The reader looks for recurring report structure, complete messages, continuations and corrections. For instance, a report in one message followed by a correction can suggest drafting immediately. Repeated findings and impression headings can suggest a short layout. The style result contains counts under fixed labels. It contains no dictation excerpts, patient identifiers, folder names or closing words.

These are suggestions. Short prose and unfamiliar formats can be missed. Repeated fragments do not establish that the clinician wants to wait. If needed, Ada asks when to draft. A correction does not change that preference. Sending a complete dictation requires no particular ending. Waiting is optional and needs confirmation. A request to draft now overrides a saved waiting preference.

## How wording is matched

The [local matcher](../skills/ada-radstack/scripts/patterns.py) uses a small Romanian and English vocabulary for common actions and objects. “Pregătește prezentarea pentru congres” and “Creează diapozitive pentru conferință” can describe the same task. Unlisted words still participate. Word order matters, especially when converting one format to another.

Ada also looks for terms that the clinician uses in the same position in two distinct contexts. For example, suppose both “machetă” and “șablon” occur between “exportă” and “congres”, and between “verifică” and “raport”. Ada can group the terms for this scan when neither has a competing match. A match suggests similar usage. It does not establish that the terms mean the same thing.

For familiar work you see a general name such as “Pregătire prezentări congres”, with the wording found shown below it on your screen only. Other suggestions show a representative phrase. The count covers files across the matched variants, with one vote per file. When a file opens with the same three or more turns as another file, those turns count once. Other copies of a conversation can still count twice, so a count is not a number of conversations or cases. A recurring specific phrase can replace a broad prefix with its own count. The reader skips labels that repeat a detected preset exactly. It keeps sequences and requests with extra context. When suggestions are mixed, work terms and ordered steps appear first. Other suggestions remain selectable in “Other ideas”. This is a display preference, not a classifier of clinical relevance.

Select or rename only useful suggestions. The preview keeps the file count for the displayed suggestion, including a general name. Changing the wording replaces that count with “Your proposal”. Restoring the original wording restores the count. Extra spaces alone do not change the wording. The matcher never changes a clinical draft.

## From recurring requests to a private skill

Imagine one conversation contains “Prepare teaching slides from the bibliography, then group slides by topic.” Another contains “Please prepare teaching slides from my bibliography. Group slides by topic.”

1. The [pattern miner](../skills/ada-radstack/scripts/patterns.py) looks for recurring word groups and neighboring steps. A possible local suggestion is “Prepare teaching slides from the bibliography → group slides by topic”.
2. In the [review window](../skills/ada-radstack/scripts/review.py), edit the suggestion to “Prepare teaching slides by topic” and select it if appropriate. Use a private screen. Fragments can contain sensitive words. All boxes start unchecked. A second view shows the exact text that will reach the chat. You can go back, cancel or continue without labels. The filters can miss a surname, so read that text before sending it.
3. The host receives approved labels and aggregate data. The assistant uses [the custom procedure](../skills/ada-radstack/references/custom.md) to propose a skill with a trigger, inputs, steps, result and a check. It can suggest verifying that each slide cites its source. That check is a proposal, not a fact inferred from history.
4. Review the proposed behavior in ordinary language. The full instructions are available on request. The choice to share a label does not authorize installation. The public skill stays unchanged.

Dictation and report checks can use [preset generation](../skills/ada-radstack/scripts/personalize.py). Excel and literature work already follow the full base procedure, so a personal skill is worth creating only for a real difference such as what a row counts. The earlier Excel and literature presets remain supported. A new activity needs no preset. The host drafts its instructions from the approved outcome. Codes, links, tools, credentials and historical commands have no place in that draft.

## What the local reader can see

The `coverage` table groups automatic selections by app and source, such as `codex_sessions` or `claude_memory`. Each group reports files discovered within the search limits, selected for reading, processed and skipped after selection. Oversized files found during discovery are excluded before selection. Manual picks use `manual_sessions`, `manual_memory` or `manual_other` without a discovery total. The reader reports known gaps in `sample_incomplete`. A missing source cannot prove there was no work.

The `evidence_files` count excludes session files with no remaining user turns after shared openings are removed. Compare a session signal only with the total session evidence files. Treat note signals separately. Counts describe the sample, never error rates or the number of patients.

“Caz nou” and “alt pacient” reset the active dictation in the reader, even before a measurement in the same message. “Te rog, înlocuiește” can signal a correction. “Acum poți să redactezi varianta completă” releases the active dictation. That request alone gives no evidence about future timing. The reader skips familiar one-off requests such as “pentru această versiune” when looking for reusable preferences. Unusual wording can still be missed.

[Source discovery](../skills/ada-radstack/scripts/sources.py) checks known locations under the approved host's configuration directory. The default Codex home is `~/.codex`. The default Claude Code home is `~/.claude`. Absolute local overrides via `CODEX_HOME` and `CLAUDE_CONFIG_DIR` are respected.

| Host | Recent conversations | Optional memory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/memories/) | Rollout JSONL files in sessions or dated subdirectories | Recognized summaries, MEMORY.md, raw_memories.md and rollout summaries under memories or memories_v2 |
| [Claude Code](https://code.claude.com/docs/en/memory) | Top-level JSONL sessions per project, excluding agent logs | Markdown files in each project’s memory directory |

The [reader](../skills/ada-radstack/scripts/learn.py) combines Codex user turns from message and event records, collapsing adjacent matching copies. It skips recognized synthetic and tool records. Optional notes contribute only `note_signals`. They never count as separate conversations or supply workflow labels. Any match can be a quote or a false positive. Confirm the proposed behavior.

Paths outside the known layouts, unsupported databases, links and inaccessible files are skipped. A network mount can appear local to the operating system. Use a trusted local configuration. The optional file picker remains available on request. Normal discovery never requires it.

## Limits and failure modes

- Discovery considers up to 8,192 entries and 512 directory enumerations per source group. It interleaves recent files by modification time across the selected groups. Large stores may be sampled incompletely.
- Automatic discovery skips files over 16 MiB before selecting up to 32 files. A separate 64 MiB total read budget applies. Identical content is counted once. Unreadable or unsupported files can reduce the usable sample. Unsupported JSONL records and records longer than 1,048,576 characters are ignored.
- Phrase discovery samples up to 512,000 characters per file. It normalizes Romanian spelling and common word endings, omits long or potentially sensitive lines, and groups adjacent steps within one message. Up to 2,048 new patterns per file enter an index capped at 65,536. A suggestion needs matches in two files. Work done monthly can fall outside the recent sample. Ada filters repeated preset duplicates and prioritizes likely work before selecting up to 12 suggestions for review.
- Repetition can reflect copied instructions or summaries. The algorithm can miss synonyms, long prompts or one-off tasks. It does not verify causality, clinical correctness or whether a workflow was completed.
- Ada looks for a trusted, available Python 3.10+ runtime. The window uses Tk and a desktop session. If the window is unavailable, the reader returns only counts, known signal keys and status. No unapproved label is printed. Without Python, the assistant skips the scan and can draft a personal skill from an interview. Closing the review window cancels the proposed handoff.
- The reader makes no network requests and writes no history index. Its filters are not a de-identification guarantee. The host may process approved output remotely or retain its own conversations. Never include identifiable case material in a label.

## Where choices apply

A direct request takes priority. A supplied blank layout precedes saved preferences. Exact folder settings override user defaults, which override personal skill defaults. Profiles under `~/.ada-radstack/` are shared by both hosts on the same OS account. User skills live under the selected host's own personal skill directory. A project can retain its own [approved progress files](../skills/ada-radstack/references/workspace.md). The reader creates no project files.

## Review and undo

The preset preview reports `create`, `update` or `unchanged`. Updates replace that skill's entire choice set. An exact preset from an earlier release can be updated after approval, and the replaced version can be restored with `--restore`. The generator stops on manual edits or extra files and distinguishes `conflict`, `base-missing`, `no-previous`, `permission-denied` and `io-error`. See [installation and availability](design.md#installation-and-availability) for platform details. Custom skills use new directories only. If a custom workflow already exists, review it instead of creating duplicates or overwriting it.

To undo a generated skill, remove only its named directory from the personal skills location. A profile reset does not remove a generated skill. To remove an overriding style, see [profile removal](design.md#change-or-remove-settings). Do not share generated skills, history, paths or patient examples in public issues.

The reader and generator use the Python standard library and make no network requests. Their local processing does not govern what the host records, uploads, syncs or remembers. Use only material authorized for your environment.
