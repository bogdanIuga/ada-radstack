# Ada Radstack

[În română](docs/ro.md) · [Setup and privacy](docs/design.md) · [Five related skills](docs/related-skills.md)

A shared skill for **Codex and Claude Code** that turns a radiologist's recurring work habits into personal skills. Choose local history or describe your workflow. Review the suggestions, then keep dictating with your existing speech-to-text tool. Each folder can retain its own report style.

**Preview for clinician review.** Start with fictional examples. Use clinical material only in an environment authorized for that data. The host may process input remotely. Ada does not capture audio, read images, verify diagnoses, sign reports or connect to a medical record system.

## Install once

In Codex, open the revision you want to install on GitHub, copy the URL of its [skill folder](skills/ada-radstack) and give it to the installer. For the main branch after this feature lands, use the following command.

```text
$skill-installer https://github.com/bogdanIuga/ada-radstack/tree/main/skills/ada-radstack
```

Alternatively, copy the [ada-radstack folder](skills/ada-radstack) from this revision to the matching personal skill directory below. Use one installation method per host. The local helpers require Python 3.10 or later. The optional file chooser uses Tk. Restart the host if the skill is missing.

| Host | Personal skill folder | Start learning | Interview or profile setup |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/ada-radstack` | `$ada-radstack learn` | `$ada-radstack setup` |
| Claude Code | `~/.claude/skills/ada-radstack` | `/ada-radstack learn` | `/ada-radstack setup` |

## Create your personal skills

1. Start learning in a folder you use. Select your own authorized local history files or preference notes. You can skip file access entirely.
2. The local reader counts recognized requests in Romanian and English. The chat receives categories and file counts. It can suggest preferences such as waiting for “gata” before drafting or separating current and prior measurements during review.
3. Review the proposed skills and a fictional example. Confirm which ones to create. Personal skills are installed under your account, outside this repository.
4. Start a new conversation and work normally. Run learning again only when you want to revise your skills.

| Personal skill | What it can capture |
| --- | --- |
| `ada-my-dictation` | Structure, headings, diacritics and when to start drafting |
| `ada-my-review` | Source checks and comparisons with a prior examination |
| `ada-my-excel` | Reconciliation of worklist exports |
| `ada-my-literature` | Evidence tables with verifiable sources |

See [history formats, privacy and limitations](docs/personalization.md). These are optional skills. Normal dictation never starts a history scan.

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
