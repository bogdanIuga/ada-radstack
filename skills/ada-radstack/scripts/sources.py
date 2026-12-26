"""Locate local conversation files and optional memory notes without reading them."""

import calendar
from itertools import islice, zip_longest
import os
from pathlib import Path
import re


MAX_ENTRIES = 8192
MAX_DIRECTORIES = 512
CODEX_NOTES = ("MEMORY.md", "memory_summary.md", "raw_memories.md")


def host_root(value):
    home = Path.home()
    root = Path(value)
    if (not root.is_absolute() or not root.name or root == home or ".." in root.parts
            or value.startswith(("//", "\\\\")) or value != value.strip()
            or any(ord(char) < 32 for char in value)):
        raise ValueError
    if os.name == "nt":
        from ctypes import windll

        if (len(root.drive) != 2 or ":" in str(root)[len(root.drive):]
                or any(part.endswith((" ", ".")) for part in root.parts)
                or windll.kernel32.GetDriveTypeW(root.anchor) not in (2, 3, 5, 6)):
            raise ValueError
    return root


class _Scan:
    def __init__(self, checked_path):
        self.checked_path = checked_path
        self.directories = MAX_DIRECTORIES
        self.entries = MAX_ENTRIES
        self.truncated = False
        self.files = []

    def names(self, directory):
        if not self.directories or not self.entries:
            self.truncated = True
            return
        self.directories -= 1
        try:
            path, _ = self.checked_path(directory, directory=True)
            with os.scandir(path) as entries:
                for entry in entries:
                    if not self.entries:
                        self.truncated = True
                        break
                    self.entries -= 1
                    if not entry.name.startswith("."):
                        yield entry.name
        except PermissionError:
            self.truncated = True
        except (OSError, ValueError):
            return

    def add(self, candidate):
        try:
            path, info = self.checked_path(candidate)
        except PermissionError:
            self.truncated = True
            return
        except (OSError, ValueError):
            return
        if info.st_nlink == 1 and info.st_size:
            self.files.append((info.st_mtime_ns, path, info.st_size))


def _rollouts(scan, directory, names):
    for name in names:
        if name.startswith("rollout-") and name.endswith(".jsonl"):
            scan.add(directory / name)


def _codex_sessions(scan, sessions):
    names = list(scan.names(sessions))
    _rollouts(scan, sessions, names)
    for year in sorted(names, reverse=True):
        if not re.fullmatch(r"[0-9]{4}", year) or year == "0000":
            continue
        for month in sorted(scan.names(sessions / year), reverse=True):
            if not re.fullmatch(r"0[1-9]|1[0-2]", month):
                continue
            folder = sessions / year / month
            days = calendar.monthrange(int(year), int(month))[1]
            for day in sorted(scan.names(folder), reverse=True):
                if re.fullmatch(r"[0-9]{2}", day) and 1 <= int(day) <= days:
                    _rollouts(scan, folder / day, scan.names(folder / day))


def _codex_memory(scan, root):
    for name in ("memories", "memories_v2"):
        folder = root / name
        for note in CODEX_NOTES:
            scan.add(folder / note)
        summaries = folder / "rollout_summaries"
        for note in scan.names(summaries):
            if note.endswith(".md"):
                scan.add(summaries / note)


def _claude(sessions, memory, projects):
    folders = []
    for name in sessions.names(projects):
        try:
            path, info = sessions.checked_path(projects / name, directory=True)
        except PermissionError:
            sessions.truncated = True
            if memory is not None:
                memory.truncated = True
            continue
        except (OSError, ValueError):
            continue
        folders.append((info.st_mtime_ns, path))
    for _, folder in sorted(folders, reverse=True):
        for name in sessions.names(folder):
            if (name.endswith(".jsonl") and name.lower() != "history.jsonl"
                    and not name.startswith("agent-")):
                sessions.add(folder / name)
        if memory is not None:
            for name in memory.names(folder / "memory"):
                if name.endswith(".md"):
                    memory.add(folder / "memory" / name)


def discover(source, roots, checked_path, limit, max_size, include_memory=False):
    """Interleave the newest files from each group and report counts before selection."""
    if source not in ("codex", "claude", "both") or limit < 1:
        raise ValueError
    hosts = ("codex", "claude") if source == "both" else (source,)
    sessions = {host: _Scan(checked_path) for host in hosts}
    memory = {host: _Scan(checked_path) for host in hosts} if include_memory else {}
    unavailable = 0
    for host in hosts:
        try:
            variable, default = roots[host]
            location = os.getenv(variable, str(Path.home() / default))
            root, _ = checked_path(host_root(location), directory=True)
        except (OSError, RuntimeError, ValueError):
            unavailable += 1
            continue
        if host == "codex":
            _codex_sessions(sessions[host], root / "sessions")
            if include_memory:
                _codex_memory(memory[host], root)
        else:
            _claude(sessions[host], memory.get(host), root / "projects")

    groups = {f"{host}_sessions": scan for host, scan in sessions.items()}
    groups.update({f"{host}_memory": scan for host, scan in memory.items()})
    counts = {key: len(scan.files) for key, scan in groups.items()}
    ordered = [sorted((item for item in scan.files if item[2] <= max_size), reverse=True)
               for scan in groups.values()]
    eligible = sum(map(len, ordered))
    counts["oversized"] = sum(counts.values()) - eligible
    counts["hosts_unavailable"] = unavailable
    counts["discovery_truncated"] = eligible > limit or any(scan.truncated for scan in groups.values())
    selected = ((key, item[1]) for row in zip_longest(*ordered)
                for key, item in zip(groups, row) if item is not None)
    return list(islice(selected, limit)), counts
