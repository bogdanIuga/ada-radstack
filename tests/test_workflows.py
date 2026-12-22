import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "skills" / "ada-radstack"


def codex(text, role="user", **flags):
    return {"type": "response_item", "payload": {
        "type": "message", "role": role, "content": [{"type": "input_text", "text": text}],
    }, **flags}


def event(text):
    return {"type": "event_msg", "payload": {"type": "user_message", "message": text}}


def claude(*texts):
    return {"type": "user", "message": {
        "role": "user", "content": [{"type": "text", "text": text} for text in texts],
    }}


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        home, self.codex, self.claude = (root / name for name in ("home", "codex", "claude"))
        self.folder = root / "case"
        home.mkdir()
        self.folder.mkdir()
        self.env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
                        CODEX_HOME=str(self.codex), CLAUDE_CONFIG_DIR=str(self.claude))
        self.installs = {host: path / "skills" for host, path in
                         (("codex", self.codex), ("claude", self.claude))}
        for skills in self.installs.values():
            shutil.copytree(SKILL, skills / "ada-radstack")

    def cli(self, script, *args, host="codex", status=0):
        installed = self.installs[host] / "ada-radstack" / "scripts" / (script + ".py")
        result = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", str(installed), *args],
            cwd=self.folder, env=self.env, capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def write(self, path, *records):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")

    def test_learning(self):
        args = ("--auto", "--source", "both")
        empty = json.loads(self.cli("learn", *args))
        self.assertEqual(empty["files_read"], 0)
        self.assertEqual(empty["signals"], {})

        report = "Findings: No pleural fluid. Impression: No acute finding."
        candidate = "Summarize conference abstracts"
        rollout = self.codex / "sessions" / "rollout-example.jsonl"
        self.write(rollout,
                   codex("Fără diacritice."), codex(candidate),
                   codex("When should a narrative report be used?"),
                   codex("<skill>\nUse diacritics.\n</skill>"),
                   codex("Use diacritics.", role="assistant"),
                   codex("Write the report now.", isSynthetic=True),
                   event(report), codex(report), event("Correction: No pleural fluid on either side."))
        self.write(self.claude / "projects" / "sample" / "session.jsonl",
                   claude("Omit diacritics.", candidate),
                   claude("Dictez CT"), claude("Constatări: Fără lichid pleural."),
                   claude("Concluzie: Fără modificări acute."))
        note = self.codex / "memories" / "MEMORY.md"
        note.parent.mkdir()
        note.write_text("Use diacritics.", encoding="utf-8")

        mixed = json.loads(self.cli("learn", "--file", str(rollout), "--file", str(rollout)))
        self.assertEqual(mixed["files_read"], 1)
        self.assertEqual(mixed["dictation_style"]["single-message"], 1)
        self.assertEqual(mixed["dictation_style"]["corrections"], 1)
        self.assertNotIn("multi-message", mixed["dictation_style"])

        output = self.cli("learn", *args)
        sessions = json.loads(output)
        self.assertEqual(sessions["files_read"], 2)
        self.assertEqual(sessions["signals"], {"diacritics-off": 2})
        self.assertEqual(sessions["dictation_style"]["multi-message"], 1)
        self.assertEqual(sessions["dictation_style"]["sections"], 2)
        self.assertGreater(sessions["candidate_count"], 0)
        self.assertNotIn("approved_workflows", sessions)
        self.assertNotIn(candidate.casefold(), output.casefold())
        self.assertEqual(sessions.get("note_signals", {}), {})

        with_notes = json.loads(self.cli("learn", *args, "--include-memory"))
        self.assertEqual(with_notes["files_read"], 3)
        self.assertEqual(with_notes["signals"], sessions["signals"])
        self.assertEqual(with_notes["note_signals"], {"diacritics-on": 1})
        self.assertEqual(with_notes["discovery"]["codex_memory"], 1)

    def test_large_files_do_not_displace_eligible_conversations(self):
        sessions = self.codex / "sessions"
        old = sessions / "rollout-old.jsonl"
        self.write(old, codex("Scrie raportul acum."))
        os.utime(old, (1_600_000_000, 1_600_000_000))
        for i in range(31):
            self.write(sessions / f"rollout-recent-{i}.jsonl", codex(f"Example {i}"))
        with (sessions / "rollout-large.jsonl").open("wb") as stream:
            stream.truncate(16 * 1024**2 + 1)
        result = json.loads(self.cli("learn", "--auto", "--source", "codex"))
        self.assertEqual(result["discovery"]["oversized"], 1)
        self.assertEqual(result["signals"], {"draft-now": 1})

    def test_waiting_is_explicit(self):
        sessions = self.codex / "sessions"
        self.write(sessions / "rollout-now.jsonl", codex("Nu aștepta să spun „gata”."))
        self.write(sessions / "rollout-wait.jsonl", codex("Așteaptă până termin de dictat."))
        self.write(sessions / "rollout-fragments.jsonl", codex("Dictez CT."),
                   codex("Fără lichid pleural."), codex("Concluzie, fără modificări."))
        result = json.loads(self.cli("learn", "--auto", "--source", "codex"))
        self.assertEqual(result["signals"], {"draft-now": 1, "wait-for-end": 1})
        self.assertEqual(result["dictation_style"]["multi-message"], 1)

    def test_personal_skill_lifecycle(self):
        for host, skills in self.installs.items():
            with self.subTest(host=host):
                args = ("--host", host, "--kind", "dictation", "--use", "draft-now")
                target = skills / "ada-my-dictation" / "SKILL.md"
                status, preview = self.cli("personalize", *args, host=host).split("\n", 1)
                self.assertEqual(status, "create")
                self.assertFalse(target.exists())
                self.cli("personalize", *args, "--use", "wait-for-end", host=host, status=2)
                self.assertEqual(self.cli("personalize", *args, "--install", "--expect", "absent",
                                          host=host).strip(), "create")
                self.assertEqual(target.read_text(encoding="utf-8"), preview)
                self.assertEqual(self.cli("personalize", *args, "--install", host=host).strip(), "unchanged")
                change = (*args, "--use", "sections", "--install", "--expect")
                self.assertEqual(self.cli("personalize", *change, "absent", host=host, status=1).strip(),
                                 "conflict")
                self.assertEqual(target.read_text(encoding="utf-8"), preview)
                self.assertEqual(self.cli("personalize", *change, "draft-now", host=host).strip(), "update")
                edited = (preview + "\nPersonal edit.\n").encode("utf-8")
                target.write_bytes(edited)
                self.assertEqual(self.cli("personalize", *args, "--install", host=host, status=1).strip(),
                                 "conflict")
                self.assertEqual(target.read_bytes(), edited)

    def test_profile_precedence_and_field_reset(self):
        show = ("profile", "show", "--saved-only")
        self.assertEqual(json.loads(self.cli(*show)), {})
        self.cli("profile", "set", "--default", "--layout", "sections", "--language", "ro")
        self.cli("profile", "set", "--folder", ".", "--layout", "narrative", "--headings", "none")
        self.assertEqual(json.loads(self.cli(*show)),
                         {"layout": "narrative", "language": "ro", "headings": "none"})
        self.cli("profile", "reset", "--folder", ".", "--field", "layout")
        self.assertEqual(json.loads(self.cli("profile", "show", "--scopes")),
                         {"default": {"layout": "sections", "language": "ro"}, "folder": {"headings": "none"}})
        self.assertEqual(json.loads(self.cli(*show)),
                         {"layout": "sections", "language": "ro", "headings": "none"})
        self.assertEqual(json.loads(self.cli(*show, "--folder", "..")),
                         {"layout": "sections", "language": "ro"})


if __name__ == "__main__":
    unittest.main()
