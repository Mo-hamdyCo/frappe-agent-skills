# API: gettext

### frappe.gettext.extractors.doctype
- `extract(fileobj, *args, **kwargs)` — Extract messages from DocType JSON files. To be used to babel extractor L14

### frappe.gettext.extractors.html_template
- `extract(*args, **kwargs)` — Extract messages from Jinja and JS microtemplates. L6

### frappe.gettext.extractors.javascript
- `extract(fileobj: BufferedReader, keywords: str, comment_tags: tuple, options: dict)` L4
- `extract_javascript(code, keywords=None, options=None, lineno=1)` — Extract messages from JavaScript source code. L25
- `parse_template_string(template_string, keywords, options, lineno=1)` — Parse JavaScript template string. L203

### frappe.gettext.extractors.module_onboarding
- `extract(fileobj, *args, **kwargs)` — Extract messages from Module Onboarding JSON files. L6

### frappe.gettext.extractors.navbar
- `extract(fileobj, *args, **kwargs)` — Extract standard navbar and help items from a python file. L7
- `get_module(path)` L47

### frappe.gettext.extractors.onboarding_step
- `extract(fileobj, *args, **kwargs)` — Extract messages from Onboarding Step JSON files. L6

### frappe.gettext.extractors.python
- `extract(*args, **kwargs)` — Wrapper around babel's `extract_python`, handling our own implementation of `_()` L4

### frappe.gettext.extractors.report
- `extract(fileobj, *args, **kwargs)` — Extract messages from report JSON files. To be used to babel extractor L6

### frappe.gettext.extractors.utils
- `extract_messages_from_code(code)` — Extracts translatable strings from a code file L32
- `is_translatable(m)` L65
- `add_line_number(messages, code)` L74
- `get_line_number(text: str, key: str, value: str)` — Return the line number of `"key": "value"` in JSON text written by `frappe.as_json`. L88

### frappe.gettext.extractors.web_form
- `extract(fileobj, *args, **kwargs)` — Extract messages from Web Form JSON files. To be used to babel extractor L6

### frappe.gettext.extractors.workspace
- `extract(fileobj, *args, **kwargs)` — Extract messages from DocType JSON files. To be used to babel extractor L6

### frappe.gettext.translate
- `new_catalog(app: str, locale: str | None=None)` L22
- `get_po_dir(app: str)` L41
- `get_locale_dir()` L45
- `get_locales(app: str)` L49
- `get_po_path(app: str, locale: str | None=None)` L57
- `get_mo_path(app: str, locale: str | None=None)` L61
- `get_pot_path(app: str)` L65
- `get_catalog(app: str, locale: str | None=None)` — Returns a catatalog for the given app and locale L69
- `write_catalog(app: str, catalog: Catalog, locale: str | None=None)` — Writes a catalog to the given app and locale L80
- `write_binary(app: str, catalog: Catalog, locale: str)` L93
- `get_method_map(app: str)` L105
- `generate_pot(target_app: str | None=None)` — Generate a POT (PO template) file. This file will contain only messages IDs. L115
- `get_is_gitignored_function_for_app(app: str | None)` — Used to check if a directory is gitignored or not. L207
- `new_po(locale, target_app: str | None=None)` L228
- `compile_translations(target_app: str | None=None, locale: str | None=None, force=False)` L247
- `update_po(target_app: str | None=None, locale: str | None=None)` — Add keys to available PO files, from POT file. This could be used to keep L281
- `migrate(app: str | None=None, locale: str | None=None)` L300
- `csv_to_po(app: str, locale: str)` L314
- `get_translations_from_mo(lang, app)` — Get translations from the MO file of exactly this locale. L346
- `escape_percent(s: str)` L380
- `update_csv_from_po(app: str, locale: str | None=None)` — Writes new strings from PO files to CSV L384
