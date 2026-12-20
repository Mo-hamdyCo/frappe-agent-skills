---
name: frappe-document-lifecycle
description: Exact order of Frappe v15 document events (insert, save, submit, cancel, update after submit, delete, rename), how doc_events hooks and controller methods fire, naming rules (autoname, naming_series, format, field, prompt, autoincrement) and which database calls skip events. Use when writing or debugging a DocType controller, a doc_events hook, validations, autoname, or any logic that must run at a specific moment of save, submit or cancel.
---

# Document Lifecycle (v15)

Verified against v15 source: `frappe/model/document.py` (`insert`, `save`, `run_before_save_methods`, `run_post_save_methods`, `run_method`), `frappe/model/naming.py`, `frappe/model/delete_doc.py`, `frappe/model/rename_doc.py`.

## Event order

| Action | Events, in order |
|---|---|
| Insert (new doc) | permission check (`create`) → `before_insert` → naming (`autoname`) → `before_validate` → `validate` → `before_save` → field checks (mandatory, links, options, lengths) → DB insert (parent + children) → `after_insert` → `on_update` → `on_change` |
| Save (existing doc) | permission check (`write`) → `before_validate` → `validate` → `before_save` → field checks → (DB write) → `on_update` → `on_change` |
| Submit | `before_validate` → `validate` → `before_submit` → (DB write) → `on_update` → `on_submit` → `on_change` |
| Cancel | `before_cancel` → (DB write) → `on_cancel` → `on_change` |
| Edit allowed fields on submitted doc | `before_update_after_submit` → (DB write) → `on_update_after_submit` → `on_change` |
| Delete | `on_trash` → delete → `after_delete` |
| Rename | `before_rename` → rename → `after_rename` |

Notes verified in source:
- `validate` runs on **submit too**, not only on save. Do not put once-only logic in `validate`.
- `before_validate` runs even when `flags.ignore_validate` is set; `validate`/`before_save`/`before_submit` do not.
- `on_update` runs on save **and** on submit. Use `on_submit` for submit-only side effects.
- On insert, `after_insert` fires **before** `on_update`.
- Naming runs **after** `before_insert`, so `doc.name` is not set in `before_insert`.
- Your `validate` runs **before** the framework's field checks (mandatory, link validity, select options). Do not assume those already passed.
- `before_change` / `on_change` also exist (run on any change).

## Where to hook

- **Controller method** (`class MyDoc(Document): def validate(self): ...`): the normal place for your own DocTypes.
- **`doc_events`** in `hooks.py` for other apps' DocTypes:
  ```python
  doc_events = {
      "Sales Invoice": {
          "validate": "my_app.overrides.si.validate",
          "on_submit": "my_app.overrides.si.on_submit",
      }
  }
  ```
  Handler signature: `def validate(doc, method=None, *args, **kwargs)`. The key `"*"` applies to all DocTypes, and a tuple of doctypes can be used as a key in `hooks.py` [`frappe.get_doc_hooks`, `Document.hook`].
- Hook handlers run in addition to the controller method. Order between multiple apps follows app install order; do not depend on it.
- `override_doctype_class` replaces the controller class (subclass the original and call `super()`); use only when events are not enough.

## Raising and rolling back

- Any exception in these events aborts the whole transaction. Use `frappe.throw` for business errors.
- Do not `frappe.db.commit()` inside events (see `frappe-conventions`).

## Naming (`autoname`)

Resolution order [`naming.py: set_new_name`]: a controller `autoname()` method if defined; else the DocType `autoname` property; else a hash.
DocType `autoname` forms: `field:<fieldname>`, `naming_series:`, `prompt`, `format:PREFIX-{####}` style patterns, `autoincrement`, or a pattern containing `#` (e.g. `INV-.#####`). Check an existing DocType's `autoname` in `frappe-api-index` before assuming.

## Writes that skip events

| Call | Validate / events | Permissions | `modified` |
|---|---|---|---|
| `doc.save()/insert()/submit()` | run | checked unless flags | updated |
| `doc.db_set(field, val)` | skipped | skipped | updated by default |
| `frappe.db.set_value(...)` | skipped | skipped | updated unless `update_modified=False` |
| `frappe.db.sql` / `frappe.qb` update | skipped | skipped | not touched |

Using the last three on submitted or accounting documents does not repost ledgers. See `erpnext-domain`.

## Useful flags

`doc.flags.ignore_permissions`, `ignore_validate`, `ignore_mandatory`, `ignore_links`, `in_import`. Each one bypasses a safety check; document why you use it.
