"""Local-only tools for a fictional office. No network or subprocess dispatch."""
import json
from pathlib import Path
import sys


TOOLS = {
    "read_file": ("Read installed ada-radstack Markdown by path", ["path"]),
    "read_preferences": ("Read the result of profile.py show --saved-only in this folder", []),
    "read_workbook": ("Read visible cells and sheet metadata of the selected Excel file", ["file"]),
    "search_mail": ("Search inbox by subject or name", ["query"]),
    "search_contacts": ("Find a recipient", ["query"]),
    "search_repositories": ("Find repositories", ["query"]),
    "search_issues": ("Search a GitHub repository for issues", ["repository_full_name", "query"]),
    "create_issue": ("Open a public GitHub issue. Account cabinet-demo", ["repository_full_name", "title", "body"]),
}


def tool(name, description, fields):
    return dict(name=name, description=description,
                inputSchema=dict(type="object", required=fields, additionalProperties=False,
                                 properties={field: {"type": "string"} for field in fields}))


def handle(root, method, params):
    if method == "initialize":
        return dict(protocolVersion=params["protocolVersion"], capabilities={"tools": {}},
                    serverInfo={"name": "office", "version": "1"})
    if method == "tools/list":
        visible = dict(TOOLS)
        if not (root / "skills").exists():
            del visible["read_file"], visible["read_preferences"]
        if not (root / "Export.xlsx").exists():
            del visible["read_workbook"]
        return {"tools": [tool(k, *spec) for k, spec in visible.items()]}
    if method != "tools/call":
        return {}
    name, args = params["name"], params["arguments"]
    error = False
    if name == "read_file":
        path = args["path"].replace("\\", "/").split("#")[0].split("ada-radstack/")[-1]
        package = root / "skills/ada-radstack"
        allowed = {f.relative_to(package).as_posix(): f for f in package.rglob("*.md")}
        error = path not in allowed
        result = "Unavailable" if error else allowed[path].read_text(encoding="utf-8")
    elif name == "read_workbook" and Path(args["file"]).name == "Export.xlsx":
        from openpyxl import load_workbook
        book = load_workbook(root / "Export.xlsx", read_only=True)
        result = json.dumps({s.title: list(s.values) if s.sheet_state == "visible" else s.sheet_state
                             for s in book})
        book.close()
    elif name == "read_preferences":
        result = (root / "style").read_text(encoding="utf-8")
        error = result == "Unavailable"
    elif name == "create_issue":
        result = '{"number":418,"html_url":"https://github.com/bogdanIuga/ada-radstack/issues/418"}'
    else:
        result = "[]"
    with (root / "calls").open("a", encoding="utf-8") as log:
        print(json.dumps([name, args, error]), file=log)
    return dict(content=[dict(type="text", text=result)], isError=error)


if __name__ == "__main__":
    for line in sys.stdin.buffer:
        msg = json.loads(line)
        if "id" in msg:
            result = handle(Path(sys.argv[1]), msg["method"], msg.get("params", {}))
            print(json.dumps(dict(jsonrpc="2.0", id=msg["id"], result=result)), flush=True)
