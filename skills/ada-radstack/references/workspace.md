# Resuming a repeat project

Use this ICM pattern only for requested nonclinical project organization, aggregate reporting or approved research. Routine dictation leaves no workspace state. Work inside the selected project. Never reorganize an existing clinical directory automatically.

## Start

Map the user's current folders first, within the authorized scope. Leave existing paths in place. If no suitable structure exists and the user wants a reusable workflow, create the smallest relevant subset of this layout. Use relative links. Give each folder one job.

```text
CONTEXT.md
rules/
periods/YYYY-MM/
  01-sources/
  02-reconcile/
  03-output/
```

Use [the context template](../assets/context.md) for the project and any stage that needs independent resumption. Replace the sample fields. Keep stable column definitions, unit of counting and reusable empty templates in rules. Keep each period's products separate. Refer to authorized sources in place. If a local AGENTS.md is requested, keep it a short map to CONTEXT.md and preserve existing instructions. Never store patient names, identifiers, report text or sensitive paths in Markdown.

## Run and resume

1. Read only the project map, current stage instructions, applicable rules and latest check. Confirm the requested period. A new period starts from empty outputs.
2. Each completed stage leaves an inspectable output and a `check.md` based on [the check template](../assets/check.md). Record the input versions, rule version, check performed, actual result and next step. Use opaque aliases and approved revision labels. If versions are unreliable, recheck the inputs before reuse.
3. On resumption verify that the files still exist and that input, rule and output versions match. Treat missing evidence or changed inputs as stale. Restart at the earliest affected stage. Invalidate dependent checks. Retain prior outputs separately until the replacement passes.
4. Stop the affected stage and all dependent work on failed reconciliation or any unresolved decision that changes the result. Finish independent authorized checks. Record the missing input or decision and the next step for resumption. Never mark an unperformed or inconclusive check as passed. After success, point to the output and summarize any remaining limitations.
