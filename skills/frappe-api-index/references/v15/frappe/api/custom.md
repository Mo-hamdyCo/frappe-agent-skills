# API: custom

### frappe.custom.doctype.client_script.client_script
- **class ClientScript**(Document) L7
  - `on_update(self)` L23
  - `on_trash(self)` L26

### frappe.custom.doctype.custom_field.custom_field
- **class CustomField**(Document) L15
  - `autoname(self)` L122
  - `set_fieldname(self)` L126
  - `before_insert(self)` L159
  - `validate(self)` L162
  - `on_update(self)` L206
  - `on_trash(self)` L218
  - `validate_insert_after(self, meta)` L243
- `get_fields_label(doctype: str | None=None)` [W] L257
- `create_custom_field_if_values_exist(doctype, df)` L272
- `create_custom_field(doctype, df, ignore_validate=False, is_system_generated=True)` L280
- `create_custom_fields(custom_fields: dict, ignore_validate=False, update=True)` — Add / update multiple custom fields L301
- `get_existing_custom_fields(custom_fields)` L370
- `rename_fieldname(custom_field: str, fieldname: str)` [W] L384
- `delete_custom_fields(custom_fields: dict, bypass_hooks: bool=False)` — Delete custom fields from doctypes. L432

### frappe.custom.doctype.customize_form.customize_form
- **class CustomizeForm**(Document) L29
  - `on_update(self)` L95
  - `fetch_to_customize(self)` [W] L100
  - `validate_doctype(self, meta)` — Check if the doctype is allowed to be customized. L120
  - `load_properties(self, meta)` — Load the customize object (this) with the metadata properties L133
  - `create_auto_repeat_custom_field_if_required(self, meta)` — Create auto repeat custom field if it's not already present L156
  - `get_name_translation(self)` — Get translation object if exists of current doctype name in the default language L181
  - `set_name_translation(self)` — Create, update custom translation for this doctype L190
  - `clear_existing_doc(self)` L214
  - `save_customization(self)` [W] L227
  - `set_property_setters(self)` L267
  - `set_property_setter_for_field_order(self, meta)` L284
  - `set_property_setters_for_doctype(self, meta)` L310
  - `set_property_setters_for_docfield(self, meta, df, meta_df)` L319
  - `allow_property_change(self, prop, meta_df, df)` L327
  - `set_property_setters_for_actions_and_links(self, meta)` — Apply property setters or create custom records for DocType Action and DocType Link L406
  - `update_order_property_setter(self, has_custom, fieldname)` — We need to maintain the order of the link/actions if the user has shuffled them. L439
  - `clear_removed_items(self, doctype, items)` — Clear rows that do not appear in `items`. These have been removed by the user. L453
  - `update_custom_fields(self)` L462
  - `add_custom_field(self, df, i)` L475
  - `update_in_custom_field(self, df, i)` L493
  - `delete_custom_fields(self)` L525
  - `make_property_setter(self, prop, value, property_type, fieldname=None, apply_on=None, row_name=None)` L535
  - `get_existing_property_value(self, property_name, fieldname=None)` L560
  - `validate_fieldtype_change(self, df, old_value, new_value)` L574
  - `validate_fieldtype_length(self)` L598
  - `reset_to_defaults(self)` [W] L626
  - `reset_layout(self)` [W] L634
  - `trim_table(self)` [W] — Removes database fields that don't exist in the doctype. L652
  - `allow_fieldtype_change(self, old_type: str, new_type: str)` — allow type change, if both old_type and new_type are in same field group. L665
- `get_orphaned_columns(doctype: str)` [W] L677
- `reset_customization(doctype)` L683
- `is_standard_or_system_generated_field(df)` L708
- `get_link_filters_from_doc_without_customisations(doctype: str, fieldname: str)` [W] — Get the filters of a link field from a doc without customisations L713

### frappe.custom.doctype.customize_form_field.customize_form_field
- **class CustomizeFormField**(Document) L7

### frappe.custom.doctype.doctype_layout.doctype_layout
- **class DocTypeLayout**(Document) L14
  - `validate(self)` L30
  - `sync_fields(self)` [W] L35
  - `add_fields(self, added_fields: list[str], doctype_fields: list['DocField'])` L58
  - `remove_fields(self, removed_fields: list[str])` L85

### frappe.custom.doctype.doctype_layout_field.doctype_layout_field
- **class DocTypeLayoutField**(Document) L8

### frappe.custom.doctype.property_setter.property_setter
- **class PropertySetter**(Document) L11
  - `autoname(self)` L34
  - `validate(self)` L39
  - `on_trash(self)` L47
  - `validate_fieldtype_change(self)` L50
  - `on_update(self)` L54
- `make_property_setter(doctype, fieldname, property, value, property_type, for_doctype=False, validate_fields_for_doctype=True, is_system_generated=True)` L64
- `delete_property_setter(doc_type, property=None, field_name=None, row_name=None)` — delete other property setters on this, if this is new L93
- `bulk_delete_property_setters(property_setters: list[dict], bypass_hooks: bool=False)` — Delete property setters. L107

### frappe.custom.report.audit_system_hooks.audit_system_hooks
- `execute(filters=None)` L7
- `get_columns()` L11
- `get_data()` L26
- `delist(val)` L65
