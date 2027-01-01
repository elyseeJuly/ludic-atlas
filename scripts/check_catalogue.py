#!/usr/bin/env python3
"""Check V1.4 catalogue structure and link/role consistency, not gameplay."""
from collections import Counter
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
M = [f"M{i:02}" for i in range(1, 21)]
P = [f"P{i:02}" for i in range(1, 26)]
IDS = M + P
ROLE_COUNTS = {"核心候选": 10, "系统": 6, "衍生": 3, "原则": 6}
RECIPE_FIELDS = [
    "开发指令", "参数与边界", "最低验收", "反例与判定口径（待运行）"
]

def check_docs(docs: dict[str, str]) -> list[str]:
    errors = []
    def expect(actual, expected, what):
        if actual != expected:
            errors.append(f"{what}: expected {expected!r}, got {actual!r}")

    required = ["references/mechanics-catalogue.md", "references/portfolio-patterns.md",
                "references/implementation-recipes.md", "references/pattern-taxonomy.md"]
    missing = [name for name in required if name not in docs]
    if missing:
        return [f"missing required file: {name}" for name in missing]
    source = docs["references/mechanics-catalogue.md"]
    portfolio = docs["references/portfolio-patterns.md"]
    recipes = docs["references/implementation-recipes.md"]
    taxonomy = docs["references/pattern-taxonomy.md"]
    expect(re.findall(r"^## (M\d{2})\b", source, re.M), M, "source headings")
    expect(re.findall(r"^### (P\d{2})\b", portfolio, re.M), P, "portfolio headings")
    expect(re.findall(r"^### ([MP]\d{2})\b", recipes, re.M), IDS, "recipe headings")
    rows = re.findall(r"^\| ([MP]\d{2}) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$", taxonomy, re.M)
    expect([i for i, *_ in rows], IDS, "taxonomy rows")
    roles = {i: role for i, role, _, _ in rows}
    expect(dict(Counter(roles.get(i) for i in P)), ROLE_COUNTS, "P role counts")
    for i, role, distinction, overlap in rows:
        if role not in ROLE_COUNTS or not distinction.strip() or not overlap.strip():
            errors.append(f"{i}: invalid taxonomy role or empty discriminator/overlap")
        invalid = set(re.findall(r"\b[MP]\d{2}\b", overlap)) - set(IDS)
        if invalid:
            errors.append(f"{i}: unknown overlap IDs {sorted(invalid)}")
    for i, body in re.findall(r"^### (P\d{2}) [^\n]+\n(.*?)(?=^### P\d{2} |^## |\Z)", portfolio, re.M | re.S):
        actual = re.findall(r"\*\*主职责：\*\* ([^；]+)；", body)
        expect(actual, [roles.get(i)], f"{i} portfolio responsibility")
    for i, body in re.findall(r"^### ([MP]\d{2}) [^\n]+\n(.*?)(?=^### [MP]\d{2} |^## |\Z)", recipes, re.M | re.S):
        for field in RECIPE_FIELDS:
            count = len(re.findall(r"^- \*\*" + re.escape(field) + r"：\*\* .+\S", body, re.M))
            expect(count, 1, f"{i} recipe field {field}")
    return errors

def check_links(root: Path, docs: dict[str, str]) -> list[str]:
    errors = []
    for name, content in docs.items():
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if "://" in link or link.startswith("#"):
                continue
            rel = link.split("#", 1)[0]
            if not rel or not re.search(r"\.(?:md|json|yaml|py|svg)$", rel):
                continue
            path = (root / name).parent / rel
            if not path.is_file():
                errors.append(f"{name}: missing linked file {rel}")
    return errors

def self_test(docs: dict[str, str]) -> list[str]:
    """Inject corruptions in memory and require the checker to reject each."""
    tests = [
        ("missing/unknown recipe ID", "references/implementation-recipes.md",
         "### M01 ", "### M99 ", "recipe headings"),
        ("missing recipe counterexample", "references/implementation-recipes.md",
         "**反例与判定口径（待运行）：**", "**other：**", "recipe field"),
        ("portfolio role drift", "references/portfolio-patterns.md",
         "**主职责：** 核心候选；", "**主职责：** 原则；", "portfolio responsibility"),
        ("duplicate taxonomy ID", "references/pattern-taxonomy.md",
         "| P02 | 系统", "| P01 | 系统", "taxonomy rows"),
    ]
    errors = []
    for label, name, old, new, expected_message in tests:
        if old not in docs[name]:
            errors.append(f"stale negative test fixture: {label}")
            continue
        broken = {**docs, name: docs[name].replace(old, new, 1)}
        if not any(expected_message in error for error in check_docs(broken)):
            errors.append(f"negative test not detected: {label}")
    missing = dict(docs)
    del missing["references/mechanics-catalogue.md"]
    if not any("missing required file" in e for e in check_docs(missing)):
        errors.append("negative test not detected: missing referenced catalogue")
    link_error = check_links(ROOT, {**docs, "SKILL.md": docs["SKILL.md"] + "\n[broken](references/does-not-exist.md)\n"})
    if not any("missing linked file" in e for e in link_error):
        errors.append("negative test not detected: broken local link")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="also test rejection of six deliberately broken in-memory inputs")
    args = parser.parse_args()
    docs = {str(p.relative_to(ROOT)): p.read_text(encoding="utf-8")
            for p in ROOT.rglob("*.md")}
    errors = check_docs(docs) + check_links(ROOT, docs)
    if not errors and args.self_test:
        errors = self_test(docs)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("OK: 20 source IDs, 25 portfolio IDs, 45 taxonomy rows + recipes, P roles, recipe fields, local links. Structural check only; no game runtime tested.")
    if args.self_test:
        print("OK: six negative structural test cases detected.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
