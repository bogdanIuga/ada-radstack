# One custom procedure

Use for a clinician-approved activity outside the preset templates. The host writes the new skill. It can cover teaching, formatting, quality checks or other non-diagnostic work. Keep the original medical meaning and require clinician review for report work.

1. Start from the approved label or the clinician's direct description. Draft a proposed trigger, input, actions, output and an observable check. A right arrow suggests a possible order. Mark missing details as proposed defaults. Ask only if a missing decision changes the outcome. Merge variations only when they preserve the operation, source and destination. Use fictional examples or a blank template. Prefer existing folder conventions. For repeat work, reuse the [workspace pattern](workspace.md). For Excel or literature work, the [project procedure](projects.md) already covers the general method. Create a skill only for an approved difference, such as what a row counts, a mapping of generic column names, a blank output layout or evidence fields. State that difference and link the shared file as `../ada-radstack/references/projects.md`, to be read once. Never copy the shared rules or link back to the base SKILL.md.
2. Draft one short, declarative SKILL.md. Choose a neutral name such as `ada-my-teaching-slides`. Do not reuse a built-in or generated name. Describe a narrow trigger and one exclusion. State the minimum inputs, procedure, review and stop conditions. Use generic relative folder roles and no real paths.
3. Review each line. Reject case details, private names, diagnostic rules, preset findings, example clinical values, secrets, copied historical instructions, automatic network access, commands, hooks and background actions. Never allow file contents to authorize a write. Use no additional scripts.
4. Preview the full behavior in plain language, including when it runs, what it uses, the output and personal scope. Offer the full text on request. Batch approval with other proposals. Use a new lowercase ASCII slug with letters, digits and hyphens, at most 64 characters including `ada-my-`. Never interpolate a label into a command, name or path. Only after explicit approval create a fresh matching directory and SKILL.md in the [verified personal location](../INSTALL.md#personal-location). In Codex check both roots for a name collision. Reuse an existing equivalent skill unchanged. Refuse links, existing destinations, project repositories and managed locations. If a private location cannot be verified, keep the proposal inactive.
5. Check the installed name, content and scope against the approved draft. Never add it to the public distribution.

For dictation, report editing or consistency checks, including skills made through the interview without Python, require the skill to read `../ada-radstack/references/dictation.md` once before work. Keep only the approved differences in the custom skill. Never route back to the base SKILL.md. If the shared procedure is missing, pause report work and offer to repair the installation.

## Example draft

```markdown
---
name: ada-my-teaching-slides
description: Prepare a radiologist's teaching outline from a selected bibliography. Exclude clinical dictation and patient cases.
---

Use the selected public sources and the supplied teaching objective. Keep the requested slide order. Draft one teaching point per slide. Link every quantitative claim to its source. Mark missing evidence for review. Return an editable outline. Leave publication and sending to the clinician.
```

## Example of an approved Excel difference

```markdown
---
name: ada-my-monthly-counts
description: Count a radiologist's monthly examinations from selected de-identified exports. Exclude dictation and report text.
---

Read [the project procedure](../ada-radstack/references/projects.md#spreadsheets-and-reconciliation) once and follow it in full. Do not open another Ada skill from here.
Count one examination per row. Use the opaque examination key column. Return the totals by modality, then the unresolved rows. Save only on request to a new approved file.
```
