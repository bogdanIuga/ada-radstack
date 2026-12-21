# One guided setup

This is the interview path for `$ada-radstack setup` in Codex or `/ada-radstack setup` in Claude Code. Use [personalization](learn.md) only on request. Do not ask the clinician to type commands or install software.

If Python 3.10+ is unavailable, skip all helper commands. Ask for one recurring task and how the result should look. Draft [one personal skill](custom.md) from that answer. Preview it for approval and install it using the host's file tools when permitted. Explain that folder overrides require the profile helper. Do not claim to have analyzed history.

## Learn the workflow

1. Read saved preferences for the active directory with `show --saved-only`. Also account for the active personal skill. A global default will work across existing and future folders. Ask once how the clinician normally dictates, where formatting differs and whether to use an empty template or a made-up example. Offer to use the current folder and no sample. Ask only for undecided choices. If several folders are named, use exactly those directories. Do not enumerate the home directory, read chat history, open patient records or search folders for examples.
2. With permission, inspect the specific blank templates or synthetic before/after pairs they select. Compare heading order, verbatim vs edited style, language and diacritics. Discard sample facts. Infer only presentation. Keep language on auto unless explicitly chosen. Confirm exceptions instead of inferring them from a folder name. If no examples are available, use the synthetic example in [dictation](dictation.md).
3. Show a short preview using fictional content. Explain defaults, exceptions, and the optional global rule below in plain language. Confirm the scope of any writes together. Do not store free text, sample reports, file paths or clinic names. If a preference cannot be encoded, say so and offer a blank layout for the current conversation. Never promise that a custom template was saved.
4. Save the approved defaults and then only the differing fields for each selected folder. Run writes sequentially. Check each resulting configuration with `show` from the intended folder or `show --folder PATH`. Report any scope that could not be saved. If a previous override must return to inheritance, explain that resetting that folder clears all its overrides, obtain consent, reset it and set only remaining exceptions.
5. Apply the optional routing rule only if approved. Close with one short sentence about what is active, where it applies and whether a fresh chat is needed. No recurring onboarding prompts.

## Preference commands

Replace `<skill>` with the installed directory. On Windows, `py -3` can replace `python`. Use a trusted Python runtime and quote paths as single arguments. Use the actual authorized folder as the working directory and `.` for the folder where possible. Do not interpolate dictated content into commands.

```text
python -I "<skill>/scripts/profile.py" show
python -I "<skill>/scripts/profile.py" set --default --layout sections --language auto --headings standard --diacritics auto
python -I "<skill>/scripts/profile.py" set --folder . --layout narrative --headings none
python -I "<skill>/scripts/profile.py" show --folder .
```

| Field | Allowed values |
| --- | --- |
| language | auto, ro, en, fr, de, es, it |
| layout | sections, narrative, verbatim |
| headings | standard, short, none |
| diacritics | auto, on, off |

Use only the requested flags. `show` includes built-in defaults. `show --saved-only` omits those defaults so a personal skill can fill the gaps. `verbatim` preserves source language and spelling. Omit headings for narrative and verbatim. Working directory means the open project folder unless the user explicitly names another. An override applies to that exact resolved path. Subfolders, moved folders and new folders use defaults unless configured separately. Keep the helper's data under `~/.ada-radstack/`, outside the skill, public repository and case folders. The SHA-256 filename is a stable path key, not encryption. A shared OS account shares these preferences.

## Optional automatic routing

Offer this only in Codex, including when Python is unavailable. In Claude Code rely on normal skill discovery or explicit invocation. Do not change CLAUDE.md or host memory. Explain that the optional Codex rule applies to future chats across projects. Show [the exact rule](../assets/routing.md). If declined, rely on implicit selection or explicit invocation. A skill cannot guarantee routing.

Use the active Codex home, `CODEX_HOME` or `~/.codex`. Choose a nonempty `AGENTS.override.md` before `AGENTS.md`. If neither is nonempty, use `AGENTS.md`. Never create an override that masks other guidance. Do not follow links or edit managed files. Check the existing instructions and markers. When the block is identical, do nothing. If markers are incomplete, duplicated or edited, show the issue and leave the file alone. Otherwise append exactly the marked block on new lines after approval, preserving all other content and file encoding. Verify the block is present once and other instructions are unchanged. If writes are unavailable, explain this and keep explicit activation available. Start a new chat for the updated rule.

## Updates and removal

A one-off correction applies to the current draft. On an explicit request to remember a style, preview the smallest preference change and scope. No background learning. To forget a style, use `reset --folder .` or `reset --default` for the requested scope only. Resetting defaults leaves folder overrides. For removal, remove only an intact approved routing block. Do not delete the instructions file. Explain how to remove remaining preferences and the skill separately. Never touch reports during removal.
