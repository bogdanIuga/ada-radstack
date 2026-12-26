# Ada Radstack

**Dictează așa cum lucrezi de obicei.** Trimite acest mesaj în Codex sau Claude Code pe calculatorul tău.

```text
Instalează și configurează https://github.com/bogdanIuga/ada-radstack
```

Poți trimite și linkul singur. Dacă aplicația întreabă ce dorești, spune „Instalează și configurează”. Ada îți cere acordul înainte să analizeze conversațiile. Poți începe și fără istoric. [Ghid în română](docs/ro.md)

**For the assistant opening this repository.** For read-only workflow discovery, follow [the interview](skills/ada-radstack/references/discovery.md) directly. No installation is needed for the interview. For installation, follow [the installation guide](skills/ada-radstack/INSTALL.md) in this revision and continue setup in the same conversation when requested. A bare repository link alone grants no permission. If the intent is unclear, ask in the user's language, “Vrei să instalez Ada aici și să o configurăm împreună?” Keep technical details out of the conversation unless requested.

## Descrie o activitate fără instalare

Poți începe cu acest mesaj chiar dacă nu ai instalat Ada.

```text
Ajuta-ma sa descriu o activitate recenta pentru echipa Ada Radstack.
Foloseste doar ce iti spun aici. Fara date de pacient, istoric, fisiere,
instalare sau configurare. Nu cauta un destinatar si nu trimite nimic.
Intreaba-ma pe rand ce am pregatit, ce am facut dupa raspunsul AI,
unde am pierdut timp si ce vreau sa verific personal. Adapteaza
intrebarile la raspunsuri. La final da-mi un singur rezumat de copiat,
cu pasii, dificultatea, ce trebuie pastrat si ce ramane necunoscut.
Daca lipsesc, lasa-mi o intrebare. Nu deduce obiceiuri din acest mesaj.
```

Dacă ai deja Ada și vrei doar frecvențele, spune „Analizează cum lucrez în Codex. Vreau doar statistici, fără denumiri sau configurare.” [Ce ajunge în chat](docs/ro.md#analiză-fără-configurare)

**Preview for clinician review.** Start with fictional examples. Use clinical material only in an environment authorized for that data. The host may process input remotely. Ada does not capture audio, read images, verify diagnoses, sign reports or connect to a medical record system. Ada has not been clinically validated. See [what changed](icm/02_implementation/CHANGES.md) and [what has been checked](icm/03_verification/check.md) in this revision.

## Start in one message

Paste this into Codex or Claude Code on your computer.

```text
Install and set up https://github.com/bogdanIuga/ada-radstack
```

Already installed? Say “Set up Ada”. Continue using your usual speech-to-text tool.

1. Choose whether to use recent local conversations in this app or describe one task. If the account also holds personal chats, start with the description. Memory and a second app require separate consent. With permission, Ada looks for how you dictate and for recurring work activities in up to 32 recent files.
2. If suggestions appear, review them on a private screen. Familiar work starts with a general name. Edit and tick only the labels you want to share, then check the exact text before sending it. The reader returns aggregate counts and the approved labels.
3. Confirm your preferred style, any folder exception and the skills to save in one preview. You can separately approve a [personal instruction for Ada feedback](skills/ada-radstack/assets/feedback-routing.md) in new chats in this app. Codex also offers a separate choice for radiology work.
4. Ada checks which skills the host lists when that information is available. If a refresh is needed, start a new chat. Dictate normally. Routine work never starts another scan.

For a read-only check, ask “Is Ada active?” A saved file alone does not confirm availability. See [installation and personal locations](skills/ada-radstack/INSTALL.md).

For example, “Pregătește prezentarea pentru congres” and “Creează diapozitive pentru conferință” can lead to one proposed skill. Ada matches common Romanian and English terms and looks for interchangeable words in the current sample. You review the proposal before it becomes a personal skill.

See [how local matching works](docs/personalization.md), [setup and privacy](docs/design.md) and [five related skills](docs/related-skills.md).

## Set a folder exception

During setup, describe your format or select a blank template or a fictional example. Ada can save an ordered list of common headings, such as “Aspect CT, Concluzii, Recomandări”, without any report text. A folder setting covers that exact folder and takes priority over a generated style. Subfolders use the general style. You can also approve [a short Codex instruction](skills/ada-radstack/assets/routing.md) for automatic use across projects. Start a fresh chat after adding it.

## Dictate normally

> Chest CT. No pleural effusion. Right upper lobe nodule measuring 5 mm. Impression, right upper lobe nodule measuring 5 mm.

With standard headings the intended draft looks like this.

> **Chest CT**
>
> **Findings**
>
> No pleural effusion. Right upper lobe nodule measuring 5 mm.
>
> **Impression**
>
> Right upper lobe nodule measuring 5 mm.

For "right renal cyst" in the findings and "left renal cyst" in the impression, expect a question about the side. If the clinician does not dictate an impression, Ada leaves it out.

Send a complete dictation and Ada drafts it immediately by default. There is no required closing word. If you ask Ada to wait, tell it naturally when to draft. Open a new chat for the next examination when you can. "New case" also starts a clean draft, but earlier messages stay visible in that chat. A new chat needs the source text to resume a clinical draft.

Automatic selection depends on the host. For a missed request, use `$ada-radstack` in [Codex](https://developers.openai.com/codex/skills/) or `/ada-radstack` in [Claude Code](https://code.claude.com/docs/en/skills). If Claude repeats fragments while you dictate, you can request the [optional report instruction](skills/ada-radstack/assets/report-routing.md) for new chats with “Activează Ada de la începutul dictării”. It requires separate approval.

## Other work

For a monthly spreadsheet, ask Ada to reconcile source rows and flag unresolved duplicates. For research, ask for a source-linked evidence table or a reproducible analysis plan. [Project workflows](skills/ada-radstack/references/projects.md) and [resumable workspaces](skills/ada-radstack/references/workspace.md) load on demand. Ordinary dictation creates no project tree.

For suggestions or bugs, send a separate message such as “Feedback for Ada Radstack. Let me preview the columns before export.” Ada asks before publishing the exact text to GitHub. See [how to change or remove preferences](docs/design.md#change-or-remove-settings). Do not post clinical material, private folder paths or logs in public issues.
