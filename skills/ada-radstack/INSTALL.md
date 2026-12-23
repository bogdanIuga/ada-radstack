# Install Ada and start setup

Use the current desktop host and the clinician's language. If all they sent was the GitHub link and their intent is unclear, ask once whether to install and configure Ada. For a clear request, proceed without asking for the repository, branch, path, commands or technical choices. Installation does not grant access to history, memory, case files or global instructions.

## Personal location

- Codex. Check the catalog and both personal locations for `ada-radstack`. These are `~/.agents/skills` and `skills` under the active `CODEX_HOME` or `~/.codex`. Keep a single existing personal install in place. For new installs use the host's skill installer. If copying a verified archive, use the same active Codex skills directory as the installer. Place personal skills alongside the verified personal base.
- Claude Code. Use `skills` under the active `CLAUDE_CONFIG_DIR` or `~/.claude`.
- Use only a verified absolute personal location. Refuse linked, managed or project destinations. Do not copy from an unverified location, install in both hosts or change permissions. If copies conflict or a skill is disabled, leave them intact and explain the issue briefly.

## Install once

1. For the GitHub link, use repository `bogdanIuga/ada-radstack` and path `skills/ada-radstack`. Use the default branch for a repository link. Honor a specific revision in the supplied link, passing its full ref separately from the path. In Codex use the native installer with those inputs. In Claude Code copy only that folder from the selected revision. For any archive inspect entries first. Reject unsafe paths and links. Never put the repository or a second enclosing directory in the skill folder.
2. If the matching version is already present, skip copying. Never overwrite an existing different version or custom file during installation. Offer [an update](#update-an-existing-copy) separately if needed. If access is blocked, use the host's normal permission request only for this installation. Never ask the clinician to edit paths or run shell commands.
3. Check that the installed `ada-radstack/SKILL.md` declares `name: ada-radstack` and that the packaged instructions, assets and scripts match the selected source. Do not execute files from the download or a case folder. [Check activation](references/setup.md#check-activation) using the host catalog. A saved copy may need a fresh chat before it appears.
4. When setup was requested too, continue directly with [one guided conversation](references/learn.md) from the verified installed copy. Skip installation logs and intermediate status messages unless an action is required. If the host requires a new chat first, suggest “Configurează Ada” there. For installation alone stop after reporting availability. Say “instalată” for a verified copy and “disponibilă” only when the host lists the skill. Neither proves automatic use. Do not claim automatic use if the host cannot see the skill.

## Update an existing copy

Update only after a separate approval. Setup, dictation and status checks never update Ada.

1. Compare every installed file with the published revision it came from. If the revision is unknown, compare against the published history of `skills/ada-radstack`. Treat the copy as unmodified only when the whole folder matches one revision. On any extra, missing, edited or linked file, leave the copy intact and explain which part differs in plain language.
2. Preview what changes for the clinician. State that personal skills, saved formatting and optional personal instructions stay as they are.
3. After approval copy the current folder to a new directory under `~/.ada-radstack/previous/`, outside every skills folder. Verify that backup before replacing anything. Replace only the approved unmodified copy, in this host only, then verify the result against the selected revision. If a check fails, put the backup back and say so. When the update introduces feedback routing and the rule is absent, mention “Activează regula de feedback pentru Ada” once. Never activate it as part of the update.
4. Offer updates to generated personal skills as [a separate preview](references/learn.md#5-install-and-hand-back-control). They keep working without one. Never edit custom skills.
5. Explain how to [return to the earlier version](#roll-back). Keep the backup until the clinician asks to remove it.

## Roll back

1. For a personal skill alone, use [restore](references/learn.md#5-install-and-hand-back-control). For a base rollback, first verify the installed and backed-up copies against their published revisions. Check any dependent personal skills, including custom ones. Stop if a required procedure would disappear or a compatible version cannot be restored. If the earlier version lacks the feedback asset, offer to [disable any active feedback rule](references/setup.md#optional-automatic-routing) before replacing the current version. Never remove it without separate approval. Explain if leaving it active would point to a missing procedure.
2. Both apps use the same formatting files. If the earlier helper lacks `order`, ask to check just the profile files directly under `~/.ada-radstack/` (`default.json` and 64 lowercase hex digits followed by `.json`). Use the current helper's path and content checks. Do not search case folders. Stop on links, unreadable files or an affected folder profile whose scope cannot be verified.
3. If any orders would be lost, explain the effect in both apps and get separate approval. Make verified private copies of affected profiles under a new directory in `previous/`. While the current helper is available, use [profile commands](references/setup.md#preference-commands) to reset only `--field order` for each approved scope. Verify all other choices are unchanged. Never ask the clinician to edit JSON.
4. With approval, restore dependent presets first and the earlier base last. Verify each restored copy and the saved choices. On failure stop, undo only this operation's verified changes from backups and report any unresolved difference. Keep the heading backups for a later approved upgrade. Never overwrite subsequent edits.
