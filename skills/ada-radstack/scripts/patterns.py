"""Mine short, repeated requests for local human review. Labels are untrusted text."""

import re
import unicodedata
from collections.abc import Iterable
from dataclasses import dataclass


_FOLD = str.maketrans("ăâîșşțţ", "aaisstt")
_BREAK = re.compile(r"[.,;!?]+|\b(?:și|şi|si|apoi|ulterior|and|then|next|afterwards)\b", re.I)
_SKIP = re.compile(
    r"[^a-z ,.!?;-]|\w\.\w|\b(?:nu|nici|fara|never|not|no|without|avoid|"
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
    of on in by at with from into as based using it is are good great yes fine
""".split())
_SUFFIX = re.compile(r"(?<=....)(?:urilor|urile|ului|ilor|elor|uri|ile|ele|ul|ei|ea|e|i|a)$")
_COMPOUND = re.compile(r"-(?!(?:urile|urilor|uri|ul)\b)", re.I)
_PRODUCTS = {"excel", "word", "powerpoint", "outlook", "drive", "sheets", "docs", "slides"}
_ARROW = " → "
_Key = tuple[str, ...]


@dataclass
class _Pattern:
    label: str
    last_file: int
    support: int = 1


def _phrases(clause: str) -> dict[_Key, str]:
    words = _COMPOUND.sub(" ", clause).split()
    if len(words) > 18:
        return {}
    content = []
    for pos, word in enumerate(words):
        folded = word.lower().translate(_FOLD).partition("-")[0]
        if folded in _FILLER or len(folded) < 2:
            continue
        name_pair = pos and word.istitle() and words[pos - 1].istitle()
        if len(word) > 24 or (name_pair and folded not in _PRODUCTS):
            return {}
        stem = _SUFFIX.sub("", folded.removesuffix("s") if len(folded) >= 4 else folded)
        content.append((pos, stem))

    phrases = {}
    for start in range(min(3, len(content) - 1)):
        for end in range(start + 2, min(len(content), start + 6) + 1):
            span = content[start:end]
            key = tuple(stem for _, stem in span)
            label = " ".join(words[span[0][0]:span[-1][0] + 1])
            if len(label) <= 90 and len(set(key)) >= 2:
                phrases.setdefault(key, label)
    return phrases


def _steps(messages: Iterable[str]) -> Iterable[dict[_Key, str]]:
    remaining = 512_000
    for message in messages:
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
        if remaining <= 0:
            break


def _subsequence(short: _Key, long: _Key) -> bool:
    words = iter(long)
    return all(token in words for token in short)


class WorkflowMiner:
    """Call add once per distinct file, in message order."""

    def __init__(self):
        self._file = 0
        self._patterns: dict[_Key, _Pattern] = {}
        self._limit = 0

    def _record(self, key: _Key, label: str):
        pattern = self._patterns.get(key)
        if pattern is None:
            if len(self._patterns) < self._limit:
                self._patterns[key] = _Pattern(label, self._file)
        elif pattern.last_file != self._file:
            pattern.support += 1
            pattern.last_file = self._file

    def add(self, messages: Iterable[str]) -> None:
        self._file += 1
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

    def candidates(self) -> list[tuple[str, int]]:
        repeated = [(key, p) for key, p in self._patterns.items() if p.support >= 2]
        repeated.sort(key=lambda item: (-(3 * item[1].support + len(item[0])), item[1].label))
        chosen = []
        result = []
        for key, pattern in repeated:
            if any(_subsequence(key, other) or _subsequence(other, key) for other in chosen):
                continue
            chosen.append(key)
            result.append((pattern.label, pattern.support))
            if len(chosen) == 12:
                break
        return result
