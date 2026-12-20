# API: printing

### frappe.printing.doctype.letter_head.letter_head
- **class LetterHead**(Document) L10
  - `before_insert(self)` L36
  - `on_trash(self)` L40
  - `validate(self)` L47
  - `validate_disabled_and_default(self)` L51
  - `set_image(self)` L59
  - `set_image_as_html(self, field, width, height, dimension_prefix, align, html_field, success_msg, failure_msg)` L84
  - `on_update(self)` L112
  - `set_as_default(self)` L118

### frappe.printing.doctype.network_printer_settings.network_printer_settings
- **class NetworkPrinterSettings**(Document) L9
  - `get_printers_list(self, ip: str='127.0.0.1', port: int=631)` [W] L24
- `get_network_printer_settings()` [W] L54

### frappe.printing.doctype.print_format.print_format
- **class PrintFormat**(Document) L14
  - `onload(self)` L56
  - `before_save(self)` L64
  - `get_html(self, docname, letterhead=None)` L69
  - `download_pdf(self, docname, letterhead=None)` L72
  - `validate(self)` L75
  - `extract_images(self)` L107
  - `on_update(self)` L120
  - `after_rename(self, old: str, new: str, *args, **kwargs)` L128
  - `export_doc(self)` L145
  - `on_trash(self)` L150
- `make_default(name: str)` [W] — Set print format as default L156

### frappe.printing.doctype.print_format_field_template.print_format_field_template
- **class PrintFormatFieldTemplate**(Document) L9
  - `validate(self)` L26
  - `before_insert(self)` L30
  - `on_update(self)` L33
  - `validate_duplicate(self)` L37
  - `export_doc(self)` L56

### frappe.printing.doctype.print_heading.print_heading
- **class PrintHeading**(Document) L8

### frappe.printing.doctype.print_settings.print_settings
- **class PrintSettings**(Document) L10
  - `validate(self)` L68
  - `on_update(self)` L72
- `is_print_server_enabled()` [W] L77

### frappe.printing.doctype.print_style.print_style
- **class PrintStyle**(Document) L8
  - `validate(self)` L24
  - `on_update(self)` L32
  - `export_doc(self)` L35

### frappe.printing.page.print.print
- `get_print_settings_to_show(doctype: str, docname: str)` [W] L5

### frappe.printing.page.print_format_builder.print_format_builder
- `create_custom_format(doctype: str, name: str | int, based_on: str='Standard', beta: str | int | bool=False)` [W] L5

### frappe.printing.page.print_format_builder_beta.print_format_builder_beta
- `get_google_fonts()` [W] L11
