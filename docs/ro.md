# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Ada caută activitățile care se repetă în conversațiile tale din Codex sau Claude Code. Îți propune skill-uri personale pe care le poți folosi apoi în limbaj obișnuit. Pentru dictare folosești în continuare instrumentul tău de transcriere.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Aplicația poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Începe cu un mesaj

Trimite acest mesaj în Codex sau Claude Code pe calculatorul pe care lucrezi.

```text
Instalează Ada Radstack de pe GitHub din bogdanIuga/ada-radstack, ramura feat/personal-skills. Urmează skills/ada-radstack/INSTALL.md, verifică dacă Ada e disponibilă și începe configurarea aici. Întreabă-mă înainte să citești istoricul.
```

Dacă ai arhiva ZIP, o poți atașa și scrie „Instalează Ada din arhivă conform INSTALL.md și începe configurarea”. Dacă ai deja Ada, spune „Configurează Ada”. Poți folosi și `$ada-radstack setup` în Codex sau `/ada-radstack setup` în Claude Code. Comanda `learn` deschide aceeași conversație.

1. **Alege sursa.** Poți permite o singură analiză a conversațiilor recente din proiectele aplicației curente sau poți descrie o activitate, fără istoric. Memoria și a doua aplicație se includ numai la cererea ta.
2. **Alege activitățile.** Dacă apar propuneri, verifică-le pe un ecran privat. Cele de lucru au prioritate. Celelalte rămân accesibile în „Alte idei”. Nimic nu e bifat automat. Elimină numele și informațiile medicale înainte de a trimite selecția. În chat ajung frecvențele și doar denumirile bifate.
3. **Confirmă ce vrei să păstrezi.** Poți spune „De obicei folosesc secțiuni fără diacritice. Doar aici vreau text cursiv cu diacritice”. În aceeași propunere poți aproba separat [regula Codex](../skills/ada-radstack/assets/routing.md) pentru conversațiile viitoare din toate proiectele.
4. **Dictează ca de obicei.** Ada verifică dacă apare în lista aplicației, când aceasta este accesibilă. Poate fi necesară o conversație nouă. Dictarea nu declanșează o nouă analiză a istoricului.

Dacă ai dubii, întreabă „Este Ada activă?”. Verificarea nu schimbă configurarea. Dacă aplicația nu recunoaște o dictare, scrie `$ada-radstack` sau `/ada-radstack` înaintea ei.

### Exemplu fictiv

Într-o conversație ceri „Pregătește prezentarea pentru congres”. În alta spui „Creează diapozitive pentru conferință”. Ada poate grupa cele două formulări și propune un singur skill pentru prezentări. Verifică dacă cererile au într-adevăr același scop.

Recunoașterea formulărilor echivalente pornește automat. Nu ai de ales un model sau de configurat un serviciu. Asocierile găsite în istoric rămân în memorie doar pe durata analizei. Se păstrează skill-urile pe care le aprobi.

Analiza istoricului folosește Python 3.10 sau mai nou, dacă este disponibil. Fereastra de verificare folosește Tk. Dacă nu se deschide, denumirile rămân private. Dacă lipsește Python, Ada îți propune să descrii o activitate într-o conversație scurtă. Nu îți cere să instalezi nimic. [Formate și limite](personalization.md).

## În timpul lucrului

| Ce spui | Ce ar trebui să se întâmple |
| --- | --- |
| „Dictez în mai multe părți. Așteaptă până spun gata.” | Ada așteaptă finalul dictării în aceeași conversație. |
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

Pentru a șterge preferințele, spune „Resetează stilul din acest folder” sau „Resetează stilul general”. Sunt operații separate. [Detalii despre configurare și dezinstalare](design.md#change-or-remove-settings).
