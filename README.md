# Ada Radstack

[În română](docs/ro.md) · [Setup and privacy](docs/design.md) · [Five related skills](docs/related-skills.md)

A Codex skill for radiologists who dictate reports across different folders. Dictate using your existing speech-to-text tool or paste text. Ada prepares an editable draft, keeps each measurement with its finding, and asks about conflicting details. You can keep different styles in different folders.

**Preview for clinician review.** Start with fictional examples. Use clinical material only in an environment authorized for that data. Codex may process input remotely. Ada does not capture audio, read images, verify diagnoses, sign reports or connect to a medical record system.

## Install once

Paste this into Codex.

```text
$skill-installer https://github.com/bogdanIuga/ada-radstack/tree/main/skills/ada-radstack
```

If the skill does not appear, restart Codex. Alternatively, copy the [ada-radstack folder](skills/ada-radstack) to `~/.agents/skills/ada-radstack`. Use one installation method. The optional profile helper requires Python 3.10 or later and uses the standard library.

## Set the style

Open a folder you normally use and enter one command.

```text
$ada-radstack setup
```

Describe your format or select a blank template or a fictional example. Ada previews the style and asks before saving. Choose defaults for all folders and name any exceptions. You can also approve [a short Codex instruction](skills/ada-radstack/assets/routing.md) for automatic use across projects. Start a fresh chat after adding it.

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

Codex chooses skills automatically when it recognizes a task. If it misses a short dictation, start the message with `$ada-radstack`. [Codex skill discovery](https://developers.openai.com/codex/skills/) and [instruction precedence](https://developers.openai.com/codex/guides/agents-md/) explain the limits.

## Other work

For a monthly spreadsheet, ask Ada to reconcile source rows and flag unresolved duplicates. For research, ask for a source-linked evidence table or a reproducible analysis plan. [Project workflows](skills/ada-radstack/references/projects.md) and [resumable workspaces](skills/ada-radstack/references/workspace.md) load on demand. Ordinary dictation creates no project tree.

See [how to change or remove preferences](docs/design.md#change-or-remove-settings). Do not post clinical material, private folder paths or logs in public issues.
