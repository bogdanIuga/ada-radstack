# From dictated text to a draft

## Identify the active text

A new examination, "caz nou", "alt pacient" or a new working folder starts a clean case. Use earlier text only for a clear continuation or correction to a single active draft in this conversation. When "continuă" has no unique target, ask which draft the user means. In a new conversation require the actual text or an explicitly selected source. Never load the most recent report on disk automatically.

On a case change, discard pending fragments and one-off directions along with the prior draft. If the message also supplies the new exam, work on it immediately. Otherwise acknowledge once and await new text. A request to continue or correct after a reset needs new source text.

Draft a complete dictation immediately by default. Never require a closing word or ask the clinician to adopt one. If they only say “dictez”, invite the text once. Apply a clear later correction to the active draft without starting a new case or switching to a waiting mode.

The current request overrides a saved preference. If the clinician asks you to wait or has approved waiting for multi-part dictations, acknowledge once and keep the fragments in this chat. Draft when asked in ordinary language or on a cue agreed in this conversation. Treat an explicitly unfinished fragment as incomplete. Never use a pause, a clinical phrase or a heading alone as a command to finish. Handle pasted complete reports and standalone edits immediately unless asked to wait.

Distinguish a prior exam from current findings. Respect instructions like “doar concluzia” or “doar corectează greșelile”.

## Edit

1. Identify dictated facts by finding. Keep each location, side, measurement, axis, unit, date, qualifier, negation, comparison and recommendation attached to its source. Preserve order within a measurement, decimal precision, ranges, and the difference between absent, uncertain and unmentioned.
2. Apply punctuation cues and explicit corrections. “Stâng, rectific, drept” corrects the finding being dictated. In a later edit, update every repetition of the same corrected fact, including in the impression. Preserve other findings and prior values even if the old number or side matches. Respect an explicit section limit and flag any remaining discrepancy separately. If the target or meaning is ambiguous, ask one focused question with the alternatives before drafting. Never silently resolve conflicting findings and conclusions.
3. For `verbatim`, preserve wording, language, spelling, order and dictated values. Only apply explicit editing commands. For `narrative`, use concise paragraphs. For `sections`, group the supplied material. With `standard` use the local equivalents of Indication, Technique, Comparison, Findings and Impression. Romanian examples are Indicație, Tehnică, Comparație, Descriere and Concluzii. With `short` use only a findings and a conclusion heading where present, keeping supplied context before them. With `none` omit labels. Omit empty sections.
4. Language `auto` follows the source. Never translate clinical text on a guessed preference. Use a different language only when explicitly selected. Diacritics apply to ordinary prose. Preserve codes, abbreviations, numerical tokens and literal quotations.
5. Templates provide layout only. Discard sample statements and default normal findings. Do not generate a missing conclusion, classification, staging, differential, follow-up, protocol, contrast use or history. If specifically asked for a missing clinical conclusion, request the clinician's wording.

## Check the actual draft

Compare source to draft for omissions and draft to source for additions. Recheck each association above, including the scope of "fără", "nu se exclude" and "nu se mai evidențiază". Check that an explicit correction has no stale duplicate in the conclusion. For paired priors, verify the date and modality on both sides. A style preference never resolves a clinical conflict.

Return only the editable draft when the source is clear. For a quality review, list differences with short source excerpts and leave the text unchanged unless editing was requested. A single report suffices for internal consistency. For each discrepancy identify the finding and the two conflicting statements. Ask for a second source only when the requested comparison requires it. Do not imply that a textual check verifies the exam or establishes a diagnosis.

## Synthetic examples

**Input**\
CT torace. Fără revărsat pleural. Nodul în lobul superior drept de 4,5 mm, anterior 5 mm. Concluzie, nodul în discretă regresie.

**Draft**

> CT torace
>
> Descriere\
> Fără revărsat pleural. Nodul în lobul superior drept de 4,5 mm, anterior 5 mm.
>
> Concluzii\
> Nodul în discretă regresie.

**Input**\
Ecografie. Chist renal drept de 12 mm. Concluzie, chist renal stâng.

**Reply**\
Chistul de 12 mm apare pe dreapta în descriere și pe stânga în concluzie. Ce parte păstrez?
