"""Read the archived Atlas 62 sources and reports using only the standard library.

This is an offline consistency check. It never starts Lean, Lake or Comparator.
The inspection follows the original artifact inventory and axiom audit.
"""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

PROJECT = Path(__file__).resolve().parent
ROOT = PROJECT.parent
AUDIT = PROJECT / "audit"
NAMESPACE = "ResearchAtlas.Atlas0062O4ExactBorelReconstruction"
TARGET = NAMESPACE + ".exact_borel_reconstruction"
ORIGINAL = ROOT / "input/atlas/lean" / NAMESPACE.replace(".", "/")
CONFIG = {
    "challenge_module": "Challenge",
    "solution_module": "Solution",
    "theorem_names": [TARGET],
    "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
}
PINS = {
    ORIGINAL / "Challenge.lean": "415ec2d1ff4e775ba8ac1fb7b75b8757e1db8b7982738a3f40bb474ead665ebc",
    ORIGINAL / "Definition.lean": "bcc74e764850810831d62c2beaed70f5a7980ee8097655e394c9c8bf9c0f9141",
    PROJECT / "Solution.lean": "3178aef486eb97d218a6f227e7bb2071d466c55ea571341d1a3f8e745158b680",
    PROJECT / "lakefile.toml": "318a73baa7b95f30c90d1175864519f1fce6a5749fbf1add2332908afb2db0bb",
    PROJECT / "lake-manifest.json": "74a20432f6e80aeea43760a52e75e600612fe8b422604c7cd1f35cecd7dc0264",
    AUDIT / "Build.tsv": "fa22725630097cdf41826c9ac9a5d0398012b5f1f1e16bc68430aa36a1c743ef",
    AUDIT / "Dependency.tsv": "61e7472e7e32ab327cc44d3d1adf39c8810668e141cac59ef550e2b49d9d07e0",
    AUDIT / "Toolchain.json": "fc7bbd769f2de7cac4641ca5f105f44e929ac4070ea76db0ee505087ee1d3e3e",
    AUDIT / "Comparator.json": "2494371735ddad9f12b119d54365214db32fa3fedad04406d1741004152b6bfa",
    AUDIT / "Export.json": "d1b8cf158e9788b98b1b285eaad2a1f0f9b608fda60bf0e62d23d34a28ae1578",
    AUDIT / "Final.txt": "ed428ec6700cafd60eeb30af80452d9842789a29b1d504914386c20e692a4f4d",
}


def check(condition, label):
    if not condition:
        raise SystemExit(f"Record mismatch: {label}")


def digest(path):
    h = sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def table(name, key):
    with (AUDIT / name).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    index = {row[key]: row for row in rows}
    check(len(rows) == len(index), name)
    return index


def declaration(path):
    text = path.read_text(encoding="utf-8")
    start = "theorem exact_borel_reconstruction :"
    check(text.count(start) == 1 and "namespace " + NAMESPACE in text, path)
    result, sep, _ = text.split(start, 1)[1].partition(" := by")
    check(sep, path)
    return result


def sources():
    for name, expected in PINS.items():
        check(digest(name) == expected, name.relative_to(ROOT))
    definition = PROJECT / NAMESPACE.replace(".", "/") / "Definition.lean"
    check(definition.read_bytes() == (ORIGINAL / "Definition.lean").read_bytes(), "definition")
    check(declaration(ORIGINAL / "Challenge.lean") == declaration(PROJECT / "Solution.lean"), TARGET)
    rows = table("Build.tsv", "module")
    local = {"ResearchAtlas", "O4", "TauCeti", "PaperLib"}
    files = {f for base in local for f in (PROJECT / base).rglob("*.lean")}
    files.add(PROJECT / "Solution.lean")
    paths = {".".join(p.relative_to(PROJECT).with_suffix("").parts): p for p in files}
    check(paths.keys() == rows.keys() and len(rows) == 109, "project inventory")
    graph = {}
    for mod, path in paths.items():
        row = rows[mod]
        check(row["status"] == "checked" and row["current_source_sha256"] == digest(path), mod)
        text = path.read_text(encoding="utf-8")
        imports = re.findall(r"^(?:(?:public|private|meta) )*import (?:all )?([\w.'«»]+)", text, re.M)
        check(all(m in paths or m.split(".")[0] == "Mathlib" for m in imports), f"{mod} imports")
        graph[mod] = {m for m in imports if m in paths}
    needed = set()
    pending = ["Solution"]
    while pending:
        mod = pending.pop()
        if mod not in needed:
            needed.add(mod)
            pending.extend(graph[mod])
    check(set(graph) - needed == {"O4.Borel.Germ", "O4.Borel.Coefficient"}, "proof imports")
    print(f"Matching declaration. {len(rows)} module records, {len(needed)} local modules including Solution.")


def dependencies():
    deps = table("Dependency.tsv", "project")
    for row in deps.values():
        check(digest(PROJECT / "license" / row["license_file"]) == row["license_file_sha256"],
              row["project"])
    packages = json.loads((PROJECT / "lake-manifest.json").read_bytes())["packages"]
    check({p["name"] for p in packages} | {"lean4", "PaperLib", "TauCeti"} == deps.keys(), "packages")
    for p in packages:
        check(p["rev"] == deps[p["name"]]["version_or_commit"], p["name"])
    lean = json.loads((AUDIT / "Toolchain.json").read_bytes())["lean"]
    check(lean["githash"] == deps["lean4"]["version_or_commit"], "Lean revision")
    version = (PROJECT / "lean-toolchain").read_text(encoding="utf-8").strip()
    check(version == "leanprover/lean4:v" + lean["version"], "Lean version")
    originals = ROOT / "input/upstream"
    selected, changed = set(), set()
    for group in ("original", "gamma-selection", "halfplane", "fragment"):
        for row in (originals / (group + ".sha256")).read_text(encoding="utf-8").splitlines():
            expected, name = row.split("  ", 1)
            path = (ROOT if group == "fragment" else PROJECT) / name
            check(ROOT in path.resolve().parents, name)
            if group != "fragment":
                selected.add(path)
                if digest(path) != expected:
                    changed.add(path)
                    path = originals / (name + ".orig")
            check(digest(path) == expected, name)
    files = {f for base in ("PaperLib", "TauCeti") for f in (PROJECT / base).rglob("*.lean")}
    check(selected == files and len(changed) == 3, "upstream selection")
    print(f"{len(deps)} dependency and licence entries. {len(files)} selected files, {len(changed)} adapted.")


def axiom_records():
    names = []
    for script in sorted(AUDIT.glob("*.lean")):
        text = script.read_text(encoding="utf-8")
        expected = re.findall(r"^#print axioms (\S+)$", text, re.M)
        types = re.findall(r"^#check @(\S+)$", text, re.M)
        log = script.with_suffix(".txt").read_text(encoding="utf-8")
        found = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]+)\]", log)
        check(expected and set(expected) == set(types) and len(found) == len(expected), script.name)
        check(not re.search(r"error(?:\(.*?\))?:|sorryAx|\badmit\b", log), script.name)
        for short, (name, axioms) in zip(expected, found):
            check(name == short or name.endswith("." + short), name)
            check({a.strip() for a in axioms.split(",")} == set(CONFIG["permitted_axioms"]), name)
            names.append(name)
        if script.stem == "Final":
            check(found[-1][0] == TARGET, "final axiom record")
    check(len(names) == 243 and len(set(names)) == 240 and TARGET in names, "audit inventory")
    print(f"{len(names)} archived axiom lists for {len(set(names))} distinct declarations.")


def comparison(exports):
    check(json.loads((PROJECT / "comparator.json").read_bytes()) == CONFIG, "configuration")
    saved = json.loads((AUDIT / "Comparator.json").read_bytes())
    report = saved["report"]
    check(saved["judgement"] == "accepted" and saved["sandboxed"] is False, "judgement")
    check(report["config"] == dict(CONFIG, definition_names=None), "compared statement")
    for step in ("compare_statements", "check_axioms"):
        check(report[step]["judgement"] == "success", step)
    kernels = report["kernel_reports"]
    check(set(kernels) == {"Lean default"} and kernels["Lean default"]["judgement"] == "success",
          "kernel")
    for step in ("resolve_dependencies", "build_challenge", "build_solution",
                 "export_challenge", "export_solution"):
        check(report[step]["judgement"] == "skipped", step)
    record = json.loads((AUDIT / "Export.json").read_bytes())
    check(TARGET in record["roots"] and "--inadvisably-no-sandbox" in record["command"], "export")
    check([e["module"] for e in record["exports"]] == ["Challenge", "Solution"], "export pair")
    print("Recorded Comparator judgement: accepted. Statement, axioms and Lean default succeeded.")
    print("Precomputed exports, no sandbox. Resolution, both builds and both exports were skipped.")
    if exports is not None:
        for item in record["exports"]:
            path = exports / item["file"]
            check(path.stat().st_size == item["bytes"] and digest(path) == item["sha256"], path)
        print("The two supplied exports match the historical byte counts and SHA-256 digests.")
    else:
        print("Raw exports were not read. No proof checker was run.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exports", type=Path, help="optional folder containing the two NDJSON files")
    args = parser.parse_args()
    sources()
    dependencies()
    axiom_records()
    comparison(args.exports)
