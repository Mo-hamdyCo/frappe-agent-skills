---
name: frappe-api-index
description: Generated, version-pinned index of every public Frappe and ERPNext function, whitelisted endpoint, DocType schema (fields, links, child tables) and hooks.py entry. Use this BEFORE writing any Python/JS helper, whitelisted API, hook, query, report, custom field or DocType reference in a Frappe or ERPNext app, even when you think you know the function. Use it to check if a utility already exists, to confirm exact signatures, and to confirm DocType and field names.
---

# Frappe API Index (v15)

Deterministic index built from the real source with `tools/build_index.py` (AST only, no LLM text). It exists so you **reuse what already exists** instead of re-implementing it or guessing field names.

## Rules

1. **Search before you write.** Before creating any utility, grep the index for 2-3 keywords (verb + noun, e.g. `balance`, `outstanding`, `mapped`). If a function exists, import and use it.
2. **Never guess a DocType or fieldname.** Check `references/v15/<app>/doctypes/<module>.md`. `*` = mandatory, `→X` = Link/Table target.
3. **Confirm signatures** in the index before calling. If the user's bench differs from the pinned version, regenerate (see below) or read the source directly.
4. **Open only the file you need.** Never load the whole index. Start from `references/v15/INDEX.md`, pick one file, grep inside it.
5. **Import paths:** headings show the defining module. Many helpers are re-exported:
   `frappe.utils.data.add_days` is imported as `from frappe.utils import add_days`; functions in `frappe/__init__.py` are `frappe.<name>` (e.g. `frappe.get_doc`, `frappe.get_cached_doc`).
6. `[W]` = `@frappe.whitelist()`; `[W guest]` = also `allow_guest=True`. Endpoint path is `/api/method/<module.dotted.path>`.

## How to search

```bash
# from the skill folder
grep -rn "outstanding" references/v15/erpnext/api/ | head
grep -n "^## Sales Invoice" -A3 references/v15/erpnext/doctypes/accounts.md
grep -n "doc_events" -A20 references/v15/erpnext/hooks.md
```

## Layout

| Path | Contains |
|---|---|
| `references/v15/INDEX.md` | Router: every file with counts, plus pinned app versions and commits |
| `references/v15/<app>/api/*.md` | Public functions, classes and methods, grouped by package |
| `references/v15/<app>/whitelisted.md` | All whitelisted endpoints with dotted paths |
| `references/v15/<app>/doctypes/*.md` | DocType schemas per module |
| `references/v15/<app>/hooks.md` | The app's own `hooks.py` (what is already hooked) |

Apps indexed: `frappe`, `erpnext`. (HRMS and others: add `--app hrms=<path>` when regenerating.)

## Regenerate

```bash
python tools/build_index.py --version v15 \
  --app frappe=~/frappe-bench/apps/frappe \
  --app erpnext=~/frappe-bench/apps/erpnext \
  --out skills/frappe-api-index/references
```

## Limits

- Python API and DocType JSON only. JS client API (`frm`, `frappe.ui`) is not indexed yet; read `apps/frappe/frappe/public/js/` directly.
- Does not index dynamic attributes (`frappe.db.*` methods live on the Database classes in `frappe/api/database.md`).
- Controller methods are listed; call order and side effects are not. Read the controller when behavior matters.
