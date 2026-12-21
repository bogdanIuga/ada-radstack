# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Dictezi în Codex cu instrumentul pe care îl folosești deja. Ada lucrează pe textul transcris. Îți întoarce o ciornă pentru verificare. Dacă găsește o contradicție importantă, îți cere să o clarifici.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Codex poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Prima utilizare

1. Trimite în Codex comanda de instalare.

   ```text
   $skill-installer https://github.com/bogdanIuga/ada-radstack/tree/main/skills/ada-radstack
   ```

2. Dacă Ada nu apare, repornește Codex. Deschide unul dintre folderele tale și scrie o dată comanda de configurare.

   ```text
   $ada-radstack setup
   ```

3. Descrie stilul preferat. Poți oferi un șablon gol sau un exemplu fictiv. De exemplu, „În general vreau Descriere și Concluzii, cu diacritice. În acest folder vreau text cursiv, fără titluri.” Ada îți arată un exemplu înainte să salveze preferințele.
4. Pentru activare automată în proiectele tale, poți aproba adăugarea [unei reguli scurte](../skills/ada-radstack/assets/routing.md) în instrucțiunile personale Codex. Începe apoi o conversație nouă. Dacă o dictare scurtă nu e recunoscută, scrie `$ada-radstack` înaintea ei.

Preferințele se păstrează local cu Python 3.10 sau mai nou. Folderul exact poate avea excepții. Un subfolder nou folosește stilul general. Ada nu parcurge arhiva cu rezultate și nu învață din istoricul conversațiilor.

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
