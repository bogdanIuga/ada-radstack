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
    parser.add_argument("--review", choices=("ro", "en"), help="Review candidate labels on this computer.")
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
    "wait-for-end": (r"asteapta (?:pana|finalul|sfarsitul|sa termin)|"
                     r"wait (?:until|till|for) (?:i|my|the end|the final|done|finish)"),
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
NEGATIVE = re.compile(r"\b(?:nu|fara|no|not|never|without|avoid|don['’]t)\b *")
NEGATED_REQUESTS = {
    "diacritics-off": r"(?:scrie )?(?:cu |with )?diacritic(?:e(?:le)?|s)",
    "no-headings": r"(?:sub)?titluri(?:le)?(?! scurte)|(?:section )?(?:headers|headings)",
    "verbatim": r"reformula(?:re|ri)?|reformulezi|parafraza|rephrase|rewrite|paraphrase|rephrasing",
    "wait-for-end": r"(?:scrie|redacta|raspunde) pana|(?:write|respond|draft) until",
}


FOLD = str.maketrans("ăâîșşțţ-", "aaisstt ")
CLAUSES = re.compile(r"[\n\r.,;:!?]+|\b(?:but|dar|ci|si|and)\b")


def signals(text):
    for line in io.StringIO(text):
        if len(line) >= 6:
            for clause in CLAUSES.split(line[:MAX_LINE].casefold().translate(FOLD)):
                if len(clause) >= 6:
                    yield from clause_signals(" ".join(clause.split()))


def clause_signals(clause):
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
    return any(counts[key] and (pattern.fullmatch(phrase) or pattern.fullmatch(core))
               for key, pattern in PRESET_PHRASES.items())


def user_messages(data, suffix):
    text = data.decode("utf-8-sig")
    if not text.strip() or "\0" in text:
        raise ValueError
    if suffix != ".jsonl":
        return [text]
    sources = {}
    for line in io.StringIO(text):
        if len(line) > MAX_RECORD or not line.startswith(("{", " ", "\t")):
            continue
        try:
            record = json.loads(line, parse_int=str)
        except (ValueError, RecursionError):
            continue
        for value in user_text(record):
            if not value.strip() or value.lstrip().startswith((
                "# AGENTS.md instructions", "<environment_context>", "<system-reminder>",
                "<local-command", "<command-", "<task-notification>", "<ide_",
            )):
                continue
            source = "fallback" if record["type"] == "event_msg" else "primary"
            sources.setdefault(source, []).append(value)
    if not sources:
        raise ValueError
    return sources["primary"] if "primary" in sources else sources["fallback"]


def aggregate(names, miner=None):
    counts = Counter()
    seen = set()
    contents = set()
    read = 0
    remaining = MAX_TOTAL
    for name in names[:MAX_FILES]:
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
            messages = user_messages(data, path.suffix.lower())
            counts.update({key for message in messages for key in signals(message)})
            if miner is not None:
                miner.add(messages)
            read += 1
        except (OSError, ValueError, OverflowError):
            continue
    return {"files_read": read, "files_skipped": len(names) - read, "signals": counts}


def main(argv):
    args = options(argv)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from patterns import WorkflowMiner

    discovery = None
    if args.auto:
        from sources import discover
        names, discovery = discover(args.source, ROOTS, checked_path, MAX_FILES, args.include_memory)
    elif args.pick:
        names = pick(args.source)
    else:
        names = args.file
    miner = WorkflowMiner()
    result = aggregate(names, miner)
    if discovery is not None:
        result["discovery"] = discovery
    candidates = [(label, support) for label, support in miner.candidates()
                  if not duplicates_preset(label, result["signals"])]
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
