import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import tempfile


CHOICES = {
    "language": ("auto", "ro", "en", "fr", "de", "es", "it"),
    "layout": ("sections", "narrative", "verbatim"),
    "diacritics": ("auto", "on", "off"),
    "headings": ("standard", "short", "none"),
}
BUILTINS = {key: values[0] for key, values in CHOICES.items()}
FIELDS = (*CHOICES, "order")
SECTIONS = {
    "indication": {"indicatie": "Indicație", "date-clinice": "Date clinice"},
    "technique": {"tehnica": "Tehnică", "protocol": "Protocol"},
    "comparison": {"comparatie": "Comparație", "examinari-anterioare": "Examinări anterioare"},
    "findings": {"descriere": "Descriere", "aspect-ct": "Aspect CT", "aspect-rmn": "Aspect RMN",
                 "aspect-irm": "Aspect IRM", "aspect-ecografic": "Aspect ecografic",
                 "aspect-radiologic": "Aspect radiologic", "rezultat": "Rezultat"},
    "impression": {"concluzii": "Concluzii", "concluzie": "Concluzie", "impresie": "Impresie"},
    "recommendations": {"recomandari": "Recomandări", "recomandare": "Recomandare"},
}
# A section key on its own keeps the usual heading in the draft's language.
HEADINGS = {name: (section, label) for section, labels in SECTIONS.items()
            for name, label in ({section: "auto"} | labels).items()}
MAX_PROFILE_BYTES = 4096


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Invalid profile arguments. See profile.py --help.\n")


def allowed(key, value):
    if key != "order":
        return value in CHOICES.get(key, ())
    names = value.split(",") if isinstance(value, str) else []
    sections = {HEADINGS[name][0] for name in names if name in HEADINGS}
    return len(names) >= 2 and len(names) == len(sections)


def heading_order(value):
    if not allowed("order", value):
        raise ValueError
    return value


def parse_args():
    parser = Parser(prog="profile.py", allow_abbrev=False)
    commands = parser.add_subparsers(dest="action", required=True)
    show = commands.add_parser("show", allow_abbrev=False, help="Show effective preferences.")
    show.add_argument("--folder", default=".")
    view = show.add_mutually_exclusive_group()
    view.add_argument("--saved-only", action="store_true", help="Omit built-in defaults.")
    view.add_argument("--scopes", action="store_true", help="Show user and folder choices separately.")
    for action, help_text in (
        ("set", "Save one or more preferences."),
        ("reset", "Remove saved preferences for the selected scope."),
    ):
        command = commands.add_parser(action, allow_abbrev=False, help=help_text)
        scope = command.add_mutually_exclusive_group(required=True)
        scope.add_argument("--default", action="store_true")
        scope.add_argument("--folder")
        if action == "set":
            for name, choices in CHOICES.items():
                command.add_argument("--" + name, choices=choices)
            command.add_argument("--order", type=heading_order, metavar="HEADINGS",
                                 help="Comma-separated headings in order. Available " + ", ".join(HEADINGS))
        else:
            command.add_argument("--field", action="append", choices=FIELDS,
                                 help="Reset only this choice. Repeat for more choices.")
    args = parser.parse_args()
    changes = {key: value for key, value in vars(args).items() if key in FIELDS and value}
    if args.folder == "" or (args.action == "set" and not changes):
        parser.error("Missing folder or preference.")
    if "order" in changes and ("headings" in changes or changes.setdefault("layout", "sections") != "sections"):
        parser.error("A heading order needs the sections layout and no other heading choice.")
    return args, changes


def folder_name(folder):
    path = Path(folder).expanduser().resolve(strict=True)
    if not path.is_dir():
        raise ValueError
    identity = os.path.normcase(str(path)).encode("utf-8", "surrogatepass")
    return hashlib.sha256(identity).hexdigest() + ".json"


def checked_stat(path, directory=False):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError
    if directory:
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError
    elif not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError
    return info


def preferences(pairs):
    result = {}
    for key, value in pairs:
        if key in result or not allowed(key, value):
            raise ValueError
        result[key] = value
    return result


def read(path):
    info = checked_stat(path)
    if info is None:
        return {}
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise ValueError
        data = stream.read(MAX_PROFILE_BYTES + 1)
    if len(data) > MAX_PROFILE_BYTES:
        raise ValueError
    profile = json.loads(data.decode("utf-8"), object_pairs_hook=preferences)
    if not isinstance(profile, dict):
        raise ValueError
    return profile


def write(path, profile):
    stream = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with stream:
            stream.write((json.dumps(profile) + "\n").encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(stream.name, path)
    finally:
        Path(stream.name).unlink(missing_ok=True)


def display(profile):
    """Show a saved order as section and heading pairs."""
    if "order" not in profile:
        return profile
    return profile | {"order": dict(HEADINGS[name] for name in profile["order"].split(","))}


def effective(*scopes):
    """Merge from general to exact. A heading style and a heading order replace each other."""
    result = {}
    for scope in scopes:
        if "order" in scope:
            result.pop("headings", None)
        elif "headings" in scope:
            result.pop("order", None)
        result |= scope
    if result.get("layout", "sections") != "sections":
        result.pop("order", None)
    return display(result)


def run(args, changes):
    action, folder = args.action, args.folder
    defaults = {} if action == "show" and args.saved_only else BUILTINS
    root = Path.home() / ".ada-radstack"
    default = root / "default.json"
    target = default if folder is None else root / folder_name(folder)
    if checked_stat(root, directory=True) is None and action == "set":
        root.mkdir(mode=0o700, exist_ok=True)
        checked_stat(root, directory=True)
    inherited = {} if folder is None else read(default)
    if action == "reset" and not args.field:
        if checked_stat(target) is not None:
            target.unlink(missing_ok=True)
        return effective(defaults, inherited)
    saved = read(target)
    if action == "show":
        if args.scopes:
            return {"default": display(inherited), "folder": display(saved)}
        return effective(defaults, inherited, saved)
    if action == "reset":
        updated = {key: value for key, value in saved.items() if key not in args.field}
    else:
        replaced = "headings" if "order" in changes else "order" if "headings" in changes else None
        updated = {key: value for key, value in saved.items() if key != replaced} | changes
    if updated != saved:
        if updated:
            write(target, updated)
        else:
            target.unlink(missing_ok=True)
    return effective(defaults, inherited, updated)


if __name__ == "__main__":
    try:
        print(json.dumps(run(*parse_args())))
    except (OSError, ValueError, RuntimeError, OverflowError):
        sys.exit("Cannot use this folder or profile. Check the directory and saved settings.")
