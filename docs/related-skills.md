# Five public skills for radiology reporting

This ranking prioritizes a radiologist who dictates text in several folders. The selection criteria were fit with dictated reports, attention to clinically important wording, and how easily a pattern transfers without connecting to a clinical system. I reviewed the linked skill instructions. The links follow each project's current branch, so their content can differ from what was reviewed. The ranking is one editor's opinion. The order reflects workflow fit, not clinical performance, download statistics or endorsements.

| Rank | Skill | Pattern worth using | Boundary in Ada |
| --- | --- | --- | --- |
| 1 | [structuring-radiology-reports · OpenMed](https://github.com/maziyarpanahi/openmed/blob/master/skills/structuring-radiology-reports/SKILL.md) | Associate a measurement, side and prior comparison with the right finding. | No named-entity model or automatic coding. Preserve only supplied facts. |
| 2 | [structured-reporting · aizech](https://github.com/aizech/clinical-skills/blob/main/skills/structured-reporting/SKILL.md) | Map free text into sections using a template. | Ignore example findings and never infer a classification. |
| 3 | [radiology-report-analysis · aizech](https://github.com/aizech/clinical-skills/blob/main/skills/radiology-report-analysis/SKILL.md) | Separate findings from impressions and identify prior measurements. | Ask about incompatible statements. Leave interpretation to the radiologist. |
| 4 | [report-quality-review · aizech](https://github.com/aizech/clinical-skills/blob/main/skills/report-quality-review/SKILL.md) | Compare report completeness and discrepancies against a defined scope. | Check the selected draft against its source. No archive monitoring. |
| 5 | [ai-report-assist · aizech](https://github.com/aizech/clinical-skills/blob/main/skills/ai-report-assist/SKILL.md) | Place review between speech transcription and use of the report. | Accept text from the existing dictation system. No microphone, PACS access or automatic submission. |

These are reading references. Installing Ada installs none of them. Skill examples sometimes assume a vendor, a particular reporting standard or an available clinical record. Verify those assumptions before considering a separate deployment.

For an imaging research manuscript, [radiology-reporting](https://github.com/huang-sir1/radiology-skills/blob/main/radiology-skills/skills/radiology-reporting/SKILL.md) focuses on study reporting guidelines. That is a different task from drafting an examination result.
