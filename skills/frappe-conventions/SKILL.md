---
name: frappe-conventions
description: Production conventions for building on Frappe Framework v15 (and ERPNext) without core changes. Use whenever creating or changing a custom app, DocType, child table, hook, fixture, patch, server/client script, whitelisted API, scheduler job, notification, integration or report in Frappe or ERPNext. Covers extension-point choice, safe database and permission patterns, fixtures, patches and testing.
---

# Frappe v15 Conventions

Target: **v15**. Check the bench version first (`bench version`) and say so if it is not v15. Pair with `frappe-api-index` (what exists), `frappe-document-lifecycle`, `frappe-permissions-and-api`, `frappe-background-jobs` and `erpnext-domain`.
Facts below were checked against the v15 source (file paths in brackets).

## 0. Before you write code

1. Search `frappe-api-index` for an existing function, field or hook. Reuse it.
2. Do not assume missing requirements. Ask one focused question when it decides the design (submittable?, accounting impact?, permissions?, volume?).
3. State risks up front: duplicate data, stock/accounting impact, upgrade breakage, permission bypass.

## 1. Pick the lightest extension point

1. Standard config: DocType settings, Workflow, Notification, Assignment Rule, Auto Repeat, Property Setter, Custom Field, Print Format, Report Builder.
2. Custom app `hooks.py`: `doc_events`, `scheduler_events`, `doctype_js`, `override_whitelisted_methods`, `permission_query_conditions`, `has_permission`, and `override_doctype_class` (last resort for controllers: subclass and call `super()`).
3. Server Script / Client Script: small, isolated logic only. They live in the database, run in a sandbox, and are hard to test and review. More than ~30 lines or shared logic goes in a custom app.
4. New DocType / app code.

`extend_doctype_class` does **not exist in v15** (grep finds nothing). Do not use it.
**Never edit files inside `frappe` or `erpnext`.** If hooks cannot do it, say so and propose the least invasive alternative.

## 2. Server-side rules

- **Commits.** The request handler commits for state-changing HTTP methods (POST/PUT/DELETE...) and rolls back on exception [`frappe/app.py: sync_database`]. A plain GET does not commit unless `frappe.local.flags.commit` is set. So: no `frappe.db.commit()` inside controllers, doc events or whitelisted methods. Commits are fine in patches and in batched background or scheduler jobs.
- `frappe.db.set_value()` writes straight to the DB: no ORM triggers (no validate, no doc events), but it **does** update `modified` unless `update_modified=False` [`frappe/database/database.py`]. Use it only for deliberate flag or status writes, never for business data on submitted or accounting documents.
- Prefer `doc.save()` / `insert()` / `submit()` so validation and hooks run. `flags.ignore_permissions` and `ignore_validate` need a written reason.
- Reads: `frappe.get_cached_doc` for rarely changing masters; `frappe.db.get_value` for a few fields; `frappe.get_list` applies permissions; **`frappe.get_all` does not check permissions** [`frappe/__init__.py`]; `frappe.qb` for joins and aggregates. No f-string SQL, pass parameters.
- Never query inside a loop. Fetch once with `filters=[["name","in",names]]` and map in memory.
- Child tables: `doc.append("items", {...})`; iterate `doc.get("items")`.
- Messages: `frappe.throw(_("..."))` blocks, `frappe.msgprint(_("..."))` informs.
- Heavy or slow work: `frappe.enqueue` (see `frappe-background-jobs`).

## 3. Integrations

- Set timeouts, retry with backoff, store the external id on the document to prevent duplicates, log request and response to an integration log DocType.
- Sync jobs need a unique external key and a last-synced watermark. Never match on names or titles.

## 4. Fixtures, patches, migration

- Export only what you own: `fixtures = [{"dt": "Custom Field", "filters": [["module", "=", "My App"]]}]`. Unfiltered fixtures overwrite client data.
- Data/schema changes go in `patches.txt`. Patches are idempotent and check before writing.
- Custom Field names get a `custom_` prefix when created through the Custom Field doctype [`frappe/custom/doctype/custom_field/custom_field.py`]. Look up the real fieldname; never assume.
- Setup that must always run belongs in `after_install` / `after_migrate`, not in manual steps.

## 5. Client side

- `frappe.ui.form.on(doctype, { refresh, <fieldname>, validate, before_submit })`. For ERPNext doctypes load your file through the `doctype_js` hook.
- Filters: `frm.set_query`. Server calls: `frm.call` / `frappe.call` to a whitelisted method, never in loops.
- Child table events use the child doctype name: `frappe.ui.form.on("Sales Invoice Item", {...})`.
- The JS client API is not in `frappe-api-index`; read `apps/frappe/frappe/public/js/` when unsure.

## 6. Testing

- v15 tests extend `frappe.tests.utils.FrappeTestCase` [`frappe/tests/utils.py`]. Run: `bench --site <site> run-tests --app <app> --module <dotted.module>`.
- Test the business rule: submit/cancel flow, permission denial, rounding, multi-currency when relevant.

## 7. Answer format for design questions

**Approach** (short), **Implementation** (code/config), **Business impact** (financial accuracy, stock integrity, workflow). If several designs fit, compare trade-offs (performance, maintainability, upgrade risk) and recommend one. Say clearly when something is not recommended in ERPNext.
