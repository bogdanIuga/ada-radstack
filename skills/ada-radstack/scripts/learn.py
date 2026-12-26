"""Discover recurring workflows locally. Run with python -I from a trusted installation."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import sys
from collections import Counter
from dataclasses import dataclass, field
from itertools import takewhile


MIN_SHARED_TURNS = 3
MAX_FILES = 32
MAX_FILE = 16 * 1024**2
MAX_TOTAL = 64 * 1024**2
MAX_RECORD = 1024**2
MAX_LINE = 4096
ROOTS = {"codex": ("CODEX_HOME", ".codex"), "claude": ("CLAUDE_CONFIG_DIR", ".claude")}


def checked_path(name, directory=False):
    path = Path(name).absolute()
    if str(path).startswith(("//", "\\\\")) or ".." in path.parts:
        raise ValueError
    if os.name == "nt":
        reserved = os.path.isreserved(path) if hasattr(os.path, "isreserved") else path.is_reserved()
        if reserved or ":" in str(path)[len(path.drive):]:
            raise ValueError
    for part in (*reversed(path.parents), path):
        info = part.lstat()
        attrs = getattr(info, "st_file_attributes", 0)
        if stat.S_ISLNK(info.st_mode) or attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError
    if directory:
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError
    elif (path.suffix.lower() not in {".jsonl", ".md", ".txt"}
          or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or path.name.startswith(".")
          or attrs & stat.FILE_ATTRIBUTE_HIDDEN
          or getattr(info, "st_flags", 0) & getattr(stat, "UF_HIDDEN", 0)):
        raise ValueError
    return path, info


def pick(source):
    from tkinter import Tk, filedialog

    class Picker(Tk):
        def readprofile(self, *args):
            pass  # Never load startup scripts from the user's home directory.

    options = {}
    if source:
        variable, default = ROOTS[source]
        try:
            folder, _ = checked_path(os.getenv(variable) or Path.home() / default, directory=True)
            options["initialdir"] = str(folder)
        except (OSError, ValueError):
            pass
    window = Picker()
    try:
        window.withdraw()
        return filedialog.askopenfilenames(
            parent=window, title="Select conversations or preference notes",
            filetypes=[("JSONL or notes", "*.jsonl *.md *.txt")], **options)
    finally:
        window.destroy()


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError


def options(argv):
    parser = Parser(prog="learn.py", allow_abbrev=False, description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--auto", action="store_true", help="Find recent sessions for approved hosts.")
    mode.add_argument("--pick", action="store_true")
    mode.add_argument("--file", action="append", metavar="PATH")
    parser.add_argument("--source", choices=(*ROOTS, "both"), action="append")
    parser.add_argument("--include-memory", action="store_true")
    sharing = parser.add_mutually_exclusive_group()
    sharing.add_argument("--review", choices=("ro", "en"), help="Review candidate labels on this computer.")
    sharing.add_argument("--counts-only", action="store_true", help="Count known categories without mining labels.")
    args = parser.parse_args(argv)
    if args.source:
        args.source, = args.source
    if args.auto and not args.source:
        raise ValueError
    if not args.auto and (args.include_memory or args.source == "both"):
        raise ValueError
    if args.file and args.source:
        raise ValueError
    return args


def user_text(record):
    if not isinstance(record, dict):
        return
    kind = record.get("type")
    claude = kind == "user"
    message = record.get("message" if claude else "payload")
    if not isinstance(message, dict):
        return
    for obj in (record, message):
        if any(obj.get(k) for k in ("isMeta", "isSynthetic", "isSidechain", "isCompactSummary",
                                    "toolUseResult", "is_meta", "is_synthetic")):
            return
    if kind == "event_msg" and message.get("type") == "user_message":
        if isinstance(message.get("message"), str):
            yield message["message"]
        return
    if message.get("role") != "user":
        return
    if not claude and (kind != "response_item" or message.get("type") != "message"):
        return
    content = message.get("content")
    if claude and isinstance(content, str):
        yield content
    elif isinstance(content, list):
        for block in content:
            if isinstance(block, dict) and block.get("type") == ("text" if claude else "input_text"):
                if isinstance(block.get("text"), str):
                    yield block["text"]


GAP = r"(?: \w+){0,4} "
SHEET = r"(?:excel|spreadsheet|workbook|xlsx)"
RECONCILE = r"(?:reconcile|match|deduplicate|reconciliaza|centralizeaza|compara|verifica|deduplica)"
END_RO = (r"(?:(?:iti )?(?:spun|zic)(?: \w+){0,3}$|(?:(?:voi )?termin|am terminat)(?: dictarea| de dictat)?$|"
          r"inchei(?: dictarea)?$|(?:la )?(?:final|sfarsit)(?:ul)?(?: dictarii)?$)")
END_EN = (r"(?:(?:i|me to) (?:say|tell you)(?: \w+){0,3}$|i(?: am|['’]m) done$|"
          r"(?:i|me to) finish(?: dictating| the dictation)?$|"
          r"(?:the )?end(?: of (?:the |my )?dictation)?$|my (?:signal|cue)$|done$)")
WAIT_RO = rf"(?:pana (?:cand )?|sa )?{END_RO}"
WAIT_EN = rf"(?:until|till|for) {END_EN}"
REQUESTS = {
    "sections": (r"(?:pe|cu|in|use|using|with) (?:sectiuni|sections)|raport structurat|"
                 r"structured report|structureaza raportul"),
    "narrative": (r"(?:text|format|stil|raport|scrie) (?:narativ|cursiv|continuu)|"
                  r"in (?:prose|narrative|paragraphs)|narrative (?:report|style|format)|continuous prose"),
    "verbatim": (r"verbatim|word for word|cuvant cu cuvant|mot a mot|"
                 r"exact (?:cum|ce) (?:am dictat|dictez)"),
    "diacritics-on": (r"(?:cu|foloseste|pune|adauga|pastreaza) diacritice(?:le)?|"
                      r"(?:with|use|keep|include|add) diacritics|diacritics on"),
    "diacritics-off": (r"(?:remove|omit|skip) diacritics|diacritics off|"
                       r"(?:scoate|elimina|omite) diacritice(?:le)?"),
    "short-headings": r"(?:sub)?titluri scurte|(?:short|brief) (?:section )?(?:headings|headers)",
    "no-headings": (r"(?:omit|remove|skip) (?:the )?(?:headings|headers)|"
                    r"(?:omite|elimina|scoate) (?:sub)?titlurile"),
    "wait-for-end": rf"(?:asteapta|astepti) {WAIT_RO}|wait {WAIT_EN}",
    "draft-now": (r"(?:redacteaza|scrie|genereaza) (?:(?:raportul |textul )?"
                  r"(?:acum|imediat|direct)|(?:acum|imediat|direct) raportul)$|"
                  r"(?:draft|write)(?: (?:it|the report|my report))? (?:now|immediately|right away)$"),
    "impression-only": (r"(?:doar|numai) concluzi(?:a|ile|i)|only (?:the )?(?:impression|conclusions?)|"
                        r"(?:impression|conclusions?) only"),
    "compare-prior": (rf"(?:compara|comparati){GAP}(?:anterioara|anterior|precedenta|precedent|vechi|veche)|"
                      rf"compare{GAP}(?:prior|previous|earlier)"),
    "quality-review": (r"proofread|quality (?:check|review)|"
                       r"(?:review|check) (?:my |the )?(?:report|dictation|consistency|for errors)|"
                       r"verifica (?:raportul|dictarea|coerenta|concordanta|greselile|textul)"),
    "excel-reconcile": RECONCILE + GAP + SHEET + "|" + SHEET + GAP + RECONCILE,
    "literature-table": (r"(?:literature|evidence|literature review) table|table of (?:studies|evidence)|"
                         rf"tabel{GAP}(?:literatura|literaturii|studii(?:le)?|articole(?:le)?|dovezi)"),
}
POSITIVE = {key: re.compile(r"\b(?:" + rule + r")\b") for key, rule in REQUESTS.items()}
PRESET_PHRASES = {
    key: re.compile(r"(?:" + rule.replace(GAP, r"(?: (?:de|cu|din|with|the|my)){0,2} ") + r")")
    for key, rule in REQUESTS.items()
}
PRESET_PREFIX = re.compile(r"^(?:create|prepare|make|draft|creeaza|pregateste|redacteaza|fa) "
                           r"(?:(?:a|an|the|un|o) )?")
NEGATIVE = re.compile(r"\b(?:nu|fara|no|not|never|without|avoid|don['’]?t)\b *")
NEGATED_REQUESTS = {
    "diacritics-off": r"(?:scrie )?(?:cu |with )?diacritic(?:e(?:le)?|s)",
    "no-headings": r"(?:sub)?titluri(?:le)?(?! scurte)|(?:section )?(?:headers|headings)",
    "verbatim": r"reformula(?:re|ri)?|reformulezi|parafraza|rephrase|rewrite|paraphrase|rephrasing",
    "wait-for-end": (rf"(?:scrie|scrii|redacta|redactezi|raspunde|raspunzi|incepe|incepi)"
                     rf"(?: raportul| textul| nimic)? pana (?:cand )?(?:nu )?{END_RO}|"
                     rf"(?:write|respond|draft)(?: the report)? (?:until|till) {END_EN}"),
    "draft-now": (rf"(?:a |trebuie sa )?(?:astepta|astepti|asteptare)(?:$| {WAIT_RO})|"
                  rf"(?:(?:need|you) to )?(?:wait|waiting)(?:$| {WAIT_EN})"),
}


FOLD = str.maketrans("ăâîșşțţ-", "aaisstt ")
CLAUSES = re.compile(r"[\n\r.,;:!?]+|\b(?:but|dar|ci|si|and)\b")
ONE_OFF = re.compile(
    r"\b(?:doar acum|de data (?:asta|aceasta)|pentru (?:acest (?:caz|raport|document)|"
    r"aceasta versiune|versiunea (?:asta|aceasta))|just this once|this time only|"
    r"(?:only )?for this (?:case|report|version|document))\b")


def signals(text):
    for line in io.StringIO(text):
        if 6 <= len(line) <= MAX_LINE:
            folded = line.strip().casefold().translate(FOLD)
            if ONE_OFF.search(folded) or folded.startswith((">", "`", "„", '"')) or re.match(
                    r"(?:explain|what|when|why|how|define|explica|ce inseamna|cand|de ce|cum)\b", folded):
                continue
            for clause in CLAUSES.split(folded):
                if len(clause) >= 6:
                    yield from clause_signals(" ".join(clause.split()))


def clause_signals(clause):
    clause = re.sub(r"(?<!\w)['’]|['’](?!\w)|[„“”\"]", "", clause)
    negative = NEGATIVE.search(clause)
    if negative:
        tail = clause[negative.end():]
        tail = re.sub(r"^(?:mai |vreau |sa |folosi |pune |adauga |use |add |include |want ){1,4}", "", tail)
        for key, rule in NEGATED_REQUESTS.items():
            if re.match(r"(?:" + rule + r")\b", tail):
                yield key
        clause = clause[:negative.start()]
    for key, pattern in POSITIVE.items():
        if pattern.search(clause):
            yield key


def duplicates_preset(label, counts):
    if "→" in label:
        return False
    phrase = " ".join(label.casefold().translate(FOLD).split())
    core = PRESET_PREFIX.sub("", phrase)
    return any(counts[key] >= 2 and (pattern.fullmatch(phrase) or pattern.fullmatch(core))
               for key, pattern in PRESET_PHRASES.items())


def user_messages(data, suffix):
    text = data.decode("utf-8-sig")
    if not text.strip() or "\0" in text:
        raise ValueError
    if suffix != ".jsonl":
        return [text]
    messages = []
    previous = None
    for line in io.StringIO(text):
        if len(line) > MAX_RECORD or not line.startswith(("{", " ", "\t")):
            continue
        try:
            record = json.loads(line, parse_int=str)
        except (ValueError, RecursionError):
            continue
        blocks = []
        for value in user_text(record):
            if not value.strip() or value.lstrip().startswith((
                "# AGENTS.md instructions", "<environment_context>", "<system-reminder>",
                "<local-command", "<command-", "<task-notification>", "<ide_", "<skill>",
                "<permissions instructions>", "<app-context>", "<subagent_notification>",
            )):
                continue
            blocks.append(value)
        if not blocks:
            continue
        kind = record["type"]
        turn = "\n".join(blocks).strip()
        if previous and {previous, kind} == {"response_item", "event_msg"} and turn == messages[-1]:
            previous = None
            continue
        messages.append(turn)
        previous = kind
    if not messages:
        raise ValueError
    return messages


REPORT = re.compile(r"\b(?:dictez|dictare|dictating|dictation|ct|irm|rmn|mri|rx|ecografi[ae]|"
                    r"radiografi[ae]|ultrasound|x ray)\b")
FINDING = re.compile(r"\b(?:se (?:observa|evidentiaza|constata)|fara semne|no evidence of|"
                     r"ficat\w*|plaman\w*|lungs?|liver|nodul\w*|leziun\w*|lesions?|fractur\w*|pleural\w*|"
                     r"pulmonar\w*|renal\w*|hepatic\w*|hemoragi\w*|hemorrhage|revarsat\w*|effusions?|"
                     r"\d+ *(?:mm|cm))\b")
HEADING = re.compile(
    r"(?:^|[.:\n])[ \t]*(?:(?P<context>indicati[ae]|indication|tehnica|technique|comparatie|comparison)|"
    r"(?P<findings>descriere|constatari|rezultat|findings)|(?P<impression>concluzi[aei]|impression|conclusions?))"
    r"(?:[ \t]*:|[ \t]*\n)\s*(?=\w)")
CONCLUSION = re.compile(r"\b(?:concluzi[aei]|impression|conclusions?)\b[,: ]+\w")
PART = re.compile(r"^(?:continui|continua|continuare|continue|continuing|continuation|(?:partea|part) \d+)\b")
ADDITION = re.compile(r"^(?:(?:de fapt[, ]+)?(?:mai )?(?:adaug|adauga|completez|completeaza)|"
                      r"(?:also )?add|addition)\b")
COURTESY = re.compile(
    r"^(?:(?:te rog(?: frumos)?|va rog|poti|puteti|ai putea|ati putea|vreau|as vrea|"
    r"scuze|please|can you|could you|would you)[ ,!:]+(?:sa |to )?)+")
CASE = re.compile(
    r"^(?:caz nou|alt caz|cazul urmator|urmatorul caz|alt pacient|alta pacienta|pacient(?:a)? nou(?:a)?|"
    r"(?:another|new|next) (?:patient|exam(?:ination)?|case(?! stud(?:y|ies)\b)))\b[\s.,:;!–—-]*")
EDIT = re.compile(
    r"^(?:rectific(?:a|i)?|corectez|corectie|corecteaza|corectezi|inlocuiest[ei]|"
    r"de fapt(?![, ]+(?:mai )?(?:adaug|adauga|completez|completeaza)\b)|"
    r"am gresit|(?:am vrut|voiam) sa spun|correction|i meant|replace)\b")
RELEASE = re.compile(
    r"(?:acum )?(?:(?:poti|puteti) (?:sa )?)?(?:(?:redact|gener)(?:a|eaza|ezi)|scri[ei])"
    r"(?: (?:acum|direct|imediat))?(?: (?:raportul|textul|varianta|versiunea)"
    r"(?: (?:complet(?:a)?|final(?:a)?))?)?(?: (?:acum|direct|imediat))?|"
    r"(?:now )?(?:you (?:can|may) )?(?:draft|write)(?: (?:it|the (?:complete |final )?"
    r"(?:report|draft|version)|my report))?(?: (?:now|immediately|right away))?")
OPENING = re.compile(r"^(?:dictez|dictating|dictation)\b[^?!\n]{0,60}$")
SENTENCE = re.compile(r"\b\w+(?:[ \t]+\w+){2}\.(?=\s|$)")
STRUCTURED = re.compile(
    r"(?:(?:dictez|dictare|dictating|dictation) )?"
    r"(?:ct|irm|rmn|mri|rx|ecografi[ae]|radiografi[ae]|ultrasound|x ray)\b[^.:\n?]{0,60}[.:\n].*"
    r"\b(?:concluzi[aei]|impression|conclusions?)\b[,: ]+\w", re.DOTALL)
TASK = re.compile(
    r"(?:^|\n)[ \t]*(?:(?:buna|salut|hello|hi|te rog(?: frumos)?|va rog|poti|puteti|ai putea|vreau|as vrea|"
    r"ajuta ma|please|can you|could you|would you|i want you|help me)[ ,!]+)*(?:sa |to )?(?:mi |ne |l |o )?"
    r"(?:verific[ai]|verificati|corecteaza|corectezi|corectati|revizuieste|revizuiesti|tradu|traduc[ei]|"
    r"compar[ai]|comparati|rezum[ai]|analizeaza|analizezi|"
    r"check|review(?! of)|proofread|translate|compare|summari[sz]e|correct)\b|"
    r"\braport\w* (?:unui|unei|altui) (?:coleg\w*|medic)\b|\bcolleague")
ANNOUNCED = re.compile(r"\b(?:raport\w*|rapoart\w*|text\w*|reports?|mai jos|urmato\w*|below|following)\b")


@dataclass
class _Dictation:
    parts: list[str] = field(default_factory=list)
    released: bool = False

    @property
    def findings(self):
        return has_findings("\n".join(self.parts))

    def accepts(self, text, finding, headings):
        if self.released:
            return False
        if not self.parts:
            return bool(finding or REPORT.match(text))
        if headings[:1] == ["impression"] or CONCLUSION.match(text):
            return True
        return (finding and not REPORT.search(text) and "findings" not in headings
                and not CONCLUSION.search(self.parts[-1]) and not text.endswith("?"))


def has_findings(text):
    return FINDING.search(text) or (STRUCTURED.match(text) and not text.endswith("?"))


def request_only(message):
    """Return the request without the report pasted beside it."""
    for line in message.splitlines():
        if TASK.search(line.strip().casefold().translate(FOLD)):
            return re.split(r"[.:]", line, maxsplit=1)[0]


def dictation_style(messages):
    styles = set()
    requests = set()
    reports = []
    workflows = []
    active = None
    pasted = False
    for message in messages:
        text = message.strip().casefold().translate(FOLD)
        control = COURTESY.sub("", text)
        boundary = CASE.match(control)
        if boundary:
            active = _Dictation()
            reports.append(active)
            pasted = False
            text = control[boundary.end():]
            control = COURTESY.sub("", text)
            if not text:
                workflows.append(None)
                continue
        if active and active.parts and text == active.parts[-1]:
            workflows.append(None)
            continue
        headings = [match.lastgroup for match in HEADING.finditer(text)]
        finding = has_findings(text)
        one_off = ONE_OFF.search(text)
        announced, pasted = pasted, False
        editing = EDIT.match(control)
        if TASK.search(text) and (not (active and editing) or ANNOUNCED.search(text)):
            pasted = bool(not finding and ANNOUNCED.search(text))
            active = None
            request = request_only(message) if finding else message
            if one_off:
                request = None
            workflows.append(request)
            if request:
                requests.update(signals(request))
            continue
        if announced and finding and not text.startswith(("dictez", "dictating", "dictation")):
            pasted = True
            workflows.append(None)
            continue
        if one_off:
            if boundary or (not editing and (REPORT.search(text) or "findings" in headings)):
                active = _Dictation([text])
            workflows.append(None)
            continue
        if editing and (active or finding):
            if active and active.findings:
                styles.add("corrections")
            workflows.append(None)
            continue
        if active and RELEASE.fullmatch(control.rstrip(" .!?")) and active.findings:
            active.released = True
            styles.add("draft-release")
            workflows.append(None)
            continue
        continuation = (PART.match(control) or ADDITION.match(control)) and (
            finding or CONCLUSION.search(text))
        requests.update(signals(message))
        if active and (continuation or active.accepts(text, finding, headings)):
            if not active.released:
                active.parts.append(text)
        elif (finding and (REPORT.search(text) or "findings" in headings)) or OPENING.match(text):
            active = _Dictation([text])
            reports.append(active)
        elif not boundary:
            active = None
        workflows.append(None if active or boundary else message)

    for report in reports:
        text = "\n".join(report.parts)
        if not has_findings(text):
            continue
        headings = [match.lastgroup for match in HEADING.finditer(text)]
        conclusion = "impression" in headings or CONCLUSION.search(text)
        prose = not headings and not conclusion and len(SENTENCE.findall(text)) >= 2
        if len(report.parts) > 1:
            styles.add("multi-message")
        elif not PART.match(text) and (conclusion or prose):
            styles.add("single-message")
        if len(set(headings)) >= 2:
            styles.add("sections")
            if headings == ["findings", "impression"]:
                styles.add("short-headings")
        elif prose:
            styles.add("narrative")
    return styles, workflows, requests


def shared_opening(turns, earlier):
    """Count the opening turns already seen in another file, such as a second export or a fork."""
    longest = max((sum(1 for _ in takewhile(lambda pair: pair[0] == pair[1], zip(turns, other)))
                   for other in earlier), default=0)
    return longest if longest >= MIN_SHARED_TURNS else 0


def manual_sources(names):
    kinds = {".jsonl": "manual_sessions", ".md": "manual_memory", ".txt": "manual_memory"}
    return [(kinds.get(Path(name).suffix.lower(), "manual_other"), name) for name in names]


def aggregate(selected, miner=None, discovery=None):
    totals = Counter(key for key, _ in selected)
    groups = [key for key in discovery if key.endswith(("_sessions", "_memory"))] if discovery else totals
    coverage = {}
    for key in groups:
        coverage[key] = {"selected": totals[key], "processed": 0, "evidence_files": 0}
        if discovery:
            coverage[key]["discovered"] = discovery[key]
    openings = []
    overlapping = 0
    counts = Counter()
    note_counts = Counter()
    style_counts = Counter()
    seen = set()
    contents = set()
    remaining = MAX_TOTAL
    for key, name in selected[:MAX_FILES]:
        source = coverage[key]
        try:
            path, info = checked_path(name)
            identity = (info.st_dev, info.st_ino)
            if identity in seen or not 0 < info.st_size <= min(MAX_FILE, remaining):
                continue
            flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
            with os.fdopen(os.open(path, flags), "rb") as stream:
                if not os.path.samestat(info, os.fstat(stream.fileno())):
                    continue
                seen.add(identity)
                remaining -= info.st_size
                data = stream.read(info.st_size)
                if len(data) != info.st_size or os.fstat(stream.fileno()).st_size != len(data):
                    continue
            digest = hashlib.sha256(data).digest()
            if digest in contents:
                continue
            contents.add(digest)
            suffix = path.suffix.lower()
            messages = user_messages(data, suffix)
            if suffix == ".jsonl":
                turns = [hashlib.sha256(" ".join(message.casefold().split()).encode("utf-8", "surrogatepass")).digest()
                         for message in messages]
                shared = shared_opening(turns, openings)
                openings.append(turns)
                overlapping += bool(shared)
                messages = messages[shared:]
                if not messages:
                    source["processed"] += 1
                    continue
                styles, messages, requests = dictation_style(messages)
                counts.update(requests)
                style_counts.update(styles)
                if miner is not None and messages:
                    miner.add(messages)
            else:
                note_counts.update({signal for note in messages for signal in signals(note)})
            source["processed"] += 1
            source["evidence_files"] += 1
        except (OSError, ValueError, OverflowError):
            continue
    for source in coverage.values():
        source["skipped"] = source["selected"] - source["processed"]
    read = sum(source["processed"] for source in coverage.values())
    incomplete_discovery = discovery and any(discovery.get(key) for key in (
        "oversized", "discovery_truncated", "hosts_unavailable"))
    return {"files_read": read, "files_skipped": len(selected) - read,
            "sample_incomplete": read < len(selected) or bool(incomplete_discovery),
            "files_overlapping": overlapping, "signals": counts,
            "dictation_style": style_counts, "note_signals": note_counts, "coverage": coverage}


def main(argv):
    args = options(argv)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    discovery = None
    if args.auto:
        from sources import discover
        selected, discovery = discover(args.source, ROOTS, checked_path, MAX_FILES, MAX_FILE, args.include_memory)
    else:
        selected = manual_sources(pick(args.source) if args.pick else args.file)

    miner = None
    if not args.counts_only:
        from patterns import WorkflowMiner
        miner = WorkflowMiner()
    result = aggregate(selected, miner, discovery)
    if discovery is not None:
        result["discovery"] = discovery
    if args.counts_only:
        return result
    candidates = miner.candidates(lambda label: duplicates_preset(label, result["signals"]))
    result["candidate_count"] = len(candidates)
    if args.review and candidates:
        try:
            from review import review
            approved = review(candidates, args.review)
        except Exception:
            result["review"] = "unavailable"
        else:
            if approved is None:
                return {"review": "cancelled"}
            result["review"] = "reviewed"
            if approved:
                result["approved_workflows"] = approved
    return result


if __name__ == "__main__":
    try:
        result = main(sys.argv[1:])
    except (Exception, KeyboardInterrupt):
        print(json.dumps(aggregate([])))
        sys.exit(2)
    print(json.dumps(result, sort_keys=True))
