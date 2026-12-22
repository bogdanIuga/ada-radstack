# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Ada caută activitățile care se repetă în conversațiile tale din Codex sau Claude Code. Îți propune skill-uri personale pe care le poți folosi apoi în limbaj obișnuit. Pentru dictare folosești în continuare instrumentul tău de transcriere.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Aplicația poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Începe cu un mesaj

Trimite linkul proiectului în Codex sau Claude Code. Ca să începi direct, poți scrie

```text
Instalează și configurează https://github.com/bogdanIuga/ada-radstack
```

Dacă ai trimis doar linkul, confirmă că dorești instalarea și configurarea. Dacă ai deja Ada, spune „Configurează Ada”.

1. **Alege sursa.** Poți permite o singură analiză a conversațiilor recente din proiectele aplicației curente sau poți descrie o activitate, fără istoric. Memoria și a doua aplicație se includ numai la cererea ta.
2. **Alege activitățile.** Dacă apar propuneri, verifică-le pe un ecran privat. Cele de lucru au prioritate. Celelalte rămân accesibile în „Alte idei”. Nimic nu e bifat automat. Elimină numele și informațiile medicale înainte de a trimite selecția. În chat ajung frecvențele și doar denumirile bifate.
3. **Confirmă stilul propus.** Dacă vede un tipar, Ada îți spune ce a observat și cum ar redacta. Îl poți corecta în aceeași replică. De exemplu, „De obicei folosesc secțiuni fără diacritice. Doar aici vreau text cursiv cu diacritice”. Poți aproba separat folosirea automată în conversațiile viitoare din toate proiectele Codex.
4. **Dictează ca de obicei.** Ada verifică dacă apare în lista aplicației, când aceasta este accesibilă. Poate fi necesară o conversație nouă. Dictarea nu declanșează o nouă analiză a istoricului.

Dacă ai dubii, întreabă „Este Ada activă?”. Verificarea nu schimbă configurarea. Dacă aplicația nu recunoaște o dictare, încearcă „Folosește Ada pentru această dictare” și adaugă textul.

## Cum îți recunoaște stilul

Nu trebuie să închei dictarea cu un anumit cuvânt. Dacă trimiți raportul complet, Ada îl redactează imediat. Dacă revii cu o rectificare, o aplică rezultatului curent. Dacă preferi să dictezi în fragmente, poți cere să aștepte până îi spui să redacteze.

Cu acordul tău, Ada caută în conversații indicii despre cum dictezi și cum structurezi rezultatele. Dacă obiceiurile diferă sau nu are suficiente exemple, îți cere doar ce mai trebuie lămurit. În lipsa istoricului, poți descrie cum lucrezi într-o singură frază.

### Exemplu fictiv

Într-o conversație ceri „Pregătește prezentarea pentru congres”. În alta spui „Creează diapozitive pentru conferință”. Ada poate grupa cele două formulări și propune un singur skill pentru prezentări. Verifică dacă cererile au într-adevăr același scop.

Recunoașterea formulărilor echivalente pornește automat. Nu ai de ales un model sau de configurat un serviciu. Asocierile găsite în istoric rămân în memorie doar pe durata analizei. Se păstrează skill-urile pe care le aprobi.

În cazul în care analiza locală nu este disponibilă, poți continua prin conversație. [Formate și limite](personalization.md).

## În timpul lucrului

| Ce spui | Ce ar trebui să se întâmple |
| --- | --- |
| „Dictez în mai multe părți. Așteaptă să termin.” | Ada așteaptă. Îi poți spune apoi „Poți redacta acum”. |
| „Rectific, 4,5 mm în loc de 5 mm la nodulul descris.” | Corectează doar valoarea indicată, dacă referința e clară. |
| „Verifică doar concordanța dintre descriere și concluzii.” | Semnalează diferențele, păstrând textul original. |
| „Caz nou.” | Începe un rezultat separat. Pentru separare mai clară, deschide un chat nou. |
| „În acest folder vreau de acum text cursiv.” | Prezintă schimbarea de stil și cere acordul înainte să o memoreze. |

### Exemplu fictiv

> Ecografie. Chist renal drept de 12 mm. Concluzie, chist renal stâng.

Răspunsul așteptat este o întrebare.

> Chistul de 12 mm apare pe dreapta în descriere și pe stânga în concluzie. Ce parte păstrez?

Verifică întotdeauna textul față de ce ai dictat, mai ales negațiile, lateralitatea, măsurătorile și comparațiile. O eroare de transcriere poate rămâne nedetectată.

## Pentru alte activități

Poți cere „Centralizează fișierele lunii, numără investigațiile distincte și arată-mi separat rândurile neclare”. Pentru un proiect repetitiv poți adăuga „Păstrează regulile și stadiul verificărilor pentru luna următoare”. Folosește materiale permise în mediul de lucru.

Poți schimba o singură preferință. De exemplu, „În acest folder folosește din nou titlurile obișnuite, dar păstrează restul setărilor”. Formatul salvat pe același cont al calculatorului se aplică și în Codex, și în Claude Code. Pentru o resetare completă, precizează „Resetează stilul din acest folder” sau „Resetează stilul general”. [Detalii despre configurare și dezinstalare](design.md#change-or-remove-settings).
