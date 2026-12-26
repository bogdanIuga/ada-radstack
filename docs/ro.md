# Ada Radstack pentru radiologi

[English](../README.md) · [Selecția celor cinci skill-uri](related-skills.md)

Ada caută activitățile care se repetă în conversațiile tale din Codex sau Claude Code. Îți propune skill-uri personale pe care le poți folosi apoi în limbaj obișnuit. Pentru dictare folosești în continuare instrumentul tău de transcriere.

**Începe cu un exemplu fictiv.** Folosește date reale numai într-un mediu aprobat de instituție pentru aceste date. Aplicația poate procesa mesajele la distanță. Tu verifici și semnezi raportul în sistemul clinic. Ada nu interpretează imagini și nu transmite rezultate.

## Analiză fără configurare

Poți încerca [interviul fără instalare](../README.md#descrie-o-activitate-fără-instalare). Descrie pașii unei activități recente, fără date de pacient. Spune ce ai corectat, ce ai mutat în altă aplicație și ce vrei să verifici personal. Dacă ai deja o descriere, poți cere direct un rezumat pentru dezvoltator. Tu decizi ce trimiți.

Cu Ada instalată, poți cere „Analizează cum lucrez. Vreau doar statistici din Codex, fără denumiri”. După acord, în chat ajung numere și categorii prestabilite. Nu se deschide fereastra pentru sugestii. Fișierele din istoric și notițele din memorie se numără separat. Memoria și a doua aplicație cer acord separat. O rectificare nu dovedește o eroare a asistentului.

Dacă lipsește cititorul sau nu ești disponibil pentru întrebări, poți primi un rezumat parțial cu ce se știe și ce rămâne de decis. Analiza nu schimbă preferințele și nu publică nimic.

## Începe cu un mesaj

Trimite linkul proiectului în Codex sau Claude Code. Ca să începi direct, poți scrie

```text
Instalează și configurează https://github.com/bogdanIuga/ada-radstack
```

Dacă ai trimis doar linkul, confirmă că dorești instalarea și configurarea. Dacă ai deja Ada, spune „Configurează Ada”.

1. **Alege sursa.** Poți descrie o activitate, fără istoric, sau poți permite o singură analiză a conversațiilor recente din aplicația curentă. Ada caută cum dictezi și ce activități de lucru se repetă, în cel mult 32 de fișiere. Dacă folosești contul și pentru conversații personale sau îl împarți cu cineva, alege varianta fără istoric. Memoria și a doua aplicație se includ numai la cererea ta.
2. **Alege activitățile.** Dacă apar propuneri, se deschide o fereastră pe calculatorul tău, uneori în spatele aplicației. Verifică-le pe un ecran privat. Activitățile cunoscute au deja o denumire generală. Nimic nu e bifat automat. Elimină numele, inclusiv numele de familie, și informațiile medicale. Apoi vezi exact textul care ajunge în chat și confirmi. Poți reveni, renunța sau continua fără denumiri.
3. **Confirmă stilul propus.** Dacă vede un tipar, Ada îți spune ce a observat și cum ar redacta. Îl poți corecta în aceeași replică. De exemplu, „De obicei folosesc secțiuni fără diacritice. Doar aici vreau text cursiv cu diacritice”. Poți cere și titlurile tale obișnuite, de exemplu „Aspect CT, Concluzii, Recomandări”. Se salvează doar titlurile și ordinea lor. Poți aproba separat [recunoașterea sugestiilor pentru Ada](#trimite-o-problemă-sau-o-idee). În Codex poți alege separat și folosirea automată pentru dictări, verificări și proiecte de radiologie.
4. **Dictează ca de obicei.** Ada verifică dacă apare în lista aplicației, când aceasta este accesibilă. Poate fi necesară o conversație nouă. Dictarea nu declanșează o nouă analiză a istoricului.

Dacă ai dubii, întreabă „Este Ada activă?”. Verificarea nu schimbă configurarea. Dacă aplicația nu recunoaște o dictare, scrie `$ada-radstack` în Codex sau `/ada-radstack` în Claude Code, apoi textul. Un skill instalat sau afișat în listă nu garantează că aplicația îl alege singură de fiecare dată.

## Cum îți recunoaște stilul

Nu trebuie să închei dictarea cu un anumit cuvânt. Dacă trimiți raportul complet, Ada îl redactează imediat. Dacă revii cu o rectificare, o aplică rezultatului curent. Dacă preferi să dictezi în fragmente, poți cere să aștepte până îi spui să redacteze.

Cu acordul tău, Ada caută în conversații indicii despre cum dictezi și cum structurezi rezultatele. Dacă obiceiurile diferă sau nu are suficiente exemple, îți cere doar ce mai trebuie lămurit. În lipsa istoricului, poți descrie cum lucrezi într-o singură frază.

### Exemplu fictiv

Într-o conversație ceri „Pregătește prezentarea pentru congres”. În alta spui „Creează diapozitive pentru conferință”. Ada poate grupa cele două formulări și propune un singur skill pentru prezentări. Verifică dacă cererile au într-adevăr același scop.

Recunoașterea formulărilor echivalente pornește automat. Nu ai de ales un model sau de configurat un serviciu. Asocierile găsite în istoric rămân în memorie doar pe durata analizei. Se păstrează skill-urile pe care le aprobi.

În cazul în care analiza locală nu este disponibilă, poți continua prin conversație. [Formate și limite](personalization.md).

## În timpul lucrului

Poți cere formatul dorit direct în dictare, inclusiv titluri proprii. De exemplu, „Azi vreau text cursiv, fără titluri”. Nu trebuie să schimbi setările.

Dacă Claude Code repetă fragmentele în timp ce dictezi, începe cu „/ada-radstack Dictez pe bucăți, așteaptă să termin”. Pentru conversațiile noi poți cere o singură dată „Activează Ada de la începutul dictării”. După aprobarea ta, [regula opțională](../skills/ada-radstack/assets/report-routing.md) se aplică dictărilor, editărilor, verificărilor și traducerilor de rapoarte în toate proiectele Claude Code. O poți opri cu „Dezactivează regula de dictare pentru Ada”.

Un chat nou separă mai bine examinările. Poți continua și în același chat cu „Caz nou”. Mesajele anterioare rămân vizibile și pot influența răspunsul. După „Caz nou”, o rectificare are nevoie de textul la care se referă.

| Ce spui | Ce ar trebui să se întâmple |
| --- | --- |
| „Nu redacta până nu termin.” | Ada așteaptă. Îi poți spune apoi „Poți redacta acum”. |
| „Rectific, dimensiunea actuală este 4,5 mm.” | Schimbă valoarea actuală în descriere și în concluzii. Păstrează valoarea anterioară. Dacă referința nu e clară, întreabă. |
| „Verifică doar concordanța dintre descriere și concluzii.” | Semnalează diferențele, păstrând textul original. Ajunge un singur raport. |
| „Tradu raportul de mai jos în engleză.” | Traduce textul lipit. Nu îl confundă cu dictarea ta și nu îi învață stilul. |
| „Caz nou.” | Începe un rezultat separat, fără informații din cel anterior. |
| „În acest folder vreau de acum text cursiv.” | Prezintă schimbarea de stil și cere acordul înainte să o memoreze. |

### Exemplu fictiv

> Ecografie. Chist renal drept de 12 mm. Concluzie, chist renal stâng.

Răspunsul așteptat este o întrebare.

> Chistul de 12 mm apare pe dreapta în descriere și pe stânga în concluzie. Ce parte păstrez?

Verifică întotdeauna textul față de ce ai dictat, mai ales negațiile, lateralitatea, măsurătorile și comparațiile. O eroare de transcriere poate rămâne nedetectată.

## Pentru alte activități

Poți cere „Centralizează fișierele lunii, numără investigațiile distincte și arată-mi separat rândurile neclare”. Pentru un proiect repetitiv poți adăuga „Păstrează regulile și stadiul verificărilor pentru luna următoare”. Folosește materiale permise în mediul de lucru.

Înainte să folosești un export Excel, verifică foile ascunse, comentariile și coloanele care nu sunt necesare. Pot conține nume sau coduri de identificare. Păstrează doar coloanele utile și un cod intern care nu identifică pacientul. Pentru probă, folosește un tabel fictiv.

## Trimite o problemă sau o idee

Dacă ceva nu merge sau ai o idee pentru Ada, spune-i în cuvintele tale, separat de dictare. De exemplu, „Feedback pentru Ada Radstack. Aș vrea să văd coloanele înainte de export.”

Ada îți arată titlul și textul care ar deveni publice pe GitHub, sub contul conectat. Poți aproba mesajul, îl poți modifica sau poți renunța. Fără acordul tău nu se publică nimic. Dacă aceeași idee apare deja pe GitHub, Ada îți poate da linkul.

La configurare poți spune „Da, pentru feedback”. Aplicația primește o instrucțiune personală ca să recunoască [proiectul Ada Radstack](https://github.com/bogdanIuga/ada-radstack/issues) când spui „Trimite o sugestie pentru Ada”. Poți cere oricând „Activează regula de feedback pentru Ada” sau „Dezactivează regula de feedback pentru Ada”. Schimbarea se aplică în conversațiile noi din toate proiectele aplicației curente.

Fără această regulă, „Ada” poate fi înțeleasă ca o persoană. Începe cu „Feedback pentru Ada Radstack” sau pornește direct cu `$ada-radstack` în Codex ori `/ada-radstack` în Claude Code. Dacă aplicația caută un destinatar, oprește căutarea.

Dacă aplicația nu poate publica, primești textul și linkul către formularul gol. Ai nevoie de un cont GitHub pentru a trimite mesajul.

Nu folosi cazuri reale, nici fără nume. Dacă e nevoie de un exemplu, inventează unul. Rectificările și preferințele de stil nu devin mesaje publice. Semnalează în privat problemele de securitate sau de confidențialitate.

## Setări, limite și dezinstalare

- **Folder.** Un stil ales pentru un folder se aplică doar acelui folder. Subfolderele, copiile și folderele mutate folosesc stilul general.
- **Două aplicații.** Formatul salvat este comun pentru Codex și Claude Code pe același cont al calculatorului. Skill-urile personale aparțin doar aplicației în care au fost create. Dacă ai Ada în ambele, actualizeaz-o în ambele înainte să salvezi o ordine a titlurilor.
- **Ce se păstrează.** Ada salvează preferințele de format, skill-urile aprobate și ultima versiune înlocuită. Nu salvează texte de raport. Aplicația gazdă își păstrează propriul istoric, după regulile ei și ale instituției.
- **Ce poate lipsi.** Analiza vede doar un eșantion recent. O activitate lunară poate lipsi. Numărul de fișiere nu arată câte conversații sau cazuri ai avut.
- **Fără Python.** Dacă analiza sau preferințele salvate nu sunt disponibile, dictarea funcționează în continuare. Ada îți spune o singură dată și folosește formatul din mesaj.
- **Actualizare.** Ada îți arată schimbarea și cere acordul. Păstrează versiunea înlocuită și nu suprascrie fișierele modificate de tine. Poți cere „Revino la versiunea anterioară a stilului meu”.
- **Revenire la o versiune veche de Ada.** Unele versiuni nu pot citi ordinea titlurilor. Ada îți cere acordul înainte să păstreze o copie și să dezactiveze această preferință în ambele aplicații. Restul setărilor se păstrează.
- **Dezinstalare.** Spune „Vreau să elimin Ada”. Ada îți explică separat cum elimini regulile personale din aplicația curentă, preferințele, versiunile păstrate, skill-urile personale și skill-ul de bază. Rapoartele și istoricul conversațiilor nu se șterg.

Poți schimba o singură preferință. De exemplu, „În acest folder folosește din nou titlurile obișnuite, dar păstrează restul setărilor”. Pentru o resetare completă, precizează „Resetează stilul din acest folder” sau „Resetează stilul general”. [Detalii tehnice în engleză](design.md#change-or-remove-settings).
