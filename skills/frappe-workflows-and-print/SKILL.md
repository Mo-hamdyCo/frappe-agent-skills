---
name: frappe-workflows-and-print
description: Frappe v15 Workflows (states, transitions, conditions, apply_workflow, docstatus rules, permissions, bulk actions) and Print Formats / PDF rendering (Jinja templates, safe globals, jinja hooks, before_print, frappe.get_print, frappe.attach_print, wkhtmltopdf headers/footers, Print Settings, Letter Head). Use whenever configuring or coding approval Workflows, workflow hooks/conditions, custom Print Formats, PDF generation, or letterhead/email print attachments in Frappe or ERPNext v15.
---

# Frappe v15 Workflows and Print Formats

Verified against local v15 source (`frappe 15.126.0 @ 53bae3ef25`). Source paths in brackets are relative to `apps/frappe/`. Pair with `frappe-document-lifecycle` and `frappe-conventions`.

## Part 1: Workflows

### 1.1 Schema & auto-setup

- Only **one** Workflow can be active (`is_active = 1`) per `document_type`; saving an active Workflow deactivates all others for that DocType [`frappe/workflow/doctype/workflow/workflow.py: set_active`].
- Saving a Workflow automatically creates a hidden, `allow_on_submit=1`, `no_copy=1` Link Custom Field for `workflow_state_field` (options: `Workflow State`) if the DocType lacks it, and backfills empty values on existing docs matching each `doc_status` [`frappe/workflow/doctype/workflow/workflow.py: on_update`].
- Key child tables:
  - `Workflow Document State`: `state`, `doc_status` (`0`/`1`/`2`), `allow_edit` (Role), `update_field`, `update_value`, `is_optional_state`, `avoid_status_override`, `next_action_email_template`, `message`, `send_email` [`frappe/workflow/doctype/workflow_document_state/workflow_document_state.json`].
  - `Workflow Transition`: `state`, `action`, `next_state`, `allowed` (Role), `allow_self_approval`, `condition` (Python expression), `send_email_to_creator` [`frappe/workflow/doctype/workflow_transition/workflow_transition.json`].

### 1.2 Legal `doc_status` transitions & runtime execution

- Forbidden transitions rejected on Workflow save [`frappe/workflow/doctype/workflow/workflow.py: validate_docstatus`]:
  - Cancelled (`2`) → anything
  - Submitted (`1`) → Draft (`0`)
  - Draft (`0`) → Cancelled (`2`) directly
- Programmatic transition: `frappe.model.workflow.apply_workflow(doc, action)` (whitelisted, masks unreadable fields) or `run_workflow_transition(doc, action)` (returns full `Document`) [`frappe/model/workflow.py`]:
  1. Loads doc from DB, checks allowed transitions via `get_transitions(doc, workflow)` (verifies `read` permission, role in `transition.allowed`, and `transition.condition`).
  2. Checks `has_approval_access(user, doc, transition)`: passes if `user == "Administrator"`, `allow_self_approval` is truthy, or `user != doc.owner` [`frappe/model/workflow.py`].
  3. Sets `workflow_state_field` to `next_state`, applies `next_state.update_field = next_state.update_value` if configured.
  4. Executes ORM action by `docstatus` change: `0→0` calls `doc.save()`; `0→1` calls `doc.submit()` (or `queue_submission` if `meta.queue_in_background`); `1→1` calls `doc.save()`; `1→2` calls `doc.cancel()` (or `queue_submission`), then adds a `"Workflow"` comment [`frappe/model/workflow.py: run_workflow_transition`].
- Bulk approval: `frappe.model.workflow.bulk_workflow_approval(docnames, doctype, action)` (POST) runs inline for `< 20` docs, enqueues on `"short"` queue for `20..500`, and throws above `500` [`frappe/model/workflow.py`].

### 1.3 Transition conditions (sandbox)

`transition.condition` runs via `frappe.safe_eval` with `doc=doc.as_dict()` and ONLY these globals [`frappe/model/workflow.py: get_workflow_safe_globals`]:
- `frappe.db.get_value`, `frappe.db.get_list`
- `frappe.session`
- `frappe.utils.now_datetime`, `frappe.utils.add_to_date`, `frappe.utils.get_datetime`, `frappe.utils.now`

Do not call other `frappe.*` methods inside `condition`; compute complex checks into a field or handle them in `validate` / `before_workflow_action`.

### 1.4 Validation & permission caveats

- During save/submit/cancel, `Document.validate_workflow()` calls `frappe.model.workflow.validate_workflow(doc)` [`frappe/model/document.py`].
- `validate_workflow` checks that **changing** `workflow_state_field` matches a transition returned by `get_transitions(doc._doc_before_save)`, raising `WorkflowPermissionError` otherwise [`frappe/model/workflow.py`].
- **Caveat on `allow_edit`:** in v15, `state.allow_edit` is enforced in Desk UI via `frappe.workflow.is_read_only()` [`frappe/public/js/frappe/model/workflow.js`], **not** on same-state server writes inside `validate_workflow`. If server-side edit locking per state is required, enforce it in controller `validate` or a `has_permission` hook.
- Client hooks: `before_workflow_action` (awaited via Promise) and `after_workflow_action` fire in Desk; `frm.selected_workflow_action` holds the clicked action name during `before_workflow_action` [`frappe/public/js/frappe/form/workflow.js`].
- Workflow actions are synced via `doc_events` (`process_workflow_actions`) registered in `frappe/hooks.py` [`frappe/hooks.py`].

---

## Part 2: Print Formats & PDF Generation

### 2.1 Print Format configuration & standard vs custom

- Key `Print Format` fields: `doc_type`, `module`, `standard` (`"No"`/`"Yes"`), `custom_format`, `print_format_type` (`"Jinja"`/`"JS"`), `raw_printing`, `html`, `css`, `format_data`, `default_print_language`, `margin_top/bottom/left/right`, `font`, `font_size`, `page_number`, `pdf_generator` (`"wkhtmltopdf"`), `print_format_for` (`"DocType"`/`"Report"`), `report` [`frappe/printing/doctype/print_format/print_format.json`].
- Standard Print Formats (`standard = "Yes"`) cannot be updated unless `developer_mode` is enabled (or during migrate/install/test) and export JSON/HTML into the module via `export_module_json` [`frappe/printing/doctype/print_format/print_format.py`].
- Setting default print format programmatically: `frappe.printing.doctype.print_format.print_format.make_default(name)` creates a `Property Setter` (`default_print_format`) on standard DocTypes or updates `doctype.default_print_format` on custom DocTypes [`frappe/printing/doctype/print_format/print_format.py`].

### 2.2 Rendering pipeline & Jinja context

`frappe.www.printview.get_rendered_template(doc, ...)` [`frappe/www/printview.py`]:
1. Enforces `validate_print_permission(doc)` unless `frappe.flags.ignore_print_permissions` is set.
2. Blocks draft/cancelled printing on submittable docs unless `Print Settings` enables `allow_print_for_draft` / `allow_print_for_cancelled`.
3. Sets `doc.flags.in_print = True`, `doc.flags.print_settings = print_settings`, and runs `doc.run_method("before_print", print_settings)` — put pre-computed print-only attributes here instead of querying inside Jinja loops.
4. Renders template with context: `doc`, `meta`, `layout`, `no_letterhead`, `trigger_print`, `letter_head` (rendered `Letter Head.content`), `footer` (rendered `Letter Head.footer`), `print_settings` [`frappe/www/printview.py`].

**Formatting & Jinja globals:**
- Format values using `doc.get_formatted("fieldname")` (or `row.get_formatted("rate", doc)` for child currency fields) [`frappe/printing/doctype/print_format/print_format.json`].
- Jinja runs in `FrappeSandboxedEnvironment` with safe globals including `frappe.format`, `frappe.format_value`, `frappe.format_date`, `frappe.utils.*`, `frappe.get_doc`, `frappe.get_cached_doc`, `frappe.get_list`, `frappe.get_all`, `frappe.db.get_value`, `frappe.db.get_single_value`, `frappe.db.exists`, `frappe.db.count`, `frappe.qb`, `frappe.sanitize_html`, `json` [`frappe/utils/jinja.py: get_jenv`, `frappe/utils/safe_exec.py: render_safe_globals`].
- Expose custom Jinja helpers from your app's `hooks.py` [`frappe/utils/jinja.py: get_jinja_hooks`]:
  ```python
  jinja = {
      "methods": ["my_app.utils.jinja_methods"],  # module path or dotted function path
      "filters": ["my_app.utils.jinja_filters.format_tax_id"],
  }
  ```
  When passing a module path, only functions defined in that module (`fn.__module__ == mod.__name__`) are registered [`frappe/utils/jinja.py`].

### 2.3 Programmatic HTML / PDF APIs & hooks

- **Generate HTML or PDF bytes:** `frappe.get_print(doctype=None, name=None, print_format=None, style=None, as_pdf=False, doc=None, output=None, no_letterhead=0, password=None, pdf_options=None, letterhead=None, pdf_generator=None)` (re-exported in `frappe/__init__.py`) [`frappe/utils/print_utils.py`].
- **Attach PDF/HTML to email:** `frappe.attach_print(doctype, name, file_name=None, print_format=None, style=None, html=None, doc=None, lang=None, print_letterhead=True, password=None, letterhead=None)` [`frappe/__init__.py`].
- **HTTP PDF download endpoint:** `frappe.utils.print_format.download_pdf(doctype, name, format=None, doc=None, no_letterhead=0, language=None, letterhead=None, pdf_generator=None)` (whitelisted, checks `validate_print_permission`) [`frappe/utils/print_format.py`].
- **Raw HTML → PDF:** `frappe.utils.pdf.get_pdf(html, options=None, output=None, smart_shrinking=False)` runs `wkhtmltopdf` with `disable-javascript` and `disable-local-file-access` forced on [`frappe/utils/pdf.py`].
- **PDF headers & footers:** elements with `id="header-html"` and `id="footer-html"` are extracted from the body and passed to `wkhtmltopdf` as `--header-html` / `--footer-html` temp files (otherwise default `15mm` top/bottom margins apply) [`frappe/utils/pdf.py`].
- **Extensibility hooks in `hooks.py`:** `get_print_format_template` [`frappe/www/printview.py`], `pdf_header_html`, `pdf_body_html`, `pdf_footer_html` [`frappe/hooks.py`, `frappe/utils/pdf.py`], `pdf_generator` (for non-`wkhtmltopdf` backends), `on_print_pdf` [`frappe/utils/print_utils.py`].
