# Development workflow

A change passes through three stages. Start at the first missing or stale output. Follow [ICM](https://github.com/RinDig/icm-architect) using numbered stages for development and stable paths for the package. This map never becomes a setup step for a radiologist.

| Stage | Contract | Output |
| --- | --- | --- |
| 01 Review | [Scope](icm/01_review/CONTEXT.md) | [Prioritized evidence](icm/01_review/REVIEW.md) |
| 02 Implementation | [Scope](icm/02_implementation/CONTEXT.md) | [Change record](icm/02_implementation/CHANGES.md) and the Git diff |
| 03 Verification | [Scope](icm/03_verification/CONTEXT.md) | [Checks and remaining work](icm/03_verification/check.md) |

## Scope and status

Stable sources remain in [skills/ada-radstack](skills/ada-radstack/SKILL.md), [docs](docs/design.md) and [tests](tests/test_workflows.py). Keep those paths because installation and relative links consume them. Leave active records beside their stage contracts. Git retains prior versions, so a separate archive and copies of the package are unnecessary. This is a single change sequence. Add another stage or template only when its job exists.

A new revision invalidates affected checks. Carry over earlier evidence only when explicitly labeled. Keep generated personal skills, history, machine paths, credentials and case data outside this repository. Only the skill directory ships to clinicians.
