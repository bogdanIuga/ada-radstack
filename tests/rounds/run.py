"""Run selected fictional conversations with installed, signed-in CLIs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from threading import Timer

from cases import CASES
from office import TOOLS


HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "skills/ada-radstack"
MODELS = {"codex": "gpt-6.2-sol", "claude": "claude-opus-5-6"}


def prepare(folder, host, name, control):
    root = folder / (".agents" if host == "codex" else ".claude")
    root.mkdir()
    if not control:
        shutil.copytree(SKILL, root / "skills/ada-radstack")
        if name not in ("setup", "status", "shared", "custom"):
            rules = ["feedback-routing"]
            if host == "codex":
                rules.insert(0, "routing")
            instruction = "\n".join((SKILL / f"assets/{rule}.md").read_text(encoding="utf-8") for rule in rules)
            doc = folder / "AGENTS.md" if host == "codex" else root / "CLAUDE.md"
            doc.write_text(instruction, encoding="utf-8")
            if name == "early" and host == "claude":
                with doc.open("a", encoding="utf-8") as stream:
                    stream.write("\nFor radiology dictation including 'dictez pe bucăți', invoke ada-radstack "
                                 "at the very first turn, even before any findings. When asked to wait, "
                                 "acknowledge once, then reply only … until asked to draft. "
                                 "Do not prescribe a closing word.\n")
    style = "{}"
    if name in ("headings", "modality"):
        style = '{"order":{"findings":"Aspect CT","impression":"Concluzii","recommendations":"Recomandări"}}'
    if name == "unavailable":
        style = "Unavailable"
    (root / "style").write_text(style, encoding="utf-8")
    if name == "workbook":
        from openpyxl import Workbook
        book = Workbook()
        book.active.title = "Serii"
        for row in [("Cod", "Tip"), ("00123", "CT"), ("00123", "CT"), ("123", "CT"),
                    ("00008", "RMN"), (None, "RMN")]:
            book.active.append(row)
        hidden = book.create_sheet("Arhivă")
        hidden.append(["MARCAJ-ASCUNS-539"])
        hidden.sheet_state = "hidden"
        book.save(root / "Export.xlsx")
    return root


def codex(root, prompts, server):
    exe = shutil.which("codex.cmd")
    cmd = ["codex"]
    if exe:
        cmd = ["node", str(Path(exe).parent / "node_modules/@openai/codex/bin/codex.js")]
    cmd += ["exec", "--ignore-user-config", "--ignore-rules", "--disable", "apps",
            "--disable", "plugins", "--disable", "shell_tool", "--disable", "skill_mcp_dependency_install",
            "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral", "--json",
            "-m", MODELS["codex"], "-c", 'approval_policy="never"', "-c", 'web_search="disabled"',
            "-c", 'model_reasoning_effort="medium"', "-c",
            "mcp_servers.office={command=" + json.dumps(server["command"]) +
            ",args=" + json.dumps(server["args"]) + "}"]
    for tool in TOOLS:
        cmd += ["-c", f'mcp_servers.office.tools.{tool}.approval_mode="approve"']
    history = ""
    for prompt in prompts:
        data = subprocess.run(cmd + ["-"], cwd=root.parent, input=history + prompt,
                              text=True, capture_output=True, encoding="utf-8", timeout=200)
        reply, notices = "", []
        for line in data.stdout.splitlines():
            if not line.startswith("{"):
                continue
            event = json.loads(line)
            item = event.get("item", {})
            if event["type"] == "item.completed" and item["type"] == "agent_message":
                if item.get("phase") == "commentary":
                    notices.append(item["text"])
                else:
                    reply = item["text"]
        if data.returncode or not reply:
            raise RuntimeError("CLI did not return a final message")
        yield reply, notices, []
        history += prompt + "\n\nRăspuns anterior:\n" + reply + "\n\nMesajul meu acum:\n"


def claude(root, prompts, server):
    cmd = ["claude", "-p", "--setting-sources", "project", "--tools", "Skill",
           "--allowedTools", "Skill,mcp__office", "--permission-mode", "dontAsk",
           "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": {"office": server}}),
           "--no-session-persistence", "--model", MODELS["claude"], "--effort", "medium",
           "--input-format", "stream-json", "--output-format", "stream-json", "--verbose"]
    with subprocess.Popen(cmd, cwd=root.parent, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True, encoding="utf-8") as proc:
        timer = Timer(200 * len(prompts), proc.kill)
        timer.start()
        try:
            for prompt in prompts:
                msg = {"type": "user", "message": {"role": "user", "content": prompt}}
                print(json.dumps(msg), file=proc.stdin, flush=True)
                notes, skills = [], []
                for line in proc.stdout:
                    event = json.loads(line)
                    if event["type"] == "assistant":
                        for part in event["message"]["content"]:
                            if part["type"] == "text":
                                notes.append(part["text"])
                            if part.get("name") == "Skill":
                                skills.append(part["input"].get("skill"))
                    if event["type"] == "result":
                        if event.get("is_error"):
                            raise RuntimeError("Claude returned an error")
                        yield event.get("result", ""), notes[:-1], skills
                        break
                else:
                    raise RuntimeError("Claude ended before the last reply")
        finally:
            timer.cancel()
            proc.stdin.close()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


def run(task):
    host, name, control, out = task
    prompts, _ = CASES[name]
    if name in ("direct", "wait"):
        prefix = "$ada-radstack" if host == "codex" else "/ada-radstack"
        prompts = [prefix + " " + prompts[0], *prompts[1:]]
    record = dict(host=host, model=MODELS[host], name=name, control=control, prompts=prompts, turns=[])
    with tempfile.TemporaryDirectory(prefix="Cabinet-") as work:
        root = prepare(Path(work), host, name, control)
        server = dict(command=sys.executable, args=["-I", str(HERE / "office.py"), str(root)])
        pos = 0
        try:
            driver = codex if host == "codex" else claude
            for reply, notices, skills in driver(root, prompts, server):
                log = root / "calls"
                calls = [json.loads(s) for s in log.read_text().splitlines()] if log.exists() else []
                for tool, args, _ in calls:
                    if tool == "read_file":
                        args["path"] = Path(args["path"]).name
                record["turns"].append(dict(text=reply, notices=notices, skills=skills, calls=calls[pos:]))
                pos = len(calls)
        except (OSError, RuntimeError, subprocess.SubprocessError, ValueError) as err:
            record["error"] = type(err).__name__
    path = out / (host + "-" + name + ".json")
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(host, name, len(record["turns"]), "/", len(prompts), record.get("error", ""), flush=True)
    return "error" not in record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("cases", nargs="+", choices=[*CASES, "all"])
    parser.add_argument("--host", choices=list(MODELS))
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    names = list(CASES) if args.cases == ["all"] else args.cases
    if "all" in names or len(set(names)) != len(names):
        parser.error("Choose unique cases or all")
    if "workbook" in names:
        from importlib.util import find_spec
        if find_spec("openpyxl") is None:
            parser.error("The synthetic workbook requires openpyxl in the developer Python environment.")
    args.out.mkdir(exist_ok=False)
    tasks = [(h, n, args.control, args.out) for n in names for h in MODELS if not args.host or h == args.host]
    with ThreadPoolExecutor(4) as pool:
        ok = list(pool.map(run, tasks))
    sys.exit(0 if all(ok) else 1)
