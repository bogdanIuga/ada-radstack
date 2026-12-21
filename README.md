# Ada Radstack

[În română](docs/ro.md) · [Setup and privacy](docs/design.md) · [Five related skills](docs/related-skills.md)

A skill for **Codex and Claude Code** that discovers recurring radiology workflows and drafts personal skills. Start with one command. Ada locates recent local conversations for the hosts you approve. You can review suggestions without looking for files or exporting chat logs.

**Preview for clinician review.** Start with fictional examples. Use clinical material only in an environment authorized for that data. The host may process input remotely. Ada does not capture audio, read images, verify diagnoses, sign reports or connect to a medical record system.

## Install once

To install this revision, download the repository ZIP from the current branch and extract the [ada-radstack folder](skills/ada-radstack). Place the folder in the personal skills location for your host.

Restart the host if the skill is missing. For the main branch after merge, you can also ask Codex to run `$skill-installer https://github.com/bogdanIuga/ada-radstack/tree/main/skills/ada-radstack`.

| Host | Personal skill folder | Start learning | Interview or profile setup |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/ada-radstack` | `$ada-radstack learn` | `$ada-radstack setup` |
| Claude Code | `~/.claude/skills/ada-radstack` | `/ada-radstack learn` | `/ada-radstack setup` |

## Create your personal skills

1. Run **learn**. Approve the active host, or both hosts, for a one-time scan of recent conversations across projects. Local memory notes are optional.
2. Ada groups related requests across files, even when some words differ. A local window lets you rename, select or reject suggestions. No label is selected initially. Only approved labels and aggregate counts can reach the assistant through the reader.
3. The assistant drafts a new skill for each distinct outcome. Review the proposed steps, scope and destination, then decide which skills to install.
4. Start a fresh conversation and work normally. No history scan runs during dictation. Ask Ada to learn again to update your choices.

For example, “Pregătește prezentarea pentru congres” and “Creează diapozitive pentru conferință” can lead to one proposed skill. Ada matches common Romanian and English terms and looks for interchangeable words in the current sample. You review the proposal before it becomes a personal skill.

Matching runs automatically inside `learn`, without downloads, extra packages or a separate model. The reader uses an available Python 3.10+ runtime. Tk displays the private review window. If either is missing, Ada can build a skill from a short conversation instead.

Ada keeps four presets for familiar requests including dictation, prior comparisons, spreadsheet reconciliation and literature tables. It can also [draft other skills](skills/ada-radstack/references/custom.md) from the activities you approve. See [recognition limits and privacy](docs/personalization.md) before using history on a shared device.

## Set a folder exception

During setup, describe your format or select a blank template or a fictional example. Saved folder settings take priority over a generated style. You can also approve [a short Codex instruction](skills/ada-radstack/assets/routing.md) for automatic use across projects. Start a fresh chat after adding it.

## Dictate normally

> Chest CT. No pleural effusion. Right upper lobe nodule measuring 4.5 mm, previously 5 mm. Impression, slight decrease in nodule size.

With standard headings the intended draft looks like this.

> **Chest CT**
>
> **Findings**
>
> No pleural effusion. Right upper lobe nodule measuring 4.5 mm, previously 5 mm.
>
> **Impression**
>
> Slight decrease in nodule size.

For "right renal cyst" in the findings and "left renal cyst" in the impression, expect a question about the side. If the clinician does not dictate an impression, Ada leaves it out.

Use "new case" or a new chat for the next examination. For several fragments, say "wait until I say done" first. A new chat needs the source text to resume a clinical draft.

Automatic selection depends on the host. For a missed request, use `$ada-radstack` in [Codex](https://developers.openai.com/codex/skills/) or `/ada-radstack` in [Claude Code](https://code.claude.com/docs/en/skills).

## Other work

For a monthly spreadsheet, ask Ada to reconcile source rows and flag unresolved duplicates. For research, ask for a source-linked evidence table or a reproducible analysis plan. [Project workflows](skills/ada-radstack/references/projects.md) and [resumable workspaces](skills/ada-radstack/references/workspace.md) load on demand. Ordinary dictation creates no project tree.

See [how to change or remove preferences](docs/design.md#change-or-remove-settings). Do not post clinical material, private folder paths or logs in public issues.
