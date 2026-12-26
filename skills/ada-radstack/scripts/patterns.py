"""Mine short, repeated requests for local human review. Labels are untrusted text."""

import re
import unicodedata
from collections.abc import Callable, Iterable
from dataclasses import dataclass


_FOLD = str.maketrans("ăâîșşțţ", "aaisstt")
_BREAK = re.compile(r"[.,;!?]+|\b(?:și|şi|si|apoi|ulterior|and|then|next|afterwards)\b", re.I)
_SKIP = re.compile(
    r"[^a-z ,.!?;-]|\w\.\w|\b(?:nu|nici|fara|evita|niciodata|never|not|no|without|avoid|dont|cannot|"
    r"cnp|id|dob|mrn|(?:pre)?nume\w*|name|dr|mr|mrs|doamna|domnul|adresa|address|"
    r"telefon|phone|pacient\w*|patient\w*|"
    r"diagnos\w*|anamne\w*|findings|impression|lezi\w*|lesion\w*|"
    r"nodul\w*|tumor\w*|fractur\w*|edem\w*|localiz\w*|bilateral\w*|"
    r"stang\w*|drept\w*|left|right|mm|cm|ani|years)\b"
)
_FILLER = set("""
    buna salut multumesc merci rog te va poti puteti sa vreau as vrea putea imi mi ma
    trebuie nevoie am de ajuta ajuti hai acum mai iar o un una niste aceasta acest
    aceste asta astea asa ca la in pe prin dupa pentru cu din ale al a ai si baza este
    bine ok da aici acolo fiecare toate tot foarte doar
    hello hi thanks thank please could can would will you i want need like help me my us
    we to do a an the these this that those here again now also just all each very for
    of in by at with from into as based using it is are good great yes fine
""".split())
_SUFFIX = re.compile(r"(?<=....)(?:urilor|urile|ului|ilor|elor|uri|ile|ele|ul|ei|ea|e|i|a)$")
_COMPOUND = re.compile(r"-(?!(?:urile|urilor|uri|ul)\b)", re.I)
_PRODUCTS = {"excel", "word", "powerpoint", "outlook", "drive", "sheets", "docs", "slides"}
_ACTIONS = (
    "create prepare make draft creeaza pregateste redacteaza fa",
    "summarize summarise rezuma sintetizeaza",
    "compare compara", "check verify verifica", "translate tradu traduce",
    "extract extrage", "export exporta", "import importa", "convert converteste transforma",
    "remove delete sterge elimina scoate", "keep retain pastreaza mentine",
    "add adauga", "include", "exclude omit omite", "save salveaza", "group grupeaza",
)
_OBJECTS = (
    "presentation presentations slide slides prezentare prezentarea prezentari diapozitiv diapozitive diapozitivele",
    "conference conferences congress congres congresul conferinta conferinte",
    "article articles study studies paper papers articol articolul articole articolele studiu studiul studii studiile",
    "report reports raport raportul rapoarte rapoartele", "table tables tabel tabelul tabele tabelele",
    "image images imagine imaginea imagini imaginile", "dictation dictare dictarea",
)
_TERMS = {word: group.split()[0] for group in _ACTIONS + _OBJECTS for word in group.split()}
_FORMATS = _PRODUCTS | set("pdf doc docx ppt pptx xls xlsx csv txt html xml json jpg jpeg png dicom".split())
_FIXED = _FORMATS | {group.split()[0] for group in _ACTIONS} | set("""
    on off enable disable start stop open close before after prior previous current from
    activ dezactivat porneste opreste deschide inchide inainte anterior curent urmator
    positive negative normal abnormal pozitiv negativ anormal short long scurt lung
""".split())
_PROTECTED = _FIXED | _TERMS.keys()
_ACTION_KEYS = {group.split()[0] for group in _ACTIONS}
_GENERIC = {
    "ro": {
        "create": "Pregătire", "summarize": "Rezumare", "compare": "Comparare", "check": "Verificare",
        "translate": "Traducere", "extract": "Extragere", "export": "Export", "import": "Import",
        "convert": "Conversie", "group": "Grupare",
        "presentation": "prezentări", "conference": "congres", "article": "articole", "report": "rapoarte",
        "table": "tabele", "image": "imagini", "dictation": "dictări",
    },
    "en": {
        "create": "Prepare", "summarize": "Summarize", "compare": "Compare", "check": "Check",
        "translate": "Translate", "extract": "Extract", "export": "Export", "import": "Import",
        "convert": "Convert", "group": "Group",
        "presentation": "presentations", "conference": "conference", "article": "articles", "report": "reports",
        "table": "tables", "image": "images", "dictation": "dictations",
    },
}
_ARROW = " → "
_Key = tuple[str, ...]
WORK_TERMS = re.compile(
    r"\b(?:research|cercetare|literatur\w*|evidence|dovezi|studii\w*|studies|articles?|articol\w*|"
    r"citations?|cita[țt]i\w*|presentations?|prezent[ăa]r\w*|slides?|diapozitiv\w*|"
    r"conferences?|conferin[țt]\w*|congress|congres\w*|reports?|raport\w*|"
    r"dictation|dictare\w*|excel|spreadsheets?|workbooks?|xlsx)\b",
    re.IGNORECASE,
)


def is_work(label: str) -> bool:
    return "→" in label or bool(WORK_TERMS.search(label))


def approved_workflow(label: str, suggestion: str, support: int) -> dict | None:
    label = " ".join(label.split())
    if not (2 <= len(label.split()) <= 15 and len(label) <= 90
            and label[0].isalpha() and label[-1].isalpha()
            and all(ch.isalpha() or ch in " '-→" for ch in label)):
        return None
    if label == suggestion:
        return {"label": label, "provenance": "historical", "files": support}
    return {"label": label, "provenance": "user-proposed"}


def generic_label(label: str, language: str) -> str | None:
    """Name familiar work without the wording found in history. Return None if a step is unfamiliar."""
    names = _GENERIC[language]
    steps = []
    for step in label.split(_ARROW):
        action = None
        objects = []
        for word in step.split():
            folded = word.lower().translate(_FOLD).partition("-")[0]
            term = _TERMS.get(folded, folded)
            if term in _ACTION_KEYS:
                action = action or names.get(term)
            elif term in names or term in _PRODUCTS:
                objects.append(names.get(term) or term.title())
        if not action or not objects:
            return None
        steps.append(" ".join(dict.fromkeys([action, *objects])))
    return _ARROW.join(steps)


@dataclass
class _Pattern:
    label: str
    files: int

    @property
    def support(self) -> int:
        return self.files.bit_count()


def _learn_aliases(keys: Iterable[_Key]) -> dict[str, str]:
    contexts = {}
    for key in keys:
        if _ARROW in key:
            continue
        for left, word, right in zip(key, key[1:], key[2:]):
            contexts.setdefault((left, right), set()).add(word)

    partners = {}
    ambiguous = set()
    for words in contexts.values():
        if len(words) < 2:
            continue
        if len(words) > 2 or not words.isdisjoint(_PROTECTED):
            ambiguous.update(words)
        else:
            a, b = words
            partners.setdefault(a, []).append(b)
            partners.setdefault(b, []).append(a)
    unique = {a: peers[0] for a, peers in partners.items()
              if a not in ambiguous and len(peers) >= 2 and len(set(peers)) == 1}
    return {a: b for a, b in unique.items() if a > b and unique.get(b) == a}


def _phrases(clause: str) -> dict[_Key, str]:
    words = _COMPOUND.sub(" ", clause).split()
    if len(words) > 18:
        return {}
    content = []
    for pos, word in enumerate(words):
        folded = word.lower().translate(_FOLD).partition("-")[0]
        if folded in {"from", "din"} and pos + 1 < len(words) and words[pos + 1].lower() in _FORMATS:
            folded = "from"
        elif folded in _FILLER or len(folded) < 2:
            continue
        possible_name = pos and word.istitle() and folded not in _PROTECTED
        if len(word) > 24 or possible_name:
            return {}
        stem = _TERMS.get(folded, folded)
        if folded not in _PROTECTED:
            stem = _SUFFIX.sub("", folded.removesuffix("s") if len(folded) >= 4 else folded)
        content.append((pos, stem))

    phrases = {}
    required = {stem for _, stem in content if stem in _FIXED}
    for start in range(min(3, len(content) - 1)):
        for end in range(start + 2, min(len(content), start + 6) + 1):
            span = content[start:end]
            key = tuple(stem for _, stem in span)
            label = " ".join(words[span[0][0]:span[-1][0] + 1])
            if len(label) <= 90 and len(set(key)) >= 2 and required.issubset(key):
                phrases.setdefault(key, label)
    return phrases


def _steps(messages: Iterable[str | None]) -> Iterable[dict[_Key, str]]:
    remaining = 512_000
    for message in messages:
        if message is None:
            yield {}
            continue
        if len(message) > remaining:
            message = message[:remaining].rpartition("\n")[0]
            remaining = 0
        remaining -= len(message) + 1
        for raw in message.splitlines():
            if len(raw) > 320:
                yield {}
                continue
            line = unicodedata.normalize("NFC", raw.strip())
            if not line:
                continue
            if _SKIP.search(line.lower().translate(_FOLD)):
                yield {}
                continue
            for clause in _BREAK.split(line):
                if clause.strip():
                    yield _phrases(clause)
        yield {}
        if remaining <= 0:
            break


def _subsequence(short: _Key, long: _Key) -> bool:
    words = iter(long)
    return all(token in words for token in short)


class WorkflowMiner:
    """Call add once per distinct file, in message order."""

    def __init__(self):
        self._file_bit = 0
        self._patterns: dict[_Key, _Pattern] = {}
        self._limit = 0

    def _record(self, key: _Key, label: str):
        pattern = self._patterns.get(key)
        if pattern is None:
            if len(self._patterns) < self._limit:
                self._patterns[key] = _Pattern(label, self._file_bit)
        else:
            pattern.files |= self._file_bit

    def add(self, messages: Iterable[str | None]) -> None:
        self._file_bit = (self._file_bit << 1) or 1
        self._limit = min(65_536, len(self._patterns) + 2_048)
        previous = {}
        for phrases in _steps(messages):
            for key, label in phrases.items():
                self._record(key, label)
            first_key = next(iter(phrases), ())[:2]
            current = {k: v for k, v in phrases.items() if k[:2] == first_key and len(k) <= 4}
            for before, first in previous.items():
                for after, second in current.items():
                    label = first + _ARROW + second
                    if len(label) <= 90 and before[:2] != after[:2]:
                        self._record((*before, _ARROW, *after), label)
            previous = current

    def candidates(self, is_preset: Callable[[str], bool]) -> list[tuple[str, int]]:
        aliases = _learn_aliases(self._patterns)
        groups = {}
        for key, pattern in self._patterns.items():
            normalized = tuple(word if i == 0 or key[i - 1] == _ARROW else aliases.get(word, word)
                               for i, word in enumerate(key))
            if normalized in groups:
                groups[normalized].files |= pattern.files
            else:
                groups[normalized] = _Pattern(pattern.label, pattern.files)
        repeated = [(key, p) for key, p in groups.items() if p.support >= 2 and not is_preset(p.label)]
        broader = set()
        for key, pattern in repeated:
            if _ARROW in key:
                continue
            for end in range(2, len(key)):
                prefix = key[:end]
                shorter = groups.get(prefix)
                if (shorter and pattern.label.casefold().startswith(shorter.label.casefold() + " ")
                        and (shorter.files & ~pattern.files).bit_count() < 2):
                    broader.add(prefix)
        repeated.sort(key=lambda item: (not is_work(item[1].label),
                                        -(3 * item[1].support + len(item[0])), item[1].label))
        chosen = []
        result = []
        for key, pattern in repeated:
            if key in broader:
                continue
            if any(_subsequence(key, other) or _subsequence(other, key) for other in chosen):
                continue
            chosen.append(key)
            result.append((pattern.label, pattern.support))
            if len(chosen) == 12:
                break
        return result
