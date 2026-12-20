# API: setup

### erpnext.setup.default_energy_point_rules
- `get_default_energy_point_rules()` L36

### erpnext.setup.default_success_action
- `get_message(doctype)` L13
- `get_first_success_message(doctype)` L18
- `get_default_success_action()` L23

### erpnext.setup.demo
- `setup_demo_data()` L19
- `clear_demo_data()` [W] L37
- `create_demo_company()` L59
- `process_masters()` L84
- `create_demo_record(doctype)` L92
- `make_transactions(company)` L96
- `create_transaction(doctype, company, start_date)` L120
- `convert_order_to_invoices(company)` L145
- `get_random_date(start_date, start_range, end_range)` L179
- `create_transaction_deletion_record(company)` L183
- `clear_masters()` L192
- `clear_demo_record(document)` L200
- `delete_company(company)` L218
- `read_data_file_using_hooks(doctype)` L223
- `get_warehouse(company)` L232

### erpnext.setup.doctype.authorization_control.authorization_control
- **class AuthorizationControl**(TransactionBase) L12
  - `get_appr_user_role(self, det, doctype_name, total, based_on, condition, master_name, company)` L23
  - `validate_auth_rule(self, doctype_name, total, based_on, cond, company, master_name='')` L64
  - `bifurcate_based_on_type(self, doctype_name, total, av_dis, based_on, doc_obj, val, company)` L122
  - `validate_approving_authority(self, doctype_name, company, total, doc_obj='')` L163
  - `get_value_based_rule(self, doctype_name, employee, total_claimed_amount, company)` L238

### erpnext.setup.doctype.authorization_rule.authorization_rule
- **class AuthorizationRule**(Document) L11
  - `check_duplicate_entry(self)` L51
  - `validate_rule(self)` L77
  - `validate(self)` L121

### erpnext.setup.doctype.branch.branch
- **class Branch**(Document) L8

### erpnext.setup.doctype.brand.brand
- **class Brand**(Document) L11
  - `validate(self)` L28
- `get_brand_defaults(item, company)` L34

### erpnext.setup.doctype.company.company
- **class Company**(NestedSet) L31
  - `onload(self)` L126
  - `check_if_transactions_exist(self)` [W] L130
  - `validate(self)` L157
  - `validate_abbr(self)` L177
  - `create_default_tax_template(self)` [W] L190
  - `validate_default_accounts(self)` L194
  - `is_value_new_or_changed(self, fieldname)` — Validate a default only when it is set, so existing defaults do not block unrelated saves. L266
  - `validate_default_account(self, account, label, filters)` L270
  - `validate_currency(self)` L291
  - `on_update(self)` L309
  - `create_default_warehouses(self)` L358
  - `create_default_accounts(self)` L394
  - `create_default_departments(self)` L412
  - `validate_coa_input(self)` L511
  - `validate_perpetual_inventory(self)` L523
  - `validate_provisional_account_for_non_stock_items(self)` L542
  - `set_provisional_expense_visibility(self, enabled)` L556
  - `check_country_change(self)` L573
  - `set_chart_of_accounts(self)` — If parent company is set, chart of accounts will be based on that company L579
  - `validate_parent_company(self)` L585
  - `set_default_accounts(self)` L592
  - `set_mode_of_payment_account(self)` L676
  - `create_default_cost_center(self)` L689
  - `after_rename(self, olddn, newdn, merge=False)` L717
  - `abbreviate(self)` L728
  - `on_trash(self)` — Trash accounts and cost centers for this company if no gl entry exists L731
  - `check_parent_changed(self)` L809
- `get_name_with_abbr(name, company)` L818
- `install_country_fixtures(company, country)` L828
- `update_company_current_month_sales(company)` — Update Company's Total Monthly Sales. L843
- `update_company_monthly_sales(company)` — Cache past year monthly sales of every company based on sales invoices L881
- `update_transactions_annual_history(company, commit=False)` L893
- `cache_companies_monthly_sales_history()` L902
- `get_children(doctype, parent=None, company=None, is_root=False)` [W] L925
- `add_node()` [W] L941
- `get_all_transactions_annual_history(company)` L957
- `get_timeline_data(doctype, name)` — returns timeline data based on linked records in dashboard L1013
- `get_default_company_address(name, sort_key='is_primary_address', existing_address=None)` [W] L1033
- `get_billing_shipping_address(name, billing_address=None, shipping_address=None)` [W] L1064
- `create_transaction_deletion_request(company)` [W] L1072

### erpnext.setup.doctype.company.company_dashboard
- `get_data()` L4

### erpnext.setup.doctype.currency_exchange.currency_exchange
- **class CurrencyExchange**(Document) L12
  - `autoname(self)` L29
  - `validate(self)` L48

### erpnext.setup.doctype.customer_group.customer_group
- **class CustomerGroup**(NestedSet) L14
  - `validate(self)` L42
  - `validate_currency_for_receivable_and_advance_account(self)` L62
  - `before_rename(self, olddn, newdn, merge=False)` L92
  - `on_update(self)` L98
- `get_parent_customer_groups(customer_group)` L103
- `on_doctype_update()` L113

### erpnext.setup.doctype.department.department
- **class Department**(NestedSet) L12
  - `autoname(self)` L33
  - `validate(self)` L39
  - `before_rename(self, old, new, merge=False)` L57
  - `on_update(self)` L64
  - `on_trash(self)` L68
- `on_doctype_update()` L73
- `get_abbreviated_name(name, company)` L77
- `get_children(doctype, parent=None, company=None, is_root=False)` [W] L84
- `add_node()` [W] L102

### erpnext.setup.doctype.designation.designation
- **class Designation**(Document) L8

### erpnext.setup.doctype.driver.driver
- **class Driver**(Document) L12
  - `validate(self)` L38
  - `set_transporter_address(self)` — A new transporter brings its default address, unless one was set with it. L44

### erpnext.setup.doctype.driving_license_category.driving_license_category
- **class DrivingLicenseCategory**(Document) L8

### erpnext.setup.doctype.email_digest.email_digest
- **class EmailDigest**(Document) L33
  - `validate(self)` L86
  - `get_eligible_recipients(self)` L94
  - `send(self)` [W] L107
  - `send_to_recipient(self, recipient)` L124
  - `can_receive_financial_cards(self)` — Company-wide cards require access to all contributing company records. L146
  - `get_msg_html(self)` — Build email digest content L191
  - `set_title(self, context)` — Set digest title L240
  - `set_style(self, context)` — Set standard digest style L252
  - `get_notifications(self)` — Get notifications for user L264
  - `get_calendar_events(self)` — Get calendar events for given user L276
  - `get_todo_list(self, user_id=None)` — Get to-do list L294
  - `get_todo_count(self, user_id=None)` — Get count of Todo L312
  - `get_issue_list(self, user_id=None)` — Get issue list L323
  - `get_issue_count(self)` — Get count of Issue L345
  - `get_project_list(self, user_id=None)` — Get project list L353
  - `get_project_count(self)` — Get count of Project L375
  - `set_accounting_cards(self, context)` — Create accounting cards if checked. L385
  - `get_income(self)` — Get income for given period L464
  - `get_income_year_to_date(self)` — Get income to date L486
  - `get_expense_year_to_date(self)` — Get income to date L490
  - `get_year_to_date_balance(self, root_type, fieldname)` — Get income to date L494
  - `get_bank_balance(self)` L523
  - `get_credit_balance(self)` L527
  - `get_payables(self)` L531
  - `get_invoiced_amount(self)` L534
  - `get_expenses_booked(self)` L537
  - `get_period_amounts(self, accounts, fieldname)` — Get amounts for current and past periods L558
  - `get_sales_orders_to_bill(self)` — Get value not billed L569
  - `get_sales_orders_to_deliver(self)` — Get value not delivered L605
  - `get_purchase_orders_to_receive(self)` — Get value not received L641
  - `get_purchase_orders_to_bill(self)` — Get purchase not billed L677
  - `get_type_balance(self, fieldname, account_type, root_type=None)` L713
  - `get_roots(self, root_type)` L784
  - `get_root_type_accounts(self, root_type)` L798
  - `get_purchase_order(self)` L809
  - `get_sales_order(self)` L812
  - `get_pending_purchase_orders(self)` L815
  - `get_pending_sales_orders(self)` L818
  - `get_sales_invoice(self)` L821
  - `get_purchase_invoice(self)` L824
  - `get_new_quotations(self)` L827
  - `get_pending_quotations(self)` L830
  - `get_summary_of_pending(self, doc_type, fieldname, getfield)` L833
  - `get_summary_of_pending_quotations(self, fieldname)` L860
  - `get_summary_of_doc(self, doc_type, fieldname)` L902
  - `get_total_on(self, doc_type, from_date, to_date)` L929
  - `get_from_to_date(self)` L945
  - `set_dates(self)` L966
  - `get_next_sending(self)` L980
  - `onload(self)` L995
  - `fmt_money(self, value, absol=True)` L998
  - `get_purchase_orders_items_overdue_list(self)` L1004
- `send()` L1051
- `get_digest_msg(name)` [W] L1068
- `get_incomes_expenses_for_period(account, from_date, to_date)` — Get amounts for current and past periods L1074
- `get_count_for_period(account, fieldname, from_date, to_date)` L1097
- `get_digest_fiscal_year(date)` L1117
- `get_future_date_for_calendaer_event(frequency)` L1128

### erpnext.setup.doctype.email_digest.quotes
- `get_random_quote()` L4

### erpnext.setup.doctype.email_digest_recipient.email_digest_recipient
- **class EmailDigestRecipient**(Document) L9

### erpnext.setup.doctype.employee.employee
- **class EmployeeUserDisabledError**(frappe.ValidationError) L19
- **class InactiveEmployeeStatusError**(frappe.ValidationError) L23
- **class Employee**(NestedSet) L27
  - `autoname(self)` L30
  - `validate(self)` L34
  - `after_rename(self, old, new, merge)` L67
  - `set_employee_name(self)` L70
  - `validate_user_details(self)` L75
  - `validate_user_access(self, user: str | None=None)` — Only a System Manager may link, unlink or update a User holding an admin role. L84
  - `update_nsm_model(self)` L97
  - `on_update(self)` L100
  - `update_user_permissions(self)` L109
  - `update_user(self)` L124
  - `validate_date(self)` L155
  - `validate_email(self)` L164
  - `set_preferred_email(self)` L170
  - `validate_status(self)` L174
  - `validate_for_enabled_user_id(self)` L196
  - `update_user_status(self)` L200
  - `can_reenable_user(self, user)` — Allow if the session user can edit the User, or if an Employee status change disabled it l L225
  - `validate_duplicate_user_id(self)` L243
  - `validate_reports_to(self)` L260
  - `on_trash(self)` L264
  - `validate_preferred_email(self)` L268
  - `reset_employee_emails_cache(self)` L272
- `get_admin_roles()` — Roles that administer the site: System Manager, Administrator and roles that can edit user L281
- `validate_employee_role(doc, method=None, ignore_emp_check=False)` L291
- `update_user_permissions(doc, method)` L310
- `get_employee_email(employee_doc)` L319
- `get_holiday_list_for_employee(employee, raise_exception=True)` L325
- `is_holiday(employee, date=None, raise_exception=True, only_non_weekly=False, with_description=False)` — Returns True if given Employee has an holiday on the given date L343
- `deactivate_sales_person(status=None, employee=None)` [W] L372
- `create_user(employee: str, user: str | None=None, email: str | None=None)` [W] L381
- `get_all_employee_emails(company)` — Returns list of employee emails either based on user_id or company_email L422
- `get_employee_emails(employee_list)` — Returns list of employee emails either based on user_id or company_email L440
- `get_children(doctype, parent=None, company=None, is_root=False, is_tree=False)` [W] L456
- `on_doctype_update()` L479
- `has_user_permission_for_employee(user_name, employee_name)` L483
- `has_upload_permission(doc, ptype='read', user=None)` L494
- `get_contact_details(employee: str)` [W] — Returns basic contact details for the given employee. L503

### erpnext.setup.doctype.employee_education.employee_education
- **class EmployeeEducation**(Document) L8

### erpnext.setup.doctype.employee_external_work_history.employee_external_work_history
- **class EmployeeExternalWorkHistory**(Document) L8

### erpnext.setup.doctype.employee_group.employee_group
- **class EmployeeGroup**(Document) L10
  - `validate(self)` L25

### erpnext.setup.doctype.employee_group_table.employee_group_table
- **class EmployeeGroupTable**(Document) L8

### erpnext.setup.doctype.employee_internal_work_history.employee_internal_work_history
- **class EmployeeInternalWorkHistory**(Document) L8

### erpnext.setup.doctype.global_defaults.global_defaults
- **class GlobalDefaults**(Document) L24
  - `on_update(self)` — update defaults L43
  - `get_defaults(self)` [W] L59
  - `toggle_rounded_total(self)` L62
  - `toggle_in_words(self)` L114

### erpnext.setup.doctype.holiday.holiday
- **class Holiday**(Document) L8

### erpnext.setup.doctype.holiday_list.holiday_list
- **class OverlapError**(frappe.ValidationError) L14
- **class HolidayList**(Document) L18
  - `validate(self)` L42
  - `get_weekly_off_dates(self)` [W] L49
  - `get_supported_countries(self)` [W] L62
  - `get_local_holidays(self)` [W] L76
  - `sort_holidays(self)` L102
  - `get_holidays(self)` L107
  - `validate_days(self)` L110
  - `get_weekly_off_date_list(self, start_date, end_date)` L122
  - `clear_table(self)` [W] L145
  - `validate_duplicate_date(self)` L148
- `get_events(start, end, filters=None)` [W] — Returns events for Gantt / Calendar view rendering. L160
- `is_holiday(holiday_list, date=None)` — Returns true if the given date is a holiday in the given holiday list L190
- `local_country_name(country_code: str)` — Return the localized country name for the given country code. L200

### erpnext.setup.doctype.holiday_list.holiday_list_dashboard
- `get_data()` L1

### erpnext.setup.doctype.incoterm.incoterm
- **class Incoterm**(Document) L8
- `create_incoterms()` — Create Incoterm records from incoterms.csv. L25

### erpnext.setup.doctype.item_group.item_group
- **class ItemGroup**(NestedSet) L11
  - `validate(self)` L34
  - `check_item_tax(self)` — Check whether Tax Rate is not entered twice for same Tax Type L44
  - `on_update(self)` L59
  - `on_trash(self)` L64
  - `delete_child_item_groups_key(self)` L68
  - `validate_item_group_defaults(self)` L71
- `get_child_item_groups(item_group_name)` L77
- `get_item_group_defaults(item, company)` L90

### erpnext.setup.doctype.party_type.party_type
- **class PartyType**(Document) L10
  - `validate(self)` L23
- `get_party_type(doctype, txt, searchfield, start, page_len, filters)` [W] L33

### erpnext.setup.doctype.print_heading.print_heading
- **class PrintHeading**(Document) L8

### erpnext.setup.doctype.quotation_lost_reason.quotation_lost_reason
- **class QuotationLostReason**(Document) L8

### erpnext.setup.doctype.quotation_lost_reason_detail.quotation_lost_reason_detail
- **class QuotationLostReasonDetail**(Document) L9

### erpnext.setup.doctype.sales_partner.sales_partner
- **class SalesPartner**(WebsiteGenerator) L15
  - `onload(self)` — Load address and contacts in `__onload` L46
  - `autoname(self)` L50
  - `validate(self)` L53
  - `validate_route(self)` L72
  - `validate_targets(self)` L80
  - `get_context(self, context)` L87
- `get_list_context(context=None)` L111
- `get_published_partners(doctype, txt, filters, limit_start, limit_page_length=20, order_by=None)` — Website list rows: only the fields `/partners` already shows, so guests cannot read intern L115
- `get_commission_rate(sales_partner: str)` [W] L128

### erpnext.setup.doctype.sales_person.sales_person
- **class SalesPerson**(NestedSet) L22
  - `validate(self)` L48
  - `onload(self)` L60
  - `load_dashboard_info(self)` L63
  - `on_update(self)` L89
  - `validate_sales_person(self)` L93
  - `get_email_id(self)` L135
  - `validate_employee_id(self)` L143
- `get_commission_rate(sales_person: str)` [W] L154
- `on_doctype_update()` L160
- `get_timeline_data(doctype: str, name: str)` L164

### erpnext.setup.doctype.sales_person.sales_person_dashboard
- `get_data()` L4

### erpnext.setup.doctype.supplier_group.supplier_group
- **class SupplierGroup**(NestedSet) L13
  - `validate(self)` L36
  - `validate_currency_for_payable_and_advance_account(self)` L41
  - `on_update(self)` L69
  - `on_trash(self)` L73
- `get_parent_supplier_groups(supplier_group)` L78

### erpnext.setup.doctype.target_detail.target_detail
- **class TargetDetail**(Document) L11
- `validate_targets(targets)` L33

### erpnext.setup.doctype.terms_and_conditions.terms_and_conditions
- **class TermsandConditions**(Document) L18
  - `validate(self)` L35
- `get_terms_and_conditions(template_name, doc)` [W] L46
- `get_terms_environment(author)` L64
- `validate_terms_globals(terms)` — Refuse `frappe` attributes that the terms sandbox does not provide, so the template can re L110
- `get_attribute_path(node)` L119
- `has_global(jenv_globals, path)` L128
- `format_terms_value(value, df=None, doc=None, currency=None, translated=False, format=None)` — Format supplied values without resolving document references through unchecked database re L141
- `get_terms_list(author, doctype, filters=None, fields=None, order_by=None, limit_page_length=20)` — Read simple fields and records permitted to both the template editor and the caller. L146
- `editor_reads_all_records(doctype, author)` — Return True when the editor's read access to the doctype has no record-level restriction. L196
- `validate_terms_and_conditions(template_name, module=None)` L207
- `get_default_terms(company, module)` — The company's default template for the module, if it is enabled, applicable and readable. L221
- `set_terms(doc, method=None)` — Render the terms of the template, and of the company default on insert, as the form does. L236
- `clear_stale_terms(doc)` — Clear terms of the previous template when only the template changed, so the new one render L247
- `clear_inapplicable_terms(doc)` — Clear a template mapped from the other side, and the terms rendered from it. L255
- `get_terms_module(doc)` L264

### erpnext.setup.doctype.territory.territory
- **class Territory**(NestedSet) L14
  - `validate(self)` L37
  - `on_update(self)` L45
- `on_doctype_update()` L50
- `restrict_customer_territory_permissions()` — Clear output and sharing grants without Read after custom permissions are synced. L54

### erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record
- **class TransactionDeletionRecord**(Document) L23
  - `validate(self)` L69
  - `validate_doctypes_to_be_ignored(self)` L73
  - `generate_job_name_for_task(self, task=None)` L84
  - `generate_job_name_for_next_tasks(self, task=None)` L88
  - `generate_job_name_for_all_tasks(self)` L97
  - `before_submit(self)` L103
  - `reset_task_flags(self)` L121
  - `before_save(self)` L129
  - `on_submit(self)` L134
  - `on_cancel(self)` L137
  - `enqueue_task(self, task: str | None=None)` L140
  - `execute_task(self, task_to_execute: str | None=None)` L163
  - `delete_notifications(self)` L179
  - `populate_doctypes_to_be_ignored_table(self)` L186
  - `validate_running_task_for_doc(self, job_names: list | None=None)` L191
  - `validate_doc_status(self)` L205
  - `start_deletion_tasks(self)` [W] L214
  - `delete_bins(self)` — Rebuild derived stock balances after deleting their source transactions. L246
  - `rebuild_bins(self)` L258
  - `set_bin_stock_value(self, bin)` L291
  - `delete_lead_addresses(self)` — Remove lead-only addresses and contacts while preserving shared records. L312
  - `delete_lead_linked_records(self, doctype, leads)` L327
  - `reset_company_values(self)` L370
  - `initialize_doctypes_to_be_deleted_table(self)` L386
  - `delete_company_transactions(self)` L414
  - `get_doctypes_to_be_ignored_list(self)` L465
  - `get_doctypes_with_company_field(self, doctypes_to_be_ignored_list)` — Return the DocTypes owned by a Company through a field named `company`. L474
  - `get_all_child_doctypes(self)` L498
  - `get_number_of_docs_linked_with_specified_company(self, doctype, company_fieldname)` L501
  - `populate_doctypes_table(self, tables, doctype, fieldname, no_of_docs)` L504
  - `delete_child_tables(self, doctype, reference_doc_names)` L512
  - `delete_docs_linked_with_specified_company(self, doctype, reference_doc_names)` L520
  - `get_affected_batches(self, doctype, docnames)` L523
  - `recalculate_batch_quantities(self, batch_nos)` L549
  - `delete_document_references(self, doctype, docnames)` L583
  - `delete_version_log(self, doctype, docnames)` L593
  - `delete_communications(self, doctype, reference_doc_names)` L599
  - `delete_comments(self, doctype, reference_doc_names)` L612
  - `unlink_attachments(self, doctype, reference_doc_names)` L619
- `get_doctypes_to_be_ignored()` [W] L647
- `is_deletion_doc_running(company: str | None=None, err_msg: str | None=None)` [W] L700
- `check_for_running_deletion_job(doc, method=None)` L721

### erpnext.setup.doctype.transaction_deletion_record_item.transaction_deletion_record_item
- **class TransactionDeletionRecordItem**(Document) L9

### erpnext.setup.doctype.uom.uom
- `validate_uoms_are_enabled(uoms)` L10
- **class UOM**(Document) L20
  - `before_rename(self, old_name, new_name, merge=False)` L34

### erpnext.setup.doctype.uom_conversion_factor.uom_conversion_factor
- **class UOMConversionFactor**(Document) L11
  - `validate(self)` L26

### erpnext.setup.doctype.vehicle.vehicle
- **class Vehicle**(Document) L11
  - `validate(self)` L42

### erpnext.setup.doctype.vehicle.vehicle_dashboard
- `get_data()` L7

### erpnext.setup.doctype.website_item_group.website_item_group
- **class WebsiteItemGroup**(Document) L10

### erpnext.setup.install
- `after_install()` L21
- `check_frappe_version()` L45
- `set_single_defaults()` L64
- `setup_currency_exchange()` L92
- `create_print_setting_custom_fields()` L101
- `create_address_and_contact_custom_fields()` L131
- `setup_company_address_permissions()` — Only Accounts Manager and System Manager may mark an address as the company's own (permlev L163
- `create_custom_company_links()` — Add link fields to Company in Email Account and Communication. L174
- `create_default_success_action()` L207
- `create_default_energy_point_rules()` L214
- `add_company_to_session_defaults()` L226
- `add_standard_navbar_items()` L232
- `add_app_name()` L285
- `hide_workspaces()` L289
- `update_roles()` L294
- `create_default_role_profiles()` L300
- `update_pegged_currencies()` L324
- `after_app_install(app_name=None)` L386
- `after_app_uninstall(app_name=None)` L393
- `grant_address_read_to_accounts_manager()` L402

### erpnext.setup.setup_wizard.data.dashboard_charts
- `get_company_for_dashboards()` L6
- `get_default_dashboards()` L17
- `get_account(account_type, company)` L148

### erpnext.setup.setup_wizard.operations.company_setup
- `create_fiscal_year_and_company(args)` L8
- `get_fy_details(fy_start_date, fy_end_date)` L35

### erpnext.setup.setup_wizard.operations.defaults_setup
- `set_default_settings(args)` L10
- `set_no_copy_fields_in_variant_settings()` L61
- `create_price_lists(args)` L68
- `create_employee_for_self(args)` L82
- `create_territories()` — create two default territories, one for home country and one named Rest of the World L100
- `create_feed_and_todo()` — update Activity feed and create todo for creation of item, customer, vendor L119
- `get_fy_details(fy_start_date, fy_end_date)` L124

### erpnext.setup.setup_wizard.operations.install_fixtures
- `read_lines(filename: str)` — Return a list of lines from a file in the data directory. L22
- `install(country=None)` L27
- `update_selling_defaults()` L330
- `update_buying_defaults()` L340
- `update_item_variant_settings()` L350
- `add_uom_data()` L357
- `add_market_segments()` L401
- `add_sale_stages()` L412
- `install_company(args)` L428
- `install_defaults(args=None)` L454
- `set_global_defaults(kwargs)` L488
- `update_stock_settings()` L507
- `create_bank_account(args, demo=False)` L520
- `get_fy_details(fy_start_date, fy_end_date)` L563

### erpnext.setup.setup_wizard.operations.taxes_setup
- `setup_taxes_and_charges(company_name: str, country: str)` L12
- `simple_to_detailed(templates)` — Convert a simple taxes object into a more detailed data structure. L33
- `from_detailed_data(company_name, data)` — Create Taxes and Charges Templates from detailed data. L88
- `update_regional_tax_settings(country, company)` L121
- `make_taxes_and_charges_template(company_name, doctype, template)` L134
- `make_item_tax_template(company_name, template)` — Create an Item Tax Template. L177
- `get_or_create_account(company_name, account)` — Check if account already exists. If not, create it. L210
- `get_or_create_tax_group(company_name, root_type)` L246
- `make_tax_category(tax_category)` L302

### erpnext.setup.setup_wizard.setup_wizard
- `get_setup_stages(args=None)` L12
- `stage_fixtures(args)` L50
- `setup_company(args)` L54
- `setup_defaults(args)` L58
- `fin(args)` L62
- `setup_demo(args)` L67
- `login_as_first_user(args)` L72
- `setup_complete(args=None)` L78

### erpnext.setup.utils
- `before_tests()` L18
- `get_pegged_currencies()` L53
- `get_pegged_rate(pegged_map, from_currency, to_currency, transaction_date=None)` L70
- `get_stored_exchange_rate(from_currency, to_currency, transaction_date, args=None, checkpoint_date=None)` — Return the latest rate from Currency Exchange records, or None if there is none. L101
- `get_exchange_rate(from_currency, to_currency, transaction_date=None, args=None)` [W] L136
- `format_ces_api(data, param)` L248
- `enable_all_roles_and_domains()` — enable all roles and domain for testing L256
- `set_defaults_for_tests()` L273
- `insert_record(records)` L284
- `welcome_email()` L290
- `identity(x, *args, **kwargs)` — Used for redefining the translation function to return the string as is. L296
- `set_root_as_default_parent(doc)` — Default an empty tree parent to the root, unless the doc is the root. L308
