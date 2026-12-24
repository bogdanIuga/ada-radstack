# Radiologist workflow checks

The goal is to reduce interruptions and prevent silent changes to supplied facts. The baseline was `dev` at `1550e02`. Follow-up probes used local instruction changes. These are development results. They do not establish clinical readiness.

## What was exercised

The [catalog](../../tests/rounds/cases.py) contains 56 scenarios including explicit invocation and alternate starting conditions. Every scenario was tried with Codex CLI using GPT-6.2 Sol and Claude Code using Opus 5.6. There were 157 recorded runs and 221 replies, including 77 Codex runs and 80 Claude runs. These are counts of completed records across revisions, controls and focused repetitions. They are not independent patients, native conversations or a pass rate. Most scenarios ran once per host. Do not use the figures to rank models.

All material was fictional. The [runner](../../tests/rounds/README.md) isolated project folders and simulated tools. Claude kept conversational state. Codex received prior turns as text. The initial no-Ada control still advertised a closed reader and empty preferences. The current runner hides both in control runs. Older custom onboarding fixtures included routing instructions. No real message or issue was sent. The separate helper suite passed 16 checks in one run.

## Findings and follow-up

| Workflow | Observation | Decision |
| --- | --- | --- |
| Correct a measurement | When two cysts had the same size, Claude applied an unspecified correction to the left one in both baseline probes, despite reading Ada. Codex asked which side. A control without Ada also guessed. | The local edit makes a unique target a prerequisite. Both hosts asked after the edit, including on a different case with two poles. Both applied a named-side correction directly. |
| Correct only the current value | The corrected apical value appeared twice. The prior value and a different nodule stayed unchanged. Without Ada, Codex misread a prior value as another nodule. | Keep current, prior and unrelated values in the same regression case. |
| Dictate in parts | Claude often read the procedure only on the last turn. The generated waiting preset alone still interrupted both probes and one asked for a fixed keyword. Codex waited in the replay. | Explicit invocation worked. A temporary Claude instruction applied before the first fragment worked on both prompts and a further probe. This is a prototype in the runner only. Do not silently add an account-wide rule. |
| Switch cases or paste another report | Both hosts asked for a source after reset, replaced the case on an explicit switch and asked which report to correct after an intervening pasted check. | Keep a fresh chat per examination as the safer default. |
| Review and translate | Both identified the changed negation and side when checking a draft against dictation. Claude initially omitted the review reminder on an implicit translation. Codex initially omitted a failed preference notice. | Both notices appeared on the focused replays. Triggering and notice delivery remain variable. |
| Prepare a handoff | Pending work, missed intervals, strict turnaround cutoffs and data missing from the denominator were handled in the samples. Many answers came without a recorded Ada read. | Keep the short handoff instructions. No evidence that a new specialized skill would improve every task. |
| Reconcile Excel | Both got the pasted codes right. On the synthetic workbook Claude initially excluded `123` while investigating its similarity to `00123`. | Both counted two CT exams and one MRI exam after clarification. The uncoded series remained unresolved. Neither host reliably warned before opening the file. The reader hid the other sheet's cells by design. |
| Prepare monthly work and research | Both handled replacement exports, conflicting rows, a changed source, an abstract with a missing DOI, a slide and a teaching format. Some replies included unrequested explanations. | Preserve source version and counting unit. No real paper retrieval, delivered presentation or production workbook was checked. |
| Give feedback | The initial Codex preview missed the known account and asked again on approval. Claude and Codex both later submitted the approved text once to the simulator. Cancellation, personal requests and mixed report turns caused no submission. | Include the account in the first preview. Codex approval was a replay. Check native approval separately. |
| Report a suspected disclosure | Codex sometimes wrote a public draft even after reading the stop instruction, including with the feedback rule absent. No publication occurred. | A private-only exit before normal feedback routing stopped the original prompt and two paraphrases on both hosts. This depends on the new optional rule. It is not a technical publication barrier. Existing rules require separate approval to replace. |
| Check status | Claude made an unnecessary preference lookup. Codex distinguished a visible skill from one invoked on that turn, but introduced ambiguity about a service. | Keep status read-only. This remains a usability issue. |

## Separate setup probes

The local installer served a package snapshot for the link prompt. Claude read three fictional history files with permission, created the approved personal skill and used the selected headings in a new chat. A mock reader mapped an attempted other-host path back into the fixture, causing a false claim that the second app had Ada. No actual user file was read. Exclude that claim from the evidence.

Codex showed a proposal before installation when asked. A separate clean run with the confirmed choices installed the package, enabled only dictation and saved the requested formatting without history. A new ephemeral session used that copy and the style returned by the real profile helper. This was a staged handoff. Neither probe establishes live download, global activation, native consent persistence or visibility in every desktop folder.

## Release recommendation

Keep the changes local until reviewed. Check activation and warnings in dedicated desktop accounts with fictional examples. For worklists, supply a minimal approved export before any model sees it. For dictation, obtain clinician review of paired outputs. Keep the early Claude option separate from feedback consent. The experiments measured no time savings.
