# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Ada caută activitățile care se repetă în conversațiile tale din Codex sau Claude Code. Îți propune skill-uri personale pe care le poți folosi apoi în limbaj obișnuit. Pentru dictare folosești în continuare instrumentul tău de transcriere.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Aplicația poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Prima utilizare

1. Descarcă arhiva ramurii dorite și copiază folderul [ada-radstack](../skills/ada-radstack) în `~/.agents/skills/` pentru Codex sau în `~/.claude/skills/` pentru Claude Code.

2. Dacă Ada nu apare, repornește aplicația. Deschide unul dintre folderele tale. În Codex scrie comanda de mai jos. În Claude Code folosește `/ada-radstack learn`.

   ```text
   $ada-radstack learn
   ```

3. Alege aplicația în care dorești să caute Ada. Poți aproba ambele aplicații și, separat, includerea notițelor de memorie. Analiza acoperă conversații recente din mai multe proiecte. Ada găsește fișierele. Poți alege și configurarea fără istoric.
4. Dacă apar propuneri noi, verifică-le în fereastra locală. Debifează sau redenumește orice conține nume ori date medicale. Inițial, toate căsuțele sunt goale. Doar denumirile bifate și frecvențele ajung în chat. Verifică apoi skill-urile propuse și alege ce se instalează.
5. Pentru excepții, folosește `$ada-radstack setup` sau `/ada-radstack setup`. De exemplu, „În acest folder vreau text cursiv, fără titluri.” În Codex poți aproba [o regulă scurtă](../skills/ada-radstack/assets/routing.md) pentru activare în toate proiectele. Începe o conversație nouă. Dacă o dictare nu e recunoscută, apelează explicit skill-ul.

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
