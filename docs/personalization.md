# How Ada learns a workflow

The public skill contains general methods for working with AI, organizing projects and checking outputs. Each clinician chooses the private skills they want on their own computer. Learning runs on request and does not train a model.

## Start with one command

Use `$ada-radstack learn` in Codex or `/ada-radstack learn` in Claude Code. The [guided procedure](../skills/ada-radstack/references/learn.md) asks what Ada can use before it opens a local file chooser. If your host cannot open a chooser, describe your workflow instead. Do not paste raw transcripts into the chat.

Select files from one workflow at a time. A note intended for all clinics can inform a general preference. A format required by a single clinic belongs in that folder's settings. Ada never needs a complete export of your account.

## Example with fictional history

Imagine two authorized notes. One says “Așteaptă până spun gata. Fără diacritice.” The other says “Fără diacritice. Compară cu examinarea anterioară.”

The [local reader](../skills/ada-radstack/scripts/learn.py) is designed to return only this kind of summary.

```json
{"files_read":2,"files_skipped":0,"signals":{"compare-prior":1,"diacritics-off":2,"wait-for-end":1}}
```

A reasonable proposal is to omit diacritics in edited prose. The other two choices need clarification. If one clinic requires diacritics, save that exception only in the clinic folder. Selecting two copies of a note could inflate the apparent evidence. Review all proposals before saving.

## Which files work

| Source | What the reader considers |
| --- | --- |
| Selected Codex session JSONL | User input text in message records. Falls back to user message events when direct records are missing. |
| Selected Claude Code JSONL | User text strings and text blocks. Skips tool results and recognized synthetic records. |
| UTF-8 Markdown or text notes | All text, including quoted examples. Use a short note that represents your preferences. |

The file chooser starts at the selected host's local configuration directory when available. In a typical local Codex installation look under `sessions` for conversation files, or `memories` and `memories_v2` for Markdown notes. In Claude Code look under `projects` for a familiar project and its memory notes. Locations vary. Choose only individual files you recognize. If the names are unclear, use the interview. Never select credentials, configuration files or a mixed archive. The reader does not crawl directories, access a cloud account, change memory settings or edit transcripts. It does not open databases. Unavailable history stays unavailable. Host storage formats can change.

[Codex local memories](https://developers.openai.com/codex/memories/) can differ from ChatGPT web memory. [Claude Code memory](https://code.claude.com/docs/en/memory) is also host-specific. You may select authorized preference notes from either host. For a memory that is available only in the current conversation, explicitly describe which nonclinical preference to include.

The reader considers at most 32 selections, 16 MiB per file and 64 MiB total per run. It ignores JSONL records over 1,048,576 characters and matches the first 4,096 characters of each text line. It skips inaccessible, duplicate-by-file-identity, invalid and unsupported files. The counters are file counts. They do not measure clinical activity. The reader looks for a finite set of Romanian and English phrases. It can miss a synonym, mistake a quote for a preference or misunderstand a negation.

## What becomes a skill

The [generator](../skills/ada-radstack/scripts/personalize.py) accepts named options only. It renders a preview using built-in text. It cannot turn a sentence inside an old report into an instruction. It runs once per approved skill. Each destination is a personal skill directory for [Codex](https://developers.openai.com/codex/skills/) or [Claude Code](https://code.claude.com/docs/en/skills).

| Scope | Examples | Stored in |
| --- | --- | --- |
| Personal workflow | Wait for the end of dictation, compare priors, reconcile spreadsheets | `ada-my-<kind>/SKILL.md` under the selected host's user skills |
| Saved presentation | Language, layout, headings, diacritics | `~/.ada-radstack/`, shared by both hosts under the same OS account |
| Folder exception | Different headings for one folder | A separate profile keyed to its resolved path |
| Project progress | A monthly reporting rule or research checkpoint | The authorized project, only on request |

A direct request takes precedence over presentation preferences. Saved settings override generated style. A profile stores no findings. A skill cannot remember who the last patient was. The host may retain conversations independently of Ada.

For a new procedure outside the recognized set, explain the task in your own words. The [custom authoring path](../skills/ada-radstack/references/custom.md) asks for approval of the entire proposed file. This path does not extract new rules from raw history.

## Review and undo

A preview reports create, update, unchanged or conflict. Updates replace the entire choice set for one skill. If the file contains manual edits or the folder contains extra material, the generator stops. Review the conflict locally. Keep a copy of a customized skill before replacing it. The personal skill directory must support local hard links for first installation. Use only a trusted, private user account and trusted host configuration directories.

To undo a generated skill, remove only its named directory from the personal skills location. A profile reset does not remove a generated skill. To remove an overriding style, see [profile removal](design.md#change-or-remove-settings). Do not share generated skills, history, paths or patient examples in public issues.

The reader and generator use the Python standard library and make no network requests. Their local processing does not govern what the host records, uploads, syncs or remembers. Use only material authorized for your environment.
