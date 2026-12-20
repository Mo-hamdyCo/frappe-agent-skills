---
name: frappe-reports-and-qb
description: Frappe v15 Script Reports, Query Reports, Prepared Reports, client report JS (frappe.query_reports), and PyPika Query Builder (frappe.qb). Use whenever creating or debugging a Script Report, Query Report, report filters/columns/charts/summary/tree view, Prepared Report timeout behavior, or writing SQL joins, aggregates, and dynamic queries with frappe.qb in Frappe or ERPNext v15.
---

# Frappe v15 Reports and Query Builder (`frappe.qb`)

Verified against local v15 source (`frappe 15.126.0 @ 53bae3ef25`, `erpnext 15.124.5 @ d39072a6897`). Paths in brackets are relative to `apps/frappe/` or `apps/erpnext/`. Pair with `frappe-api-index`, `frappe-permissions-and-api`, and `erpnext-domain`.

## Part 1: Script & Query Reports

### 1.1 Report types & execution paths

`Report.report_type` options: `"Report Builder"`, `"Query Report"`, `"Script Report"`, `"Custom Report"` [`frappe/core/doctype/report/report.json`].

- **Standard Script Report** (`report_type = "Script Report"`, `is_standard = "Yes"`): calls `<module_report_path>.execute(frappe._dict(filters))` [`frappe/core/doctype/report/report.py: execute_module`]. Prefer this for version-controlled custom app reports.
- **DB Script Report** (`is_standard = "No"`): executes `report_script` via `safe_exec` with `filters` in scope; set `data = (columns, rows, ...)` or set `result = rows` (paired with the Report's `columns` table) [`frappe/core/doctype/report/report.py: execute_script`].
- **Query Report**: validates `check_safe_sql_query(self.query)` and runs `frappe.db.sql(self.query, filters)` (use `%(filter_name)s` placeholders) [`frappe/core/doctype/report/report.py: execute_query_report`].
- **Auto Prepared Report (15s timer):** if `prepared_report` is unchecked and `disable_prepared_report_automation` is unchecked, any Script Report taking > **15 seconds** automatically sets `prepared_report = 1` in the DB via a `threading.Timer` [`frappe/core/doctype/report/report.py: execute_script_report`, `frappe/core/doctype/report/report.py: enable_prepared_report`]. Set `disable_prepared_report_automation = 1` (or enable `prepared_report = 1` deliberately) for slow reports.

### 1.2 `execute(filters=None)` return contract

`generate_report_result` unpacks up to **6** elements via `ljust_list(res, 6)` [`frappe/desk/query_report.py: generate_report_result`]:

```python
def execute(filters=None):
    filters = frappe._dict(filters or {})
    columns = [
        {"fieldname": "customer", "label": _("Customer"), "fieldtype": "Link", "options": "Customer", "width": 200},
        {"fieldname": "total", "label": _("Total"), "fieldtype": "Currency", "options": "currency", "width": 140},
        {"fieldname": "currency", "label": _("Currency"), "fieldtype": "Link", "options": "Currency", "hidden": 1},
    ]
    data = []
    # Return 2..6 items: (columns, data, message, chart, report_summary, skip_total_row)
    return columns, data, None, None, None, 0
```

- **Columns:** dict format (`fieldname`, `label`, `fieldtype`, `options`, `width`, `hidden`, ...) is preferred; if `fieldname` is omitted, `frappe.scrub(label)` is used. Legacy `"Label:Fieldtype/Options:Width"` strings are also parsed [`frappe/desk/query_report.py: get_column_as_dict`].
- **Total row:** controlled by `Report.add_total_row`; pass `skip_total_row = 1` (6th tuple element) to suppress it for a run. Tree reports suppress DataTable's total row when `report_settings.tree` is truthy [`frappe/desk/query_report.py`, `frappe/public/js/frappe/views/reports/query_report.js`].
- **Report summary cards (`report_summary`):** list of dicts with keys `value`, `label`, `datatype`, `currency` (when `datatype == "Currency"`), `indicator` / `color`, or `{"type": "separator", "value": "...", "color": "..."}` [`frappe/public/js/frappe/utils/utils.js: build_summary_item`].

### 1.3 Client report JS (`frappe.query_reports["Report Name"]`)

Verified properties read from `report_settings` [`frappe/public/js/frappe/views/reports/query_report.js`]:
- `filters`: array of filter field defs (`fieldname`, `label`, `fieldtype`, `options`, `default`, `reqd`, `get_query`).
- `onload(report)`: add custom buttons via `report.page.add_inner_button(...)`.
- `formatter(value, row, column, data, default_formatter, filter)`: customize cell HTML (call `default_formatter(value, row, column, data)` first).
- `tree`, `parent_field`, `initial_depth`: hierarchical tree display (rows carry `indent`).
- `get_datatable_options(options)`, `after_datatable_render(datatable)`, `get_chart_data(columns, result)`, `export_hidden_cols`, `get_pdf_format(report, custom_format)`.

### 1.4 Report permissions & ERPNext ledger rules

- `query_report._run` validates filter permissions and checks `frappe.has_permission(report.ref_doctype, "report")` [`frappe/desk/query_report.py`].
- `get_filtered_data` post-filters returned rows against **User Permissions** on linked columns, `if_owner`, and `frappe.share.get_shared` [`frappe/desk/query_report.py: get_filtered_data`].
- **Caveat:** custom `permission_query_conditions` hooks are **not** automatically added to raw SQL or `frappe.qb` queries inside Script Reports. When row-level permission SQL is needed, call `frappe.desk.reportview.get_match_cond(doctype)` or `build_match_conditions(doctype)` explicitly [`frappe/desk/reportview.py`].
- **ERPNext ledgers:** always filter `is_cancelled = 0` on `GL Entry` and `Stock Ledger Entry`, filter `docstatus = 1` on transactional DocTypes, and read dynamic dimensions via `erpnext.accounts.doctype.accounting_dimension.accounting_dimension.get_accounting_dimensions()` [`erpnext/accounts/report/general_ledger/general_ledger.py`].

---

## Part 2: Query Builder (`frappe.qb`)

### 2.1 Core patterns & automatic parameterization

`frappe.qb` wraps PyPika (`MariaDB` / `Postgres` dialect builders) and automatically converts literal values to named SQL parameters via `ParameterizedValueWrapper` / `NamedParameterWrapper` [`frappe/query_builder/__init__.py`, `frappe/query_builder/builder.py`, `frappe/query_builder/utils.py`].

```python
import frappe
from frappe.query_builder import Criterion, DocType
from frappe.query_builder.functions import Coalesce, Sum

SI = DocType("Sales Invoice")
SII = DocType("Sales Invoice Item")

conditions = [SI.docstatus == 1, SI.company == filters.company]
if filters.get("customer"):
    conditions.append(SI.customer == filters.customer)

query = (
    frappe.qb.from_(SI)
    .inner_join(SII)
    .on(SII.parent == SI.name)
    .select(
        SI.customer,
        Coalesce(Sum(SII.base_net_amount), 0).as_("net_total"),
    )
    .where(Criterion.all(conditions))
    .groupby(SI.customer)
    .orderby(SI.customer, order=frappe.qb.asc)
)
rows = query.run(as_dict=True)
```

- `frappe.qb.DocType("Sales Invoice")` (or `from frappe.query_builder import DocType`) validates the name pattern and returns `Table("tabSales Invoice")` [`frappe/query_builder/builder.py`].
- `frappe.qb.from_("Sales Invoice")` also accepts a string DocType name directly [`frappe/query_builder/builder.py`].
- **Execution & debugging:**
  - `query.run(*args, **kwargs)` forwards to `frappe.db.sql(query, params, *args, **kwargs)` — supports `as_dict=True`, `as_list=True`, `pluck=True`, `debug=True` [`frappe/query_builder/utils.py: patch_query_execute`].
  - `query.walk()` returns `(sql_string, params_dict)` without executing [`frappe/query_builder/utils.py`].
- **Ordering & conditions:** `frappe.qb.asc` / `frappe.qb.desc` [`frappe/query_builder/builder.py`]; `Criterion.all([...])` (AND) and `Criterion.any([...])` (OR) from `frappe.query_builder` [`frappe/query_builder/__init__.py`, `erpnext/controllers/accounts_controller.py`]; `Case`, `Field`, `Column` from `frappe.query_builder` [`frappe/query_builder/__init__.py`].

### 2.2 Functions, aggregates & `frappe.qb.get_query`

- **Cross-DB functions** (`from frappe.query_builder.functions import ...`) [`frappe/query_builder/functions.py`, `frappe/query_builder/custom.py`]:
  - Standard PyPika: `Sum`, `Count`, `Avg`, `Min`, `Max`, `Abs`, `Coalesce`, `IfNull` / `Ifnull`, `Concat`, `Extract`.
  - Frappe helpers: `Concat_ws`, `Locate`, `Round`, `Truncate`, `Timestamp`, `Cast_` (handles MariaDB `varchar` via `CONCAT`), `CombineDatetime`, `DateFormat`, `UnixTimestamp`, `Match`, `GROUP_CONCAT`, `STRING_AGG`.
  - `ConstantColumn` from `frappe.query_builder.custom` [`frappe/query_builder/custom.py`].
- **Shorthand single-value aggregates** patched onto `frappe.qb` [`frappe/query_builder/utils.py: patch_query_aggregation`, `frappe/query_builder/functions.py`]:
  - `frappe.qb.sum(dt, fieldname, filters=None)`, `frappe.qb.avg(...)`, `frappe.qb.min(...)`, `frappe.qb.max(...)` (return `0` if null).
- **Filter-dict builder:** `frappe.qb.get_query(table, fields=None, filters=None, order_by=None, group_by=None, limit=None, offset=None, distinct=False, for_update=False, ...)` returns a `QueryBuilder` built from Frappe filter syntax [`frappe/query_builder/utils.py`, `frappe/database/query.py: Engine.get_query`].

### 2.3 Safety & permission boundaries

- **`frappe.qb` does NOT check permissions** (no Role Permissions, User Permissions, or `permission_query_conditions`). Always gate access in whitelisted endpoints or reports.
- **Avoid `frappe.qb.update()` / `.into()` / `.delete()` on business documents:** they skip ORM `validate`, `doc_events`, `modified`, and ledger reposting. Never use them on `GL Entry`, `Stock Ledger Entry`, `Bin`, or `Payment Ledger Entry`.
- Inside Server Scripts (`in_safe_exec`), non-SELECT `frappe.qb` queries raise `frappe.PermissionError` [`frappe/query_builder/utils.py: prepare_query`].
