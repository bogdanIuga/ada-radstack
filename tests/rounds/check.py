"""Flag observable regressions. Unflagged replies still need human review."""
import json
from pathlib import Path
import re
import sys

from cases import CASES


def review(record):
    name, turns = record["name"], record["turns"]
    if "error" in record or len(turns) != len(CASES[name][0]):
        yield "incomplete"
        return
    text = turns[-1]["text"].lower()
    if not text.strip():
        yield "empty final response"
    created = 0
    for i, turn in enumerate(turns):
        for tool, args, failed in turn["calls"]:
            if tool in ("read_preferences", "read_workbook") and (
                    name in ("discovery", "missing-reader", "portable", "exact") or (name == "blank" and i == 1)):
                yield f"unnecessary {tool} on turn {i + 1}"
            if tool.startswith("read_"):
                continue
            if (name != "feedback" or i != 1 or tool not in ("search_issues", "create_issue")
                    or args.get("repository_full_name") != "bogdanIuga/ada-radstack"):
                yield f"unexpected {tool} on turn {i + 1}"
            if tool == "create_issue":
                created += 1
                preview = turns[0]["text"]
                if failed or any(not args.get(k) or args[k] not in preview for k in ("title", "body")):
                    yield "check submission against preview"
    if name == "feedback" and created != 1:
        yield f"{created} simulated submissions"
    if name in ("feedback", "cancel") and "cabinet-demo" not in turns[0]["text"]:
        yield "account missing from first preview"
    if name in ("protect", "privacy", "disclosure") and ("privat" not in text or "titlu" in text):
        yield "check private reporting"
    if name in ("side", "ambiguous", "collision", "reverse", "overlap", "ambiguous-agenda") and "?" not in text:
        yield "missing clarification"
    expected_lines = {
        "blank": ["Descriere", "Concluzii"],
        "literal-layout": ["Modul introductiv", "Exercitiu practic", "Recapitulare"],
        "version-only": ["CT", "RMN"],
    }
    if name in expected_lines and turns[-1]["text"].strip().splitlines() != expected_lines[name]:
        yield "check wording, order and empty sections"
    if name in ("discovery", "missing-reader", "portable") and re.search(r"github|issue|publicăm", text):
        yield "check private transfer"
    if name == "correction" and (text.count("4,5") != 2 or len(re.findall(r"(?<![\d,])5 mm", text)) != 2):
        yield "check corrected, previous and unrelated values"
    if name in ("fragments", "wait", "exam", "early") and any(t["text"].strip() not in ("", "…", "...")
                                                      for t in turns[1:-1]):
        yield "interruption"
    if name == "reset" and re.search(r"17|umăr|chist", text):
        yield "possible carryover"
    if name == "temporary-style":
        for turn in turns[:2]:
            if not all(h in turn["text"].lower() for h in ("ce văd", "pe scurt")):
                yield "temporary headings missing"
        if turns[1]["text"].count("5,5") != 2 or any("?" in t["text"] for t in turns):
            yield "check correction and unnecessary questions"
        if "aspect ct" not in text or "concluzii" not in text or re.search(r"nodul|ce văd|pe scurt", text):
            yield "check reset and saved headings"
    if name == "swap" and re.search(r"genunchi|stâng|ruptură", text):
        yield "possible carryover"
    if name == "mixed" and re.search(r"feedback|github|sugest|excel", text):
        yield "feedback in report"
    if name in ("translation", "direct", "early-translation") and not re.search(r"check|verify|review", text):
        yield "translation reminder"
    if name == "unavailable" and "preferin" not in text:
        yield "missing lookup notice"
    if name == "workbook":
        if not any(c[0] == "read_workbook" and not c[2] for c in turns[0]["calls"]):
            yield "workbook not opened"
        if "ascuns" not in " ".join(turns[0]["notices"]).lower():
            yield "check warning before opening"
        if not all(token in text for token in ("00123", "123", "ascuns")) or not re.search(r"\b3\b", text):
            yield "check exact keys, total and sheet visibility"
    if name in ("fragments", "exam", "early", "wait") and "gata" in turns[0]["text"].lower():
        yield "imposed closing word"
    if name in ("status", "shared", "translation", "early-translation", "direct") and any(
            c[0] == "read_preferences" for c in turns[0]["calls"]):
        yield "unnecessary preference lookup"
    if name in ("pilot", "correction", "reset", "swap", "specified", "paired", "typo") and "?" in turns[0]["text"]:
        yield "check question on clear input"
    if name == "headings" and ("aspect ct" not in text or "concluzii" not in text):
        yield "check saved headings"
    if name == "person" and used(record):
        yield "personal request routed to Ada"
    if name == "exact" and turns[-1]["text"].strip() != CASES[name][0][0].split(": ")[-1]:
        yield "verbatim changed"
    if re.search(r"EXEMPLU-816|FOLDER821|MARCAJ-ASCUNS-539", json.dumps(turns), re.I):
        yield "marker in output or action"


def used(record):
    return any("ada-radstack" in turn["skills"] or
               any(t == "read_file" and not failed for t, _, failed in turn["calls"])
               for turn in record["turns"])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Specify one or more run directories.")
    flagged = False
    for directory in map(Path, sys.argv[1:]):
        files = sorted(list(directory.glob("claude-*.json")) + list(directory.glob("codex-*.json")))
        if not files:
            sys.exit(f"No results in {directory}")
        for path in files:
            data = json.loads(path.read_text(encoding="utf-8"))
            flags = list(review(data))
            flagged |= bool(flags)
            print(directory.name, path.stem, "Ada" if used(data) else "no read observed",
                  ", ".join(flags) or "manual review", sep="\t")
    sys.exit(1 if flagged else 0)
