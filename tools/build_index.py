#!/usr/bin/env python3
"""
Deterministic Frappe/ERPNext index generator (AST + JSON only, nothing is imported or executed).

Usage:
  python tools/build_index.py --version v15 \
      --app frappe=/path/to/frappe --app erpnext=/path/to/erpnext \
      --out skills/frappe-api-index/references

Output (per version / app):
  <out>/<version>/INDEX.md                      router: every file + counts
  <out>/<version>/<app>/api/<bucket>.md         public functions + class methods
  <out>/<version>/<app>/whitelisted.md          every @frappe.whitelist() endpoint (dotted path)
  <out>/<version>/<app>/doctypes/<module>.md    DocType schemas from JSON
  <out>/<version>/<app>/hooks.md                hooks.py contents
"""
import argparse, ast, json, pathlib, re, shutil, subprocess

SKIP_PARTS = {"tests", "patches", "migrations", "node_modules", "test_runner",
              "locale", "docs", "public", "templates", "www"}
LAYOUT = {"Section Break", "Column Break", "Tab Break", "HTML", "Heading", "Fold"}
MAX_BUCKET = 150_000  # bytes; larger buckets are split one level deeper


def skip(p: pathlib.Path) -> bool:
    return any(s in p.parts for s in SKIP_PARTS) or p.name.startswith("test_")


def dotted(rel: pathlib.Path) -> str:
    parts = list(rel.with_suffix("").parts)
    if parts[-1] == "__init__":
        parts.pop()
    return ".".join(parts)


def whitelist_tag(n):
    for d in n.decorator_list:
        s = ast.unparse(d)
        if "whitelist" in s:
            return " [W guest]" if "allow_guest" in s else " [W]"
    return ""


def fn_line(n):
    prefix = "async " if isinstance(n, ast.AsyncFunctionDef) else ""
    doc = (ast.get_docstring(n) or "").strip().split("\n")[0][:90]
    return f"- {prefix}`{n.name}({ast.unparse(n.args)})`{whitelist_tag(n)}" + (f" — {doc}" if doc else "") + f" L{n.lineno}"


def scan_py(app_root: pathlib.Path):
    """returns [(module_dotted, [lines], [(dotted_fn, sig)])]"""
    out, wl = [], []
    for py in sorted(app_root.rglob("*.py")):
        rel = py.relative_to(app_root)
        if skip(rel):
            continue
        try:
            tree = ast.parse(py.read_text(encoding="utf-8"))
        except Exception:
            continue
        mod, lines = dotted(rel), []
        for n in tree.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                lines.append(fn_line(n))
                if whitelist_tag(n):
                    wl.append((f"{mod}.{n.name}", n, whitelist_tag(n)))
            elif isinstance(n, ast.ClassDef) and not n.name.startswith("_"):
                bases = ", ".join(ast.unparse(b) for b in n.bases)
                lines.append(f"- **class {n.name}**({bases}) L{n.lineno}")
                for m in n.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and not m.name.startswith("_"):
                        lines.append("  " + fn_line(m))
                        if whitelist_tag(m):
                            wl.append((f"{mod}.{n.name}.{m.name}", m, whitelist_tag(m)))
        if lines:
            out.append((mod, lines))
    return out, wl


def bucketize(entries, depth):
    b = {}
    for mod, lines in entries:
        parts = mod.split(".")
        key = ".".join(parts[1:1 + depth]) or "root"
        b.setdefault(key, []).append((mod, lines))
    return b


def write_api(entries, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {}

    def emit(key, items):
        body = "\n\n".join(f"### {m}\n" + "\n".join(l) for m, l in items)
        name = key.replace(".", "_")
        (out_dir / f"{name}.md").write_text(f"# API: {key}\n\n{body}\n", encoding="utf-8")
        files[name] = (len(items), sum(len(l) for _, l in items))

    for key, items in bucketize(entries, 1).items():
        size = sum(len(x) for _, l in items for x in l)
        if size > MAX_BUCKET:
            for k2, it2 in bucketize(items, 2).items():
                emit(k2, it2)
        else:
            emit(key, items)
    return files


def write_whitelisted(wl, path):
    lines = ["# Whitelisted methods (callable via /api/method/<dotted.path>)", ""]
    for dp, n, tag in sorted(wl):
        lines.append(f"- `{dp}({ast.unparse(n.args)})`{tag}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(wl)


def write_doctypes(app_root, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    by_module, count = {}, 0
    for js in sorted(app_root.rglob("doctype/*/*.json")):
        if skip(js.relative_to(app_root)):
            continue
        try:
            d = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        if d.get("doctype") != "DocType":
            continue
        flags = [k for k in ("istable", "is_submittable", "issingle", "is_tree", "is_virtual", "custom") if d.get(k)]
        head = f"## {d['name']}" + (f" [{', '.join(flags)}]" if flags else "")
        meta = [f"autoname={d['autoname']}"] if d.get("autoname") else []
        if d.get("title_field"):
            meta.append(f"title_field={d['title_field']}")
        fields = []
        for f in d.get("fields", []):
            if f.get("fieldtype") in LAYOUT:
                continue
            s = f"{f['fieldname']}:{f['fieldtype']}"
            if f["fieldtype"] in ("Link", "Table", "Table MultiSelect", "Dynamic Link") and f.get("options"):
                s += f"→{f['options']}"
            elif f["fieldtype"] == "Select" and f.get("options"):
                s += "(" + "|".join(f["options"].split("\n"))[:80] + ")"
            if f.get("reqd"):
                s += "*"
            fields.append(s)
        by_module.setdefault(d.get("module", "Other"), []).append(
            head + ("\n" + " ".join(meta) if meta else "") + "\n" + ", ".join(fields))
        count += 1
    files = {}
    for mod, rows in by_module.items():
        name = re.sub(r"\W+", "_", mod).lower()
        (out_dir / f"{name}.md").write_text(
            f"# DocTypes: {mod}\n(`*` = mandatory, `→` = Link/Table target)\n\n" + "\n\n".join(rows) + "\n", encoding="utf-8")
        files[name] = len(rows)
    return files, count


def write_hooks(app_root, path):
    hp = next(app_root.glob("*/hooks.py"), None)
    if not hp:
        return 0
    tree = ast.parse(hp.read_text(encoding="utf-8"))
    lines = [f"# hooks.py ({hp.relative_to(app_root)})", ""]
    for n in tree.body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            name = n.targets[0].id
            try:
                v = ast.literal_eval(n.value)
            except Exception:
                v = ast.unparse(n.value)[:500]
            if isinstance(v, dict):
                lines.append(f"## {name}")
                for k, val in v.items():
                    lines.append(f"- {k}: {json.dumps(val, ensure_ascii=False, default=str)[:700]}")
            else:
                lines.append(f"## {name}\n{json.dumps(v, ensure_ascii=False, default=str)[:700]}")
            lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def git_sha(p):
    try:
        return subprocess.check_output(["git", "-C", str(p), "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return "unknown"


def app_version(app_root, app):
    init = app_root / app / "__init__.py"
    m = re.search(r'__version__\s*=\s*"([^"]+)"', init.read_text()) if init.exists() else None
    return m.group(1) if m else "unknown"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--app", action="append", required=True, help="name=/path/to/app/repo")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    root = pathlib.Path(a.out) / a.version
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    index = [f"# Index — Frappe {a.version}", "",
             "Generated by tools/build_index.py (AST, deterministic). Open only the file you need.", ""]

    for spec in a.app:
        app, path = spec.split("=", 1)
        app_root = pathlib.Path(path).expanduser().resolve()
        base = root / app
        base.mkdir(parents=True)
        index += [f"## {app} {app_version(app_root, app)} @ {git_sha(app_root)}", ""]

        entries, wl = scan_py(app_root)
        files = write_api(entries, base / "api")
        index.append("### Python API (`api/`)")
        for name, (mods, n) in sorted(files.items()):
            index.append(f"- `{app}/api/{name}.md` — {mods} modules, {n} entries")
        index.append(f"\n### Whitelisted endpoints\n- `{app}/whitelisted.md` — {write_whitelisted(wl, base / 'whitelisted.md')} endpoints")
        dfiles, dcount = write_doctypes(app_root, base / "doctypes")
        index.append(f"\n### DocType schemas ({dcount} doctypes)")
        for name, n in sorted(dfiles.items()):
            index.append(f"- `{app}/doctypes/{name}.md` — {n} doctypes")
        write_hooks(app_root, base / "hooks.md")
        index.append(f"\n### Hooks\n- `{app}/hooks.md`\n")

    (root / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"done → {root}")


if __name__ == "__main__":
    main()
