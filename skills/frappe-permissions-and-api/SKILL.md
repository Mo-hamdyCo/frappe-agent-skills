---
name: frappe-permissions-and-api
description: Frappe v15 permission model and HTTP API patterns. Use when writing whitelisted methods, REST calls (/api/resource, /api/method), permission_query_conditions or has_permission hooks, user permissions, guest endpoints, API keys, or deciding between get_list and get_all. Covers how permission hooks are applied and common security mistakes.
---

# Permissions and API (v15)

Source: `frappe/permissions.py`, `frappe/model/db_query.py`, `frappe/api/__init__.py`, `frappe/handler.py`.

## HTTP surface

- `/api/method/<dotted.path>` calls a function decorated with `@frappe.whitelist()`.
- `/api/resource/<DocType>` lists; `/api/resource/<DocType>/<name>` reads one (GET), creates (POST), updates (PUT), deletes (DELETE) [`frappe/api/__init__.py`].
- The full list of whitelisted functions per app is in `frappe-api-index/references/v15/<app>/whitelisted.md`. Check it before writing a new endpoint.

## Writing a whitelisted method

```python
import frappe
from frappe import _

@frappe.whitelist(methods=["POST"])
def approve(name: str):
    doc = frappe.get_doc("My Doc", name)
    doc.check_permission("write")        # enforce permission explicitly
    doc.status = "Approved"
    doc.save()
    return {"name": doc.name, "status": doc.status}
```

Rules:
- Use `methods=[...]` to restrict HTTP verbs; mutations must be POST.
- `allow_guest=True` makes it public. Use only for intentionally public endpoints and validate everything. For guest methods add `@frappe.rate_limiter.rate_limit(...)` below the decorator (the decorator's own `rate_limit=None` is for deliberately unlimited guest methods). Other args: `xss_safe`, `methods`.
- Fetching with `frappe.get_all` or `ignore_permissions=True` bypasses permissions. If you do, check access yourself (`frappe.has_permission(doctype, ptype, doc=...)`).
- Never build SQL with string formatting from request args. Use `frappe.qb` or parameters.
- Return plain dicts or lists. Raise `frappe.PermissionError` / `frappe.throw` for failures.

## Permission layers (what decides access)

1. Role permissions on the DocType (read, write, create, submit, cancel, delete, ...), per role and permission level.
2. User Permissions (restrict by linked value, e.g. a Company or Territory).
3. Share and ownership rules (`if_owner`).
4. Hooks from your app:
   ```python
   permission_query_conditions = {
       "My Doc": "my_app.perm.my_doc_conditions",   # list filtering: returns a SQL condition string
   }
   has_permission = {
       "My Doc": "my_app.perm.my_doc_has_permission",  # single-doc check
   }
   ```
   - `permission_query_conditions` handlers receive `(user, doctype=...)` and return a SQL condition string (or empty). It is appended to list queries, so escape values with `frappe.db.escape`.
   - `has_permission` handlers are called with keyword args `doc, ptype, user, debug`: write `def f(doc, ptype=None, user=None, debug=False, **kwargs)`. They can only **deny**: return `False` to deny, `None` to stay neutral. Returning `True` does **not** grant access that role permissions did not already give [`permissions.py: has_controller_permissions`].
   - Both hooks accept the key `"*"` for all DocTypes.
5. Server Scripts of type Permission Query can also add conditions.

## get_list vs get_all

| | Applies permissions | Use for |
|---|---|---|
| `frappe.get_list` | yes | anything shown to or triggered by a user |
| `frappe.get_all` | **no** | system jobs, internal lookups |
| `frappe.db.get_value` | no | single/few fields by name or filter |

## Checks you can call

`frappe.has_permission(doctype, ptype="read", doc=None, user=None, throw=False)`, `doc.check_permission(ptype)`, `frappe.only_for(roles)` to gate a function to roles. Confirm exact signatures in the index.

## Common mistakes

- Whitelisted method that takes a `name` and returns data without a permission check.
- Using `get_all` in an endpoint that serves normal users.
- `permission_query_conditions` that return unescaped user input.
- Relying on hiding a button in JS instead of enforcing on the server.
- Exposing `allow_guest=True` endpoints that write data.
