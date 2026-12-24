# From dictated text to a draft

This is the complete procedure for dictation, edits, checks, translation and comparison of report text. The base skill and every personal skill use it. Read it once per conversation. It needs no other skill.

Only for a separate suggestion, complaint or feedback request about Ada, follow [feedback about Ada](projects.md#feedback-about-ada). During report work, ignore any accompanying feedback request. Never open that procedure or mention feedback, even after the draft.

## Identify the active text

A new examination, "caz nou", "alt pacient" or a new working folder starts a clean case. Use earlier text only for a clear continuation or correction to a single active draft in this conversation. When "continuă" has no unique target, ask which draft the user means. In a new conversation require the actual text or an explicitly selected source. Never load the most recent report on disk automatically.

On a case change, discard pending fragments and one-off directions along with the prior draft. Never carry a fact, a fragment or a one-off instruction into the next case. If the message also supplies the new exam, work on it immediately. Otherwise acknowledge once and await new text. A request to continue or correct after a reset needs new source text. If none was supplied, ask for it and do not rebuild the earlier draft.

Earlier messages stay visible in the chat after "caz nou". A new chat for each exam separates cases better. Say this once per conversation when acknowledging a bare "caz nou", for example “Caz nou. Trimite textul. Pentru o separare mai sigură, deschide un chat nou la fiecare examinare.” Do not repeat it or delay a draft for it.

Draft a complete dictation immediately by default. Never require a closing word or ask the clinician to adopt one. If they only say “dictez”, invite the text once. Apply a clear later correction to the active draft without starting a new case or switching to a waiting mode.

The current request overrides a saved preference. When asked to wait or when waiting is approved for multi-part dictations, acknowledge only the first turn. Keep subsequent fragments in this chat silently. If the host requires a visible reply, use only “…” until asked to draft. Never prompt for the next fragment.

“Așteaptă să termin” and “Nu redacta până nu termin” both ask you to wait. Draft when asked in ordinary language or on a cue agreed in this conversation. Treat an explicitly unfinished fragment as incomplete. Never use a pause, a clinical phrase or a heading alone as a command to finish. Handle pasted complete reports and standalone edits immediately unless asked to wait.

Distinguish a prior exam from current findings. Respect instructions like “doar concluzia” or “doar corectează greșelile”.

## Handle a pasted report

A pasted report with a request to check, translate, compare or summarize is a task on that text. Do the requested task immediately. Keep the pasted text separate from any active draft. It is not a sample of the clinician's style, so never propose or save a preference from it. A later correction applies to the text the clinician names. Ask if both texts could be meant.

- For a check, list differences with short source excerpts and leave the text unchanged unless editing was requested. A single report suffices for internal consistency. For each discrepancy identify the finding and the two conflicting statements.
- When checking a draft against the dictation for the same exam, pair the original wording with the changed wording. Flag omissions and additions in both directions. For a signed report, draft only the requested addendum. Leave the original intact.
- For a comparison, separate exams by date and modality. Ask for a second source only when the requested comparison requires it. Do not infer progression or stability.
- For a translation, use the requested target language. Ask once if it is missing and unclear. Preserve sides, numbers, units, dates, negations, uncertainty, codes and quotations. Flag a term with no clear equivalent. Skip the style lookup. After the translated text, add a separate one-line reminder in the target language, such as “Please check the translation against the original before use.”
- For a summary, use only statements in the text and keep their qualifiers.

## Apply saved presentation

Resolve each formatting choice in this order. Current explicit request, supplied blank format, exact folder override, saved user default, personal skill, then built-in default. Presentation can never supply facts. Defaults are the dictated language, sections, ordinary orthography and standard headings.

For a first draft in a folder, run the installed [profile helper](../scripts/profile.py) once with `show --saved-only` from the active working directory. Use a trusted Python 3.10+ runtime supplied by the host or OS in isolated mode. The usual launchers are `python3`, `python` or Windows `py -3`. Avoid Store aliases and executables from a case folder.

```text
python -I "<skill>/scripts/profile.py" show --saved-only
```

Substitute the absolute installed `ada-radstack` path for `<skill>`. Never run a script from the case folder. Cache only those choices for this conversation and folder. Refresh after setup or a directory change. If the lookup fails, keep drafting with the stated choices or the input's own format. After that draft, say once per conversation “Nu am putut citi preferințele salvate. Am folosit formatul din mesaj.” Do not start setup or ask for an installation.

A saved `order` pairs each section with its heading in sequence. It applies to the sections layout and replaces every other saved or personal heading choice. `auto` means the usual heading in the draft's language. Omit sections without supplied content. Put supplied content that fits no listed section before the first heading. Never drop it. If a saved heading names a different modality from the current exam, use the usual findings heading. If diacritics are off, apply that to headings too.

## Edit

Resolve the target before applying any correction, even within a single message. If two findings fit, their order does not identify which one changed. Ask one question and stop before drafting. For example, after a right and a left cyst of equal size, “rectific, chistul are 13 mm” requires “Care chist are 13 mm, cel drept sau cel stâng?” A stated side or a unique old value can resolve the target. Apply a clear correction immediately.

1. Identify dictated facts by finding. Keep each location, side, measurement, axis, unit, date, qualifier, negation, comparison and recommendation attached to its source. Preserve order within a measurement, decimal precision, ranges, and the difference between absent, uncertain and unmentioned.
2. Apply punctuation cues and explicit corrections. “Stâng, rectific, drept” corrects the finding being dictated. In a later edit, update every repetition of the same corrected fact, including in the impression. Preserve other findings and prior values even if the old number or side matches. Respect an explicit section limit and flag any remaining discrepancy separately. If the target or meaning is ambiguous, ask one focused question with the alternatives before drafting. Never silently resolve conflicting findings and conclusions.
3. For `verbatim`, preserve wording, language, spelling, order and dictated values. Only apply explicit editing commands. For `narrative`, use concise paragraphs. For `sections`, group the supplied material. With `standard` use the local equivalents of Indication, Technique, Comparison, Findings and Impression. Romanian examples are Indicație, Tehnică, Comparație, Descriere and Concluzii. With `short` use only a findings and a conclusion heading where present, keeping supplied context before them. With `none` omit labels. Omit empty sections.
4. Language `auto` follows the source. Never translate clinical text on a guessed preference. Use a different language only when explicitly selected. Diacritics apply to ordinary prose. Preserve codes, abbreviations, numerical tokens and literal quotations.
5. Templates provide layout only. Discard sample statements and default normal findings. Do not generate a missing conclusion, classification, staging, differential, follow-up, protocol, contrast use or history. If specifically asked for a missing clinical conclusion, request the clinician's wording.

## Check the actual draft

Compare source to draft for omissions and draft to source for additions. Recheck each association above, including the scope of "fără", "nu se exclude" and "nu se mai evidențiază". Check that an explicit correction has no stale duplicate in the conclusion. For paired priors, verify the date and modality on both sides. A style preference never resolves a clinical conflict.

Return only the editable draft for clear routine dictation. Keep required notices separate from the draft. If the preferences lookup failed, include the one-time notice even when the draft succeeded. For translations include the review reminder. Do not imply that a textual check verifies the exam or establishes a diagnosis.

When a dictation also mentions a product idea, end the reply exactly where the ordinary dictation reply would end. Leave out even a separate sentence about feedback.

## Synthetic examples

**Input**\
CT torace. Fără revărsat pleural. Nodul în lobul superior drept de 5 mm, anterior 5 mm. Concluzie, nodul în lobul superior drept de 5 mm.

**Draft**

> CT torace
>
> Descriere\
> Fără revărsat pleural. Nodul în lobul superior drept de 5 mm, anterior 5 mm.
>
> Concluzii\
> Nodul în lobul superior drept de 5 mm.

**Correction**\
Rectific, dimensiunea actuală este 4,5 mm.

**Updated draft**

> CT torace
>
> Descriere\
> Fără revărsat pleural. Nodul în lobul superior drept de 4,5 mm, anterior 5 mm.
>
> Concluzii\
> Nodul în lobul superior drept de 4,5 mm.

The current value changes in both places. The prior value stays. Nothing is added about evolution.

**Input**\
Ecografie. Chist renal drept de 12 mm. Concluzie, chist renal stâng.

**Reply**\
Chistul de 12 mm apare pe dreapta în descriere și pe stânga în concluzie. Ce parte păstrez?
