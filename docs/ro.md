# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Dictezi în Codex sau Claude Code cu instrumentul pe care îl folosești deja. Ada lucrează pe textul transcris. Îți întoarce o ciornă pentru verificare. Dacă găsește o contradicție importantă, îți cere să o clarifici.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Aplicația poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Prima utilizare

1. Copiază folderul [ada-radstack](../skills/ada-radstack) din versiunea dorită în `~/.agents/skills/` pentru Codex sau în `~/.claude/skills/` pentru Claude Code. Pentru versiunea de pe ramura principală poți folosi și instalatorul Codex.

   ```text
   $skill-installer https://github.com/bogdanIuga/ada-radstack/tree/main/skills/ada-radstack
   ```

2. Dacă Ada nu apare, repornește aplicația. Deschide unul dintre folderele tale. În Codex scrie comanda de mai jos. În Claude Code folosește `/ada-radstack learn`.

   ```text
   $ada-radstack learn
   ```

3. Alege fișierele tale de istoric local sau notițele despre stil pe care ai voie să le folosești. Poți refuza accesul și descrie tu cum lucrezi. Analiza locală caută expresii în română și engleză. În chat ajung categoriile detectate și numărul de fișiere în care apar. Nu încărca fișierele de istoric în chat.
4. Verifică propunerile. De exemplu, dacă spui des „așteaptă până spun gata” și „fără diacritice”, Ada poate propune un skill personal pentru dictare. Dacă mai ceri comparații cu investigația anterioară, poate propune un al doilea skill pentru verificări. Alegi ce se instalează.
5. Pentru excepții, folosește `$ada-radstack setup` sau `/ada-radstack setup`. De exemplu, „În acest folder vreau text cursiv, fără titluri.” În Codex poți aproba [o regulă scurtă](../skills/ada-radstack/assets/routing.md) pentru activare în toate proiectele. Începe o conversație nouă. Dacă o dictare nu e recunoscută, apelează explicit skill-ul.

Analiza și instalarea automată folosesc Python 3.10 sau mai nou. Selectorul de fișiere folosește Tk. Preferințele salvate pentru folderul exact au prioritate. Un subfolder nou folosește stilul general. Ada nu monitorizează contul, nu caută singură în arhiva cu rezultate și nu învață în fundal. Repetă comanda `learn` pentru o actualizare. [Formate și limite](personalization.md).

### Ce fișiere aleg?

În selector, caută notițe proprii despre preferințe sau conversații recunoscute. În Codex, pot fi în `sessions`, `memories` sau `memories_v2`. În Claude Code caută proiectul relevant în `projects`. Poziția acestor directoare depinde de instalare. Alege fișiere individuale `.jsonl`, `.md` sau `.txt`. Dacă nu recunoști fișierele, renunță la selecție și folosește interviul din `setup`.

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
