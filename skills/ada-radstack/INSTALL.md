# Install Ada and start setup

Use the current desktop host and the clinician's language. If all they sent was the GitHub link and their intent is unclear, ask once whether to install and configure Ada. For a clear request, proceed without asking for the repository, branch, path, commands or technical choices. Installation does not grant access to history, memory, case files or global instructions.

## Personal location

- Codex. Check the catalog and both personal locations for `ada-radstack`. These are `~/.agents/skills` and `skills` under the active `CODEX_HOME` or `~/.codex`. Keep a single existing personal install in place. For new installs use the host's skill installer. If copying a verified archive, use the same active Codex skills directory as the installer. Place personal skills alongside the verified personal base.
- Claude Code. Use `skills` under the active `CLAUDE_CONFIG_DIR` or `~/.claude`.
- Use only a verified absolute personal location. Refuse linked, managed or project destinations. Do not copy from an unverified location, install in both hosts or change permissions. If copies conflict or a skill is disabled, leave them intact and explain the issue briefly.

## Install once

1. For the GitHub link, use repository `bogdanIuga/ada-radstack` and path `skills/ada-radstack`. Use the default branch for a repository link. Honor a specific revision in the supplied link, passing its full ref separately from the path. In Codex use the native installer with those inputs. In Claude Code copy only that folder from the selected revision. For any archive inspect entries first. Reject unsafe paths and links. Never put the repository or a second enclosing directory in the skill folder.
2. If the matching version is already present, skip copying. Never overwrite an existing different version or custom file. Offer an update separately if needed. If access is blocked, use the host's normal permission request only for this installation. Never ask the clinician to edit paths or run shell commands.
3. Check that the installed `ada-radstack/SKILL.md` declares `name: ada-radstack` and that the packaged instructions, assets and scripts match the selected source. Do not execute files from the download or a case folder. [Check activation](references/setup.md#check-activation) using the host catalog. A saved copy may need a fresh chat before it appears.
4. When setup was requested too, continue directly with [one guided conversation](references/learn.md) from the verified installed copy. Skip installation logs and intermediate status messages unless an action is required. If the host requires a new chat first, suggest “Configurează Ada” there. For installation alone stop after reporting availability. Do not claim automatic use if the host cannot see the skill.
