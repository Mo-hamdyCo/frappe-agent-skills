# API: core

### frappe.core.api.file
- `unzip_file(name: str)` [W] — Unzip the given file and make file records for each of the extracted files L10
- `get_attached_images(doctype: str, names: list[str] | str)` [W] — get list of image urls attached in form L17
- `get_files_in_folder(folder: str, start: int=0, page_length: int=20)` [W] L43
- `get_files_by_search_text(text: str)` [W] L66
- `get_max_file_size()` [W guest] L86
- `get_max_extract_size()` L94
- `get_max_extract_members()` L102
- `create_new_folder(file_name: str, folder: str)` [W] — create new folder under current parent folder L107
- `move_file(file_list: list[File | dict] | str, new_parent: str, old_parent: str)` [W] L118
- `zip_files(files: str)` [W] L132

### frappe.core.api.user_invitation
- `invite_by_email(emails: str, roles: list[str], redirect_to_path: str, app_name: str='frappe', **kwargs)` [W] L8
- `get_allowed_invite_params(app_name: str, kwargs: dict)` L66
- `accept_invitation(key: str)` [W guest] L80
- `cancel_invitation(name: str, app_name: str)` [W] L86
- `resend_invitation(name: str, app_name: str)` [W] L108
- `get_pending_invitations(app_name: str)` [W] L130

### frappe.core.doctype.access_log.access_log
- **class AccessLog**(Document) L12
  - `clear_old_logs(days=30)` L34
- `make_access_log(doctype: str | None=None, document: str | int | None=None, method: str | None=None, file_type: str | None=None, report_name: str | None=None, filters: str | list | dict[str, Any] | None=None, page: str | None=None, columns: str | None=None)` [W] L43

### frappe.core.doctype.activity_log.activity_log
- **class ActivityLog**(Document) L12
  - `before_insert(self)` L38
  - `validate(self)` L42
  - `set_status(self)` L47
  - `set_ip_address(self)` L54
  - `clear_old_logs(days=None)` L59
- `on_doctype_update()` — Add indexes in `tabActivity Log` L66
- `add_authentication_log(subject, user, operation='Login', status='Success')` L72

### frappe.core.doctype.activity_log.feed
- `login_feed(login_manager)` L11
- `logout_feed(user, reason)` L17

### frappe.core.doctype.amended_document_naming_settings.amended_document_naming_settings
- **class AmendedDocumentNamingSettings**(Document) L8

### frappe.core.doctype.audit_trail.audit_trail
- **class AuditTrail**(Document) L12
  - `validate(self)` L26
  - `validate_doctype_name(self)` L30
  - `validate_document(self)` L34
  - `compare_document(self)` [W] L39
  - `get_amended_documents(self)` L60
  - `get_diff_grid(self, i, diff)` L70
  - `get_rows_added_removed_grid(self, i, diff, key, changed_dict)` L82
  - `get_rows_updated_grid(self, i, diff)` L90
- `get_field_label(fieldname, doctype, child_field=None)` L107
- `filter_fields_for_gridview(row)` L121

### frappe.core.doctype.block_module.block_module
- **class BlockModule**(Document) L7

### frappe.core.doctype.comment.comment
- **class Comment**(Document) L15
  - `after_insert(self)` L59
  - `validate(self)` L69
  - `on_update(self)` L76
  - `on_trash(self)` L81
  - `notify_change(self, action)` L85
  - `remove_comment_from_cache(self)` L106
- `on_doctype_update()` L115
- `has_permission(doc, ptype='read', user=None, debug=False)` — A comment is readable as far as the document it was written on is. L125
- `get_permission_query_conditions(user: str | None=None)` — Drop comments on doctypes the user cannot read at all. L154
- `get_document_comments(reference_doctype: str, reference_name: str | int, fields: list[str], comment_types: list[str] | None=None, extra_filters: list | None=None, user: str | None=None, **kwargs)` — Read a document's comment rows, honouring the Comment `has_permission` hooks. L172
- `update_comment_in_doc(doc)` — Record `doc` in the parent's `_comments`, a JSON list of `{"name": ...}` that only L213
- `get_comments_from_parent(doc)` — get the list of comments cached in the document record in the column L233
- `update_comments_in_parent(reference_doctype, reference_name, _comments)` — Updates `_comments` property in parent Document with given dict. L257

### frappe.core.doctype.communication.communication
- **class Communication**(Document, CommunicationEmailMixin) L34
  - `onload(self)` — create email flag queue L127
  - `validate(self)` L153
  - `validate_reference(self)` L182
  - `after_insert(self)` L213
  - `set_signature_in_email_content(self)` — Set sender's User.email_signature or default outgoing's EmailAccount.signature to the emai L234
  - `before_save(self)` L273
  - `on_update(self)` L277
  - `on_trash(self)` L290
  - `sender_mailid(self)` L295
  - `to_list(self, exclude_displayname=True)` — Returns to list. L310
  - `cc_list(self, exclude_displayname=True)` — Returns cc list. L314
  - `bcc_list(self, exclude_displayname=True)` — Returns bcc list. L318
  - `get_attachments(self)` L322
  - `notify_change(self, action)` L332
  - `set_status(self)` L341
  - `mark_email_as_spam(self)` L352
  - `find(cls, name, ignore_error=False)` L362
  - `find_one_by_filters(cls, *, order_by=None, **kwargs)` L371
  - `update_db(self, **kwargs)` L375
  - `set_sender_full_name(self)` L378
  - `set_delivery_status(self, commit=False)` — Look into the status of Email Queue linked to this Communication and set the Delivery Stat L407
  - `parse_email_for_timeline_links(self)` L438
  - `set_timeline_links(self)` L457
  - `deduplicate_timeline_links(self)` L479
  - `add_link(self, link_doctype, link_name, autosave=False)` L488
  - `get_links(self)` L501
  - `remove_link(self, link_doctype, link_name, autosave=False, ignore_permissions=True)` L504
- `on_doctype_update()` — Add indexes in `tabCommunication` L513
- `has_permission(doc, ptype, user=None, debug=False)` L524
- `get_permission_query_conditions_for_communication(user)` L535
- `get_contacts(email_strings: list[str], auto_create_contact=False)` L557
- `get_emails(email_strings: list[str])` L586
- `add_contact_links_to_communication(communication, contact_name)` L596
- `parse_email(email_strings)` — Parse email to add timeline links. L608
- `get_email_without_link(email)` — returns email address without doctype links L639
- `update_parent_document_on_communication(doc)` — Update mins_to_first_communication of parent document based on who is replying. L657
- `update_first_response_time(parent, communication)` L690
- `set_avg_response_time(parent, communication)` L707

### frappe.core.doctype.communication.email
- `make(doctype: str | None=None, name: str | int | None=None, content: str | None=None, subject: str | None=None, sent_or_received: str='Sent', sender: str | None=None, sender_full_name: str | None=None, recipients: str | list[str] | None=None, communication_medium: str='Email', send_email: str | bool | int=False, print_html: str | None=None, print_format: str | None=None, attachments: str | list[str | dict[str, Any]] | None=None, send_me_a_copy: str | int | bool=False, cc: str | list[str] | None=None, bcc: str | list[str] | None=None, read_receipt: str | int | bool | None=None, print_letterhead: int | bool=True, email_template: str | None=None, communication_type: str | None=None, send_after: str | datetime | None=None, print_language: str | None=None, now: int | bool=False, in_reply_to: str | None=None, **kwargs)` [W] — Make a new communication. Checks for email permissions for specified Document. L29
- `validate_email(doc: 'Communication')` — Validate Email Addresses of Recipients and CC L212
- `set_incoming_outgoing_accounts(doc)` L232
- `add_attachments(name: str, attachments: Iterable[str | dict])` — Add attachments to the given Communication L248
- `mark_email_as_seen(name: str | None=None)` [W guest] L286
- `update_communication_as_read(name)` L300

### frappe.core.doctype.communication.mixins
- **class CommunicationEmailMixin**() L15
  - `is_email_communication(self)` L18
  - `get_owner(self)` — Get owner of the communication docs parent. L21
  - `get_notification_recipient(self)` — Get notification recipient of the communication docs parent. L26
  - `get_all_email_addresses(self, exclude_displayname=False)` — Get all Email addresses mentioned in the doc along with display name. L42
  - `get_email_with_displayname(self, email_address)` — Returns email address after adding displayname. L50
  - `mail_recipients(self, is_inbound_mail_communcation=False)` — Build to(recipient) list to send an email. L60
  - `get_mail_recipients_with_displayname(self, is_inbound_mail_communcation=False)` — Build to(recipient) list to send an email including displayname in email. L73
  - `mail_cc(self, is_inbound_mail_communcation=False, include_sender=False)` — Build cc list to send an email. L78
  - `get_mail_cc_with_displayname(self, is_inbound_mail_communcation=False, include_sender=False)` L120
  - `mail_bcc(self, is_inbound_mail_communcation=False)` — * Thread_notify check L126
  - `get_mail_bcc_with_displayname(self, is_inbound_mail_communcation=False)` L148
  - `mail_sender(self)` L152
  - `mail_sender_fullname(self)` L158
  - `get_mail_sender_with_displayname(self)` L164
  - `get_content(self, print_format=None)` L167
  - `get_attach_link(self, print_format)` — Returns public link for the attachment via `templates/emails/print_link.html`. L172
  - `get_outgoing_email_account(self)` L184
  - `get_incoming_email_account(self)` L199
  - `mail_attachments(self, print_format=None, print_html=None, print_language=None)` L206
  - `get_unsubscribe_message(self)` L223
  - `exclude_emails_list(self, is_inbound_mail_communcation=False, include_sender=False)` — List of mail id's excluded while sending mail. L229
  - `get_assignees(self)` — Get owners of the reference document. L243
  - `filter_thread_notification_disbled_users(emails)` — Filter users based on notifications for email threads setting is disabled. L257
  - `filter_disabled_users(emails)` L265
  - `sendmail_input_dict(self, print_html=None, print_format=None, send_me_a_copy=None, print_letterhead=None, is_inbound_mail_communcation=None, print_language=None)` L272
  - `get_inbound_notification(self)` — Return the From, content and header of the email that tells assignees about this received  L331
  - `send_email(self, print_html=None, print_format=None, send_me_a_copy=None, print_letterhead=None, is_inbound_mail_communcation=None, print_language=None, now=False)` L351

### frappe.core.doctype.communication_link.communication_link
- **class CommunicationLink**(Document) L8
- `on_doctype_update()` L28

### frappe.core.doctype.custom_docperm.custom_docperm
- **class CustomDocPerm**(Document) L8
  - `on_update(self)` L36

### frappe.core.doctype.custom_role.custom_role
- **class CustomRole**(Document) L8
  - `validate(self)` L24
- `get_custom_allowed_roles(field, name)` L29

### frappe.core.doctype.data_export.data_export
- **class DataExport**(Document) L7

### frappe.core.doctype.data_export.exporter
- `get_data_keys()` L20
- `export_data(doctype: str | list[str | dict[str, Any]] | None=None, parent_doctype: str | None=None, all_doctypes: bool | int | str=True, with_data: bool | int | str=False, select_columns: str | dict[str, list[str]] | None=None, file_type: str='CSV', template: bool | str=False, filters: str | dict[str, Any] | list | None=None, export_without_column_meta: bool | str=False)` [W] L33
- **class DataExporter**() L77
  - `prepare_args(self)` L103
  - `build_response(self)` L129
  - `add_main_header(self)` L174
  - `build_field_columns(self, dt, parentfield=None)` L208
  - `append_field_column(self, docfield, for_mandatory)` L290
  - `append_empty_field_column(self)` L316
  - `getinforow(docfield)` — make info comment for options, links etc. L326
  - `add_field_headings(self)` L346
  - `add_data(self)` L362
  - `add_data_row(self, rows, dt, parentfield, doc, rowidx)` L432
  - `build_response_as_excel(self)` L460

### frappe.core.doctype.data_import.data_import
- **class DataImport**(Document) L23
  - `validate(self)` L45
  - `validate_doctype(self)` L60
  - `validate_import_file(self)` L78
  - `validate_google_sheets_url(self)` L83
  - `set_payload_count(self)` L88
  - `get_preview_from_template(self, import_file: str | None=None, google_sheets_url: str | None=None)` [W] L95
  - `start_import(self)` L108
  - `export_errored_rows(self)` L131
  - `download_import_log(self)` L134
  - `get_importer(self)` L137
  - `on_trash(self)` L140
- `get_preview_from_template(data_import: str, import_file: str | None=None, google_sheets_url: str | None=None)` [W] L145
- `form_start_import(data_import: str)` [W] L154
- `start_import(data_import)` — This method runs in background job L160
- `download_template(doctype: str, export_fields: str | dict[str, list[str]] | None=None, export_records: str | None=None, export_filters: str | dict[str, Any] | list[list[Any]] | None=None, file_type: str='CSV')` [W] — Download template from Exporter L180
- `download_errored_template(data_import_name: str)` [W] L213
- `download_import_log(data_import_name: str)` [W] L220
- `get_import_status(data_import_name: str)` [W] L227
- `get_import_log_count(data_import: str)` [W] L254
- `get_import_logs(data_import: str)` [W] L262
- `import_file(doctype, file_path, import_type, submit_after_import=False, console=False)` — Import documents in from CSV or XLSX using data import. L275
- `import_doc(path, pre_process=None)` L296
- `export_json(doctype, path, filters=None, or_filters=None, name=None, order_by='creation asc')` L314
- `export_csv(doctype, path)` L358

### frappe.core.doctype.data_import.exporter
- **class Exporter**() L13
  - `get_all_exportable_fields(self)` L52
  - `serialize_exportable_fields(self)` L71
  - `get_exportable_fields(self, doctype, fieldnames)` L87
  - `get_data_to_export(self)` L112
  - `add_data_row(self, doctype, parentfield, doc, rows, row_idx)` L142
  - `get_data_as_docs(self)` L161
  - `add_header(self)` L218
  - `add_data(self)` L240
  - `get_csv_array(self)` L243
  - `get_csv_array_for_export(self)` L246
  - `build_response(self)` L255
  - `group_children_data_by_parent(self, children_data: dict[str, list])` L261

### frappe.core.doctype.data_import.importer
- **class Importer**() L29
  - `get_data_for_import_preview(self)` L51
  - `before_import(self)` L64
  - `import_data(self)` L75
  - `after_import(self)` L246
  - `process_doc(self, doc)` L250
  - `insert_record(self, doc)` L256
  - `update_record(self, doc)` L276
  - `get_eta(self, current, total, processing_time)` L297
  - `export_errored_rows(self)` L305
  - `export_import_log(self)` L336
  - `print_import_log(self, import_log)` L366
  - `print_grouped_warnings(self, warnings)` L387
- **class ImportFile**() L405
  - `get_data_from_template_file(self)` L429
  - `parse_data_from_template(self)` L455
  - `get_data_for_import_preview(self)` — Adds a serial number column as the first column L480
  - `get_payloads_for_import(self)` L515
  - `parse_next_row_for_import(self, data)` — Parses rows that make up a doc. A doc maybe built from a single row or multiple rows. L524
  - `get_warnings(self)` L569
  - `read_file(self, file_path: str)` L587
  - `read_content(self, content, extension)` L603
- **class Row**() L617
  - `parse_doc(self, doctype, parent_doc=None, table_df=None)` L643
  - `validate_value(self, value, col)` L701
  - `link_exists(self, value, df)` L762
  - `parse_value(self, value, col)` L765
  - `get_date(self, value, column)` L789
  - `get_values(self, indexes)` L803
  - `get(self, index)` L806
  - `as_list(self)` L809
- **class Header**(Row) L813
  - `get_column_indexes(self, doctype, tablefield=None)` L842
  - `get_columns(self, indexes)` L854
- **class Column**() L858
  - `parse(self)` L879
  - `guess_date_format_for_column(self)` — Guesses date format for a column by parsing all the values in the column, L953
  - `validate_values(self)` L996
  - `as_dict(self)` L1061
- `build_fields_dict_for_column_matching(parent_doctype)` — Build a dict with various keys to match with column headers and value as docfield L1078
- `get_df_for_column_header(doctype, header)` L1221
- `get_id_field(doctype)` L1234
- `get_autoname_field(doctype)` L1241
- `get_item_at_index(_list, i, default=None)` L1248
- `get_user_format(date_format)` L1256
- `df_as_json(df)` L1260
- `get_select_options(df)` L1271
- `create_import_log(data_import, log_index, log_details)` L1275

### frappe.core.doctype.data_import_log.data_import_log
- **class DataImportLog**(Document) L8

### frappe.core.doctype.defaultvalue.defaultvalue
- **class DefaultValue**(Document) L8
- `on_doctype_update()` — Create indexes for `tabDefaultValue` on `(parent, defkey)` L26

### frappe.core.doctype.deleted_document.deleted_document
- **class DeletedDocument**(Document) L13
  - `clear_old_logs(days=180)` L32
- `restore(name: str | int, alert: bool=True)` [W] L41
- `bulk_restore(docnames: str | list[str])` [W] L100

### frappe.core.doctype.docfield.docfield
- **class DocField**(Document) L8
  - `get_link_doctype(self)` — Returns the Link doctype for the docfield (if applicable) L124
  - `get_select_options(self)` L146

### frappe.core.doctype.docperm.docperm
- **class DocPerm**(Document) L7

### frappe.core.doctype.docshare.docshare
- **class DocShare**(Document) L12
  - `validate(self)` L33
  - `cascade_permissions_downwards(self)` L40
  - `get_doc(self)` L46
  - `validate_user(self)` L51
  - `check_share_permission(self)` L57
  - `check_is_submittable(self)` L63
  - `after_insert(self)` L71
  - `on_trash(self)` L82
- `on_doctype_update()` — Add index in `tabDocShare` for `(user, share_doctype)` L94

### frappe.core.doctype.doctype.doctype
- **class InvalidFieldNameError**(frappe.ValidationError) L48
- **class UniqueFieldnameError**(frappe.ValidationError) L52
- **class IllegalMandatoryError**(frappe.ValidationError) L56
- **class DoctypeLinkError**(frappe.ValidationError) L60
- **class WrongOptionsDoctypeLinkError**(frappe.ValidationError) L64
- **class HiddenAndMandatoryWithoutDefaultError**(frappe.ValidationError) L68
- **class NonUniqueError**(frappe.ValidationError) L72
- **class CannotIndexedError**(frappe.ValidationError) L76
- **class CannotCreateStandardDoctypeError**(frappe.ValidationError) L80
- **class DocType**(Document) L87
  - `validate(self)` — Validate DocType before saving. L184
  - `validate_field_name_conflicts(self)` — Check if field names dont conflict with controller properties and methods L231
  - `set_defaults_for_single_and_table(self)` L276
  - `set_defaults_for_autoincremented(self)` L287
  - `set_default_in_list_view(self)` — Set default in-list-view for first 4 mandatory fields L291
  - `set_default_translatable(self)` — Ensure that non-translatable never will be translatable L304
  - `check_indexing_for_dashboard_links(self)` — Enable indexing for outgoing links used in dashboard L310
  - `check_developer_mode(self)` — Throw exception if not developer mode or via patch L329
  - `setup_fields_to_fetch(self)` — Setup query to update values for newly set fetch values L347
  - `update_fields_to_fetch(self)` — Update fetch values based on queries setup L396
  - `validate_document_type(self)` L402
  - `validate_website(self)` — Ensure that website generator has field 'route' L408
  - `validate_virtual_doctype_methods(self)` L421
  - `ensure_minimum_max_attachment_limit(self)` — Ensure that max_attachments is *at least* bigger than number of attach fields. L429
  - `patch_old_naming_expressions(self)` L448
  - `change_modified_of_parent(self)` — Change the timestamp of parent DocType if the current one is a child to clear caches. L460
  - `scrub_field_names(self)` — Sluggify fieldnames if not set from Label. L470
  - `on_update(self)` — Update database schema, make controller templates if `custom` is not set and clear cache. L518
  - `sync_doctype_layouts(self)` — Sync Doctype Layout L568
  - `setup_autoincrement_and_sequence(self)` — Changes name type and makes sequence on change (if required) L578
  - `sync_global_search(self)` — If global search settings are changed, rebuild search properties for this table L589
  - `set_base_class_for_controller(self)` — If DocType.has_web_view has been changed, updates the controller class and import L605
  - `run_module_method(self, method)` L647
  - `before_rename(self, old, new, merge=False)` — Throw exception if merge. DocTypes cannot be merged. L654
  - `after_rename(self, old, new, merge=False)` — Change table name using `RENAME TABLE` if table exists. Or update L665
  - `after_delete(self)` L687
  - `rename_files_and_folders(self, old, new)` L691
  - `rename_inside_controller(self, new, old, new_path)` L708
  - `before_reload(self)` — Preserve naming series changes in Property Setter. L738
  - `preserve_naming_series_options_in_property_setter(self)` — Preserve naming_series as property setter if it does not exist L743
  - `before_export(self, docdict)` L780
  - `prepare_for_import(docdict)` L829
  - `export_doc(self)` — Export to standard folder `[module]/doctype/[name]/[name].json`. L851
  - `make_controller_template(self)` — Make boilerplate controller template. L860
  - `export_types_to_controller(self)` L880
  - `make_amendable(self)` — If is_submittable is set, add amended_from docfields. L892
  - `make_repeatable(self)` — If allow_auto_repeat is set, add auto_repeat custom field. L913
  - `validate_nestedset(self)` L932
  - `add_nestedset_fields(self)` — If is_tree is set, add parent_field, lft, rgt, is_group fields. L946
  - `validate_child_table(self)` L996
  - `add_child_table_fields(self)` L1005
  - `get_max_idx(self)` — Returns the highest `idx` L1012
  - `validate_name(self, name=None)` L1017
  - `check_pending_migration(self)` [W] — Checks if all migrations are applied on doctype. L1050
- `check_doctype_files_writable()` — DocType files are written into apps, which only a developer's site or an install does. L1068
- `validate_series(dt, autoname=None, name=None)` — Validate if `autoname` property is correctly set. L1078
- `validate_autoincrement_autoname(dt: Union[DocType, 'CustomizeForm'])` — Checks if can doctype can change to/from autoincrement autoname L1127
- `change_name_column_type(doctype_name: str, type: str)` — Changes name column type L1168
- `validate_links_table_fieldnames(meta)` — Validate fieldnames in Links table L1180
- `validate_fields_for_doctype(doctype)` L1235
- `validate_fields(meta: Meta)` — Validate doctype fields. Checks L1242
- `get_fields_not_allowed_in_list_view(meta)` L1750
- `validate_permissions_for_doctype(doctype, for_remove=False, alert=False)` — Validates if permissions are set correctly. L1759
- `clear_permissions_cache(doctype)` L1771
- `validate_permissions(doctype, for_remove=False, alert=False)` L1780
- `make_module_and_roles(doc, perm_fieldname='permissions')` — Make `Module Def` and `Role` records if already not made. Called while installing. L1902
- `check_fieldname_conflicts(docfield)` — Checks if fieldname conflicts with methods or properties L1942
- `clear_linked_doctype_cache()` L1954
- `check_email_append_to(doc)` L1958
- `get_field(doc, fieldname)` L1989
- `get_row_size_utilization(doctype: str)` [W] — Get row size utilization in percentage L1999

### frappe.core.doctype.doctype_action.doctype_action
- **class DocTypeAction**(Document) L8

### frappe.core.doctype.doctype_link.doctype_link
- **class DocTypeLink**(Document) L8

### frappe.core.doctype.doctype_state.doctype_state
- **class DocTypeState**(Document) L8

### frappe.core.doctype.doctype_to_sync.doctype_to_sync
- **class DoctypeToSync**(Document) L8

### frappe.core.doctype.document_naming_rule.document_naming_rule
- **class DocumentNamingRule**(Document) L11
  - `validate(self)` L32
  - `clear_doctype_map(self)` L35
  - `on_update(self)` L38
  - `on_trash(self)` L41
  - `validate_fields_in_conditions(self)` L44
  - `apply(self, doc)` — Apply naming rules for the given document. Will set `name` if the rule is matched. L55

### frappe.core.doctype.document_naming_rule_condition.document_naming_rule_condition
- **class DocumentNamingRuleCondition**(Document) L8

### frappe.core.doctype.document_naming_settings.document_naming_settings
- **class NamingSeriesNotSetError**(frappe.ValidationError) L13
- **class DocumentNamingSettings**(Document) L17
  - `get_transactions_and_prefixes(self)` [W] L41
  - `get_options_list(self, options: str)` L104
  - `update_series(self)` [W] — update series list L108
  - `validate_set_series(self)` L118
  - `set_series_options_in_meta(self, doctype: str, options: str)` L122
  - `update_naming_series_property_setter(self, doctype, property, value)` L145
  - `check_duplicate(self)` L150
  - `validate_series_name(self, series)` L173
  - `get_options(self, doctype: str | None=None)` [W] L177
  - `get_current(self)` [W] — get series current L186
  - `update_amendment_rule(self)` [W] L193
  - `update_series_start(self)` [W] L210
  - `create_version_log_for_change(self, series, old, new)` L228
  - `preview_series(self)` [W] — Preview what the naming series will generate. L238

### frappe.core.doctype.document_share_key.document_share_key
- **class DocumentShareKey**(Document) L10
  - `before_insert(self)` L25
- `is_expired(expires_on)` L33

### frappe.core.doctype.domain.domain
- **class Domain**(Document) L9
  - `setup_domain(self)` — Setup domain icons, permissions, custom fields etc. L24
  - `remove_domain(self)` — Unset domain settings L43
  - `remove_custom_field(self)` — Remove custom_fields when disabling domain L56
  - `setup_roles(self)` — Enable roles that are restricted to this domain L73
  - `setup_data(self, domain=None)` — Load domain info via hooks L88
  - `get_domain_data(self, module)` L92
  - `set_default_portal_role(self)` — Set default portal role based on domain L95
  - `setup_properties(self)` L102
  - `set_values(self)` — set values based on `data.set_value` L107
  - `setup_sidebar_items(self)` — Enable / disable sidebar items L116

### frappe.core.doctype.domain_settings.domain_settings
- **class DomainSettings**(Document) L8
  - `set_active_domains(self, domains)` L21
  - `on_update(self)` L32
  - `restrict_roles_and_modules(self)` — Disable all restricted roles and set `restrict_to_domain` property in Module Def L43
- `get_active_domains()` — get the domains set in the Domain Settings as active domain L76
- `get_active_modules()` — get the active modules from Module Def L91

### frappe.core.doctype.duckdb_sync.duckdb_sync
- **class DuckDBSync**(Document) L15
  - `before_save(self)` L33
  - `on_submit(self)` L49
  - `get_duckdb_conn(self)` L53
  - `sync_schema(self)` L56
  - `on_cancel(self)` L66
  - `on_trash(self)` L69
  - `clear_old_logs(days=45)` L76
- `is_data_sync_pending(docname: str)` [W] L92
- `start_data_sync(docname: str)` [W] L98
- `sync_using_pyarrow(conn, dt, duck_tb)` L110
- `sync_using_extension(conn, dt, duck_tb)` L169
- `sync_data_to_duckdb(docname: str)` L194

### frappe.core.doctype.duckdb_sync_item.duckdb_sync_item
- **class DuckDBSyncItem**(Document) L8

### frappe.core.doctype.dynamic_link.dynamic_link
- **class DynamicLink**(Document) L8
- `on_doctype_update()` L27
- `deduplicate_dynamic_links(doc)` L31

### frappe.core.doctype.error_log.error_log
- **class ErrorLog**(Document) L10
  - `onload(self)` L27
  - `clear_old_logs(days=30)` L33
- `clear_error_logs()` [W] — Flush all Error Logs L39

### frappe.core.doctype.file.exceptions
- **class MaxFileSizeReachedError**(frappe.ValidationError) L4
- **class FolderNotEmpty**(frappe.ValidationError) L8
- **class FileTypeNotAllowed**(frappe.ValidationError) L12

### frappe.core.doctype.file.file
- **class File**(Document) L49
  - `is_remote_file(self)` L87
  - `autoname(self)` — Set name for folder L92
  - `before_insert(self)` L103
  - `after_insert(self)` L143
  - `create_attachment_copy(self, attached_to_doctype: str, attached_to_name: str, attached_to_field: str | None=None, ignore_permissions: bool=False)` — Efficiently copy an attachment from one document to another by reusing `file_url`. L147
  - `before_validate(self)` L170
  - `validate(self)` L174
  - `validate_attachment_change(self)` — Apply the stored row's permission and protection before its document or content changes. L202
  - `enforce_public_file_restrictions(self)` L218
  - `normalize_file_url(self)` — Collapse `.` and `//` segments in a local file URL; reject `..`. L227
  - `get_site_url_prefix(self)` — This site's URL if file_url starts with it (it is stripped later), else an empty string. L255
  - `validate_private_file_access(self)` — Validate that the user has permission to access an existing private file. L260
  - `validate_attachment_references(self)` L290
  - `after_rename(self, *args, **kwargs)` L307
  - `on_trash(self)` L311
  - `on_rollback(self)` L320
  - `get_name_based_on_parent_folder(self)` L354
  - `get_successors(self)` L358
  - `validate_file_path(self)` L361
  - `validate_file_url(self)` L376
  - `handle_is_private_changed(self)` L387
  - `fetch_attached_to_field(self, old_file_url)` L464
  - `validate_attachment_limit(self)` L475
  - `validate_remote_file(self)` — Validates if file uploaded using URL already exist L501
  - `set_folder_name(self)` — Make parent folders if not exists based on reference doctype and name L507
  - `set_file_type(self)` L518
  - `validate_file_on_disk(self)` — Validates existence file L529
  - `validate_file_extension(self)` L539
  - `check_content(self)` L552
  - `validate_duplicate_entry(self)` L556
  - `set_file_name(self)` L586
  - `generate_content_hash(self)` L596
  - `make_thumbnail(self, set_as_thumbnail: bool=True, width: int=300, height: int=300, suffix: str='small', crop: bool=False)` L607
  - `validate_empty_folder(self)` — Throw exception if folder is not empty L648
  - `validate_protected_file(self)` — Throw an exception if this file is attached to a doctype that protects files. L653
  - `unzip(self)` — Unzip current file and replace it by its children L707
  - `exists_on_disk(self)` L782
  - `get_content(self)` L785
  - `get_full_path(self)` — Returns file path from given file name L814
  - `write_file(self)` — write file to disk with a random name (to compare) L849
  - `save_file(self, content: bytes | str | None=None, decode=False, ignore_existing_file_check=False, overwrite=False)` L867
  - `save_file_on_filesystem(self)` L947
  - `check_max_file_size(self)` L958
  - `delete_file_data_content(self, only_thumbnail=False)` L972
  - `delete_file_from_filesystem(self, only_thumbnail=False)` — Delete file, thumbnail from File document L979
  - `is_downloadable(self)` L987
  - `get_extension(self)` — returns split filename and extension L990
  - `create_attachment_record(self)` L994
  - `add_comment_in_reference_doc(self, comment_type, text)` L1004
  - `set_is_private(self)` L1012
  - `validate_file_url_matches_record(self)` — Ensure file_url actually resolves back to an existing File record with this name. L1016
  - `optimize_file(self)` [W] L1026
  - `unique_url(self)` — Unique URL contains file ID in URL to speed up permisison checks. L1057
  - `zip_files(files)` L1067
- `on_doctype_update()` L1089
- `has_permission(doc, ptype=None, user=None, debug=False)` L1094
- `get_permission_query_conditions(user: str | None=None)` L1136

### frappe.core.doctype.file.utils
- `make_home_folder()` L27
- `setup_folder_path(filename: str, new_parent: str)` L43
- `get_extension(filename, extn: str | None=None, content: bytes | None=None, response: Optional['Response']=None)` L54
- `get_local_image(file_url: str)` L86
- `get_web_image(file_url: str)` L118
- `delete_file(path: str)` — Delete file from `public folder` L153
- `remove_file_by_url(file_url: str, doctype: str | None=None, name: str | None=None)` L173
- `get_content_hash(content: bytes | str)` L187
- `generate_file_name(name: str, suffix: str | None=None, is_private: bool=False)` — Generate conflict-free file name. Suffix will be ignored if name available. If the L193
- `get_file_name(fname: str, optional_suffix: str | None=None)` L211
- `extract_images_from_doc(doc: 'Document', fieldname: str)` L220
- `extract_images_from_html(doc: 'Document', content: str, is_private: bool=False)` L227
- `get_corrupted_image_msg()` L289
- `get_random_filename(content_type: str | None=None)` L293
- `update_existing_file_docs(doc: 'File')` L301
- `attach_files_to_document(doc: 'Document', event)` — Runs on on_update hook of all documents. L313
- `relink_files(doc, fieldname, temp_doc_name)` — Relink files attached to incorrect document name to the new document name L381
- `relink_mismatched_files(doc: 'Document')` L415
- `decode_file_content(content: bytes)` L449
- `find_file_by_url(path: str, name: str | None=None)` L457
- `get_safe_file_name(file_name: str)` L473
- `check_path_safety(base_path: str, requested_path: str)` — Util to check path safety by ensuring sandboxing and logging unsuccessful attempts L477

### frappe.core.doctype.has_domain.has_domain
- **class HasDomain**(Document) L7

### frappe.core.doctype.has_role.has_role
- **class HasRole**(Document) L8
  - `before_insert(self)` L23

### frappe.core.doctype.installed_application.installed_application
- **class InstalledApplication**(Document) L8

### frappe.core.doctype.installed_applications.installed_applications
- **class InvalidAppOrder**(frappe.ValidationError) L11
- **class InstalledApplications**(Document) L15
  - `update_versions(self)` L28
  - `get_app_wise_setup_details(self)` — Get app wise setup details from the Installed Application doctype L71
  - `reload_doc_if_required(self)` L82
- `has_non_admin_user()` L91
- `has_company()` L100
- `update_installed_apps_order(new_order: list[str] | str)` [W] — Change the ordering of `installed_apps` global L108
- `get_installed_app_order()` [W] L149
- `get_setup_wizard_completed_apps()` — Get list of apps that have completed setup wizard L156
- `get_setup_wizard_not_required_apps()` — Get list of apps that do not require setup wizard L166
- `get_apps_with_incomplete_dependencies(current_app)` — Get apps with incomplete dependencies. L176
- `get_setup_wizard_pending_apps(apps=None)` — Get list of apps that have completed setup wizard L194

### frappe.core.doctype.language.language
- **class Language**(Document) L12
  - `validate(self)` L28
  - `before_rename(self, old, new, merge=False)` L31
  - `on_update(self)` L34
- `validate_with_regex(name, label)` L39
- `export_languages_json()` — Export list of all languages L50
- `sync_languages()` — Sync frappe/geo/languages.json with Language L61
- `update_language_names()` — Update frappe/geo/languages.json names (for use via patch) L78

### frappe.core.doctype.log_setting_user.log_setting_user
- **class LogSettingUser**(Document) L8

### frappe.core.doctype.log_settings.log_settings
- **class LogType**(Protocol) L14
  - `clear_old_logs(days: int)` L18
- **class LogSettings**(Document) L30
  - `validate(self)` L43
  - `remove_unsupported_doctypes(self)` L48
  - `add_default_logtypes(self)` L66
  - `clear_logs(self)` — Log settings can clear any log type that's registered to it and provides a method to delet L82
  - `register_doctype(self, doctype: str, days=30)` L99
- `run_log_clean_up()` L111
- `has_unseen_error_log()` [W] L120
- `get_log_doctypes(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: list)` [W] L132
- `clear_log_table(doctype, days=90)` — If any logtype table grows too large then clearing it with DELETE query L159

### frappe.core.doctype.logs_to_clear.logs_to_clear
- **class LogsToClear**(Document) L8

### frappe.core.doctype.module_def.module_def
- **class ModuleDef**(Document) L13
  - `on_update(self)` — If in `developer_mode`, create folder for module and L29
  - `create_modules_folder(self)` — Creates a folder `[app]/[module]` and adds `__init__.py` L37
  - `add_to_modules_txt(self)` — Adds to `[app]/modules.txt` L45
  - `on_trash(self)` — Delete module name from modules.txt L62
  - `delete_module_from_file(self)` L71
- `get_installed_apps()` [W] L88

### frappe.core.doctype.module_profile.module_profile
- **class ModuleProfile**(Document) L10
  - `onload(self)` L24
  - `on_update(self)` L29
  - `update_all_users(self)` — Changes in module_profile reflected across all its user L37

### frappe.core.doctype.navbar_item.navbar_item
- **class NavbarItem**(Document) L8

### frappe.core.doctype.navbar_settings.navbar_settings
- **class NavbarSettings**(Document) L9
  - `validate(self)` L25
  - `validate_standard_navbar_items(self)` L28
- `get_app_logo()` L46
- `get_navbar_settings()` L60

### frappe.core.doctype.package.package
- **class Package**(Document) L17
  - `validate(self)` L34
- `get_license_text(license_type: str)` [W] L44

### frappe.core.doctype.package_import.package_import
- **class PackageImport**(Document) L18
  - `validate(self)` L33
  - `import_package(self)` L37

### frappe.core.doctype.package_release.package_release
- **class PackageRelease**(Document) L14
  - `set_version(self)` L32
  - `autoname(self)` L62
  - `validate(self)` L68
  - `export_files(self, package)` — Export all the documents in this package to site/packages folder L77
  - `export_modules(self)` L84
  - `export_package_files(self, package)` L94
  - `make_tarfile(self, package)` L111

### frappe.core.doctype.page.page
- **class Page**(Document) L16
  - `autoname(self)` — Creates a url friendly name for this page. L36
  - `validate(self)` L57
  - `on_update(self)` — Writes the .json for this page and if write_content is checked, L68
  - `as_dict(self, no_nulls=False)` L98
  - `on_trash(self)` L104
  - `is_permitted(self)` — Returns true if Has Role is not set or the user is allowed. L107
  - `load_assets(self)` L124
- `delete_custom_role(field, docname)` L181

### frappe.core.doctype.patch_log.patch_log
- **class PatchLog**(Document) L10
- `before_migrate()` L26

### frappe.core.doctype.permission_inspector.permission_inspector
- **class PermissionInspector**(Document) L9
  - `debug(self)` [W] L41
  - `load_from_db(self)` L53
  - `db_insert(self, *args, **kwargs)` L56
  - `db_update(self)` L58
  - `get_list(args)` L61
  - `get_count(args)` L64
  - `get_stats(args)` L67
  - `delete(self)` L69

### frappe.core.doctype.prepared_report.prepared_report
- **class PreparedReport**(Document) L26
  - `queued_by(self)` L47
  - `queued_at(self)` L51
  - `clear_old_logs(days=30)` L55
  - `before_insert(self)` L64
  - `on_trash(self)` — Remove pending job from queue, if already running then kill the job. L67
  - `after_insert(self)` L76
  - `get_prepared_data(self, with_file_name=False)` L86
- `generate_report(prepared_report)` L104
- `update_job_id(prepared_report)` L155
- `make_prepared_report(report_name: str, filters: dict[str, Any] | str | list | None=None)` [W] — run reports in background L171
- `process_filters_for_prepared_report(filters: dict[str, Any] | str)` L187
- `get_reports_in_queued_state(report_name: str, filters: dict[str, Any] | str | list)` [W] L199
- `get_completed_prepared_report(filters, user, report_name)` L211
- `expire_stalled_report()` L223
- `delete_prepared_reports(reports: str | list[dict[str, Any]])` [W] L239
- `create_json_gz_file(data, dt, dn, report_name)` L247
- `download_attachment(dn: str)` [W] L271
- `get_permission_query_condition(user)` L282
- `has_permission(doc, user)` L303
- `enqueue_json_to_csv_conversion(prepared_report_name: str)` [W] — Call this to enqueue the conversion in background. L320
- `convert_json_to_csv(prepared_report_name)` — Background job: Fetch JSON file, convert to CSV, attach CSV to Prepared Report. L330

### frappe.core.doctype.recorder.db_optimizer
- **class DBColumn**() L24
  - `from_frappe_ouput(cls, data)` — Parse DBColumn from output of describe-database-table command in Frappe L32
- **class DBIndex**() L44
  - `from_frappe_ouput(cls, data, table)` — Parse DBIndex from output of describe-database-table command in Frappe L61
- **class ColumnStat**() L75
  - `from_frappe_ouput(cls, data)` L87
- **class DBTable**() L98
  - `update_cardinality(self, column_stats: list[ColumnStat])` — Estimate cardinality using mysql.column_stat L110
  - `from_frappe_ouput(cls, data)` — Parse DBTable from output of describe-database-table command in Frappe L120
  - `has_column(self, column: str)` L130
- **class DBOptimizer**() L138
  - `tables_examined(self)` L148
  - `update_table_data(self, table: DBTable)` L151
  - `potential_indexes(self)` — Get all columns that can potentially be indexed to speed up this query. L208
  - `suggest_index(self)` — Suggest best possible column to index given query and table stats. L242
  - `index_score(self, index: DBIndex)` — Score an index from 0 to 1 based on usefulness. L270

### frappe.core.doctype.recorder.recorder
- **class Recorder**(Document) L18
  - `load_from_db(self)` L46
  - `get_list(args)` L54
  - `get_count(args)` L80
  - `get_filtered_requests(args)` L84
  - `get_stats(args)` L90
  - `delete(self)` L94
  - `db_insert(self, *args, **kwargs)` L97
  - `db_update(self)` L100
- `serialize_request(request)` L104
- `add_indexes(indexes: str)` [W] L126
- `optimize(recorder_id: str)` [W] L146
- `get_doctype_name(table_name: str)` L296

### frappe.core.doctype.recorder_query.recorder_query
- **class RecorderQuery**(Document) L8
  - `db_insert(self, *args, **kwargs)` L31
  - `load_from_db(self)` L34
  - `db_update(self)` L37
  - `get_list(args)` L41
  - `get_count(args)` L45
  - `get_stats(args)` L49
  - `delete(self)` L52

### frappe.core.doctype.recorder_suggested_index.recorder_suggested_index
- **class RecorderSuggestedIndex**(Document) L8
  - `db_insert(self, *args, **kwargs)` L24
  - `load_from_db(self)` L27
  - `db_update(self)` L30
  - `delete(self)` L33
  - `get_list(filters=None, page_length=20, **kwargs)` L37
  - `get_count(filters=None, **kwargs)` L41
  - `get_stats(**kwargs)` L45

### frappe.core.doctype.report.boilerplate.controller
- `execute(filters=None)` L7
- `execute_snapshot_report(filters: dict | None=None)` — Return columns and data for the report. L12

### frappe.core.doctype.report.report
- **class Report**(Document) L21
  - `validate(self)` — only administrator can save standard report L59
  - `before_insert(self)` L90
  - `on_update(self)` L93
  - `before_export(self, doc)` L96
  - `on_trash(self)` L100
  - `get_columns(self)` L109
  - `set_doctype_roles(self)` [W] L113
  - `is_permitted(self)` — Returns true if Has Role is not set or the user is allowed. L120
  - `update_report_json(self)` L137
  - `export_doc(self)` L141
  - `create_report_py(self)` L150
  - `execute_query_report(self, filters)` L155
  - `execute_script_report(self, filters)` L166
  - `execute_module(self, filters)` L199
  - `execute_script(self, filters)` L205
  - `execute_snapshot_report(self, filters)` L214
  - `get_data(self, filters=None, limit=None, user=None, as_dict=False, ignore_prepared_report=False, are_default_filters=True)` L223
  - `run_query_report(self, filters=None, user=None, ignore_prepared_report=False, are_default_filters=True)` L244
  - `run_standard_report(self, filters, limit, user)` L279
  - `get_standard_report_columns(self, params)` L315
  - `get_standard_report_filters(self, params, filters)` L331
  - `get_standard_report_order_by(self, params)` L343
  - `build_standard_report_columns(self, columns, group_by_args)` L369
  - `build_data_dict(self, result, columns)` L393
  - `validate_standard_report(self)` L407
  - `toggle_disable(self, disable: bool)` [W] L420
- `is_prepared_report_enabled(report)` L427
- `get_report_module_dotted_path(module, report_name)` L431
- `get_group_by_field(args, doctype)` L443
- `get_group_by_column_label(args, meta)` L452
- `enable_prepared_report(report: str, site: str)` L462

### frappe.core.doctype.report_column.report_column
- **class ReportColumn**(Document) L8

### frappe.core.doctype.report_filter.report_filter
- **class ReportFilter**(Document) L8

### frappe.core.doctype.role.role
- **class Role**(Document) L14
  - `before_rename(self, old, new, merge=False)` L32
  - `after_insert(self)` L36
  - `validate(self)` L39
  - `disable_role(self)` L46
  - `validate_homepage(self)` L52
  - `set_desk_properties(self)` L59
  - `remove_roles(self)` L64
  - `on_update(self)` — update system user desk access if this has changed in this update L68
  - `update_user_type_on_change(self)` — When desk access changes, all the users that have this role need to be re-evaluated L75
  - `replicate_role(self, cur_role: str, new_role: str)` [W] L92
- `get_info_based_on_role(role, field='email', ignore_permissions=False)` — Get information of all users that have been assigned this role L119
- `get_user_info(users, field='email')` — Fetch details about users for the specified field L138
- `get_users(role)` L148
- `role_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: list | dict | str)` [W] L158

### frappe.core.doctype.role_permission_for_page_and_report.role_permission_for_page_and_report
- **class RolePermissionforPageandReport**(Document) L11
  - `set_report_page_data(self)` [W] L29
  - `set_custom_roles(self)` L33
  - `check_prepared_report_disabled(self)` L46
  - `get_standard_roles(self)` L50
  - `reset_roles(self)` [W] L57
  - `update_report_page_data(self)` [W] L64
  - `update_custom_roles(self)` L68
  - `update_disable_prepared_report(self)` L84
  - `get_args(self, row=None)` L93
  - `get_roles(self)` L99
  - `update_status(self)` L106

### frappe.core.doctype.role_profile.role_profile
- **class RoleProfile**(Document) L10
  - `autoname(self)` — set name as Role Profile name L24
  - `on_update(self)` L28
  - `update_all_users(self)` — Changes in role_profile reflected across all its user L36

### frappe.core.doctype.rq_job.rq_job
- `check_permissions(method)` L28
- **class RQJob**(Document) L41
  - `load_from_db(self)` L62
  - `job(self)` L75
  - `get_list(args)` L79
  - `get_matching_job_ids(args)` L93
  - `delete(self)` L109
  - `stop_job(self)` L113
  - `cancel(self)` L120
  - `get_count(args)` L130
  - `get_stats(args)` L135
  - `db_insert(self, *args, **kwargs)` L138
  - `db_update(self, *args, **kwargs)` L141
- `serialize_job(job: Job)` L145
- `for_current_site(job: Job)` L181
- `filter_current_site_jobs(job_ids: list[str])` L185
- `fetch_job_ids(queue: Queue, status: str)` L198
- `remove_failed_jobs()` [W] L218
- `get_all_queued_jobs()` L231
- `stop_job(job_id: str)` [W] L240
- `get_custom_queues()` [W] L245

### frappe.core.doctype.rq_worker.rq_worker
- **class RQWorker**(Document) L16
  - `load_from_db(self)` L39
  - `get_list(args)` L49
  - `get_count(args)` L65
  - `get_stats(args)` L70
  - `db_insert(self, *args, **kwargs)` L73
  - `db_update(self, *args, **kwargs)` L76
  - `delete(self)` L79
- `serialize_worker(worker: Worker)` L83
- `compute_utilization(worker: Worker)` L113

### frappe.core.doctype.scheduled_job_log.scheduled_job_log
- **class ScheduledJobLog**(Document) L10
  - `clear_old_logs(days=90)` L26

### frappe.core.doctype.scheduled_job_type.scheduled_job_type
- **class ScheduledJobType**(Document) L18
  - `autoname(self)` L52
  - `validate(self)` L55
  - `enqueue(self, force=False)` L71
  - `is_event_due(self, current_time=None)` — Return true if event is due based on time lapsed since last execution L89
  - `is_job_in_queue(self)` L94
  - `rq_job_id(self)` — Unique ID created to deduplicate jobs with single RQ call. L98
  - `next_execution(self)` L103
  - `get_next_execution(self)` L106
  - `execute(self)` L142
  - `log_status(self, status)` L158
  - `update_scheduler_log(self, status)` L163
  - `get_queue_name(self)` L182
  - `on_trash(self)` L185
- `execute_event(doc: str)` [W] L190
- `run_scheduled_job(job_type: str)` — This is a wrapper function that runs a hooks.scheduler_events method L197
- `sync_jobs(hooks: dict | None=None)` L207
- `insert_events(scheduler_events: dict)` L214
- `insert_cron_jobs(events: dict)` L226
- `insert_event_jobs(events: list, event_type: str)` L235
- `insert_single_event(frequency: str, event: str, cron_format: str | None='')` L244
- `clear_events(all_events: list)` L282

### frappe.core.doctype.scheduler_event.scheduler_event
- **class SchedulerEvent**(Document) L8

### frappe.core.doctype.security_settings.security_settings
- **class SecuritySettings**(Document) L20
  - `security_txt(self)` L42
  - `public_policy_section(self)` L56
  - `public_contacts_section(self)` L61
  - `public_languages_section(self)` L69
  - `public_expires_section(self)` L75
  - `with_protocol(self, url: str, type_: str)` — Prefix the URL with the appropriate protocol based on the contact type. L83
  - `validate(self)` L94
  - `validate_public_policy(self)` L99
  - `validate_public_contacts(self)` L104
  - `validate_expires(self)` L116

### frappe.core.doctype.security_settings.security_settings_alert
- `check_security_txt_expiry()` L9
- `send_expiry_alert(site: str, expires, days_until_expiry: int)` L23
- `get_email_subject(site: str, days_until_expiry: int)` L40

### frappe.core.doctype.security_settings_contact.security_settings_contact
- **class SecuritySettingsContact**(Document) L8

### frappe.core.doctype.security_settings_language.security_settings_language
- **class SecuritySettingsLanguage**(Document) L8

### frappe.core.doctype.server_script.server_script
- **class ServerScript**(Document) L20
  - `validate(self)` L74
  - `on_update(self)` L80
  - `clear_cache(self)` L83
  - `on_trash(self)` L87
  - `get_code_fields(self)` L93
  - `scheduled_jobs(self)` L97
  - `sync_scheduled_jobs(self)` — Sync Scheduled Job Type statuses if Server Script's disabled status is changed L104
  - `sync_scheduler_events(self)` — Create or update Scheduled Job Type documents for Scheduler Event Server Scripts L115
  - `clear_scheduled_events(self)` — Deletes existing scheduled jobs by Server Script if self.event_frequency or self.cron_form L123
  - `check_if_compilable_in_restricted_context(self)` — Check compilation errors and send them back as warnings. L132
  - `execute_method(self)` — Specific to API endpoint Server Scripts L141
  - `execute_doc(self, doc: Document)` — Specific to Document Event triggered Server Scripts L163
  - `execute_scheduled_method(self)` — Specific to Scheduled Jobs via Server Scripts L176
  - `get_permission_query_conditions(self, user: str)` — Specific to Permission Query Server Scripts L187
  - `get_autocompletion_items(self)` [W] — Generates a list of a autocompletion strings from the context dict L202
- `setup_scheduler_events(script_name: str, frequency: str, cron_format: str | None=None)` — Creates or Updates Scheduled Job Type documents based on the specified script name and fre L222
- `execute_api_server_script(script=None, *args, **kwargs)` L260
- `enabled()` [W] L279

### frappe.core.doctype.server_script.server_script_utils
- `run_server_script_for_doc_event(doc, event)` L27
- `get_server_script_map()` L45

### frappe.core.doctype.session_default.session_default
- **class SessionDefault**(Document) L8

### frappe.core.doctype.session_default_settings.session_default_settings
- **class SessionDefaultSettings**(Document) L12
- `get_session_default_values()` [W] L28
- `set_session_default_values(default_values: str | dict[str, Any])` [W] L46
- `clear_session_defaults()` L57

### frappe.core.doctype.sms_parameter.sms_parameter
- **class SMSParameter**(Document) L7

### frappe.core.doctype.sms_settings.sms_settings
- **class SMSSettings**(Document) L10
- `validate_receiver_nos(receiver_list)` L31
- `get_contact_number(contact_name: str, ref_doctype: str, ref_name: str)` [W] — Return mobile number of the given contact. L50
- `check_sms_permission()` L65
- `send_sms(receiver_list: str | list[str], msg: str, sender_name: str='', success_msg: bool=True)` [W] L76
- `send_via_gateway(arg)` L103
- `get_headers(sms_settings=None)` L129
- `send_request(gateway_url, params, headers=None, use_post=False, use_json=False)` L141
- `create_sms_log(args, sent_to)` L171

### frappe.core.doctype.submission_queue.submission_queue
- **class SubmissionQueue**(Document) L17
  - `created_at(self)` L37
  - `enqueued_by(self)` L41
  - `queued_doc(self)` L45
  - `clear_old_logs(days=30)` L49
  - `insert(self, to_be_queued_doc: Document, action: str)` L56
  - `lock(self)` L62
  - `unlock(self)` L65
  - `update_job_id(self, job_id)` L68
  - `after_insert(self)` L77
  - `background_submission(self, to_be_queued_doc: Document, action_for_queuing: str)` L86
  - `notify(self, submission_status: str, action: str)` L112
  - `unlock_doc(self)` [W] L154
- `queue_submission(doc: Document, action: str, alert: bool=True)` L166
- `get_latest_submissions(doctype: str, docname: str | int)` [W] L195
- `format_tb(traceback: str | None=None)` L218

### frappe.core.doctype.success_action.success_action
- **class SuccessAction**(Document) L7

### frappe.core.doctype.system_settings.system_settings
- **class SystemSettings**(Document) L12
  - `validate(self)` L114
  - `validate_otp_sms_template(self)` L165
  - `validate_user_pass_login(self)` L176
  - `validate_backup_limit(self)` L190
  - `validate_file_extensions(self)` L195
  - `on_update(self)` L203
  - `set_defaults(self)` L212
  - `validate_snapshot_reports(self)` L222
- `update_last_reset_password_date()` L232
- `load()` [W] L244
- `sync_system_settings()` L260
- `disable_duckdb_cron_job()` L265
- `enable_duckdb_cron_job(frequency: str='Weekly')` L272
- `snapshot_report_scheduler(enable: bool=False, frequency: str='Weekly')` L296

### frappe.core.doctype.transaction_log.transaction_log
- **class TransactionLog**(Document) L12
  - `before_insert(self)` L33
  - `hash_line(self)` L51
  - `hash_chain(self)` L60
- `get_current_index()` L68

### frappe.core.doctype.translation.translation
- **class Translation**(Document) L10
  - `validate(self)` L28
  - `on_update(self)` L31
  - `on_trash(self)` L36
- `clear_user_translation_cache(lang)` L40

### frappe.core.doctype.user.user
- **class User**(Document) L59
  - `autoname(self)` — set name as Email Address L151
  - `onload(self)` L159
  - `before_insert(self)` L164
  - `after_insert(self)` L168
  - `validate(self)` L173
  - `populate_role_profile_roles(self)` L209
  - `validate_roles(self)` L216
  - `validate_allowed_modules(self)` L219
  - `validate_user_image(self)` L226
  - `on_update(self)` L230
  - `has_website_permission(self, ptype, user, verbose=False)` — Returns true if current user is the session user L259
  - `clean_name(self)` L263
  - `set_full_name(self)` L268
  - `check_enable_disable(self)` L271
  - `set_new_password(self, new_password=None)` — Set New Password for user L283
  - `set_system_user(self)` — For the standard users like admin and guest, the user type is fixed. L301
  - `set_roles_and_modules_based_on_user_type(self)` L314
  - `has_desk_access(self)` — Return true if any of the set roles has desk access L329
  - `share_with_self(self)` L340
  - `send_password_notification(self, new_password)` L348
  - `validate_reset_password(self)` L381
  - `get_fullname(self)` — get first_name space last_name L402
  - `password_reset_mail(self, link)` L406
  - `send_welcome_mail_to_user(self)` L417
  - `send_login_mail(self, subject, template, add_args, now=None, custom_template=None)` — send mail with login details L444
  - `on_trash(self)` L485
  - `before_rename(self, old_name, new_name, merge=False)` L566
  - `validate_rename(self, old_name, new_name)` L574
  - `validate_no_pending_owner_sweep(self, *names)` L582
  - `validate_email_type(self, email)` L599
  - `after_rename(self, old_name, new_name, merge=False)` L604
  - `append_roles(self, *roles)` — Add roles to user L625
  - `add_roles(self, *roles)` — Add roles to user and save L633
  - `remove_roles(self, *roles)` L638
  - `remove_all_roles_for_guest(self)` L646
  - `remove_disabled_roles(self)` L650
  - `ensure_unique_roles(self)` L656
  - `validate_username(self)` L664
  - `free_username(self, base)` L682
  - `db_insert(self, ignore_if_duplicate=False)` L692
  - `password_strength_test(self)` — test password strength L712
  - `suggest_username(self)` L725
  - `username_exists(self, username=None)` L744
  - `get_blocked_modules(self)` — Returns list of modules blocked for that user L747
  - `validate_user_email_inbox(self)` — check if same email account added in User Emails twice L751
  - `get_social_login_userid(self, provider: str)` L758
  - `set_social_login_userid(self, provider, userid, username=None)` L766
  - `set_frappe_social_login_userid(self)` — The `frappe` provider userid is this site's OIDC `sub` claim, so it must stay L774
  - `get_restricted_ip_list(self)` L800
  - `find_by_credentials(cls, user_name: str, password: str, validate_password: bool=True)` — Find the user by credentials. L804
  - `set_time_zone(self)` L840
  - `check_roles_added(self)` L844
- `get_timezones()` [W] L861
- `get_all_roles()` [W] — return all roles L873
- `get_roles(arg: None=None)` [W] — get roles for a user L891
- `get_current_user_roles()` [W] — Return the logged-in user's roles. L900
- `get_perm_info(role: str)` [W] — get permission info L910
- `update_password(new_password: str, logout_all_sessions: int=0, key: str | None=None, old_password: str | None=None)` [W guest] — Update password for the current user. L918
- `test_password_strength(new_password: str, key: str | None=None, old_password: str | None=None, user_data: tuple | None=None)` [W guest] L973
- `has_email_account(email: str)` [W] L1009
- `get_email_awaiting(user: str)` [W guest] L1014
- `ask_pass_update()` L1025
- `rewrite_owner_fields(old_name: str, new_name: str, commit: bool=False)` — Point `owner` and `modified_by` at a renamed user's new name in every table. L1064
- `reset_user_data(user)` L1087
- `verify_password(password: str)` [W] L1098
- `sign_up(email: str, full_name: str, redirect_to: str)` [W guest] L1103
- `reset_password(user: str)` [W guest] L1157
- `user_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L1187
- `get_total_users()` — Returns total no. of system users L1219
- `get_system_users(exclude_users: Iterable[str] | str | None=None, limit: int | None=None)` L1233
- `get_active_users()` — Returns No. of system users who logged in, in the last 3 days L1252
- `get_website_users()` — Returns total no. of website users L1263
- `get_active_website_users()` — Returns No. of website users who logged in, in the last 3 days L1268
- `get_permission_query_conditions(user)` L1277
- `has_permission(doc, user)` L1286
- `notify_admin_access_to_system_manager(login_manager=None)` L1292
- `handle_password_test_fail(feedback: dict)` L1315
- `throttle_user_creation()` L1346
- `get_role_profile(role_profile: str)` [W] L1355
- `get_module_profile(module_profile: str)` [W] L1360
- `create_contact(user, ignore_links=False, ignore_mandatory=False)` L1366
- `get_restricted_ip_list(user)` L1433
- `generate_keys(user: str)` [W] — generate api key and api secret L1441
- `switch_theme(theme: str)` [W] L1461
- `get_enabled_users()` L1466
- `impersonate(user: str, reason: str)` [W] L1475

### frappe.core.doctype.user_document_type.user_document_type
- **class UserDocumentType**(Document) L8

### frappe.core.doctype.user_email.user_email
- **class UserEmail**(Document) L7

### frappe.core.doctype.user_group.user_group
- **class UserGroup**(Document) L10
  - `after_insert(self)` L23
  - `on_trash(self)` L26

### frappe.core.doctype.user_group_member.user_group_member
- **class UserGroupMember**(Document) L8

### frappe.core.doctype.user_invitation.user_invitation
- **class UserInvitation**(Document) L11
  - `before_insert(self)` L33
  - `after_insert(self)` L38
  - `accept(self, ignore_permissions: bool=False)` L41
  - `cancel_invite(self)` [W] L49
  - `expire(self)` [W] L65
  - `send_invitation_mail(self)` L102
  - `get_redirect_to_path(self)` L187
  - `validate_app_name(app_name: str)` L192
  - `validate_role(app_name: str)` L197
- `mark_expired_invitations()` L206
- `get_allowed_apps(user: Document | None)` L219
- `get_permission_query_conditions(user: Document | None)` L232
- `has_permission(doc: UserInvitation, user: Document | None=None, permission_type: str | None=None)` L244
- `get_user_roles(user: Document | None)` L250
- `get_user(user: Document | None)` L254

### frappe.core.doctype.user_permission.user_permission
- **class UserPermission**(Document) L15
  - `validate(self)` L33
  - `on_update(self)` L37
  - `on_trash(self)` L41
  - `validate_user_permission(self)` — checks for duplicate user permission records L45
  - `validate_default_permission(self)` — validate user permission overlap for default value of a particular doctype L63
- `send_user_permissions(bootinfo)` L81
- `get_user_permissions(user: str | None=None)` [W] — Get all users permissions for the user as a dict of doctype L86
- `user_permission_exists(user, allow, for_value, applicable_for=None)` — Checks if similar user permission already exists L151
- `get_applicable_for_doctype_list(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L164
- `get_permitted_documents(doctype)` — Returns permitted documents from the given doctype for the session user L186
- `check_applicable_doc_perm(user: str, doctype: str, docname: str | int)` [W] L197
- `clear_user_permissions(user: str, for_doctype: str)` [W] L229
- `add_user_permissions(data: str | dict[str, Any])` [W] — Add and update the user permissions L247
- `insert_user_perm(user, doctype, docname, is_default=0, hide_descendants=0, apply_to_all=None, applicable=None)` L297
- `remove_applicable(perm_applied_docs, user, doctype, docname)` L314
- `remove_apply_to_all(user, doctype, docname)` L327
- `update_applicable(already_applied, to_apply, user, doctype, docname)` L339

### frappe.core.doctype.user_role.user_role
- **class UserRole**(Document) L8

### frappe.core.doctype.user_select_document_type.user_select_document_type
- **class UserSelectDocumentType**(Document) L8

### frappe.core.doctype.user_social_login.user_social_login
- **class UserSocialLogin**(Document) L9
  - `validate(self)` L26
  - `disallow_frappe_userid_change(self)` — `userid` for the `frappe` provider is this site's OIDC `sub`; it is managed on the L29

### frappe.core.doctype.user_type.user_type
- **class UserType**(Document) L12
  - `validate(self)` L36
  - `clear_cache(self)` L40
  - `on_update(self)` L46
  - `on_trash(self)` L56
  - `set_modules(self)` L60
  - `update_users(self)` L75
  - `update_roles_in_user(self, user)` L82
  - `update_modules_in_user(self, user)` L86
  - `add_role_permissions_for_user_doctypes(self)` L96
  - `add_select_perm_doctypes(self)` L104
  - `prepare_select_perm_doctypes(self, doc, user_doctypes, select_doctypes)` L127
  - `add_role_permissions_for_select_doctypes(self)` L132
  - `add_role_permissions_for_file(self)` L140
  - `remove_permission_for_deleted_doctypes(self)` L144
- `add_role_permissions(doctype, role)` L158
- `get_non_standard_user_types()` L167
- `get_user_linked_doctypes(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict | list | str)` [W] L179
- `get_user_id(parent: str)` [W] L217
- `user_linked_with_permission_on_doctype(doc, user)` L238
- `apply_permissions_for_non_standard_user_type(doc, method=None)` — Create user permission for the non standard user type L265

### frappe.core.doctype.user_type.user_type_dashboard
- `get_data()` L4

### frappe.core.doctype.user_type_module.user_type_module
- **class UserTypeModule**(Document) L8

### frappe.core.doctype.version.version
- **class Version**(Document) L15
  - `update_version_info(self, old: Document | None, new: Document)` — Update changed info and return true if change contains useful data. L29
  - `set_impersonator(data)` L38
  - `set_diff(self, old: Document, new: Document)` — Set the data property with the diff of the docs if present L47
  - `for_insert(self, doc: Document)` L59
  - `get_data(self)` L75
  - `onload(self)` — Generate HTML diffs for multiline changes on document load. L78
- `get_diff(old, new, for_child=False, compare_cancelled=False)` — Get diff between 2 document objects L102
- `on_doctype_update()` L204

### frappe.core.doctype.view_log.view_log
- **class ViewLog**(Document) L8
  - `clear_old_logs(days=180)` L23

### frappe.core.notifications
- `get_notification_config()` L7
- `get_things_todo(as_list=False)` — Returns a count of incomplete todos L19
- `get_todays_events(as_list: bool=False)` — Returns a count of todays events in calendar L37

### frappe.core.page.permission_manager.permission_manager
- `get_roles_and_doctypes()` [W] L29
- `get_permissions(doctype: str | None=None, role: str | None=None)` [W] L70
- `add(parent: str, role: str, permlevel: int)` [W] L106
- `update(doctype: str, role: str, permlevel: int, ptype: str, value: str | int | None=None, if_owner: str | int=0)` [W] — Update role permission params L112
- `remove(doctype: str, role: str, permlevel: int, if_owner: str | int=0)` [W] L152
- `reset(doctype: str)` [W] L168
- `get_users_with_role(role: str)` [W] L175
- `get_standard_permissions(doctype: str)` [W] L181

### frappe.core.report.database_storage_usage_by_tables.database_storage_usage_by_tables
- `execute(filters=None)` L14
- `optimize_doctype(doctype_name: str)` [W] L45
- `optimize_doctype_job(doctype_name: str)` L56

### frappe.core.report.permitted_documents_for_user.permitted_documents_for_user
- `execute(filters=None)` L12
- `get_columns_and_fields(doctype)` L34
- `query_doctypes(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L48

### frappe.core.report.prepared_report_analytics.prepared_report_analytics
- `execute(filters: dict | None=None)` — Return columns and data for the report. L12
- `get_columns(filters)` — Return columns for the report. L25
- `get_data(filters)` — Return data for the report. L71

### frappe.core.report.transaction_log_report.transaction_log_report
- `execute(filters=None)` L11
- `get_data(filters=None)` L17
- `check_data_integrity(chaining_hash, transaction_hash, registered_previous_hash, previous_hash)` L61
- `calculate_chain(transaction_hash, previous_hash)` L73
- `get_columns(filters=None)` L79

### frappe.core.utils
- `get_parent_doc(doc)` — Return document of `reference_doctype`, `reference_doctype`. L13
- `set_timeline_doc(doc)` — Set timeline_doctype and timeline_name L23
- `find(list_of_dict, match_function)` — Returns a dict in a list of dicts on matching the conditions L44
- `find_all(list_of_dict, match_function)` — Returns all matching dicts in a list of dicts. L60
- `ljust_list(_list, length, fill_word=None)` — Similar to ljust but for list. L76
- `html2text(html, strip_links=False, wrap=True)` L93
- `html_to_plain_text(html: str, exclude: str | None=None)` — Return the given `html` as plain text, with the URLs of its links and images. L98

### frappe.core.web_form.edit_profile.edit_profile
- `get_context(context)` L1
