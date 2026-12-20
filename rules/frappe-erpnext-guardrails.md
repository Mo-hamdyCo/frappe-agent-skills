# Frappe & ERPNext v15 Guardrails

Mandatory safety rules whenever reading, designing, or modifying code or configuration in a Frappe Framework v15 or ERPNext v15 project.

## 1. Never edit core (`frappe` or `erpnext`)
- Do not modify files inside `apps/frappe` or `apps/erpnext`.
- Use standard configuration first (Custom Field, Property Setter, Workflow, Notification, Print Format), then custom app `hooks.py` (`doc_events`, `scheduler_events`, `doctype_js`, `doctype_list_js`, `override_whitelisted_methods`, `permission_query_conditions`, `has_permission`, `override_doctype_class`), or custom DocTypes.
- If hooks or configuration cannot satisfy a requirement, state that explicitly and propose the least invasive alternative.

## 2. Never write directly to accounting or stock ledgers / Bin
- Never run direct `INSERT`, `UPDATE`, or `DELETE` (via raw SQL, `frappe.qb`, ORM writes, `doc.db_set`, or `frappe.db.set_value`) against:
  - `GL Entry`
  - `Stock Ledger Entry`
  - `Bin`
  - `Payment Ledger Entry`
- These tables are outputs of submitting and cancelling transactions [`erpnext/accounts/general_ledger.py: make_gl_entries`, `erpnext/accounts/utils.py: create_payment_ledger_entry`, `erpnext/stock/stock_ledger.py: make_sl_entries`].
- Fix ledger or quantity issues only via cancel and amend, a standard correcting document (`Journal Entry`, `Stock Reconciliation`), or standard repost DocTypes (`Repost Item Valuation`, `Repost Accounting Ledger`, `Repost Payment Ledger`).

## 3. Never call `frappe.db.commit()` inside controllers, `doc_events`, or whitelisted methods
- Frappe's request handler automatically commits state-changing HTTP requests and rolls back on exception [`frappe/app.py: sync_database`].
- Calling `frappe.db.commit()` inside a DocType controller, `doc_events` handler, or `@frappe.whitelist()` endpoint breaks transaction atomicity and prevents rollback when a subsequent step fails.
- Explicit `frappe.db.commit()` is only appropriate in `patches.txt` data migrations and batched background or scheduler jobs.

## 4. Search `frappe-api-index` before writing any helper or reference
- Before writing any Python helper, whitelisted endpoint, hook, query, report, custom field, or DocType/fieldname reference, search `frappe-api-index` (`references/v15/INDEX.md`, `api/`, `whitelisted.md`, `doctypes/`, `hooks.md`).
- Reuse existing Frappe/ERPNext utilities instead of re-implementing them, and verify exact function signatures, DocType names, and fieldnames rather than guessing.
