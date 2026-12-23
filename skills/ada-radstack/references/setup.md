# One guided setup

Use this short interview when the clinician prefers no history or wants to change a setting. For [guided discovery](learn.md), reuse the preference and activation steps without repeating the interview. Never ask the clinician to run a terminal command or install software.

If Python 3.10+ is unavailable, skip helper commands. Ask for one recurring task and how the result should look. Draft [one personal skill](custom.md) from that answer. Preview it for approval and install it using the host's file tools when permitted. Explain that folder overrides require the profile helper. Do not claim to have analyzed history. Finish with [check activation](#check-activation).

## Learn the workflow

Use only the installed profile helper for saved preferences. If it cannot run, say that the saved settings could not be checked. Never open profile files directly or infer that a setting is absent.

1. Read saved preferences for the active directory with `show --scopes` if available. Respect the current personal skill. Ask only what is missing, for example “Cum dictezi de obicei și cum vrei să arate rezultatul?” Accept an answer without examples. If asking for a sample, request fictional or de-identified text. Never enumerate folders, read history or search for reports.
2. With permission, inspect the specific blank templates or synthetic before/after pairs they select. Compare heading order, verbatim vs edited style, language and diacritics. If the clinician names headings such as “Aspect CT, Concluzii, Recomandări”, match them to the [available headings](#preference-commands) and confirm the order. Save only the headings, never text beneath them. Discard sample facts. Infer only presentation. Keep language on auto unless explicitly chosen. Confirm exceptions instead of inferring them from a folder name. If no examples are available, use the synthetic example in [dictation](dictation.md).
3. Use [the same preview and approval](learn.md#4-preview-and-approve) without discovery. If the clinician asks for a lasting change to when drafting starts, preview the dictation preset and [install it after approval](learn.md#5-install-and-hand-back-control). The profile helper stores only formatting. Preserve existing compatible choices during a change. Do not store free text, sample reports, file paths or clinic names. If a preference or heading cannot be encoded, say so and offer the closest available heading or a blank layout for this conversation. Accept a wording preference only when it cannot change clinical meaning, and keep it for this conversation. Never save a default finding.
4. Save only the approved settings. State that saved formatting applies to both apps on this OS account. For a folder choice, say that it covers only that exact folder. Subfolders, a copy or a moved folder use the general style, for example “Setarea e valabilă doar pentru acest folder. Subfolderele folosesc stilul general.” Set defaults first, then only the differing fields for each selected folder. To restore inheritance for one choice, use `reset --folder . --field layout` with the approved field. Repeat `--field` for multiple choices in one command. Reserve an unqualified reset for an explicitly requested full reset. Verify each scope with `show --scopes` and the effective style with `show --saved-only` from the intended folder. Report any scope that could not be saved.
5. Apply the optional routing rule only if approved. [Check activation](#check-activation) once. No recurring onboarding prompts.

## Preference commands

Replace `<skill>` with the installed directory. On Windows, `py -3` can replace `python`. Use a trusted Python runtime and quote paths as single arguments. Use the actual authorized folder as the working directory and `.` for the folder where possible. Do not interpolate dictated content into commands.

```text
python -I "<skill>/scripts/profile.py" show
python -I "<skill>/scripts/profile.py" set --default --layout sections --language auto --headings standard --diacritics auto
python -I "<skill>/scripts/profile.py" set --default --order aspect-ct,concluzii,recomandari
python -I "<skill>/scripts/profile.py" set --folder . --layout narrative --headings none
python -I "<skill>/scripts/profile.py" show --folder .
```

| Field | Allowed values |
| --- | --- |
| language | auto, ro, en, fr, de, es, it |
| layout | sections, narrative, verbatim |
| headings | standard, short, none |
| diacritics | auto, on, off |
| order | two to six names from the next table, separated by commas without spaces |

| Section | Names for `order` |
| --- | --- |
| indication | indicatie, date-clinice |
| technique | tehnica, protocol |
| comparison | comparatie, examinari-anterioare |
| findings | descriere, aspect-ct, aspect-rmn, aspect-irm, aspect-ecografic, aspect-radiologic, rezultat |
| impression | concluzii, concluzie, impresie |
| recommendations | recomandari, recomandare |

Use each section at most once. A section name on its own, such as `findings`, keeps the usual heading in the draft's language. The helper shows the full headings with diacritics. Setting `order` also selects the sections layout and replaces `headings` in that scope. Setting `headings` replaces `order`. A folder choice of either kind overrides the other kind from the defaults. To undo an order and its layout, reset both `order` and `layout`. An Ada copy from before this field rejects the whole saved profile, so if Ada is installed in both apps, update both before saving an order.

Use only the requested flags. `show` includes built-in defaults. `show --saved-only` omits those defaults so a personal skill can fill the gaps. `verbatim` preserves source language and spelling. Omit headings for narrative and verbatim. Working directory means the open project folder unless the user explicitly names another. An override applies to that exact resolved path. Subfolders, moved folders and new folders use defaults unless configured separately. Keep the helper's data under `~/.ada-radstack/`, outside the skill, public repository and case folders. The SHA-256 filename is a stable path key, not encryption. A shared OS account shares these preferences.

## Optional automatic routing

Use ordinary skill discovery by default. In Codex, unless already active or declined, offer this as a separate choice in the same preview. “Vrei să folosesc Ada automat pentru dictări, verificări și proiecte de radiologie în toate conversațiile noi din Codex? Celelalte activități rămân neschimbate.” Explain that this adds a personal instruction across projects. Show [the exact rule](../assets/routing.md) only on request. Require explicit agreement for this item. Never change CLAUDE.md, host memory or enabled flags. If declined, use normal skill discovery. A skill cannot guarantee routing.

Use the active Codex home, `CODEX_HOME` or `~/.codex`. Choose a nonempty `AGENTS.override.md` before `AGENTS.md`. If neither is nonempty, use `AGENTS.md`. Never create an override that masks other guidance. Do not follow links or edit managed files. Check the existing instructions and markers. When the block is identical, do nothing. Keep an existing rule unless asked to update or remove it. Only an exact match to the current block or the [original rule](https://github.com/bogdanIuga/ada-radstack/blob/c818931068e75d994fc0b136ed99580277ccdc22/skills/ada-radstack/assets/routing.md) qualifies for an approved replacement or removal. If the prior version cannot be verified or markers are incomplete, duplicated or edited, leave the file alone. When no block exists, append exactly the marked block on new lines after approval. Preserve encoding and verify that the block appears once and other instructions are unchanged. If writes are unavailable, explain this and keep explicit activation available. Start a new chat for the updated rule.

## Check activation

Use this at the end of setup, after installation and for an explicit status request. It is read-only. Do not scan history, ask for a sample, change settings or run a second host process.

1. Check the current host's available skills for `ada-radstack` and the personal skills just approved. On a standalone status request include the visible `ada-my-*` entries. Use the host's native refresh if exposed, such as Codex `skills/list` with `forceReload` for the working directory. Otherwise use the current skill catalog. Match names, enabled state and personal scope or installed paths when available. Stop on duplicates or an unexpected source. Respect disabled and managed skills.
2. Distinguish files saved on disk from skills actually listed by the host. A matching file, a global rule or an explicit mention cannot prove automatic activation. If the catalog is unavailable or stale, say visibility is unconfirmed and suggest one fresh chat. Never install a second copy, start onboarding again or enable a disabled skill to make this check pass.
3. Give one short handoff in the clinician’s language. Mention a fresh chat if a global rule changed. On partial success name the missing activities in plain language. Do not suggest invoking a missing skill. For a status request report availability only. At first setup, before inviting dictation, give this one-time reminder if not yet shown. “Ada este disponibilă. Încearcă o dictare fictivă sau anonimizată. Folosește date identificabile doar într-un mediu aprobat de instituție.” Adapt the first sentence to actual availability. Offer one optional fictional example the clinician can paste, such as “Dictez ecografie. Chist renal drept de 12 mm. Concluzie, chist renal drept.” Add the fallback for this host once, “Dacă Ada nu pornește singură, scrie $ada-radstack înaintea textului” in Codex or `/ada-radstack` in Claude Code. A correct reply shows that Ada answered this time. It does not prove automatic use later. End the first-setup handoff with this hint, without a question. “Pentru o problemă sau o idee, scrie «Feedback pentru Ada Radstack» într-un mesaj separat și spune-mi ce ai schimba.” Never repeat this handoff during dictation.

## Updates and removal

A one-off correction applies to the current draft. On an explicit request to remember a style, preview the smallest preference change and scope. No background learning. To forget a single preference, use `reset --folder . --field NAME` or `reset --default --field NAME` with the specific field. Omit `--field` only on an explicit request to clear every choice in that scope. Resetting defaults leaves folder overrides. To undo the last update of a generated personal skill, follow [restore](learn.md#5-install-and-hand-back-control). To update Ada itself, follow [the update steps](../INSTALL.md#update-an-existing-copy). For removal, remove only an intact approved routing block. Do not delete the instructions file. Explain how to remove remaining preferences, the kept previous versions under `~/.ada-radstack/previous/` and the skill separately. Removing Ada does not delete the host's conversation history. Never touch reports during removal.
