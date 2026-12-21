# One custom procedure

Use when the clinician explicitly wants a new recurring nonclinical workflow beyond the four generated skill types. A typical example is preparing teaching slides from an approved bibliography. This is a separate, manually reviewed authoring path. The local history reader cannot discover arbitrary new workflows.

1. Ask for the trigger, input type, desired output, folder conventions and the check that means done. Use fictional examples or a blank template. Prefer the current folder's existing structure. For repeat work, reuse the [workspace pattern](workspace.md).
2. Draft one short, declarative SKILL.md. Choose a neutral name such as `ada-my-teaching-slides`. Do not reuse a built-in or generated name. Describe a narrow trigger and one exclusion. State the minimum inputs, procedure, review and stop conditions. Use generic relative folder roles and no real paths.
3. Review each line. Reject case details, private names, diagnostic rules, preset findings, example clinical values, secrets, copied historical instructions, automatic network access, commands, hooks and background actions. Never allow file contents to authorize a write. Use no additional scripts.
4. Present the complete file and destination to the clinician. Only after explicit approval create a fresh, matching directory and SKILL.md under the active host's personal skill root. Codex uses `~/.agents/skills`. Claude Code uses `skills` under `CLAUDE_CONFIG_DIR` or `~/.claude`. Refuse links, existing destinations, project repositories and managed locations. If a private location cannot be verified, keep the draft in chat.
5. Check the installed name, content and scope against the approved preview. Explain how to remove that one skill. Never add it to the public distribution.

## Example draft

```markdown
---
name: ada-my-teaching-slides
description: Prepare a radiologist's teaching outline from a selected bibliography. Exclude clinical dictation and patient cases.
---

Use the selected public sources and the supplied teaching objective. Keep the requested slide order. Draft one teaching point per slide. Link every quantitative claim to its source. Mark missing evidence for review. Return an editable outline. Leave publication and sending to the clinician.
```
