# API: utilities

### erpnext.utilities
- `clear_logs_with_references(doctype, filters)` L22
- `update_doctypes()` L39
- `get_site_info(site_info)` L55
- `payment_app_import_guard()` L71

### erpnext.utilities.activation
- `get_level(site_info)` L12
- `get_help_messages()` — Returns help messages to be shown on Desktop L66

### erpnext.utilities.bulk_transaction
- `transaction_processing(data, from_doctype, to_doctype)` [W] L10
- `retry(date: str | None=None)` [W] L61
- `retry_failed_transactions(failed_docs: list | None)` L86
- `succeeded_since(log: dict)` — Whether a later run already created the target for this failed log's source document. L103
- `update_log(log_name, status, retried, err=None)` L119
- `job(deserialized_data, from_doctype, to_doctype)` L126
- `task(doc_name, from_doctype, to_doctype)` L150
- `create_log(doc_name, e, from_doctype, to_doctype, status, log_date=None, restarted=0)` L210
- `show_job_status(fail_count, deserialized_data_count, to_doctype)` L224

### erpnext.utilities.doctype.portal_user.portal_user
- **class PortalUser**(Document) L8

### erpnext.utilities.doctype.rename_tool.rename_tool
- **class RenameTool**(Document) L15
- `get_doctypes()` [W] L33
- `upload(select_doctype: str | None=None, file_to_rename: str | None=None)` [W] L45
- `delete_file_to_rename(file: Document)` L68
- `get_file_to_rename(file_url: str | None)` L76

### erpnext.utilities.doctype.sms_log.sms_log
- **class SMSLog**(Document) L8

### erpnext.utilities.doctype.video.video
- **class Video**(Document) L20
  - `validate(self)` L43
  - `validate_web_url(self)` L49
  - `set_video_id(self)` L57
  - `set_youtube_statistics(self)` L61
- `is_tracking_enabled()` L78
- `get_frequency(value)` L82
- `update_youtube_data()` L91
- `get_formatted_ids(video_list)` L112
- `get_id_from_url(url)` [W] — Returns video id from url L122
- `batch_update_youtube_data()` [W] L136

### erpnext.utilities.doctype.video_settings.video_settings
- **class VideoSettings**(Document) L11
  - `validate(self)` L25
  - `validate_youtube_api_key(self)` L28

### erpnext.utilities.naming
- **class NamingSeriesNotSetError**(frappe.ValidationError) L5
- `set_by_naming_series(doctype, fieldname, naming_series, hide_name_field=True, make_mandatory=1)` — Change a doctype's naming to user naming series L9

### erpnext.utilities.product
- `get_price(item_code, price_list, customer_group, company, qty=1, party=None)` L10
- `get_item_codes_by_attributes(attribute_filters, template_item_code=None)` L118

### erpnext.utilities.query
- `get_user_permission_conditions_qb(doctype, table)` L7
- `get_child_user_permission_conditions_qb(doctype, table, user_permissions)` L22
- `get_refused_link_conditions(table, link_fields, doctype, user_permissions)` L43

### erpnext.utilities.regional
- `temporary_flag(flag_name, value)` L7

### erpnext.utilities.report.youtube_interactions.youtube_interactions
- `execute(filters=None)` L12
- `get_columns()` L24
- `get_data(filters)` L36
- `get_chart_summary_data(data)` L51

### erpnext.utilities.transaction_base
- **class UOMMustBeIntegerError**(frappe.ValidationError) L16
- **class TransactionBase**(StatusUpdater) L20
  - `on_change(self)` L21
  - `validate_posting_time(self)` L29
  - `validate_uom_is_integer(self, uom_field, qty_fields, child_dt=None)` L44
  - `validate_item_stock_uom_is_integer(self, item_field, qty_fields, child_dt, row_filter=None)` L47
  - `copy_terms_and_conditions_attachments(self)` L50
  - `validate_with_previous_doc(self, ref)` L100
  - `compare_values(self, ref_doc, fields, doc=None)` L130
  - `compare_prev_doc_values(self, prev_doc_detail_map, reference_doctype, reference_name, fields, doc=None)` L138
  - `get_prev_doc_reference_details(self, reference_names, reference_doctype, fields)` L149
  - `validate_rate_with_reference_doc(self, ref_details)` L162
  - `get_rate_mismatch_message(self, row, ref_dt, ref_dn, ref_row)` L205
  - `get_reference_rows(self, reference_names, reference_doctype)` L215
  - `get_reference_details(self, reference_names, reference_doctype)` L223
  - `get_link_filters(self, for_doctype)` L233
  - `reset_default_field_value(self, default_field: str, child_table: str, child_table_field: str)` — Reset "Set default X" fields on forms to avoid confusion. L248
  - `copy_changed_default_field(self, default_field: str, child_table: str, child_table_field: str)` — Copy a "Set default X" field changed since the last save to the saved rows, as the form do L272
  - `set_values_not_sent(self, values: dict)` L296
  - `is_value_sent(self, fieldname: str)` — On insert a value other than the default, on save a changed one. L301
  - `set_customer_details(self)` — Fetch the customer's name, groups, address and contact, as the form does. L310
  - `set_party_address_and_contact(self, party_type: str, party_field: str)` — Default the party's address and contact, then fill their details, as the form does. L321
  - `get_readable_default_address(self, party_type: str, party: str)` — The party's default address, skipped when the user may not read it. L342
  - `set_contact_details(self)` — Contact fields follow the contact person, as the form does. L348
  - `validate_currency_for_receivable_payable_and_advance_account(self)` L357
- `delete_events(ref_type, ref_name)` L421
- `get_whole_number_uoms(uoms)` L442
- `validate_uom_is_integer(doc, uom_field, qty_fields, child_dt=None)` L452
- `validate_item_stock_uom_is_integer(doc, item_field, qty_fields, child_dt, row_filter=None)` L469
- `validate_qty_is_integer(qty, uom, precision, row_idx)` L496

### erpnext.utilities.web_form.addresses.addresses
- `get_context(context)` L1
