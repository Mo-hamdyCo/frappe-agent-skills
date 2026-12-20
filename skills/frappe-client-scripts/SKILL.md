---
name: frappe-client-scripts
description: Frappe v15 client-side JavaScript scripting for Forms, child tables, List Views, dialogs, and server calls. Use whenever writing or debugging frappe.ui.form.on handlers, frm.* methods (set_value, set_query, set_df_property, add_custom_button, add_child, frm.call), child table events, frappe.call / frappe.xcall / frappe.db.*, frappe.listview_settings, frappe.ui.Dialog / msgprint / confirm / prompt, doctype_js / doctype_list_js hooks, or Client Script DocTypes in Frappe or ERPNext v15.
---

# Frappe v15 Client Scripts

Verified against local v15 source (`frappe 15.126.0 @ 53bae3ef25`). Source paths in brackets are relative to `apps/frappe/`. Pair with `frappe-conventions` and `frappe-permissions-and-api` (never rely on JS alone for security).

## 1. Where client scripts live & load order

- **Custom app `hooks.py`** (preferred for version-controlled logic):
  - `doctype_js` → loaded into `__js` (Form view) [`frappe/desk/form/meta.py: add_code_via_hook`]
  - `doctype_list_js` → `__list_js`, `doctype_tree_js` → `__tree_js`, `doctype_calendar_js` → `__calendar_js` [`frappe/desk/form/meta.py`]
  - `app_include_js` → global Desk assets [`frappe/www/app.py`]
- **`Client Script` DocType** (DB-stored, small isolated tweaks): fields `dt`, `view` (`"Form"` or `"List"`), `enabled`, `script`, `module`; saving or deleting clears DocType cache [`frappe/custom/doctype/client_script/client_script.py`]. Enabled scripts are concatenated in `creation asc` order into `__custom_js` / `__custom_list_js` [`frappe/desk/form/meta.py: add_custom_script`].
- **Execution order:** standard/hooked `__js` executes before DB `__custom_js` inside `ScriptManager.setup()` [`frappe/public/js/frappe/form/script_manager.js: setup`].

## 2. Registering handlers (`frappe.ui.form`)

```js
frappe.ui.form.on("Sales Invoice", {
    refresh(frm) { /* ... */ },
    customer(frm) { /* field change */ },
});
```

- `frappe.ui.form.on(doctype, handlers_dict)` (or `(doctype, event, fn)`) appends to `frappe.ui.form.handlers[doctype][event]` [`frappe/public/js/frappe/form/script_manager.js`].
- Handlers receive `(frm, cdt, cdn)` and run **serially** via `frappe.run_serially` (except `setup`, which runs immediately). Returning a Promise causes subsequent handlers to await it [`frappe/public/js/frappe/form/script_manager.js: trigger`].
- `frappe.ui.form.off(doctype, fieldname)` removes **all** handlers registered for that `(doctype, fieldname)` and deletes `cur_frm.events[fieldname]` and `cur_frm.cscript[fieldname]` [`frappe/public/js/frappe/form/script_manager.js`].
- `frm.trigger(event, doctype, docname)` manually invokes `script_manager.trigger` [`frappe/public/js/frappe/form/form.js`].

## 3. Form event order

| Phase | Events fired in order | Notes |
|---|---|---|
| Initial load | `setup` → `before_load` → `onload` → `refresh_header` → `refresh` → `onload_post_render` | `refresh_header` calls `clear_custom_buttons()` before `refresh`; `onload_post_render` runs only on first load [`frappe/public/js/frappe/form/script_manager.js`, `frappe/public/js/frappe/form/form.js`] |
| Field / Button | `<fieldname>` | Fired with `(frm, doc.doctype, doc.name)` on value change or Button click [`frappe/public/js/frappe/form/form.js`, `frappe/public/js/frappe/form/controls/button.js`] |
| Save | `validate` → `before_save` → (server save) → `after_save` | `frappe.validated` resets to `true` before `validate`; set `frappe.validated = false` to abort save [`frappe/public/js/frappe/form/form.js`] |
| Submit | `before_submit` → (server submit) → `on_submit` | Set `frappe.validated = false` in `before_submit` to abort [`frappe/public/js/frappe/form/form.js`] |
| Cancel | `before_cancel` → (server cancel) → `after_cancel` | Set `frappe.validated = false` in `before_cancel` to abort [`frappe/public/js/frappe/form/form.js`] |
| Workflow | `before_workflow_action` → (server action) → `after_workflow_action` | `before_workflow_action` is awaited via `.then()` [`frappe/public/js/frappe/form/workflow.js`] |
| Other | `on_hide`, `on_tab_change`, `timeline_refresh`, `dashboard_update` | [`frappe/public/js/frappe/form/form.js`, `frappe/public/js/frappe/form/footer/form_timeline.js`, `frappe/public/js/frappe/form/dashboard.js`] |

Always add custom buttons in `refresh`, never `setup`/`onload`, because `refresh_header()` clears all custom buttons right before `refresh` [`frappe/public/js/frappe/form/form.js`].

## 4. Child table events & manipulation

Register child events on the **child DocType name**, receiving `(frm, cdt, cdn)`:

```js
frappe.ui.form.on("Sales Invoice Item", {
    qty(frm, cdt, cdn) {
        const row = locals[cdt][cdn];
        frappe.model.set_value(cdt, cdn, "amount", (row.qty || 0) * (row.rate || 0));
    },
    items_add(frm, cdt, cdn) { /* row added */ },
});
```

- **Fired on child DocType** `(frm, cdt, cdn)`:
  - `<child_fieldname>` on cell change [`frappe/public/js/frappe/form/form.js`]
  - `<table_fieldname>_add` when a row is added [`frappe/public/js/frappe/form/grid.js`]
  - `before_<table_fieldname>_remove` before row deletion (runs in `frappe.run_serially`; rejecting aborts removal), followed by `<table_fieldname>_remove` [`frappe/public/js/frappe/form/grid_row.js`]
  - `<table_fieldname>_move` after drag-and-drop reorder [`frappe/public/js/frappe/form/grid.js`]
  - `form_render` when a row's edit dialog opens [`frappe/public/js/frappe/form/grid_row.js`]
- **Fired on parent DocType**:
  - `<table_fieldname>_delete` on bulk delete / delete all rows [`frappe/public/js/frappe/form/grid.js`]
  - `<table_fieldname>_on_form_rendered` when a row's edit dialog opens [`frappe/public/js/frappe/form/grid_row.js`]
- Use `frappe.model.set_value(cdt, cdn, fieldname, value)` (not direct assignment) when field triggers must run [`frappe/public/js/frappe/model/model.js`].

## 5. Key `frm` methods

All verified in [`frappe/public/js/frappe/form/form.js`]:

- **Values & tables:**
  - `frm.set_value(field, value, if_missing, skip_dirty_trigger=false)` — accepts `(fieldname, value)` or `{f1: v1, ...}`, returns a Promise; passing an Array to a Table field clears and replaces all rows then refreshes.
  - `frm.add_child(fieldname, values)` — wraps `frappe.model.add_child` [`frappe/public/js/frappe/model/create_new.js`], ignores `idx`/`name`, returns the row, and does **not** auto-refresh; call `frm.refresh_field(fieldname)` afterward.
  - `frm.clear_table(fieldname)`, `frm.refresh_field(fname)`, `frm.refresh_fields()`.
- **Field properties & queries:**
  - `frm.set_df_property(fieldname, property, value, docname, table_field, table_row_name=null)` — updates parent field or child column/row property and refreshes.
  - `frm.toggle_display(fnames, show)`, `frm.toggle_reqd(fnames, mandatory)`, `frm.toggle_enable(fnames, enable)`, `frm.set_read_only()`.
  - `frm.set_query(fieldname, query_fn)` for parent Link fields; **`frm.set_query(child_fieldname, parent_table_fieldname, query_fn)`** for child Link fields (child field first, parent table second).
- **Buttons & state:**
  - `frm.add_custom_button(label, fn, group)`, `frm.remove_custom_button(label, group)`, `frm.clear_custom_buttons()`, `frm.change_custom_button_type(label, group, type)`.
  - `frm.is_new()`, `frm.is_dirty()`, `frm.dirty()`, `frm.reload_doc()`, `frm.set_intro(txt, color)`.
  - `frm.save(save_action, callback, btn, on_error)`, `frm.savesubmit(btn, callback, on_error)`, `frm.savecancel(btn, callback, on_error)`.

## 6. Server calls (`frm.call`, `frappe.call`, `frappe.xcall`, `frappe.db`)

- **`frm.call(opts, args, callback)`** [`frappe/public/js/frappe/form/form.js`]:
  - String form `frm.call("method_name", args, cb)` passes `doc: this.doc` (invoking `run_doc_method` on the Python controller) and refreshes form fields on success.
  - Object form `frm.call({ method: "dotted.path", args })` **without** `doc`: if `r.message` is a plain object, it auto-applies `frm.set_value(r.message)` (or updates `opts.child` if provided).
- **`frappe.call(opts)`** [`frappe/public/js/frappe/request.js`]: posts to `/api/method/<method>` (`type` defaults to `"POST"`). Key options: `method`, `args`, `type`, `freeze`, `freeze_message`, `btn`, `callback`, `error`, `always`, `async`, `silent`, `debounce`.
- **`frappe.xcall(method, params)`** [`frappe/public/js/frappe/request.js`]: Promise wrapper resolving directly to `r.message` (rejecting on error).
- **`frappe.db` helpers** [`frappe/public/js/frappe/db.js`] (all async/Promise-based, routed through whitelisted endpoints):
  - `get_list(doctype, args)` (defaults: `fields: ["name"]`, `limit: 20`; calls `frappe.desk.reportview.get_list`)
  - `get_value(doctype, filters, fieldname, callback, parent_doc)` (`frappe.client.get_value`)
  - `get_single_value(doctype, field)` (`frappe.client.get_single_value`)
  - `get_doc(doctype, name, filters)` (`frappe.client.get`, syncs `locals`)
  - `exists(doctype, name)`, `count(doctype, { filters, limit })`, `get_link_options(doctype, txt, filters, page_length)`
  - `set_value(doctype, docname, fieldname, value, callback)`, `insert(doc)`, `delete_doc(doctype, name)`

Avoid calling `frappe.call` / `frappe.db.*` inside loops over child rows; batch in one whitelisted method.

## 7. Dialogs & messages

- **Messages** [`frappe/public/js/frappe/ui/messages.js`]:
  - `frappe.msgprint(msg, title, is_minimizable)` (string or `{ message, title, indicator }`)
  - `frappe.throw(msg)` (shows red `msgprint` and throws `Error`)
  - `frappe.show_alert(message, seconds=7, actions={})` (alias `frappe.toast`)
  - `frappe.confirm(message, confirm_action, reject_action, primary_label, secondary_label)`
  - `frappe.warn(title, message_html, proceed_action, primary_label, is_minimizable)`
  - `frappe.prompt(fields, callback, title, primary_label)`
- **Custom dialogs** [`frappe/public/js/frappe/ui/dialog.js`, `frappe/public/js/frappe/ui/field_group.js`]:
  - `const d = new frappe.ui.Dialog({ title, fields, size, primary_action_label, primary_action, secondary_action_label, secondary_action, minimizable, static })` (`size`: `"small"`, `"large"`, `"extra-large"`).
  - Methods: `d.show()`, `d.hide()`, `d.set_primary_action(label, click)`, `d.get_values()`, `d.set_value(key, val)`, `d.set_df_property(fieldname, prop, value)`.

## 8. List View customization (`frappe.listview_settings`)

Loaded via `doctype_list_js` hook or `Client Script` with `view = "List"` [`frappe/desk/form/meta.py`]:

```js
frappe.listview_settings["My DocType"] = {
    add_fields: ["status"],
    get_indicator(doc) {
        return [__(doc.status), doc.status === "Open" ? "orange" : "green", `status,=,${doc.status}`];
    },
    onload(listview) { /* listview.page.add_inner_button(...) */ },
};
```

Verified keys read from `frappe.listview_settings[doctype]`:
- `onload(listview)`, `refresh(listview)`, `before_render()`, `primary_action()` [`frappe/public/js/frappe/list/list_view.js`, `frappe/public/js/frappe/list/base_list.js`]
- `add_fields`, `filters`, `hide_name_column`, `empty_state_image`, `get_form_link(doc)` [`frappe/public/js/frappe/list/list_view.js`]
- `get_indicator(doc)` [`frappe/public/js/frappe/model/indicator.js`]
- `formatters: { fieldname(value, df, doc) }` [`frappe/public/js/frappe/list/list_view.js`]
- `button: { show(doc), get_label(doc), get_description(doc), action(doc) }` [`frappe/public/js/frappe/list/list_view.js`]
