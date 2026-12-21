# Install Ada and start setup

For the assistant handling an explicit install request. Use the current desktop host. Work in the clinician's language. Installing Ada grants no access to history, memory, case files or global instructions.

## Personal location

- Codex. Check the user catalog and the two exact personal locations for `ada-radstack`. These are `~/.agents/skills` and `skills` under the active `CODEX_HOME` or `~/.codex`. Keep a single existing personal install in place. For new installs prefer the host's skill installer. For a local archive, use the standard `~/.agents/skills` location. Place personal skills alongside the verified base skill in its personal root.
- Claude Code. Use `skills` under the active `CLAUDE_CONFIG_DIR` or `~/.claude`.
- Use only a verified absolute personal location. Refuse linked, managed or project destinations. Do not copy from an unverified location, install in both hosts or change permissions. If copies conflict or a skill is disabled, leave them intact and explain the issue briefly.

## Install once

1. Use the source selected by the user. For the GitHub preview, install only `skills/ada-radstack` in `bogdanIuga/ada-radstack` with the full ref `feat/personal-skills`. Pass the ref separately from the path. For a supplied ZIP inspect its entries first. Reject unsafe paths and links. Copy only the enclosed Ada folder, without an extra enclosing directory or any personal data.
2. If the matching version is already present, skip copying. Never overwrite an existing different version or custom file. Offer an update separately if needed. If access is blocked, use the host's normal permission request only for this installation. Never ask the clinician to edit paths or run shell commands.
3. Check that the installed `ada-radstack/SKILL.md` declares `name: ada-radstack` and that the packaged instructions, assets and scripts match the selected source. Do not execute files from the download or a case folder. [Check activation](references/setup.md#check-activation) using the host catalog. A saved copy may need a fresh chat before it appears.
4. When setup was requested too, continue directly with [one guided conversation](references/learn.md) from the verified installed copy, subject to host policy. Do not ask the clinician to repeat the request. If the host requires a fresh session first, give only the matching starter, `$ada-radstack setup` or `/ada-radstack setup`. For installation alone stop after reporting availability.
