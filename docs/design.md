# How Ada Radstack works

[Codex](https://developers.openai.com/codex/skills/) or [Claude Code](https://code.claude.com/docs/en/skills) loads [one shared skill](../skills/ada-radstack/SKILL.md). The [personalization workflow](personalization.md) can create additional skills in the clinician's account. The local helpers use Python's standard library. The host can send context to its configured service.

## Installation and availability

[Installation](../skills/ada-radstack/INSTALL.md) starts at the repository link. The assistant resolves the skill folder and revision. It uses the Codex installer and keeps new presets beside the base in `CODEX_HOME/skills`. Existing personal installations in `~/.agents/skills` stay there. A collision in the other root stops the write. Claude Code uses `CLAUDE_CONFIG_DIR/skills` or `~/.claude/skills`. A shared history scan does not install in both hosts.

On Windows a first write renames a completed temporary file without replacing an existing destination. Other platforms use a hard link for exclusive creation. The generator distinguishes a conflicting destination from a permission denial or another I/O error. Regenerating an unchanged skill leaves it intact.

The generator recognizes its own current files and the [exact text of earlier releases](../skills/ada-radstack/scripts/released.py). It offers an update only for an exact match. It keeps the replaced file under `~/.ada-radstack/previous/` and can restore it. An edited or unknown file is a conflict and stays untouched. [Updating the base](../skills/ada-radstack/INSTALL.md#update-an-existing-copy) is a separate, approved step.

The assistant checks the [current catalog](../skills/ada-radstack/references/setup.md#check-activation) when exposed. In Codex it can use [skills/list](https://developers.openai.com/codex/app-server/) if available. A listed skill is eligible for selection. The host still decides whether to use it on a given turn.

## What happens during dictation

1. Codex can select the skill implicitly. Setup also offers a [marked instruction](../skills/ada-radstack/assets/routing.md) in the active personal [Codex instructions file](https://developers.openai.com/codex/guides/agents-md/). That rule applies to future chats across folders. Higher-priority instructions, product restrictions or disabled skills can affect activation.
2. The matching personal skill can supply defaults. On the first draft in a working directory, the [helper](../skills/ada-radstack/scripts/profile.py) resolves the folder path without reading its contents. The read-only command `show --saved-only` returns only saved settings. Folder preferences override user preferences. Both take precedence over generated skill defaults. A direct request or supplied layout has priority. Without Python, dictation still works with the stated preferences for that conversation.
3. The [dictation procedure](../skills/ada-radstack/references/dictation.md) handles fragments, corrections, pasted reports, translation and report comparison. The base skill and each generated preset read this same file, so a preset selected on its own still gets the full checks. It asks for clarification on unresolved contradictions. These are instructions for a language model. They cannot guarantee detection of an error or erase earlier messages from a conversation. Use a fresh chat for each examination when separation matters.

The [ACR dictation assistant use case](https://www.acr.org/Data-Science-and-Informatics/AI-in-Your-Practice/AI-Use-Cases/Virtual-Transcriptionist-Dictation-Assistant) describes the error types that motivated the text checks. A clinician must compare the draft with the source. Ada has not been clinically validated.

## Settings and privacy

[Setup](../skills/ada-radstack/references/setup.md) offers a style interview with fictional examples or blank templates. With approval, [automatic discovery](personalization.md) locates recent local history and identifies recurring requests. The clinician chooses any new labels to share, then reviews the proposed skills. Neither route infers a clinical protocol from a folder. A saved heading order uses [a fixed list of common headings](../skills/ada-radstack/references/setup.md#preference-commands). It cannot hold report text. Give one-off instructions for any other heading.

| Location | Content |
| --- | --- |
| `~/.ada-radstack/default.json` | User preferences |
| `~/.ada-radstack/<hash>.json` | Overrides for one resolved directory, keyed by SHA-256 of its normalized path |
| `~/.ada-radstack/previous/` | Last replaced version of each generated preset and any base copy kept during an approved update |
| Active personal instructions in Codex or Claude Code | Optional [feedback rule](../skills/ada-radstack/assets/feedback-routing.md) for new chats. Separate choices cover [radiology work in Codex](../skills/ada-radstack/assets/routing.md) and, on request, [reports in Claude Code](../skills/ada-radstack/assets/report-routing.md). |
| User skills for the chosen host | One SKILL.md per approved personal workflow |
| Project folders | No setup files. Project state is created only on request. |

The hash is a lookup key. Someone with access to the settings can check guesses about the folder name. Use separate OS accounts on shared computers. Store preferences under a trusted home directory. Change one profile at a time. Concurrent edits to one profile can overwrite each other. Moving a folder changes its lookup key. Reusing the same path can reuse an old style.

The profile helper accepts a fixed set of formatting choices and heading names. An older Ada copy does not know the heading order and rejects a profile that contains it, so update Ada in both apps first. The history reader can return new labels only after local review. Neither tool controls host chat history, operating system logs, shell history, organization retention or file sync. Avoid sensitive paths and never send clinical content as command arguments. This repository should only contain software, documentation and synthetic examples.

## Design choices

| Approach | What Ada uses |
| --- | --- |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | One entry point, task-specific procedures and explicit checks. A simple dictation stays in the current conversation. |
| [ICM Architect](https://github.com/RinDig/icm-architect) | A [resumable workspace](../skills/ada-radstack/references/workspace.md) for recurring projects. Inputs, rules and outputs have different roles. A changed input invalidates dependent checks. |
| [Related skills](related-skills.md) | Report structure and discrepancy review inform the workflow. No third-party skill code runs during dictation. |

The original separate Excel, statistics, research, writing, review, automation and feedback functions live in [project procedures](../skills/ada-radstack/references/projects.md), the relevant checks and the setup flow. This keeps the clinician's commands the same across tasks.

## Change or remove settings

Ask Ada to change a default or a named folder. It should preview the change before writing. To remove an override, name just the setting or reset the entire folder. A default reset leaves folder profiles intact. The helper can show both scopes separately with `show --scopes`. The guided preset installer checks the previous choices from the preview with `--expect` before applying an update.

Ask Ada to enable or disable the [feedback rule](../skills/ada-radstack/references/setup.md#optional-automatic-routing) in the current app, then start a new chat. The rule directs suggestions to Ada Radstack without searching for a recipient. Publishing requires separate approval of the exact text.

For complete removal, ask Ada to remove its unchanged marked blocks in each app. Review and remove the remaining Ada preference files and kept versions under `~/.ada-radstack/` if desired. Remove approved personal skill directories and the installed base skill separately in each host, then start a new chat. Project outputs remain where you saved them.
