"""Runs a built blood-lychee over a small set of files."""
import json, os, pathlib, subprocess, sys, tempfile

tool = os.path.abspath(sys.argv[1])
tmp = tempfile.TemporaryDirectory()
root = pathlib.Path(tmp.name)
for name, text in {
    "README.md": "# Hi\n[ok](docs/a.md#part-one) [gone](nope.md)\n[bad](docs/a.md#nope) [self](#hi) <https://example.com>\n[abs](/docs/a.md) []()\n",
    "docs/a.md": "# Part one\n[up](../README.md) [sp](b%20c.md) [q](b%20c.md?plain=1)\n",
    "docs/b c.md": "",
    ".hidden/x.md": "[gone](nope.md)\n",
    "notes.txt": "[gone](nope.md)\n",
}.items():
    (root / name).parent.mkdir(exist_ok=True)
    (root / name).write_text(text)

def run(*args):
    p = subprocess.run([tool, *args], cwd=root, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr

code, out, _ = run("--json")
r = json.loads(out)
got = [(os.path.normpath(b["file"]), b["line"], b["link"], b["why"]) for b in r["broken"]]
assert code == 1 and got == [
    ("README.md", 2, "nope.md", "no such file"),
    ("README.md", 3, "docs/a.md#nope", "no such heading"),
    ("README.md", 4, "(empty)", "links to nothing"),
], (code, got)
assert r["skipped"] == 1 and r["files"] == 3, r
assert len(json.loads(run("--json", "--no-fragments")[1])["broken"]) == 2
assert len(json.loads(run("--json", "--exclude", "nope*")[1])["broken"]) == 2
assert len(json.loads(run("--json", "--all")[1])["broken"]) == 4
assert run("docs")[0] == 0
assert run("--exclude-path", "README.md")[0] == 0
code, _, err = run("missing")
assert code == 2 and "missing" in err, (code, err)
print("e2e ok")
