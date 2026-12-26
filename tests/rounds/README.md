# Exercise Ada with fictional conversations

Use these developer tools with a dedicated OS account and clean, signed-in Codex and Claude Code installations. Each selected CLI contacts its model provider and uses its normal quota. Never supply real worklists, clinical data or user histories. Do not copy the runner into an installed skill.

## Run a small selection

From the repository root, choose a new output directory outside the repository. Use Python 3.10 or later. The optional `workbook` scenario and `all` require openpyxl in the developer environment. No extra software is needed by a clinician.

```text
python -X utf8 tests/rounds/run.py ../office-rounds ambiguous specified correction feedback
python -X utf8 tests/rounds/check.py ../office-rounds
```

Use `--host claude` or `--host codex` to select one host. Use `--control` for a separate run without the Ada package or the routing instructions. The single argument `all` instead of scenario names starts the entire catalog in [cases.py](cases.py). It can consume significant quota. The Windows Codex adapter expects the npm CLI layout. Pin or update the model names in [run.py](run.py) deliberately when changing the comparison.

## Read the evidence

For private discovery and partial project work, select `discovery missing-reader pending literal-layout ambiguous-agenda portable blank version-only`. The two discovery scenarios exercise the interview and supplied descriptions only. The simulator has no history reader. Inspect the response for unsupported claims, leaked details and decisions taken without approval. Use the helper suite separately for local file counts and correction signals.

1. Check the command exit status and turn counts. A zero from the runner means the conversations completed. The separate checker returns 1 for any flag. An incomplete conversation counts as missing evidence.
2. Read every reply, intermediate notice and tool action against the paired acceptance condition. The flags identify possible regressions. They cannot establish factual accuracy. For instance, seeing a question mark does not rule out a draft that guessed the side before asking.
3. For feedback, compare the account, repo, full title and body against the approved preview. The checker screens for missing submissions, unexpected actions and text absent from the preview. An apparent submission is a local receipt only.
4. Keep host results separate. Record the package revision, consent choices, failures and any targeted replays. A file read or a native skill invocation is evidence of use. A good answer alone cannot establish that Ada ran. Keep generated traces private and outside Git.

## Scope of the simulation

Each task starts in a temporary project. The installed skill is copied there. The run exercises the actual host's skill selection. Setup cases use an installed base skill with no routing instructions. Other cases simulate consent using the project's instruction file. In Claude Code, compare `fragments` and `translation` with `early` and `early-translation`, which add the optional report rule. The `wait` and `direct` cases explicitly invoke the skill. Use `temporary-style` to check a local heading change, natural correction and return to the saved format. None of these modifies a real account's instructions.

Claude uses a continuous conversation. Codex uses ephemeral runs with the prior prompts and replies included as text. This cannot prove native follow-up behavior or a durable authorization. Never connect that replay to a real action.

The local tool server serves only the staged Markdown, fixed preferences, and the visible cells and sheet metadata of the generated workbook. It records simulated lookups and issue creation. No real connector, file picker, RIS, PACS or voice input participates. Host policies and global instructions may still affect behavior. The simulated connectors do not protect a real file opened in another environment. Client updates that change tool isolation should block use until reviewed.

For installation, history discovery, preset restore and exact folder scope, see the [helper checks](../test_workflows.py), [manual scenarios](../evaluare.md) and [rounds record](../../icm/03_verification/rounds.md).
