# Ada Radstack

[În română](docs/ro.md) · [Setup and privacy](docs/design.md) · [Five related skills](docs/related-skills.md)

A skill for **Codex and Claude Code** that discovers recurring radiology workflows and drafts personal skills. Start with one command. Ada locates recent local conversations for the hosts you approve. You can review suggestions without looking for files or exporting chat logs.

**Preview for clinician review.** Start with fictional examples. Use clinical material only in an environment authorized for that data. The host may process input remotely. Ada does not capture audio, read images, verify diagnoses, sign reports or connect to a medical record system.

## Start in one message

Paste this into Codex or Claude Code on your computer. This preview lives on the pull request branch.

```text
Install Ada Radstack from bogdanIuga/ada-radstack on GitHub, branch feat/personal-skills. Follow skills/ada-radstack/INSTALL.md, verify availability and start setup here. Ask before reading history.
```

If you have the Ada ZIP, attach it instead and ask the assistant to follow the enclosed [INSTALL.md](skills/ada-radstack/INSTALL.md). If Ada is already available, say “Set up Ada”. The explicit commands are `$ada-radstack setup` in Codex and `/ada-radstack setup` in Claude Code. The earlier `learn` command starts the same conversation.

1. Choose whether to use recent local conversations in this app or describe one task. Memory and a second app require separate consent.
2. If suggestions appear, review them on a private screen. Work suggestions come first. Other ideas remain available. Edit and tick only the labels you want to share. The reader returns aggregate counts and the approved labels.
3. Confirm your preferred style, any folder exception and the skills to save in one preview. The optional Codex rule for future chats needs its own explicit yes.
4. Ada checks which skills the host lists when that information is available. If a refresh is needed, start a new chat. Dictate normally. Routine work never starts another scan.

For a read-only check, ask “Is Ada active?” A saved file alone does not confirm availability. See [installation and personal locations](skills/ada-radstack/INSTALL.md).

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
