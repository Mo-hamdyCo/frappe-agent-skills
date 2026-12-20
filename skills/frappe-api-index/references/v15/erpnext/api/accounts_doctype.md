# API: accounts.doctype

### erpnext.accounts.doctype.account.account
- **class RootNotEditable**(frappe.ValidationError) L16
- **class BalanceMismatchError**(frappe.ValidationError) L20
- **class InvalidAccountMergeError**(frappe.ValidationError) L24
- **class Account**(NestedSet) L28
  - `on_update(self)` L91
  - `onload(self)` L97
  - `is_allowed_to_set_frozen_value(self)` L101
  - `autoname(self)` L107
  - `validate(self)` L112
  - `validate_parent_child_account_type(self)` L130
  - `validate_parent(self)` — Fetch Parent Details and validate parent account L144
  - `set_root_and_report_type(self)` L169
  - `validate_report_type_change(self)` L201
  - `validate_receivable_payable_account_type(self)` L233
  - `validate_stock_account_type_change(self)` L251
  - `stock_ledger_entry_exists(self)` L266
  - `validate_root_details(self)` L281
  - `validate_root_company_and_sync_account_to_children(self)` L290
  - `validate_disabled(self)` L329
  - `validate_group_or_ledger(self)` L337
  - `validate_default_accounts_in_company(self)` L351
  - `validate_frozen_accounts_modifier(self)` L373
  - `validate_balance_must_be_debit_or_credit(self)` L381
  - `validate_account_currency(self)` L400
  - `validate_account_number(self, account_number=None)` L415
  - `create_account_for_child_company(self, parent_acc_name_map, descendants, parent_acc_name)` L431
  - `convert_group_to_ledger(self)` [W] L492
  - `convert_ledger_to_group(self)` [W] L503
  - `check_gle_exists(self)` L514
  - `check_if_child_exists(self)` L517
  - `validate_mandatory(self)` L524
  - `on_trash(self)` L531
- `get_parent_account(doctype, txt, searchfield, start, page_len, filters)` [W] L541
- `get_blocking_period_closing_voucher(company: str, lft: int, rgt: int)` L558
- `has_closing_balance(closing_voucher: str, lft: int, rgt: int)` L572
- `get_account_currency(account)` — Helper function to get account currency L590
- `on_doctype_update()` L607
- `get_account_autoname(account_number, account_name, company)` L611
- `update_account_number(name: str, account_name: str, account_number: str | None=None, from_descendant: bool=False)` [W] L624
- `validate_rename_in_child_company(account: Account)` L649
- `update_child_company_account_number(name: str, account_name: str, account_number: str | None=None)` L679
- `set_account_name_and_number(account: Account, account_name: str, account_number: str | None=None)` L685
- `merge_account(old: str, new: str)` [W] L702
- `validate_accounts_can_be_merged(old_account: Account, new_account: Account)` L724
- `validate_balance_after_merge(old_account: Account, new_account: Account)` L735
- `get_balance_after_merge(old: str, new: str)` L756
- `get_merge_properties(account: Account)` L768
- `get_root_company(company)` [W] L779
- `sync_update_account_number_in_child(descendants, old_acc_name, account_name, account_number=None, old_acc_number=None)` L785
- `get_company_default_account_fields()` L827

### erpnext.accounts.doctype.account.chart_of_accounts.chart_of_accounts
- `create_charts(company, chart_template=None, existing_company=None, custom_chart=None, from_coa_importer=None)` L13
- `add_suffix_if_duplicate(account_name, account_number, accounts)` L82
- `identify_is_group(child)` L95
- `get_chart(chart_template, existing_company=None)` [W] L120
- `get_charts_for_country(country, with_standard=False)` [W] L156
- `get_account_tree_from_existing_company(existing_company)` L192
- `build_account_tree(tree, parent, all_accounts)` L218
- `validate_bank_account(coa, bank_account)` [W] L248
- `build_tree_from_json(chart_template, chart_data=None, from_coa_importer=False)` [W] — get chart template from its folder and parse the json to be rendered as tree L273

### erpnext.accounts.doctype.account.chart_of_accounts.verified.standard_chart_of_accounts
- `get()` L8

### erpnext.accounts.doctype.account.chart_of_accounts.verified.standard_chart_of_accounts_with_account_number
- `get()` L8

### erpnext.accounts.doctype.account_closing_balance.account_closing_balance
- **class AccountClosingBalance**(Document) L14
- `make_closing_entries(closing_entries, voucher_name, company, closing_date)` L41
- `get_closing_balance_row(value, voucher_name, closing_date, timestamp)` — Return the row that `Document.submit` would have written. L65
- `aggregate_with_last_account_closing_balance(entries, accounting_dimensions)` L89
- `generate_key(entry, accounting_dimensions)` L112
- `get_previous_closing_entries(company, closing_date, accounting_dimensions)` L138

### erpnext.accounts.doctype.accounting_dimension.accounting_dimension
- **class AccountingDimension**(Document) L21
  - `before_insert(self)` L41
  - `validate(self)` L44
  - `validate_doctype(self)` L49
  - `validate_document_type_change(self)` L71
  - `validate_dimension_defaults(self)` L78
  - `on_update(self)` L86
  - `on_trash(self)` L97
  - `set_fieldname_and_label(self)` L103
- `make_dimension_in_accounting_doctypes(doc, doclist=None)` L111
- `add_dimension_to_budget_doctype(df, doc)` L148
- `delete_accounting_dimension(doc)` L180
- `update_dimension_filter_options(exclude=None)` L214
- `disable_dimension(doc)` [W] L231
- `toggle_disabling(doc)` L241
- `get_doctypes_with_dimensions()` L261
- `get_accounting_dimensions(as_list=True, filters=None)` L265
- `get_checks_for_pl_and_bs_accounts()` L282
- `get_dimension_with_children(doctype, dimensions)` L295
- `get_dimensions(with_cost_center_and_project=False)` L309
- `get_dimensions_for_user(with_cost_center_and_project=False)` [W] — `get_dimensions` for client scripts, with defaults only for the companies the user can see L346
- `create_accounting_dimensions_for_doctype(doctype)` L359

### erpnext.accounts.doctype.accounting_dimension_detail.accounting_dimension_detail
- **class AccountingDimensionDetail**(Document) L9

### erpnext.accounts.doctype.accounting_dimension_filter.accounting_dimension_filter
- **class AccountingDimensionFilter**(Document) L10
  - `before_save(self)` L32
  - `validate(self)` L38
  - `validate_applicable_accounts(self)` L45
- `get_dimension_filter_map()` L71
- `get_dimension_label(meta, fieldname)` — Translated label of the dimension field, or the unscrubbed fieldname when the field no lon L106
- `build_map(map_object, dimension, account, filter_value, allow_or_restrict, is_mandatory)` L113

### erpnext.accounts.doctype.accounting_period.accounting_period
- **class OverlapError**(frappe.ValidationError) L11
- **class ClosedAccountingPeriod**(frappe.ValidationError) L15
- **class AccountingPeriod**(Document) L19
  - `validate(self)` L37
  - `validate_dates(self)` L41
  - `before_insert(self)` L52
  - `autoname(self)` L55
  - `validate_overlap(self)` L59
  - `get_doctypes_for_closing(self)` [W] L84
  - `bootstrap_doctypes_for_closing(self)` L95
- `validate_accounting_period_on_doc_save(doc, method=None)` L107

### erpnext.accounts.doctype.accounts_settings.accounts_settings
- **class AccountsSettings**(Document) L17
  - `validate(self)` L84
  - `validate_stale_days(self)` L115
  - `hide_or_show_party_and_account_balance(self)` L121
  - `enable_payment_schedule_in_print(self)` L133
  - `validate_pending_reposts(self)` L148
  - `validate_and_sync_auto_reconcile_config(self)` L152
  - `validate_auto_tax_settings(self)` L166

### erpnext.accounts.doctype.advance_payment_ledger_entry.advance_payment_ledger_entry
- **class AdvancePaymentLedgerEntry**(Document) L10
  - `on_update(self)` L30
- `on_doctype_update()` L39

### erpnext.accounts.doctype.advance_tax.advance_tax
- **class AdvanceTax**(Document) L8

### erpnext.accounts.doctype.advance_taxes_and_charges.advance_taxes_and_charges
- **class AdvanceTaxesandCharges**(Document) L9

### erpnext.accounts.doctype.allowed_dimension.allowed_dimension
- **class AllowedDimension**(Document) L9

### erpnext.accounts.doctype.allowed_to_transact_with.allowed_to_transact_with
- **class AllowedToTransactWith**(Document) L8

### erpnext.accounts.doctype.applicable_on_account.applicable_on_account
- **class ApplicableOnAccount**(Document) L9

### erpnext.accounts.doctype.bank.bank
- **class Bank**(Document) L12
  - `onload(self)` — Load address and contacts in `__onload` L32
  - `on_trash(self)` L36

### erpnext.accounts.doctype.bank.bank_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.bank_account.bank_account
- **class BankAccount**(Document) L16
  - `onload(self)` — Load address and contacts in `__onload` L44
  - `autoname(self)` L48
  - `on_trash(self)` L51
  - `validate(self)` L54
  - `validate_is_company_account(self)` L58
  - `validate_iban(self)` — Kept for backward compatibility, will be removed in v16. L69
  - `validate_account(self)` L73
  - `update_default_bank_account(self)` L84
- `make_bank_account(doctype, docname)` [W] L102
- `get_party_bank_account(party_type, party)` L110
- `get_default_company_bank_account(company, party_type, party, ignore_permissions=True)` L118
- `get_bank_account_details(bank_account)` [W] L141

### erpnext.accounts.doctype.bank_account_subtype.bank_account_subtype
- **class BankAccountSubtype**(Document) L8

### erpnext.accounts.doctype.bank_account_type.bank_account_type
- **class BankAccountType**(Document) L9

### erpnext.accounts.doctype.bank_clearance.bank_clearance
- **class BankClearance**(Document) L19
  - `get_payment_entries(self)` [W] L43
  - `get_entries_for_account(self)` L71
  - `update_clearance_date(self)` [W] L99
- `validate_clearance_date(voucher, clearance_date, account, row_idx=None, cheque_date=None)` — Validate manual clearance changes using the stored voucher and bank allocations. L154
- `has_clearance_date_changed(voucher, clearance_date, account)` L212
- `get_payment_entries_for_bank_clearance(from_date, to_date, account, bank_account, include_reconciled_entries, include_pos_transactions)` L226

### erpnext.accounts.doctype.bank_clearance_detail.bank_clearance_detail
- **class BankClearanceDetail**(Document) L8

### erpnext.accounts.doctype.bank_guarantee.bank_guarantee
- **class BankGuarantee**(Document) L10
  - `validate(self)` L45
  - `on_submit(self)` L49
- `get_voucher_details(bank_guarantee_type: str, reference_name: str)` [W] L59

### erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool
- **class BankReconciliationTool**(Document) L34
- `get_bank_transactions(bank_account: str, from_date: str | date | None=None, to_date: str | date | None=None)` [W] L59
- `get_account_balance(bank_account, till_date, company)` [W] L96
- `update_bank_transaction(bank_transaction_name: str, reference_number: str, party_type: str | None=None, party: str | None=None)` [W] L123
- `create_journal_entry_bts(bank_transaction_name: str, reference_number: str | None=None, reference_date: str | None=None, posting_date: str | date | None=None, entry_type: str | None=None, second_account: str | None=None, mode_of_payment: str | None=None, party_type: str | None=None, party: str | None=None, allow_edit: bool | None=None)` [W] L153
- `create_payment_entry_bts(bank_transaction_name: str, reference_number: str | None=None, reference_date: str | None=None, party_type: str | None=None, party: str | None=None, posting_date: str | None=None, mode_of_payment: str | None=None, project: str | None=None, cost_center: str | None=None, allow_edit: bool | None=None, company_bank_account: str | None=None)` [W] L347
- `auto_reconcile_vouchers(bank_account: str, from_date: str | date | None=None, to_date: str | date | None=None, filter_by_reference_date: bool | None=None, from_reference_date: str | date | None=None, to_reference_date: str | date | None=None)` [W] L437
- `start_auto_reconcile(bank_transactions, from_date, to_date, filter_by_reference_date, from_reference_date, to_reference_date)` — Reconcile matched vouchers the user may write. This filter is the one check outside a whit L480
- `get_auto_reconcile_message(partially_reconciled, reconciled)` — Returns alert message and indicator for auto reconciliation depending on result state. L529
- `get_reconcilable_doctypes()` L550
- `reconcile_vouchers(bank_transaction_name: str | int, vouchers: str | list)` [W] L555
- `get_linked_payments(bank_transaction_name: str, document_types: str | list[str] | None=None, from_date: str | date | None=None, to_date: str | date | None=None, filter_by_reference_date: bool | None=None, from_reference_date: str | date | None=None, to_reference_date: str | date | None=None)` [W] L591
- `validate_date_range(from_date, to_date, filter_by_reference_date=False, from_reference_date=None, to_reference_date=None)` L652
- `subtract_allocations(gl_account, vouchers)` — Look up & subtract any existing Bank Transaction allocations L669
- `get_allocated_amount(voucher_allocated_amounts, voucher, gl_account)` L684
- `check_matching(bank_account, company, transaction, document_types=None, from_date=None, to_date=None, filter_by_reference_date=None, from_reference_date=None, to_reference_date=None)` L694
- `get_queries(bank_account, company, transaction, document_types=None, from_date=None, to_date=None, filter_by_reference_date=None, from_reference_date=None, to_reference_date=None, exact_match=None, common_filters=None)` L739
- `get_matching_queries(bank_account, company, transaction, document_types=None, exact_match=None, account_from_to=None, from_date=None, to_date=None, filter_by_reference_date=None, from_reference_date=None, to_reference_date=None, common_filters=None)` L779
- `get_bt_matching_query(exact_match, transaction)` L839
- `get_pe_matching_query(exact_match, account_from_to, transaction, from_date, to_date, filter_by_reference_date, from_reference_date, to_reference_date, common_filters)` L883
- `get_je_matching_query(exact_match, transaction, from_date, to_date, filter_by_reference_date, from_reference_date, to_reference_date, common_filters)` L945
- `get_si_matching_query(exact_match, currency, common_filters)` L1012
- `get_pi_matching_query(exact_match, currency, common_filters)` L1050

### erpnext.accounts.doctype.bank_statement_import.bank_statement_import
- **class BankStatementImport**(DataImport) L22
  - `validate(self)` L51
  - `start_import(self)` L71
- `get_preview_from_template(data_import, import_file=None, google_sheets_url=None)` [W] L108
- `form_start_import(data_import)` [W] L115
- `download_errored_template(data_import_name)` [W] L122
- `download_import_log(data_import_name)` [W] L129
- `parse_data_from_template(raw_data)` L135
- `start_import(data_import, bank_account, import_file_path, google_sheets_url, bank, template_options)` — This method runs in background job L148
- `update_mapping_db(bank, template_options)` L180
- `add_bank_account(data, bank_account)` L191
- `write_files(import_file, data)` L207
- `write_xlsx(data, sheet_name, wb=None, column_widths=None, file_path=None)` L222
- `get_import_status(docname)` [W] L258
- `get_import_logs(docname: str)` [W] L287
- `upload_bank_statement(**args)` [W] L300

### erpnext.accounts.doctype.bank_transaction.auto_match_party
- **class AutoMatchParty**() L7
  - `get(self, key)` L18
  - `match(self)` L21
- **class AutoMatchbyAccountIBAN**() L38
  - `get(self, key)` L42
  - `match(self)` L45
  - `match_account_in_party(self)` — Returns (Party Type, Party) if a matching account is found in Bank Account or Employee: L51
  - `get_or_filters(self, party: str | None=None)` — Return OR filters for Bank Account and IBAN L78
- **class AutoMatchbyPartyNameDescription**() L91
  - `get(self, key)` L95
  - `match(self)` L98
  - `match_party_name_desc_in_party(self)` — Fuzzy search party name and/or description against parties in the system L105
  - `fuzzy_search_and_return_result(self, party, names, field)` L130
  - `process_fuzzy_result(self, result: list | None)` — If there are multiple valid close matches return None as result may be faulty. L142
- `get_parties_in_order(deposit: float)` L170

### erpnext.accounts.doctype.bank_transaction.bank_transaction
- **class BankTransaction**(Document) L12
  - `before_validate(self)` L50
  - `validate(self)` L54
  - `validate_currency(self)` — Bank Transaction should be on the same currency as the Bank Account. L60
  - `set_status(self)` L79
  - `validate_duplicate_references(self)` — Make sure the same voucher is not allocated twice within the same Bank Transaction L89
  - `update_allocated_amount(self)` L105
  - `delink_old_payment_entries(self)` L114
  - `before_submit(self)` L127
  - `before_update_after_submit(self)` L134
  - `on_cancel(self)` L141
  - `add_payment_entries(self, vouchers)` — Add the vouchers with zero allocation. Save() will perform the allocations and clearance L149
  - `allocate_payment_entries(self)` — Refactored from bank reconciliation tool. L164
  - `remove_payment_entries(self)` [W] L234
  - `remove_payment_entry(self, payment_entry)` — Clear payment entry and clearance L240
  - `delink_payment_entry(self, payment_entry)` L245
  - `clear_linked_payment_entry(self, payment_entry, clearance_date=None)` L251
  - `update_linked_bank_transaction(self, bank_transaction_name, allocated_amount=None)` — For when a second bank transaction has fixed another, e.g. refund L270
  - `auto_set_party(self)` L301
  - `validate_included_fee(self)` — The included_fee is only handled for withdrawals. An included_fee for a deposit, is not cr L324
  - `handle_excluded_fee(self)` L334
- `get_doctypes_for_bank_reconciliation()` [W] — Get Bank Reconciliation doctypes from all the apps L360
- `get_clearance_details(transaction, payment_entry, bt_allocations, gl_entries, gl_bank_account)` — There should only be one bank gl entry for a voucher, except for JE. L365
- `get_related_bank_gl_entries(docs)` L426
- `get_total_allocated_amount(docs)` — Gets the sum of allocations for a voucher on each bank GL account L463
- `get_reconciled_bank_transactions(doctype, docname)` L509
- `remove_from_bank_transaction(doctype, docname)` — Remove a (cancelled) voucher from all Bank Transactions. L517

### erpnext.accounts.doctype.bank_transaction.bank_transaction_upload
- `upload_bank_statement()` [W] L13
- `create_bank_entries(columns: str, data: str | list, bank_account: str)` [W] L42
- `get_header_mapping(columns, bank_account)` L74
- `get_bank_mapping(bank_account)` L85

### erpnext.accounts.doctype.bank_transaction_mapping.bank_transaction_mapping
- **class BankTransactionMapping**(Document) L8

### erpnext.accounts.doctype.bank_transaction_payments.bank_transaction_payments
- **class BankTransactionPayments**(Document) L8

### erpnext.accounts.doctype.bisect_accounting_statements.bisect_accounting_statements
- **class BisectAccountingStatements**(Document) L16
  - `validate(self)` L37
  - `validate_dates(self)` L40
  - `bfs(self, from_date: datetime, to_date: datetime)` L48
  - `dfs(self, from_date: datetime, to_date: datetime)` L86
  - `build_tree(self)` [W] L125
  - `get_report_summary(self)` L147
  - `update_node(self)` L161
  - `current_node_has_summary_info(self)` — Assertion method L169
  - `fetch_summary_info_from_current_node(self)` L173
  - `fetch_or_calculate(self)` L179
  - `bisect_left(self)` [W] L187
  - `bisect_right(self)` [W] L201
  - `move_up(self)` [W] L215

### erpnext.accounts.doctype.bisect_nodes.bisect_nodes
- **class BisectNodes**(Document) L8

### erpnext.accounts.doctype.budget.budget
- **class BudgetError**(frappe.ValidationError) L18
- **class DuplicateBudgetError**(frappe.ValidationError) L22
- **class BudgetCheckConflictError**(frappe.QueryDeadlockError, frappe.RetryBackgroundJobError) L26
- **class Budget**(Document) L31
  - `validate(self)` L63
  - `before_update_after_submit(self)` L71
  - `before_cancel(self)` L74
  - `keep_commitment_version(self)` L77
  - `validate_duplicate(self)` L80
  - `validate_accounts(self)` L106
  - `set_null_value(self)` L132
  - `validate_applicable_for(self)` L138
- `validate_expense_against_budget(args, expense_amount=0)` L157
- `validate_budget_records(args, budget_records, expense_amount)` L244
- `claim_budgets(budget_rows: list)` L279
- `compare_expense_with_budget(args, budget_amount, action_for, action, budget_against, amount=0)` L303
- `get_expense_breakup(args, currency, budget_against)` L349
- `get_actions(args, budget)` L424
- `get_requested_amount(params)` L439
- `get_ordered_amount(params)` L466
- `get_other_condition(params, child, parent, for_doc)` L503
- `get_actual_expense(args)` L521
- `get_accumulated_monthly_budget(monthly_distribution, posting_date, fiscal_year, annual_budget)` L564
- `get_item_details(args)` L597
- `get_expense_cost_center(doctype, args)` L628

### erpnext.accounts.doctype.budget_account.budget_account
- **class BudgetAccount**(Document) L8

### erpnext.accounts.doctype.campaign_item.campaign_item
- **class CampaignItem**(Document) L8

### erpnext.accounts.doctype.cashier_closing.cashier_closing
- **class CashierClosing**(Document) L11
  - `validate(self)` L38
  - `before_save(self)` L41
  - `get_outstanding(self)` L45
  - `make_calculations(self)` L56
  - `validate_time(self)` L65

### erpnext.accounts.doctype.cashier_closing_payments.cashier_closing_payments
- **class CashierClosingPayments**(Document) L8

### erpnext.accounts.doctype.chart_of_accounts_importer.chart_of_accounts_importer
- **class ChartofAccountsImporter**(Document) L27
  - `validate(self)` L40
- `validate_columns(data)` L45
- `validate_company(company)` [W] L59
- `import_coa(file_name, company)` [W] L84
- `get_file(file_name)` L113
- `generate_data_from_csv(file_doc, as_dict=False)` — read csv file and return the generated nested tree L133
- `generate_data_from_excel(file_doc, extension, as_dict=False)` L141
- `generate_data_from_rows(rows, as_dict=False)` L152
- `get_coa(doctype, parent, is_root=False, file_name=None, for_validate=0)` [W] — called by tree view (to fetch node's children) L172
- `build_forest(data)` — converts list of list into a nested tree L201
- `build_response_as_excel(writer)` L298
- `download_template(file_type, template_type, company)` [W] L321
- `get_template(template_type, company)` L335
- `get_sample_template(writer, company)` L366
- `validate_accounts(file_doc, extension)` [W] L378
- `validate_root(accounts)` L416
- `validate_missing_roots(roots)` L438
- `get_root_types()` L447
- `get_report_type(root_type)` L451
- `get_mandatory_group_accounts()` L458
- `get_mandatory_account_types()` L462
- `unset_existing_data(company)` L476
- `validate_user_perms(company)` L495
- `set_default_accounts(company)` L508

### erpnext.accounts.doctype.cheque_print_template.cheque_print_template
- **class ChequePrintTemplate**(Document) L12
- `create_or_update_cheque_print_format(template_name: str)` [W] L53
- `get_cheque_print_format_signature(html, message_to_show=None)` L185
- `update_existing_cheque_print_formats()` L220

### erpnext.accounts.doctype.closed_document.closed_document
- **class ClosedDocument**(Document) L8

### erpnext.accounts.doctype.cost_center.cost_center
- **class CostCenter**(NestedSet) L12
  - `autoname(self)` L34
  - `validate(self)` L39
  - `validate_mandatory(self)` L43
  - `validate_parent_cost_center(self)` L49
  - `convert_group_to_ledger(self)` [W] L59
  - `convert_ledger_to_group(self)` [W] L70
  - `check_gle_exists(self)` L83
  - `check_if_child_exists(self)` L86
  - `if_allocation_exists_against_cost_center(self)` L93
  - `check_if_part_of_cost_center_allocation(self)` L98
  - `before_rename(self, olddn, newdn, merge=False)` L103
  - `after_rename(self, olddn, newdn, merge=False)` L116
- `on_doctype_update()` L145
- `get_name_with_number(new_account, account_number)` L149

### erpnext.accounts.doctype.cost_center.cost_center_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.cost_center_allocation.cost_center_allocation
- **class MainCostCenterCantBeChild**(frappe.ValidationError) L12
- **class InvalidMainCostCenter**(frappe.ValidationError) L16
- **class InvalidChildCostCenter**(frappe.ValidationError) L20
- **class WrongPercentageAllocation**(frappe.ValidationError) L24
- **class InvalidDateError**(frappe.ValidationError) L28
- **class DuplicateCostCenterAllocation**(frappe.ValidationError) L32
- **class CostCenterAllocation**(Document) L36
  - `validate(self)` L60
  - `validate_allocation_percentages(self)` L71
  - `validate_total_allocation_percentage(self)` L81
  - `validate_from_date_based_on_existing_gle(self)` L89
  - `validate_duplicate_allocation(self)` L109
  - `validate_backdated_allocation(self)` L129
  - `validate_cost_centers(self)` L160
  - `get_cost_center_error(self, cost_center)` L175
  - `validate_main_cost_center(self)` L187
  - `validate_child_cost_centers(self)` L210
  - `clear_cache(self)` L226

### erpnext.accounts.doctype.cost_center_allocation_percentage.cost_center_allocation_percentage
- **class CostCenterAllocationPercentage**(Document) L8

### erpnext.accounts.doctype.coupon_code.coupon_code
- **class CouponCode**(Document) L11
  - `autoname(self)` L33
  - `validate(self)` L48
  - `validate_pricing_rule(self)` L57

### erpnext.accounts.doctype.currency_exchange_settings.currency_exchange_settings
- **class CurrencyExchangeSettings**(Document) L13
  - `validate(self)` L39
  - `on_update(self)` L46
  - `set_parameters_and_result(self)` L54
  - `validate_parameters(self)` L91
  - `validate_result(self, response, value)` L112
- `get_api_endpoint(service_provider: str | None=None, use_http: bool=False)` [W] L127

### erpnext.accounts.doctype.currency_exchange_settings_details.currency_exchange_settings_details
- **class CurrencyExchangeSettingsDetails**(Document) L8

### erpnext.accounts.doctype.currency_exchange_settings_result.currency_exchange_settings_result
- **class CurrencyExchangeSettingsResult**(Document) L8

### erpnext.accounts.doctype.customer_group_item.customer_group_item
- **class CustomerGroupItem**(Document) L8

### erpnext.accounts.doctype.customer_item.customer_item
- **class CustomerItem**(Document) L8

### erpnext.accounts.doctype.discounted_invoice.discounted_invoice
- **class DiscountedInvoice**(Document) L9

### erpnext.accounts.doctype.dunning.dunning
- **class Dunning**(AccountsController) L28
  - `validate(self)` L76
  - `validate_currency(self)` L88
  - `before_submit(self)` L108
  - `set_dunning_fee(self)` L114
  - `validate_overdue_payment_references(self)` L134
  - `validate_overdue_payments(self)` L284
  - `validate_totals(self)` L291
  - `set_party_details(self)` L304
  - `set_dunning_level(self)` L329
  - `get_unpaid_base_dunning_amount(self, ignore_successors=False)` — Interest and dunning fee that is still to be collected, in company currency. L342
  - `get_settled_successor(self)` — Find a paid later notice covering every installment and the earlier charges. L355
  - `get_unpaid_dunning_amount(self)` — Interest and dunning fee that is still to be collected, in the dunning currency. L392
  - `get_unpaid_overdue_payments(self, in_account_currency=False)` — Overdue payments with their outstanding as of now, not as of dunning creation. L399
  - `before_cancel(self)` L407
  - `on_cancel(self)` L411
  - `get_dunning_letter_text(self)` [W] L428
- `get_invoice_outstanding(invoice)` — Return the invoice balance in its transaction currency. L468
- `get_payment_schedule_outstanding(invoice, payment_schedule, in_account_currency=False)` — Apply payments without term allocations to the oldest installments first. L475
- `update_linked_dunnings(doc, previous_outstanding_amount)` L496
- `update_dunnings_linked_to_payment(payment_entry)` — Refresh dunnings whose interest and fee are settled by this payment. L570
- `update_superseded_dunnings()` L588
- `set_dunning_status(dunning, has_outstanding_payments: bool, respect_manual_resolution: bool=False)` — A dunning is only resolved once the invoiced sum *and* its interest and fee are paid. L595
- `get_paid_dunning_amount(dunning: str)` — Interest and fee collected for this dunning, in company currency. L621
- `get_current_outstanding(overdue_payment, in_account_currency=False)` — Return the live outstanding in transaction currency, or in receivable-account currency. L650
- `get_related_dunnings(dunnings)` L685

### erpnext.accounts.doctype.dunning_letter_text.dunning_letter_text
- **class DunningLetterText**(Document) L42
- `render_letter_text(template, context, dunning_type)` L63
- `validate_letter_globals(template)` L79
- `get_letter_environment()` L87

### erpnext.accounts.doctype.dunning_type.dunning_type
- **class DunningType**(Document) L14
  - `autoname(self)` L35
  - `validate(self)` L39
  - `validate_dunning_letter_text(self)` L45
  - `validate_income_account(self)` L50
  - `validate_cost_center(self)` L93
  - `validate_languages(self)` L129
  - `validate_is_default_language(self)` L137
  - `validate_dunning_letter_text_templates(self)` L151
  - `set_default_dunning_type(self)` L158

### erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation
- **class ExchangeRateRevaluation**(Document) L19
  - `validate(self)` L42
  - `validate_rounding_loss_allowance(self)` L46
  - `set_total_gain_loss(self)` L50
  - `validate_mandatory(self)` L73
  - `before_submit(self)` L77
  - `remove_accounts_without_gain_loss(self)` L80
  - `on_cancel(self)` L92
  - `check_journal_and_reversal(self)` [W] L96
  - `fetch_and_calculate_accounts_data(self)` L158
  - `get_accounts_data(self)` [W] L166
  - `get_account_balance_from_gle(company, posting_date, account, party_type, party, rounding_loss_allowance)` L186
  - `calculate_new_account_balance(company, posting_date, account_details)` L275
  - `throw_invalid_response_message(self, account_details)` L351
  - `get_for_unrealized_gain_loss_account(self)` L358
  - `make_jv_entries(self)` [W] L369
  - `make_jv_for_zero_balance(self)` L386
  - `make_jv_for_revaluation(self)` L499
  - `make_reverse_journal(self)` [W] L601
- `calculate_exchange_rate_using_last_gle(company, account, party_type, party)` — Use last GL entry to calculate exchange rate L644
- `get_account_details(company, posting_date, account, party_type=None, party=None, rounding_loss_allowance: float | None=None)` [W] L690

### erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.exchange_rate_revaluation_account.exchange_rate_revaluation_account
- **class ExchangeRateRevaluationAccount**(Document) L8

### erpnext.accounts.doctype.finance_book.finance_book
- **class FinanceBook**(Document) L8

### erpnext.accounts.doctype.finance_book.finance_book_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.fiscal_year.fiscal_year
- **class FiscalYear**(Document) L12
  - `validate(self)` L32
  - `on_update(self)` L36
  - `on_trash(self)` L39
  - `clear_fiscal_year_cache(self)` L42
  - `validate_dates(self)` L48
  - `validate_overlap(self)` L63
- `auto_create_fiscal_year()` L104
- `get_from_and_to_date(fiscal_year)` L141

### erpnext.accounts.doctype.fiscal_year.fiscal_year_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.fiscal_year_company.fiscal_year_company
- **class FiscalYearCompany**(Document) L8

### erpnext.accounts.doctype.gl_entry.gl_entry
- **class GLEntry**(Document) L27
  - `autoname(self)` — Hash even when a v11 Property Setter sets a series: a series locks its counter row on ever L69
  - `validate(self)` L74
  - `on_update(self)` L86
  - `check_mandatory(self)` L121
  - `pl_must_have_cost_center(self)` — Validate that profit and loss type account GL entries have a cost center. L160
  - `validate_dimensions_for_pl_and_bs(self)` L177
  - `check_pl_account(self)` L207
  - `validate_account_details(self, adv_adj)` — Account must be ledger, active and not freezed L219
  - `validate_cost_center(self)` L248
  - `validate_party(self)` L268
  - `validate_currency(self)` L272
  - `validate_and_set_fiscal_year(self)` L293
  - `on_cancel(self)` L297
- `validate_balance_type(account, adv_adj=False)` L303
- `update_outstanding_amt(account, party_type, party, against_voucher_type, against_voucher, on_cancel=False)` L321
- `validate_frozen_account(account, adv_adj=None)` L393
- `update_against_account(voucher_type, voucher_no)` L406
- `on_doctype_update()` L435

### erpnext.accounts.doctype.invoice_discounting.invoice_discounting
- **class InvoiceDiscounting**(AccountsController) L19
  - `validate(self)` L48
  - `set_end_date(self)` L55
  - `validate_mandatory(self)` L59
  - `validate_invoices(self)` L63
  - `calculate_total_amount(self)` L89
  - `on_submit(self)` L92
  - `on_cancel(self)` L96
  - `set_status(self, status=None, cancel=0)` L101
  - `update_sales_invoice(self)` L119
  - `make_gl_entries(self)` L130
  - `create_disbursement_entry(self)` [W] L193
  - `close_loan(self)` [W] L258
- `get_invoices(filters)` [W] L320
- `get_party_account_based_on_invoice_discounting(sales_invoice)` L366

### erpnext.accounts.doctype.invoice_discounting.invoice_discounting_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.item_tax_template.item_tax_template
- **class ItemTaxTemplate**(Document) L10
  - `validate(self)` L29
  - `set_zero_rate_for_not_applicable_tax(self)` — Ensure tax_rate is 0 for any row marked as not applicable. L33
  - `autoname(self)` L39
  - `validate_tax_accounts(self)` — Check whether Tax Rate is not entered twice for same Tax Type L44

### erpnext.accounts.doctype.item_tax_template.item_tax_template_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.item_tax_template_detail.item_tax_template_detail
- **class ItemTaxTemplateDetail**(Document) L8

### erpnext.accounts.doctype.journal_entry.journal_entry
- **class StockAccountInvalidTransaction**(frappe.ValidationError) L43
- **class JournalEntry**(AccountsController) L47
  - `validate(self)` L122
  - `validate_account_company(self)` — Catch an account/Company mismatch on save, before GL Entry has to reject it on submit. L165
  - `validate_advance_accounts(self)` L173
  - `validate_for_repost(self)` L187
  - `submit(self)` L191
  - `before_cancel(self)` L197
  - `cancel(self)` L200
  - `before_submit(self)` L206
  - `on_submit(self)` L211
  - `on_update_after_submit(self)` L222
  - `on_cancel(self)` L233
  - `on_trash(self)` L264
  - `update_payment_order_requests(self, cancel=False)` L270
  - `sync_payment_schedules(self)` — A reference moves the invoice outstanding through the ledger only, so follow it in the sch L277
  - `get_title(self)` L283
  - `validate_inter_company_accounts(self)` L286
  - `validate_depr_entry_voucher_type(self)` L304
  - `validate_stock_accounts(self)` L311
  - `apply_tax_withholding(self)` L327
  - `update_asset_value(self)` L330
  - `update_inter_company_jv(self)` L358
  - `update_invoice_discounting(self)` L367
  - `update_booked_depreciation(self, cancel=0)` L411
  - `unlink_advance_entry_reference(self)` L430
  - `unlink_asset_reference(self)` L439
  - `unlink_inter_company_jv(self)` L492
  - `has_asset_adjustment_entry(self)` L502
  - `unlink_asset_adjustment_entry(self)` L516
  - `validate_party(self)` L524
  - `check_credit_limit(self)` L552
  - `validate_cheque_info(self)` L570
  - `validate_entries_for_advance(self)` L581
  - `system_generated_gain_loss(self)` L607
  - `validate_against_jv(self)` L612
  - `validate_reference_doc(self)` — Validates reference document L669
  - `validate_orders(self)` — Validate totals, closed and docstatus for orders L770
  - `validate_invoices(self)` — Validate totals and docstatus for invoices L807
  - `set_against_account(self)` L847
  - `validate_debit_credit_amount(self)` L870
  - `validate_total_debit_and_credit(self)` L876
  - `set_total_debit_credit(self)` L885
  - `validate_multi_currency(self)` L900
  - `set_amounts_in_company_currency(self)` L922
  - `set_exchange_rate(self)` L935
  - `create_remarks(self)` L969
  - `set_print_format_fields(self)` L1028
  - `set_total_amount(self, amt, currency)` L1059
  - `build_gl_map(self)` L1066
  - `make_gl_entries(self, cancel=0, adv_adj=0)` L1149
  - `get_balance(self, difference_account=None)` [W] L1173
  - `get_outstanding_invoices(self)` [W] L1208
  - `get_values(self)` L1238
  - `validate_credit_debit_note(self)` L1262
  - `validate_empty_accounts_table(self)` L1276
- **class JournalEntryTaxWithholding**() L1281
  - `apply(self)` L1296
- `get_default_bank_cash_account(company, account_type=None, mode_of_payment=None, account=None)` [W] L1506
- `get_payment_entry_against_order(dt, dn, amount=None, debit_in_account_currency=None, journal_entry=False, bank_account=None)` [W] L1566
- `get_payment_entry_against_invoice(dt, dn, amount=None, debit_in_account_currency=None, journal_entry=False, bank_account=None)` [W] L1612
- `get_payment_entry(ref_doc, args)` L1652
- `get_against_jv(doctype, txt, searchfield, start, page_len, filters)` [W] L1730
- `get_outstanding(args)` [W] L1771
- `get_party_account_and_currency(company, party_type, party)` [W] L1834
- `get_account_details_and_party_type(account, date, company, debit=None, credit=None, exchange_rate=None)` [W] — Returns dict of account details and party type to be set in Journal Entry on selection of  L1847
- `get_exchange_rate(posting_date, account: str | None=None, account_currency=None, company=None, reference_type=None, reference_name=None, debit=None, credit=None, exchange_rate=None)` [W] L1891
- `get_average_exchange_rate(account)` [W] L1933
- `make_inter_company_journal_entry(name, voucher_type, company)` [W] L1944
- `make_reverse_journal_entry(source_name: str, target_doc: str | dict | Document | None=None)` [W] L1954
- `map_reverse_journal_entry(source_name: str, target_doc: str | dict | Document | None=None, ignore_permissions: bool=False)` L1963

### erpnext.accounts.doctype.journal_entry_account.journal_entry_account
- **class JournalEntryAccount**(Document) L8

### erpnext.accounts.doctype.journal_entry_template.journal_entry_template
- **class JournalEntryTemplate**(Document) L9
- `get_naming_series()` [W] L49

### erpnext.accounts.doctype.journal_entry_template_account.journal_entry_template_account
- **class JournalEntryTemplateAccount**(Document) L9

### erpnext.accounts.doctype.ledger_health.ledger_health
- **class LedgerHealth**(Document) L8
- `update_ledger_health(check, vouchers, run_date, scan)` L28
- `get_kept_and_stale_ledger_health(check, vouchers, scan)` L46
- `get_vouchers_in_scan(vouchers, scan)` L62

### erpnext.accounts.doctype.ledger_health_monitor.ledger_health_monitor
- **class LedgerHealthMonitor**(Document) L8

### erpnext.accounts.doctype.ledger_health_monitor_company.ledger_health_monitor_company
- **class LedgerHealthMonitorCompany**(Document) L8

### erpnext.accounts.doctype.ledger_merge.ledger_merge
- **class LedgerMerge**(Document) L12
  - `start_merge(self)` L35
- `form_start_merge(docname)` [W] L60
- `start_merge(docname)` L66

### erpnext.accounts.doctype.ledger_merge_accounts.ledger_merge_accounts
- **class LedgerMergeAccounts**(Document) L8

### erpnext.accounts.doctype.loyalty_point_entry.loyalty_point_entry
- **class LoyaltyPointEntry**(Document) L12
- `get_loyalty_point_entries(customer, loyalty_program, company, expiry_date=None)` L37
- `get_redemption_details(customer, loyalty_program, company)` L54

### erpnext.accounts.doctype.loyalty_point_entry_redemption.loyalty_point_entry_redemption
- **class LoyaltyPointEntryRedemption**(Document) L8

### erpnext.accounts.doctype.loyalty_program.loyalty_program
- **class LoyaltyProgram**(Document) L12
- `get_loyalty_details(customer, loyalty_program, expiry_date=None, company=None, include_expired_entry=False)` L43
- `get_loyalty_program_details_with_points(customer, loyalty_program=None, expiry_date=None, company=None, silent=False, include_expired_entry=False, current_transaction_amount=0)` [W] L80
- `get_loyalty_program_details(customer, loyalty_program=None, expiry_date=None, company=None, silent=False, include_expired_entry=False)` [W] L113
- `get_redeemption_factor(loyalty_program=None, customer=None)` [W] L145
- `validate_loyalty_points(ref_doc, points_to_redeem)` L163

### erpnext.accounts.doctype.loyalty_program.loyalty_program_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.loyalty_program_collection.loyalty_program_collection
- **class LoyaltyProgramCollection**(Document) L8

### erpnext.accounts.doctype.mode_of_payment.mode_of_payment
- **class ModeofPayment**(Document) L10
  - `validate(self)` L29
  - `validate_repeating_companies(self)` — Error when Same Company is entered multiple times in accounts L34
  - `validate_accounts(self)` L43
  - `validate_pos_mode_of_payment(self)` L71
- `validate_enabled_mode_of_payment(mode_of_payment)` L86

### erpnext.accounts.doctype.mode_of_payment_account.mode_of_payment_account
- **class ModeofPaymentAccount**(Document) L8

### erpnext.accounts.doctype.monthly_distribution.monthly_distribution
- **class MonthlyDistribution**(Document) L11
  - `get_months(self)` [W] L30
  - `validate(self)` L53
- `get_periodwise_distribution_data(distribution_id, period_list, periodicity)` L60
- `get_percentage(doc, start_date, period)` L73

### erpnext.accounts.doctype.monthly_distribution.monthly_distribution_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.monthly_distribution_percentage.monthly_distribution_percentage
- **class MonthlyDistributionPercentage**(Document) L8

### erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool
- **class OpeningInvoiceCreationTool**(Document) L16
  - `onload(self)` — Load the Opening Invoice summary L37
  - `get_opening_invoice_summary(self)` L44
  - `validate_company(self)` L98
  - `set_missing_values(self, row)` L102
  - `validate_mandatory_invoice_fields(self, row)` L112
  - `validate_temporary_opening_account(self, row)` L130
  - `get_invoices(self)` L139
  - `add_party(self, party_type, party)` L167
  - `get_invoice_dict(self, row=None)` L182
  - `make_invoices(self)` [W] L244
- `start_import(invoices)` L270
- `publish(index, total, doctype, errors=None)` L313
- `get_temporary_opening_account(company=None)` [W] L328

### erpnext.accounts.doctype.opening_invoice_creation_tool_item.opening_invoice_creation_tool_item
- **class OpeningInvoiceCreationToolItem**(Document) L8

### erpnext.accounts.doctype.overdue_payment.overdue_payment
- **class OverduePayment**(Document) L8

### erpnext.accounts.doctype.party_account.party_account
- **class PartyAccount**(Document) L8

### erpnext.accounts.doctype.party_link.party_link
- **class PartyLink**(Document) L9
  - `validate(self)` L24
- `create_party_link(primary_role, primary_party, secondary_party)` [W] L70

### erpnext.accounts.doctype.payment_entry.payment_entry
- **class InvalidPaymentEntry**(ValidationError) L66
- **class PaymentEntry**(AccountsController) L70
  - `setup_party_account_field(self)` L76
  - `validate(self)` L91
  - `validate_dunning_deductions(self)` L121
  - `before_save(self)` L176
  - `on_submit(self)` L179
  - `update_linked_dunnings(self)` L189
  - `validate_for_repost(self)` L194
  - `on_update_after_submit(self)` L198
  - `set_liability_account(self)` L211
  - `on_cancel(self)` L277
  - `update_payment_requests(self, cancel=False)` L300
  - `update_outstanding_amounts(self)` L307
  - `validate_duplicate_entry(self)` L310
  - `set_bank_account_data(self)` L323
  - `validate_payment_type_with_outstanding(self)` L337
  - `validate_allocated_amount(self)` L345
  - `validate_allocated_amount_as_per_payment_request(self)` — Allocated amount should not be greater than the outstanding amount of the Payment Request. L364
  - `term_based_allocation_enabled_for_reference(self, reference_doctype: str, reference_name: str)` L385
  - `validate_allocated_amount_with_latest_data(self)` L399
  - `sync_payment_schedules(self)` — Reconciled references carry no payment term, so cancel cannot reverse them term by term. L498
  - `delink_advance_entry_references(self)` L504
  - `set_missing_values(self)` L510
  - `set_missing_ref_details(self, force: bool=False, update_ref_details_only_for: list | None=None, reference_exchange_details: dict | None=None)` L578
  - `validate_payment_type(self)` L627
  - `validate_internal_transfer_accounts(self)` L631
  - `validate_party_details(self)` L635
  - `set_exchange_rate(self, ref_doc=None)` L657
  - `set_source_exchange_rate(self, ref_doc=None)` L661
  - `set_target_exchange_rate(self, ref_doc=None)` L673
  - `validate_mandatory(self)` L685
  - `validate_reference_documents(self)` L693
  - `get_valid_reference_doctypes(self)` L760
  - `validate_paid_invoices(self)` L768
  - `validate_journal_entry(self)` L799
  - `update_payment_schedule(self, cancel=0)` L830
  - `set_payment_term_discounts(self)` L964
  - `get_allocated_amount_in_transaction_currency(self, allocated_amount, reference_doctype, reference_docname)` — Payment Entry could be in base currency while reference's payment schedule L1027
  - `set_status(self)` L1048
  - `set_total_in_words(self)` L1060
  - `set_tax_withholding(self)` L1075
  - `calculate_tax_withholding_net_total(self)` L1126
  - `get_order_wise_tax_withholding_net_total(self)` L1145
  - `apply_taxes(self)` L1162
  - `set_amounts(self)` L1167
  - `validate_amounts(self)` L1175
  - `validate_received_amount(self)` L1178
  - `set_received_amount(self)` L1183
  - `set_amounts_after_tax(self)` L1191
  - `set_amounts_in_company_currency(self)` L1213
  - `calculate_base_allocated_amount_for_reference(self, d)` L1226
  - `set_total_allocated_amount(self)` L1267
  - `set_unallocated_amount(self)` L1280
  - `get_base_unallocated_amount(self)` L1288
  - `get_unallocated_amount_rounding(self)` L1300
  - `set_exchange_gain_loss(self)` L1315
  - `set_difference_amount(self)` L1363
  - `get_included_taxes(self)` L1387
  - `clear_unallocated_reference_document_rows(self)` L1402
  - `set_title(self)` L1412
  - `validate_transaction_reference(self)` L1422
  - `set_remarks(self)` L1430
  - `set_transaction_currency_and_rate(self)` L1477
  - `build_gl_map(self)` L1489
  - `set_transaction_currency_and_rate_in_gl_map(self, gl_entries)` L1510
  - `make_gl_entries(self, cancel=0, adv_adj=0)` L1515
  - `add_party_gl_entries(self, gl_entries)` L1526
  - `make_advance_gl_entries(self, entry: object | dict=None, cancel: bool=0, update_outstanding: str='Yes')` L1651
  - `add_advance_gl_entries(self, gl_entries: list, entry: object | dict | None)` — If 'entry' is passed, GL entries only for that reference is added. L1663
  - `get_dr_and_account_for_advances(self, reference)` L1681
  - `add_advance_gl_for_reference(self, gl_entries, invoice)` L1701
  - `add_bank_gl_entries(self, gl_entries)` L1772
  - `add_tax_gl_entries(self, gl_entries)` L1809
  - `add_deductions_gl_entries(self, gl_entries)` L1874
  - `get_party_account_for_taxes(self)` L1898
  - `get_value_in_transaction_currency(self, account_currency, gl_dict, field)` L1904
  - `on_recurring(self, reference_doc, auto_repeat_doc)` L1912
  - `calculate_deductions(self, tax_details)` L1916
  - `set_gain_or_loss(self, account_details=None)` L1923
  - `get_exchange_rate(self)` L1939
  - `initialize_taxes(self)` L1942
  - `determine_exclusive_rate(self)` L1957
  - `calculate_taxes(self)` L1976
  - `get_current_tax_amount(self, tax)` L2029
  - `get_current_tax_fraction(self, tax)` L2056
  - `set_matched_unset_payment_requests_to_response(self)` — Find matched Payment Requests for those references which have no Payment Request set. L2078
  - `allocate_amount_to_references(self, paid_amount, paid_amount_change, allocate_payment_amount)` [W] — Allocate `Allocated Amount` and `Payment Request` against `Reference` based on `Paid Amoun L2096
  - `set_matched_payment_requests(self, matched_payment_requests)` [W] — Set `Payment Request` against `Reference` based on `matched_payment_requests`. L2274
- `get_matched_payment_request_of_references(references=None)` — Get those `Payment Requests` which are matched with `References`. L2307
- `get_references_outstanding_amount(references=None)` — Fetch accurate outstanding amount of `References`. L2362
- `get_outstanding_of_references_with_payment_term(references=None)` — Fetch outstanding amount of `References` which have `Payment Term` set. L2379
- `get_outstanding_of_references_with_no_payment_term(references)` — Fetch outstanding amount of `References` which have no `Payment Term` set. L2410
- `get_payment_request_outstanding_set_in_references(references=None)` — Fetch outstanding amount of `Payment Request` which are set in `References`. L2435
- `validate_inclusive_tax(tax, doc)` L2459
- `get_outstanding_reference_documents(args, validate=False)` [W] L2490
- `filter_readable_vouchers(data)` — Drop rows whose voucher the user cannot read. L2502
- `split_invoices_based_on_payment_terms(outstanding_invoices, company)` — Split a list of invoices based on their payment terms. L2686
- `get_currency_data(outstanding_invoices: list, company: str | None=None)` — Get currency and conversion data for a list of invoices. L2716
- `get_split_invoice_rows(invoice: dict, payment_term_template: str, exc_rates: dict)` — Split invoice based on its payment schedule table. L2741
- `get_orders_to_be_billed(posting_date, party_type, party, company, party_account_currency, company_currency, cost_center=None, filters=None)` L2789
- `get_negative_outstanding_invoices(party_type, party, party_account, party_account_currency, company_currency, cost_center=None, condition=None, voucher_type=None, voucher_no=None)` L2876
- `get_party_details(company, party_type, party, date, cost_center=None)` [W] L2942
- `get_account_details(account, date, cost_center=None)` [W] L2983
- `get_company_defaults(company)` [W] L3010
- `get_journal_entry_exchange_rate(voucher_no, party_type, party, account_currency, party_account=None)` L3016
- `get_outstanding_on_journal_entry(voucher_no, party_type, party)` L3041
- `get_reference_details(reference_doctype, reference_name, party_account_currency, party_type=None, party=None, party_account=None)` [W] L3074
- `get_payment_entry(dt: str, dn: str, party_amount: int | float | None=None, bank_account: str | None=None, bank_amount: int | float | None=None, party_type: str | None=None, payment_type: str | None=None, reference_date: str | date | None=None, created_from_payment_request: bool | None=False)` [W] L3166
- `get_open_payment_requests_for_references(references=None)` — Fetch all unpaid Payment Requests for the references.  L3349
- `allocate_open_payment_requests_to_references(references=None, precision=None)` — Allocate unpaid Payment Requests to the references.  L3396
- `update_accounting_dimensions(pe, doc)` — Updates accounting dimensions in Payment Entry based on the accounting dimensions in the r L3516
- `get_bank_cash_account(doc, bank_account)` L3528
- `set_party_type(dt)` L3541
- `set_party_account(dt, dn, doc, party_type)` L3549
- `set_party_account_currency(dt, party_account, doc)` L3559
- `set_payment_type(dt, doc)` L3567
- `set_grand_total_and_outstanding_amount(party_amount, dt, party_account_currency, doc)` L3579
- `set_paid_amount_and_received_amount(dt, party_account_currency, bank, outstanding_amount, payment_type, bank_amount, doc)` L3609
- `apply_early_payment_discount(paid_amount, received_amount, doc, party_account_currency, reference_date, payment_type=None, bank_account_currency=None)` L3637
- `set_pending_discount_loss(pe, doc, discount_amount, base_total_discount_loss, party_account_currency)` L3691
- `split_early_payment_discount_loss(pe, doc, valid_discounts)` — Split early payment discount into Income Loss & Tax Loss. L3728
- `get_early_payment_discount_loss(doc, valid_discounts, payment_type, company, cost_center=None)` — Split early payment discount into Income Loss & Tax Loss, in base currency. L3740
- `get_total_discount_percent(doc, valid_discounts)` — Get total percentage and amount discount applied as a percentage. L3794
- `get_reference_as_per_payment_terms(payment_schedule, dt, dn, doc, grand_total, outstanding_amount, party_account_currency)` L3815
- `get_paid_amount(dt, dn, party_type, party, account, due_date)` L3860
- `get_party_and_account_balance(company, date, paid_from=None, paid_to=None, ptype=None, pty=None, cost_center=None)` [W] L3885
- `make_payment_order(source_name, target_doc=None)` [W] L3905
- `add_regional_gl_entries(gl_entries, doc)` L3943
- `get_linked_bank_transactions(payment_entry: str)` [W] L3948

### erpnext.accounts.doctype.payment_entry.payment_entry_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.payment_entry_deduction.payment_entry_deduction
- **class PaymentEntryDeduction**(Document) L8

### erpnext.accounts.doctype.payment_entry_reference.payment_entry_reference
- **class PaymentEntryReference**(Document) L8
  - `payment_request_outstanding(self)` L42

### erpnext.accounts.doctype.payment_gateway_account.payment_gateway_account
- **class PaymentGatewayAccount**(Document) L9
  - `autoname(self)` L27
  - `validate(self)` L31
  - `update_default_payment_gateway(self)` L37
  - `set_as_default_if_not_set(self)` L46

### erpnext.accounts.doctype.payment_gateway_account.payment_gateway_account_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.payment_ledger_entry.payment_ledger_entry
- **class PaymentLedgerEntry**(Document) L24
  - `validate_account(self)` L55
  - `validate_account_details(self)` — Account must be ledger, active and not freezed L65
  - `validate_allowed_dimensions(self)` L94
  - `validate_dimensions_for_pl_and_bs(self)` L131
  - `validate(self)` L159
  - `on_update(self)` L162
- `on_doctype_update()` L183

### erpnext.accounts.doctype.payment_order.payment_order
- **class PaymentOrder**(Document) L20
  - `validate(self)` L45
  - `reference_field(self)` L51
  - `get_reference_names(self)` L54
  - `validate_references(self)` L57
  - `validate_reference(self, row, reference)` L77
  - `validate_references_not_in_other_orders(self)` L107
  - `validate_company_bank_account(self)` L134
  - `on_submit(self)` L157
  - `on_cancel(self)` L160
  - `update_payment_status(self, cancel=False)` L163
  - `reset_payment_request_status(self)` L175
- `set_payment_requests_as_ordered(payment_requests: list[str])` L193
- `get_mop_query(doctype, txt, searchfield, start, page_len, filters)` [W] L217
- `get_supplier_query(doctype, txt, searchfield, start, page_len, filters)` [W] L234
- `make_payment_records(name, supplier, mode_of_payment=None)` [W] L254
- `make_journal_entry(doc, supplier, mode_of_payment=None)` L260
- `get_unpaid_rows(doc, supplier, mode_of_payment=None)` L294
- `set_payment_reference(rows: list[str], journal_entry: str)` L319
- `clear_payment_reference(journal_entry)` L326
- `update_payment_requests_from_journal_entry(journal_entry, cancel=False)` L336
- `get_payment_request_allocations(journal_entry)` L348

### erpnext.accounts.doctype.payment_order.payment_order_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.payment_order_reference.payment_order_reference
- **class PaymentOrderReference**(Document) L8

### erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation
- **class PaymentReconciliation**(Document) L27
  - `load_from_db(self)` L77
  - `save(self)` L105
  - `get_list(args)` L109
  - `get_count(args)` L113
  - `get_stats(args)` L117
  - `db_insert(self, *args, **kwargs)` L120
  - `db_update(self, *args, **kwargs)` L123
  - `delete(self)` L126
  - `get_unreconciled_entries(self)` [W] L130
  - `validate_limits(self)` L135
  - `get_nonreconciled_payment_entries(self)` L146
  - `get_payment_entries(self)` L168
  - `get_jv_entries(self)` L208
  - `get_return_invoices(self)` L275
  - `get_dr_or_cr_notes(self)` L302
  - `add_payment_entries(self, non_reconciled_payments)` L345
  - `get_invoice_entries(self, vouchers=None)` L353
  - `add_invoice_entries(self, non_reconciled_invoices)` L395
  - `get_difference_amount(self, payment_entry, invoice, allocated_amount)` L408
  - `is_auto_process_enabled(self)` [W] L445
  - `calculate_difference_on_allocation_change(self, payment_entry, invoice, allocated_amount)` [W] L449
  - `allocate_entries(self, args)` [W] L461
  - `update_dimension_values_in_allocated_entries(self, res)` L528
  - `get_allocated_entry(self, pay, inv, allocated_amount)` L535
  - `reconcile_allocations(self, skip_ref_details_update_for_pe=False)` L555
  - `reconcile(self)` [W] L582
  - `get_payment_details(self, row, dr_or_cr)` L607
  - `check_mandatory_to_fetch(self)` L638
  - `validate_entries(self)` L643
  - `get_invoice_exchange_map(self, invoices, payments)` L650
  - `validate_allocation(self)` L739
  - `build_dimensions_filter_conditions(self)` L776
  - `build_qb_filter_conditions(self, get_invoices=False, get_return_invoices=False)` L783
  - `get_journal_filter_conditions(self)` L808
- `reconcile_dr_cr_note(dr_cr_notes, company, active_dimensions=None)` L829
- `adjust_allocations_for_taxes(doc)` L941
- `get_queries_for_dimension_filters(company: str | None=None)` [W] L946

### erpnext.accounts.doctype.payment_reconciliation_allocation.payment_reconciliation_allocation
- **class PaymentReconciliationAllocation**(Document) L8
  - `get_list(args)` L39

### erpnext.accounts.doctype.payment_reconciliation_invoice.payment_reconciliation_invoice
- **class PaymentReconciliationInvoice**(Document) L8
  - `get_list(args)` L30

### erpnext.accounts.doctype.payment_reconciliation_payment.payment_reconciliation_payment
- **class PaymentReconciliationPayment**(Document) L8
  - `get_list(args)` L34

### erpnext.accounts.doctype.payment_request.payment_request
- `run_as_administrator()` L40
- **class PaymentRequest**(Document) L59
  - `validate(self)` L123
  - `validate_party(self, ref_doc)` L139
  - `validate_bank_account(self)` L165
  - `validate_reference_document(self)` L197
  - `validate_print_format(self)` L208
  - `validate_reference_company(self, ref_doc)` L220
  - `validate_payment_request_amount(self, ref_doc)` L232
  - `validate_currency(self)` L259
  - `validate_subscription_details(self)` L266
  - `before_submit(self)` L291
  - `on_submit(self)` L294
  - `request_phone_payment(self)` L317
  - `get_request_amount(self)` L335
  - `on_cancel(self)` L352
  - `make_invoice(self)` L356
  - `payment_gateway_validation(self)` L366
  - `set_payment_request_url(self)` L376
  - `get_payment_url(self)` L390
  - `on_payment_authorized(self, status: str | None=None)` L422
  - `set_as_paid(self)` L426
  - `create_payment_entry(self, submit=True)` — create entry L437
  - `resend_payment_email(self)` [W] L516
  - `send_email(self)` — send email with payment link L532
  - `get_message(self)` — return message with payment gateway link L561
  - `set_failed(self)` L572
  - `set_as_cancelled(self)` L575
  - `check_if_payment_entry_exists(self)` L578
  - `make_communication_entry(self)` — Make communication entry L588
  - `get_payment_success_url(self)` L602
  - `create_subscription(self, payment_provider, gateway_controller, data)` L605
- `make_payment_request(**args)` [W] — Make payment request L670
- `get_portal_payment_args(doctype, docname, submit_doc)` L818
- `apply_loyalty_points(sales_order, loyalty_points: int)` L835
- `validate_loyalty_points_used_in_other_orders(sales_order, loyalty_points: int)` L853
- `get_amount(ref_doc, payment_account=None)` — get amount based on doctype L888
- `get_irequest_status(payment_requests: None | list=None)` L935
- `cancel_old_payment_requests(ref_dt, ref_dn, ignore_permissions=False)` L950
- `get_existing_payment_request_amount(ref_doc, statuses: list | None=None)` — Return the total amount of Payment Requests against a reference document. L975
- `get_gateway_details(args)` — Return gateway and payment account of default payment gateway L1002
- `get_payment_gateway_account(args)` L1015
- `get_print_format_list(ref_doctype)` [W] L1025
- `make_payment_entry(docname)` [W] L1034
- `get_requested_amount_in_party_account_currency(doc)` — Return the total requested amount converted to party account currency when applicable. L1040
- `update_payment_requests_as_per_pe_references(references=None, cancel=False)` — Update Payment Request's `Status` and `Outstanding Amount` based on Payment Entry Referenc L1074
- `get_payment_requests_with_total_requested(names: list[str])` L1127
- `get_payment_request_status(payment_request, outstanding_amount, total_requested, precision)` L1149
- `get_dummy_message(doc)` L1156
- `get_subscription_details(reference_doctype, reference_name)` [W] L1176
- `make_payment_order(source_name, target_doc=None)` [W] L1196
- `validate_payment(doc, method=None)` L1234
- `get_bank_account_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict)` [W] L1249
- `get_open_payment_requests_query(doctype, txt, searchfield, start, page_len, filters)` [W] L1282
- `get_irequests_of_payment_request(doc: str | None=None)` L1309

### erpnext.accounts.doctype.payment_request.payment_request_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.payment_schedule.payment_schedule
- **class PaymentSchedule**(Document) L8

### erpnext.accounts.doctype.payment_term.payment_term
- **class PaymentTerm**(Document) L8

### erpnext.accounts.doctype.payment_term.payment_term_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.payment_terms_template.payment_terms_template
- **class PaymentTermsTemplate**(Document) L11
  - `validate(self)` L29
  - `validate_invoice_portion(self)` L33
  - `validate_terms(self)` L41

### erpnext.accounts.doctype.payment_terms_template.payment_terms_template_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.payment_terms_template_detail.payment_terms_template_detail
- **class PaymentTermsTemplateDetail**(Document) L8

### erpnext.accounts.doctype.pegged_currencies.pegged_currencies
- **class PeggedCurrencies**(Document) L8

### erpnext.accounts.doctype.pegged_currency_details.pegged_currency_details
- **class PeggedCurrencyDetails**(Document) L8

### erpnext.accounts.doctype.period_closing_voucher.period_closing_voucher
- **class PeriodClosingVoucher**(AccountsController) L24
  - `validate(self)` L45
  - `validate_accounts_not_frozen(self)` L53
  - `validate_start_and_end_date(self)` L56
  - `check_if_previous_period_closed(self)` L77
  - `get_last_closing(self)` L101
  - `get_first_unclosed_date(self, last_closed_date)` L110
  - `block_if_future_closing_voucher_exists(self)` L128
  - `get_future_closing_voucher(self)` L138
  - `check_closing_account(self)` L145
  - `check_closing_account_currency(self)` L173
  - `on_submit(self)` L179
  - `on_cancel(self)` L187
  - `cancel_process_pcv_docs(self)` L204
  - `on_trash(self)` L209
  - `make_gl_entries(self)` L217
  - `post_closing_entries(self)` L233
  - `reverse_closing_entries(self)` L244
  - `get_pcv_gl_entries(self)` L253
  - `get_gle_for_pl_account(self, acc, balances, dimensions)` L274
  - `get_gle_for_closing_account(self, dimension_balance, dimensions)` L304
  - `update_default_dimensions(self, gl_entry, dimensions)` L332
  - `get_account_balances_based_on_dimensions(self, report_type)` — Get balance for dimension-wise pl accounts L336
  - `get_accounting_dimension_fields(self)` L354
  - `get_gl_entries_for_current_period(self, report_type, only_opening_entries=False, as_iterator=False)` L358
  - `set_account_balance_dict(self, gle, acc_bal_dict)` L394
  - `get_key(self, gle)` L434
  - `get_account_closing_balances(self)` L437
  - `get_closing_entries_for_pl_accounts(self)` L444
  - `get_closing_entries_for_balance_sheet_accounts(self)` L459
  - `get_closing_entry(self, account, balances, dimensions)` L472
  - `get_closing_entries_for_closing_account(self)` L490
  - `is_first_period_closing_voucher(self)` L497
  - `cancel_gl_entries(self)` L508
  - `get_gle_count_against_current_pcv(self)` L524
- `process_gl_and_closing_entries(doc)` L531
- `process_cancellation(voucher_type, voucher_no)` L539
- `run_and_record_failure(pcv_name, title, method, *args)` L547
- `delete_closing_entries(voucher_no)` L561
- `get_period_start_end_date(fiscal_year, company)` [W] L569
- `get_previous_closed_period_in_current_year(fiscal_year, company)` L583
- `has_balance(balances)` L597

### erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry
- **class POSClosingEntry**(StatusUpdater) L16
  - `validate(self)` L54
  - `validate_duplicate_pos_invoices(self)` L64
  - `validate_pos_invoices(self)` L79
  - `get_payment_reconciliation_details(self)` [W] L118
  - `before_submit(self)` L125
  - `validate_session_invoices_are_included(self)` L128
  - `on_submit(self)` L148
  - `on_cancel(self)` L156
  - `retry(self)` [W] L160
  - `update_opening_entry(self, for_cancel=False)` L173
- `get_cashiers(doctype, txt, searchfield, start, page_len, filters)` [W] L182
- `get_pos_invoices(start, end, pos_profile, user)` [W] L195
- `get_session_invoices(start, end, pos_profile, user)` L206
- `make_closing_entry_from_opening(opening_entry)` L225
- `get_change_payment_row(rows, change_account)` — Choose the payment row that supplied change for this invoice. L308

### erpnext.accounts.doctype.pos_closing_entry_detail.pos_closing_entry_detail
- **class POSClosingEntryDetail**(Document) L8

### erpnext.accounts.doctype.pos_closing_entry_taxes.pos_closing_entry_taxes
- **class POSClosingEntryTaxes**(Document) L8

### erpnext.accounts.doctype.pos_customer_group.pos_customer_group
- **class POSCustomerGroup**(Document) L8

### erpnext.accounts.doctype.pos_field.pos_field
- **class POSField**(Document) L9

### erpnext.accounts.doctype.pos_invoice.pos_invoice
- **class PartialPaymentValidationError**(frappe.ValidationError) L31
- **class ProductBundleStockValidationError**(frappe.ValidationError) L35
- **class POSInvoice**(SalesInvoice) L39
  - `validate(self)` L202
  - `before_submit(self)` L238
  - `on_submit(self)` L242
  - `validate_mandatory_pos_fields(self)` L268
  - `before_cancel(self)` L299
  - `on_cancel(self)` L318
  - `update_status_of_return_against(self)` L339
  - `delink_serial_and_batch_bundle(self)` L343
  - `submit_serial_batch_bundle(self, table_name)` L354
  - `check_phone_payments(self)` L363
  - `validate_pos_opening_entry(self)` L382
  - `validate_stock_availablility(self)` L394
  - `validate_item_stock(self, row, required_qty, available_qty)` L425
  - `validate_bundle_stock(self, row, components, required_qty, available_qty, keys_to_check)` L445
  - `validate_serialised_or_batched_item(self)` L469
  - `validate_return_items_qty(self)` L490
  - `validate_mode_of_payment(self)` L529
  - `validate_change_account(self)` L533
  - `set_pos_paid_amount(self)` L545
  - `validate_change_amount(self)` L554
  - `validate_payment_amount(self)` L570
  - `validate_company_with_pos_company(self)` L585
  - `validate_loyalty_transaction(self)` L593
  - `validate_full_payment(self)` L608
  - `set_status(self, update=False, status=None, update_modified=True)` L629
  - `set_pos_fields(self, for_validate=False)` — Set retail related fields from POS Profiles L679
  - `set_missing_values(self, for_validate=False)` [W] L772
  - `reset_mode_of_payments(self)` [W] L804
  - `create_payment_request(self)` [W] L811
  - `get_new_payment_request(self, mop)` L830
  - `get_existing_payment_request(self, pay)` L852
- `get_stock_availability(item_code, warehouse)` [W] L873
- `get_bundle_availability(bundle_item_code, warehouse)` L919
- `get_bin_qty(item_code, warehouse)` L936
- `get_bin_data(item_code, warehouse)` L941
- `is_negative_stock_allowed_in_pos(item_code, reserved_stock)` L953
- `get_pos_reserved_qty(item_code, warehouse)` L960
- `get_pos_reserved_qty_map(item_codes, warehouses)` L964
- `get_pos_reserved_qty_from_table(child_table, qty_column, item_codes, warehouses)` L973
- `get_active_bundle_items(item_codes)` L992
- `get_required_stock_qty(rows, bundle_items)` L1010
- `get_available_stock_qty(required_qty)` L1019
- `get_stock_item_details(item_codes)` L1034
- `is_stock_check_needed(item, has_reserved_stock)` L1043
- `make_sales_return(source_name, target_doc=None)` [W] L1048
- `make_merge_log(invoices)` [W] L1055
- `add_return_modes(doc, pos_profile)` L1091
- `item_query(doctype, txt, searchfield, start, page_len, filters, as_dict=False)` [W] L1111
- `get_permitted_pos_profile(condition)` L1119
- `get_item_group(pos_profile)` L1135

### erpnext.accounts.doctype.pos_invoice_item.pos_invoice_item
- **class POSInvoiceItem**(Document) L9

### erpnext.accounts.doctype.pos_invoice_merge_log.pos_invoice_merge_log
- **class POSInvoiceMergeLog**(Document) L24
  - `validate(self)` L48
  - `validate_duplicate_pos_invoices(self)` L53
  - `validate_customer(self)` L68
  - `validate_customer_group(self)` L81
  - `validate_pos_invoice_status(self)` L105
  - `on_submit(self)` L143
  - `on_cancel(self)` L162
  - `process_merging_into_sales_invoice(self, data)` L171
  - `process_merging_into_credit_notes(self, data)` L193
  - `distinguish_return_pos_invoices(self, data, sales_invoice_doc=None)` L219
  - `merge_pos_invoice_into(self, invoice, data)` L238
  - `get_new_sales_invoice(self)` L388
  - `update_pos_invoices(self, invoice_docs, sales_invoice='', credit_notes=None)` L397
  - `serial_and_batch_bundle_reference_for_pos_invoice(self)` L410
  - `delink_serial_and_batch_bundle(self)` L416
  - `get_serial_and_batch_bundles(self)` L430
  - `get_consolidated_credit_notes(self)` L448
  - `cancel_linked_invoices(self, credit_notes)` L460
- `set_summed_amounts(invoice, data, fieldnames)` L469
- `update_item_wise_tax_detail(consolidate_tax_row, tax_row)` L474
- `get_reversed_rows(return_against)` — Rows of the consolidated sales these returns reverse, keyed by the POS invoice row. L493
- `get_all_unconsolidated_invoices()` L516
- `get_invoice_customer_map(pos_invoices)` L538
- `split_invoices_by_accounting_dimension(pos_invoices)` L552
- `consolidate_pos_invoices(pos_invoices=None, closing_entry=None)` L574
- `unconsolidate_pos_invoices(closing_entry)` L588
- `split_invoices(invoices)` — Keep returns before later sales that can consume the returned stock. L601
- `create_merge_logs(invoice_by_customer, closing_entry=None)` L616
- `cancel_merge_logs(merge_logs, closing_entry=None)` L669
- `set_closing_entry_status_after_failure(closing_entry, status, error_message)` L707
- `enqueue_job(job, **kwargs)` L718
- `check_scheduler_status()` L744
- `get_error_message(message)` L749

### erpnext.accounts.doctype.pos_invoice_reference.pos_invoice_reference
- **class POSInvoiceReference**(Document) L9

### erpnext.accounts.doctype.pos_item_group.pos_item_group
- **class POSItemGroup**(Document) L8

### erpnext.accounts.doctype.pos_opening_entry.pos_opening_entry
- **class POSOpeningEntry**(StatusUpdater) L12
  - `validate(self)` L38
  - `validate_pos_profile_and_cashier(self)` L44
  - `validate_cashier_of_pos_profile(self)` L65
  - `validate_balance_details(self)` L79
  - `validate_payment_method_account(self)` L96
  - `on_submit(self)` L115
  - `on_cancel(self)` L118

### erpnext.accounts.doctype.pos_opening_entry_detail.pos_opening_entry_detail
- **class POSOpeningEntryDetail**(Document) L9

### erpnext.accounts.doctype.pos_payment_method.pos_payment_method
- **class POSPaymentMethod**(Document) L9

### erpnext.accounts.doctype.pos_profile.pos_profile
- **class POSProfile**(Document) L17
  - `validate(self)` L72
  - `validate_accounting_dimensions(self)` L82
  - `validate_disabled(self)` L100
  - `validate_default_profile(self)` L115
  - `validate_all_link_fields(self)` L141
  - `validate_write_off_settings(self)` L155
  - `validate_duplicate_groups(self)` L174
  - `validate_payment_methods(self)` L189
  - `on_update(self)` L218
  - `on_trash(self)` L221
  - `set_defaults(self, include_current_pos=True)` L224
- `get_item_groups(pos_profile)` L243
- `get_permitted_nodes(group_type)` L265
- `get_child_nodes(group_type, root)` L281
- `pos_profile_query(doctype, txt, searchfield, start, page_len, filters)` [W] L292

### erpnext.accounts.doctype.pos_profile_user.pos_profile_user
- **class POSProfileUser**(Document) L8

### erpnext.accounts.doctype.pos_search_fields.pos_search_fields
- **class POSSearchFields**(Document) L9

### erpnext.accounts.doctype.pos_settings.pos_settings
- **class POSSettings**(Document) L49
  - `validate(self)` L65
  - `validate_duplicate_invoice_fields(self)` L71
  - `validate_invoice_fields(self)` L80
  - `validate_duplicate_pos_search_fields(self)` L100
  - `validate_pos_search_fields(self)` L110
- `is_valid_invoice_field(df)` L133
- `get_searchable_item_fields()` L137
- `get_search_field_option(df)` L145
- `get_pos_search_field_options()` [W] L151

### erpnext.accounts.doctype.pricing_rule.pricing_rule
- **class PricingRule**(Document) L43
  - `validate(self)` L153
  - `validate_duplicate_apply_on(self)` L171
  - `validate_template_with_variant(self, item_codes)` L185
  - `validate_mandatory(self)` L200
  - `validate_applicable_for_selling_or_buying(self)` L243
  - `validate_min_max_qty(self)` L263
  - `validate_min_max_amt(self)` L267
  - `validate_recursion(self)` L271
  - `cleanup_fields_value(self)` L283
  - `validate_rate_or_discount(self)` L317
  - `validate_max_discount(self)` L328
  - `validate_price_list_with_currency(self)` L335
  - `validate_dates(self)` L341
  - `validate_condition(self)` L347
  - `validate_mixed_with_recursion(self)` L355
- `apply_pricing_rule(args, doc=None)` [W] — args = { L364
- `update_pricing_rule_uom(pricing_rule, args)` L423
- `get_pricing_rule_for_item(args, doc=None, for_validate=False)` L435
- `update_args_for_pricing_rule(args)` L639
- `get_pricing_rule_details(args, pricing_rule)` L667
- `apply_price_discount_rule(pricing_rule, item_details, args)` L679
- `apply_pricing_rule_margin(pricing_rule, item_details, args)` L742
- `remove_pricing_rule_for_item(pricing_rules, item_details, item_code=None, rate=None)` [W] L765
- `remove_pricing_rules(item_list)` [W] L812
- `validate_pricing_context(ctx: frappe._dict)` — Authorise the transaction, parties and price lists that a client-supplied pricing context  L829
- `validate_pricing_parties(ctx: frappe._dict)` L848
- `validate_pricing_price_lists(ctx: frappe._dict, doctype: str)` L855
- `fits_price_list_side(ctx: frappe._dict, price_list: str, side: str)` L874
- `is_return_against_price_list(ctx: frappe._dict, price_list: str, side: str)` L890
- `set_transaction_type(pricing_ctx: frappe._dict)` L914
- `make_pricing_rule(doctype, docname)` [W] L934
- `get_item_uoms(doctype, txt, searchfield, start, page_len, filters)` [W] L946

### erpnext.accounts.doctype.pricing_rule.utils
- **class MultiplePricingRuleConflict**(frappe.ValidationError) L20
- `get_pricing_rules(args, doc=None)` L27
- `sorted_by_priority(pricing_rules, args, doc=None)` L78
- `filter_pricing_rule_based_on_condition(pricing_rules, doc=None)` L98
- `apply_multiple_pricing_rules(pricing_rules)` L191
- `get_other_conditions(conditions, values, args)` L248
- `filter_pricing_rules(args, pricing_rules, doc=None)` L290
- `validate_quantity_and_amount_for_suggestion(args, qty, amount, item_code, transaction_type)` L372
- `filter_pricing_rules_for_qty_amount(qty, rate, pricing_rules, args=None)` L410
- `if_all_rules_same(pricing_rules, fields)` L447
- `apply_internal_priority(pricing_rules, field_set, args)` L458
- `get_qty_and_rate_for_mixed_conditions(doc, pr_doc, args)` L471
- `get_qty_and_rate_for_other_item(doc, pr_doc, pricing_rules, row_item)` L499
- `get_qty_amount_data_for_cumulative(pr_doc, doc, items=None)` L525
- `apply_pricing_rule_on_transaction(doc)` L576
- `get_transaction_pricing_rules(doc)` — Transaction level pricing rules are tracked as rows without an item in the pricing rules t L668
- `set_transaction_pricing_rules(doc, applied_rules)` L712
- `is_transaction_discount_changed(doc)` — Check if the user has changed the discount in this save L725
- `remove_transaction_discount(doc, pricing_rules)` — Reset the discount set by a transaction level pricing rule which is no longer applicable L739
- `remove_free_item(doc)` L757
- `get_applied_pricing_rules(pricing_rules)` L763
- `get_product_discount_rule(pricing_rule, item_details, args=None, doc=None)` L773
- `apply_pricing_rule_for_free_items(doc, pricing_rule_args)` L833
- `get_pricing_rule_items(pr_doc, other_items=False)` L855
- `validate_coupon_code(coupon_name, customer=None)` L874
- `update_coupon_code_count(coupon_name, transaction_type)` L887

### erpnext.accounts.doctype.pricing_rule_brand.pricing_rule_brand
- **class PricingRuleBrand**(Document) L8

### erpnext.accounts.doctype.pricing_rule_detail.pricing_rule_detail
- **class PricingRuleDetail**(Document) L8

### erpnext.accounts.doctype.pricing_rule_item_code.pricing_rule_item_code
- **class PricingRuleItemCode**(Document) L8

### erpnext.accounts.doctype.pricing_rule_item_group.pricing_rule_item_group
- **class PricingRuleItemGroup**(Document) L8

### erpnext.accounts.doctype.process_deferred_accounting.process_deferred_accounting
- **class ProcessDeferredAccounting**(Document) L17
  - `validate(self)` L35
  - `validate_account_company(self)` L41
  - `on_submit(self)` L53
  - `on_cancel(self)` L60

### erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation
- **class ProcessPaymentReconciliation**(Document) L14
  - `validate(self)` L41
  - `validate_receivable_payable_account(self)` L45
  - `validate_bank_cash_account(self)` L54
  - `before_save(self)` L63
  - `on_submit(self)` L67
  - `on_cancel(self)` L71
- `get_reconciled_count(docname: str | None=None)` [W] L79
- `get_pr_instance(doc: str)` L98
- `is_job_running(job_name: str)` L122
- `pause_job_for_doc(docname: str | None=None)` [W] L127
- `trigger_job_for_doc(docname: str | None=None)` [W] — Trigger background job L137
- `trigger_reconciliation_for_queued_docs()` — Will be called from Cron Job L189
- `reconcile_based_on_filters(doc: None | str=None)` — Identify current state of document and execute next tasks in background L238
- `get_next_allocation(log: str)` L304
- `fetch_and_allocate(doc: str)` — Fetch Invoices and Payments based on filters applied. FIFO ordering is used for allocation L332
- `reconcile(doc: None | str=None)` L389
- `check_multi_currency(pr_doc)` L514
- `is_any_doc_running(for_filter: str | dict | None=None)` [W] L546

### erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.process_payment_reconciliation_log.process_payment_reconciliation_log
- **class ProcessPaymentReconciliationLog**(Document) L8

### erpnext.accounts.doctype.process_payment_reconciliation_log_allocations.process_payment_reconciliation_log_allocations
- **class ProcessPaymentReconciliationLogAllocations**(Document) L8

### erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher
- **class ProcessPeriodClosingVoucher**(Document) L20
  - `validate(self)` L42
  - `validate_processing(self, statuses)` L54
  - `validate_parent_pcv(self)` L64
  - `populate_processing_tables(self)` L78
  - `get_dates(self, start, end)` L82
  - `generate_pcv_dates(self)` L85
  - `generate_opening_balances_dates(self)` L99
  - `on_submit(self)` L115
  - `on_cancel(self)` L118
- `initialize_parallel_threads(docname: str)` L122
- `start_pcv_processing(docname: str)` [W] L167
- `pause_pcv_processing(docname: str)` [W] L177
- `cancel_pcv_processing(docname: str)` [W] L196
- `resume_pcv_processing(docname: str)` [W] L214
- `update_default_dimensions(dimension_fields, gl_entry, dimension_values)` L237
- `get_gle_for_pl_account(pcv, acc, balances, dimensions)` L242
- `get_gle_for_closing_account(pcv, dimension_balance, dimensions)` L274
- `schedule_next_date(docname: str)` [W] L303
- `make_dict_json_compliant(dimension_wise_balance)` — convert tuple -> str L375
- `get_consolidated_gles(balances, report_type)` L389
- `get_gl_entries(docname)` — Calculate total closing balance of all P&L accounts across PCV start and end date L398
- `calculate_balance_sheet_balance(docname)` — Calculate total closing balance of all P&L accounts across PCV start and end date. L430
- `get_p_l_closing_entries(pl_gles, pcv)` L449
- `get_bs_closing_entries(dimension_wise_balance, pcv)` L465
- `get_closing_account_closing_entry(closing_account_gle, pcv)` L475
- `summarize_and_post_ledger_entries(docname)` L482
- `get_closing_entry(pcv, account, balances, dimensions)` L511
- `get_dimensions()` L531
- `get_dimension_key(res)` L541
- `build_dimension_wise_balance_dict(gl_entries)` L545
- `process_individual_date(docname: str, row_name, date, report_type, parentfield)` L592

### erpnext.accounts.doctype.process_period_closing_voucher_detail.process_period_closing_voucher_detail
- **class ProcessPeriodClosingVoucherDetail**(Document) L8
- `on_doctype_update()` L29

### erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts
- **class ProcessStatementOfAccounts**(Document) L25
  - `validate(self)` L84
  - `validate_account(self)` L130
  - `validate_company_for_table(self, doctype)` L142
- `get_report_pdf(doc, consolidated=True)` L168
- `get_statement_dict(doc, get_statement_dict=False)` L182
- `set_ageing(doc, entry)` L225
- `get_common_filters(doc)` L248
- `get_gl_filters(doc, entry, tax_id, presentation_currency)` L260
- `get_ar_filters(doc, entry)` L278
- `get_html(doc, filters, entry, col, res, ageing)` L298
- `get_customers_based_on_territory_or_customer_group(customer_collection, collection_name)` L345
- `get_customers_based_on_sales_person(sales_person)` L367
- `get_recipients_and_cc(customer, doc)` L392
- `get_context(customer, doc)` L412
- `fetch_customers(customer_collection, collection_name, primary_mandatory)` [W] L424
- `get_customer_emails(customer_name, primary_mandatory, billing_and_primary=True)` [W] — Returns first email from Contact Email table as a Billing email L464
- `download_statements(document_name)` [W] L512
- `send_emails(document_name, from_scheduler=False, posting_date=None)` [W] L523
- `send_auto_email()` [W] L583

### erpnext.accounts.doctype.process_statement_of_accounts_cc.process_statement_of_accounts_cc
- **class ProcessStatementOfAccountsCC**(Document) L8

### erpnext.accounts.doctype.process_statement_of_accounts_customer.process_statement_of_accounts_customer
- **class ProcessStatementOfAccountsCustomer**(Document) L9

### erpnext.accounts.doctype.process_subscription.process_subscription
- **class ProcessSubscription**(Document) L11
  - `on_submit(self)` L25
  - `process_all_subscription(self)` L28
  - `get_subscriptions(self)` L38
- `create_subscription_process(subscription: str | None=None, posting_date: DateTimeLikeObject | None=None)` — Create a new Process Subscription document L46

### erpnext.accounts.doctype.promotional_scheme.promotional_scheme
- **class TransactionExists**(frappe.ValidationError) L76
- **class PromotionalScheme**(Document) L80
  - `validate(self)` L148
  - `validate_applicable_for(self)` L159
  - `validate_overlapping_slabs(self)` L167
  - `validate_pricing_rules(self)` L189
  - `get_invalid_pricing_rules(self)` L217
  - `on_update(self)` L238
  - `remove_pricing_rules_of_deleted_slabs(self)` L252
  - `validate_mixed_with_recursion(self)` L272
  - `update_pricing_rules(self, pricing_rules)` L281
  - `on_trash(self)` L303
- `are_slabs_conflicting(slab, other_slab)` L308
- `are_warehouses_distinct(warehouse, other_warehouse)` L328
- `are_price_lists_distinct(slab, other_slab)` L337
- `are_ranges_overlapping(min_value, max_value, other_min_value, other_max_value)` L351
- `raise_for_transaction_exists(name)` L356
- `get_linked_pricing_rules(pricing_rules)` L364
- `get_pricing_rules(doc, rules=None)` L386
- `get_pricing_rule_docname(row: dict, applicable_for: str | None=None, applicable_for_value: str | None=None)` L449
- `prepare_pricing_rule(args, doc, child_doc, discount_fields, d, docname=None, applicable_for=None, value=None)` L463
- `set_args(args, pr, doc, child_doc, discount_fields, child_doc_fields)` L480
- `get_args_for_pricing_rule(doc)` L505

### erpnext.accounts.doctype.promotional_scheme.promotional_scheme_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.promotional_scheme_price_discount.promotional_scheme_price_discount
- **class PromotionalSchemePriceDiscount**(Document) L8

### erpnext.accounts.doctype.promotional_scheme_product_discount.promotional_scheme_product_discount
- **class PromotionalSchemeProductDiscount**(Document) L8

### erpnext.accounts.doctype.psoa_cost_center.psoa_cost_center
- **class PSOACostCenter**(Document) L9

### erpnext.accounts.doctype.psoa_project.psoa_project
- **class PSOAProject**(Document) L9

### erpnext.accounts.doctype.purchase_invoice.purchase_invoice
- **class WarehouseMissingError**(frappe.ValidationError) L67
- **class PurchaseInvoice**(BuyingController) L74
  - `onload(self)` L263
  - `before_save(self)` L271
  - `invoice_is_blocked(self)` L275
  - `validate(self)` L278
  - `reset_receipt_qty(self)` — Clear qty left over from Update Stock once it is turned off. L339
  - `set_percentage_received(self)` L349
  - `validate_exchange_rate_with_purchase_receipt(self)` L360
  - `get_receipts_billed_through_order(self, stock_items)` L402
  - `validate_invoice_hold(self)` L440
  - `validate_closed_purchase_receipts(self)` L447
  - `validate_release_date(self)` L463
  - `validate_cash(self)` L467
  - `create_remarks(self)` L476
  - `set_missing_values(self, for_validate=False)` L486
  - `validate_credit_to_acc(self)` L510
  - `check_on_hold_or_closed_status(self)` L538
  - `validate_with_previous_doc(self)` L549
  - `validate_warehouse(self, for_validate=True)` L582
  - `validate_item_code(self)` L596
  - `set_expense_account(self, for_validate=False)` L601
  - `validate_expense_account(self)` L748
  - `set_against_expense_account(self, force=False)` L753
  - `force_set_against_expense_account(self)` L761
  - `po_required(self)` L765
  - `pr_required(self)` L786
  - `validate_write_off_account(self)` L808
  - `validate_write_off_cost_center(self)` L822
  - `check_prev_docstatus(self)` L833
  - `update_status_updater_args(self)` L849
  - `validate_purchase_receipt_if_update_stock(self)` L910
  - `validate_for_repost(self)` L921
  - `before_submit(self)` L928
  - `on_submit(self)` L931
  - `on_update_after_submit(self)` L981
  - `make_gl_entries(self, gl_entries=None, from_repost=False)` L994
  - `cancel_provisional_entries(self)` L1015
  - `update_supplier_outstanding(self, update_outstanding)` L1037
  - `get_gl_entries(self, warehouse_account=None)` L1049
  - `check_asset_cwip_enabled(self)` L1078
  - `make_supplier_gl_entry(self, gl_entries)` L1087
  - `add_supplier_gl_entry(self, gl_entries, base_grand_total, grand_total, against_account=None, remarks=None, skip_merge=False)` L1103
  - `make_item_gl_entries(self, gl_entries)` L1134
  - `get_provisional_accounts(self)` L1444
  - `make_provisional_gl_entry(self, gl_entries, item)` L1490
  - `update_gross_purchase_amount_for_linked_assets(self, item)` L1523
  - `make_rejected_warehouse_gl_entry(self, gl_entries, item, voucher_wise_stock_value, warehouse_account)` — Book the material the invoice moved into the rejected warehouse. L1546
  - `get_transit_stock_value(self, item, voucher_wise_stock_value)` — Stock value an internal transfer took out of the in-transit warehouse, negative for a retu L1588
  - `make_stock_adjustment_entry(self, gl_entries, item, voucher_wise_stock_value, account_currency)` L1602
  - `make_tax_gl_entries(self, gl_entries)` L1721
  - `make_internal_transfer_gl_entries(self, gl_entries)` L1820
  - `make_gl_entries_for_tax_withholding(self, gl_entries)` — Tax withholding amount is not part of supplier invoice. L1838
  - `make_payment_gl_entries(self, gl_entries)` L1863
  - `make_write_off_gl_entry(self, gl_entries)` L1910
  - `make_gle_for_rounding_adjustment(self, gl_entries)` L1955
  - `on_cancel(self)` L2006
  - `update_project(self)` L2068
  - `validate_supplier_invoice(self)` L2071
  - `update_billing_status_in_pr(self, update_modified=True)` L2102
  - `update_billing_status_in_receipts_on_po_lines(self, updated_pr: set, update_modified: bool)` — Order invoices are spread over every receipt on the line, so billing by qty can shift on a L2147
  - `get_already_billed_amount(self, reference_names, item_ref_dn, based_on)` — Qty billing counts each receipt row's invoiced qty the way the receipt's billing status do L2160
  - `get_pr_details_billed_amt(self)` L2168
  - `on_recurring(self, reference_doc, auto_repeat_doc)` L2186
  - `block_invoice(self, hold_comment: str | None=None, release_date: DateTimeLikeObject | None=None)` [W] L2191
  - `unblock_invoice(self)` [W] L2200
  - `change_release_date(self, release_date: DateTimeLikeObject | None=None)` [W] L2205
  - `validate_block_invoice(self)` L2216
  - `set_tax_withholding(self)` L2223
  - `allocate_advance_tds(self, tax_withholding_details, advance_taxes)` L2281
  - `update_advance_tax_references(self, cancel=0)` L2306
  - `set_status(self, update=False, status=None, update_modified=True)` L2319
- `get_purchase_document_details(doc)` L2359
- `get_list_context(context=None)` L2396
- `make_regional_gl_entries(gl_entries, doc)` L2412
- `make_debit_note(source_name, target_doc=None)` [W] L2417
- `make_stock_entry(source_name, target_doc=None)` [W] L2424
- `make_inter_company_sales_invoice(source_name, target_doc=None)` [W] L2442
- `make_purchase_receipt(source_name, target_doc=None, args=None)` [W] L2449

### erpnext.accounts.doctype.purchase_invoice.purchase_invoice_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.purchase_invoice_advance.purchase_invoice_advance
- **class PurchaseInvoiceAdvance**(Document) L8

### erpnext.accounts.doctype.purchase_invoice_item.purchase_invoice_item
- **class PurchaseInvoiceItem**(Document) L8

### erpnext.accounts.doctype.purchase_taxes_and_charges.purchase_taxes_and_charges
- **class PurchaseTaxesandCharges**(Document) L8

### erpnext.accounts.doctype.purchase_taxes_and_charges_template.purchase_taxes_and_charges_template
- **class PurchaseTaxesandChargesTemplate**(Document) L14
  - `validate(self)` L35
  - `autoname(self)` L39

### erpnext.accounts.doctype.purchase_taxes_and_charges_template.purchase_taxes_and_charges_template_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger
- **class RepostAccountingLedger**(Document) L22
  - `validate(self)` L50
  - `validate_repost_preconditions(self)` — The checks a repost queued days ago could have outlived, re-run before it touches L54
  - `validate_for_deferred_accounting(self)` L60
  - `validate_for_closed_fiscal_year(self)` L65
  - `validate_vouchers(self)` L92
  - `validate_no_duplicate_vouchers(self)` L108
  - `validate_vouchers_are_submitted(self)` L114
  - `on_discard(self)` L137
  - `get_existing_ledger_entries(self)` L140
  - `generate_preview_data(self)` L156
  - `generate_preview(self)` [W] L176
  - `on_submit(self)` L202
  - `before_cancel(self)` L205
  - `on_cancel(self)` L208
  - `start_repost(self)` [W] L216
- `repost(repost_doc_name: str, commit: bool=True)` — Repost every voucher of the document, one transaction at a time. L289
- `get_allowed_types_from_settings(child_doc: bool=False)` L445
- `get_child_docs(doc: list)` L466
- `validate_docs_for_deferred_accounting(sales_docs, purchase_docs)` L476
- `validate_docs_for_voucher_types(doc_voucher_types)` L506
- `get_repost_allowed_types(doctype, txt, searchfield, start, page_len, filters)` [W] L527

### erpnext.accounts.doctype.repost_accounting_ledger_items.repost_accounting_ledger_items
- **class RepostAccountingLedgerItems**(Document) L8

### erpnext.accounts.doctype.repost_accounting_ledger_settings.repost_accounting_ledger_settings
- **class RepostAccountingLedgerSettings**(Document) L13
  - `validate(self)` L27
  - `update_property_for_accounting_dimension(self)` L30
- `set_allow_on_submit_for_dimension_fields(doctypes)` L39

### erpnext.accounts.doctype.repost_allowed_types.repost_allowed_types
- **class RepostAllowedTypes**(Document) L8

### erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger
- `repost_ple_for_voucher(voucher_type, voucher_no, gle_map=None)` L16
- `start_payment_ledger_repost(docname=None)` [W] — Repost Payment Ledger Entries for Vouchers through Background Job L24
- **class RepostPaymentLedger**(Document) L56
  - `before_validate(self)` L83
  - `load_vouchers_based_on_filters(self)` L87
  - `get_vouchers(self)` L93
  - `set_status(self)` L113
  - `on_submit(self)` L117
- `execute_repost_payment_ledger(docname)` [W] — Repost Payment Ledger Entries by background job. L123

### erpnext.accounts.doctype.repost_payment_ledger_items.repost_payment_ledger_items
- **class RepostPaymentLedgerItems**(Document) L8

### erpnext.accounts.doctype.sales_invoice.sales_invoice
- **class SalesInvoice**(SellingController) L75
  - `set_indicator(self)` — Set indicator for portal L278
  - `validate(self)` L296
  - `validate_accounts(self)` L399
  - `validate_for_repost(self)` L404
  - `validate_fixed_asset(self)` L411
  - `validate_asset_sale_date(self, item)` L459
  - `validate_item_cost_centers(self)` L468
  - `validate_income_account(self)` L478
  - `set_tax_withholding(self)` L483
  - `before_save(self)` L515
  - `before_submit(self)` L519
  - `on_submit(self)` L522
  - `validate_pos_return(self)` L604
  - `validate_pos_paid_amount(self)` L617
  - `check_if_consolidated_invoice(self)` L621
  - `get_pos_closing_entry_of_consolidated_invoice(self)` L632
  - `before_cancel(self)` L654
  - `on_cancel(self)` L661
  - `update_status_updater_args(self)` L729
  - `check_credit_limit(self)` L771
  - `unlink_sales_invoice_from_timesheets(self)` L792
  - `set_missing_values(self, for_validate=False)` [W] L805
  - `update_time_sheet(self, sales_invoice)` L838
  - `update_time_sheet_detail(self, timesheet, args, sales_invoice)` L849
  - `on_update_after_submit(self)` L870
  - `set_paid_amount(self)` L889
  - `set_account_for_mode_of_payment(self)` [W] L908
  - `validate_time_sheets_are_submitted(self)` L914
  - `set_pos_fields(self, for_validate=False)` — Set retail related fields from POS Profiles L950
  - `get_company_abbr(self)` L1040
  - `validate_debit_to_acc(self)` L1043
  - `clear_unallocated_mode_of_payments(self)` L1078
  - `validate_with_previous_doc(self)` L1087
  - `unlink_rate_adjustment_from_orders(self)` — A rate adjustment re-prices billed rows, so it must not bill their orders or delivery note L1131
  - `validate_closed_delivery_notes(self)` L1140
  - `validate_delivery_note_rows_billed_by_invoice(self)` L1154
  - `set_against_income_account(self)` — Set against account for debit to account L1176
  - `force_set_against_income_account(self)` L1184
  - `add_remarks(self)` L1188
  - `validate_auto_set_posting_time(self)` L1198
  - `so_dn_required(self)` — check in manage account if sales order / delivery note required or not. L1205
  - `get_rows_without_delivery_note(self)` — Sales Order rows that never reach a Delivery Note: drop-ship rows. L1229
  - `validate_proj_cust(self)` — check for does customer belong to same project as entered.. L1242
  - `validate_pos(self)` L1253
  - `validate_warehouse(self)` L1266
  - `validate_delivery_note(self)` L1277
  - `allow_write_off_only_on_pos(self)` L1285
  - `validate_write_off_account(self)` L1289
  - `validate_account_for_change_amount(self)` L1296
  - `validate_dropship_item(self)` L1300
  - `update_current_stock(self)` L1306
  - `update_packing_list(self)` L1319
  - `set_billing_hours_and_amount(self)` — Fill rows from their time logs; a row without one gets its timesheet's unbilled logs. L1329
  - `fill_from_time_log(self, row, time_logs: list, exchange_rates: dict)` L1350
  - `replace_with_time_logs(self, row, time_logs: list, exchange_rates: dict)` L1355
  - `link_time_log(self, row, time_logs: list)` — Bill a row's own amount against the only unbilled log of its timesheet. L1373
  - `update_timesheet_billing_for_project(self)` L1385
  - `is_auto_fetch_timesheet_enabled(self)` [W] L1398
  - `add_timesheet_data(self)` [W] L1402
  - `get_timesheet_row(self, time_log, exchange_rates: dict)` L1411
  - `get_billing_amount(self, time_log, exchange_rates: dict)` — Time log billing amount in the invoice currency; `exchange_rates` keeps each rate for the  L1424
  - `calculate_billing_amount_for_timesheet(self)` L1441
  - `get_warehouse(self)` L1448
  - `set_income_account_for_fixed_assets(self)` L1470
  - `check_prev_docstatus(self)` L1483
  - `process_asset_depreciation(self)` L1497
  - `set_asset_disposal_values(self)` — Store the asset values the sale or return entries are built from, so a repost reproduces t L1508
  - `depreciate_asset_on_sale(self)` — Depreciate asset on sale or cancellation of return sales invoice L1524
  - `get_note_for_asset_sale(self, asset)` L1535
  - `restore_asset(self)` — Restore asset on return or cancellation of original sales invoice L1542
  - `get_note_for_asset_return(self, asset)` L1557
  - `update_asset(self)` — Update asset status, disposal date and asset activity on sale or return sales invoice L1569
  - `get_disposal_date(self)` L1593
  - `make_gl_entries(self, gl_entries=None, from_repost=False)` L1601
  - `get_gl_entries(self, warehouse_account=None)` L1642
  - `make_customer_gl_entry(self, gl_entries)` L1671
  - `make_tax_gl_entries(self, gl_entries)` L1713
  - `make_internal_transfer_gl_entries(self, gl_entries)` L1744
  - `make_item_gl_entries(self, gl_entries, deferred_return_items=None)` L1762
  - `get_item_income_account(self, item, deferred_return_items=None)` L1814
  - `get_deferred_return_items(self)` L1828
  - `get_gl_entries_for_fixed_asset(self, item, gl_entries)` L1873
  - `enable_discount_accounting(self)` L1903
  - `set_asset_status(self, asset)` L1911
  - `make_loyalty_point_redemption_gle(self, gl_entries)` L1919
  - `make_pos_gl_entries(self, gl_entries)` L1953
  - `get_payment_to_net_change_from(self)` L2010
  - `make_gle_for_change_amount(self, gl_entries)` L2019
  - `make_write_off_gl_entry(self, gl_entries)` L2061
  - `make_gle_for_rounding_adjustment(self, gl_entries)` L2117
  - `update_billing_status_in_dn(self, update_modified=True)` L2170
  - `on_recurring(self, reference_doc, auto_repeat_doc)` L2196
  - `update_project(self)` L2204
  - `verify_payment_amount_is_positive(self)` L2215
  - `verify_payment_amount_is_negative(self)` L2220
  - `make_loyalty_point_entry(self)` L2226
  - `delete_loyalty_point_entry(self)` L2268
  - `set_loyalty_program_tier(self)` L2293
  - `get_returned_amount(self)` L2302
  - `apply_loyalty_points(self)` L2315
  - `set_status(self, update=False, status=None, update_modified=True)` L2357
- `get_total_in_party_account_currency(doc)` L2404
- `is_overdue(doc, total)` L2412
- `get_discounting_status(sales_invoice)` L2438
- `validate_inter_company_party(doctype, party, company, inter_company_reference)` L2462
- `get_inter_company_counterpart(doctype: str)` — Return the counterpart doctype and the field both documents use to reference each other. L2507
- `update_linked_doc(doctype, name, inter_company_reference)` L2517
- `unlink_inter_company_doc(doctype, name, inter_company_reference)` L2523
- `get_list_context(context=None)` L2538
- `get_bank_cash_account(mode_of_payment, company)` [W] L2554
- `check_mode_of_payment_permission(mode_of_payment)` L2562
- `get_mode_of_payment_account(mode_of_payment, company)` L2572
- `make_maintenance_schedule(source_name, target_doc=None)` [W] L2587
- `make_delivery_note(source_name, target_doc=None)` [W] L2604
- `make_sales_return(source_name, target_doc=None)` [W] L2655
- `get_inter_company_details(doc, doctype)` L2661
- `get_internal_party(parties, link_doctype, doc)` L2698
- `validate_inter_company_transaction(doc, doctype)` L2722
- `validate_no_counterpart_sales_invoice(purchase_invoice)` — Purchase Invoice rows link no Sales Invoice rows, so its header link marks it as already i L2739
- `make_inter_company_purchase_invoice(source_name, target_doc=None)` [W] L2750
- `make_regional_gl_entries(gl_entries, doc)` L2755
- `make_inter_company_transaction(doctype, source_name, target_doc=None)` L2759
- `validate_not_made_from_counterpart(source_doc, target_doctype, received_items)` — A document made from its counterpart links it, but the counterpart rows link none of its r L2980
- `clear_item_tax_template_of_other_company(item, company)` L2995
- `get_received_items(reference_name: str, doctype: str, reference_fieldname: str)` [W] L3004
- `get_inter_company_items(doctype, filters, reference_fieldname, fields)` — Items of the submitted documents matching `filters`, and of their returns for Purchase Inv L3040
- `set_purchase_references(doc)` L3064
- `update_pi_items(doc, detail_field, parent_field, sales_item_map, purchase_item_map, parent_child_map, warehouse_map)` L3097
- `update_pr_items(doc, sales_item_map, purchase_item_map, parent_child_map, warehouse_map)` L3117
- `get_delivery_note_details(internal_reference)` L3124
- `get_sales_invoice_details(internal_reference)` L3132
- `get_pd_details(doctype, sd_detail_map, sd_detail_field)` L3151
- `update_taxes(doc, party=None, party_type=None, company=None, doctype=None, party_address=None, company_address=None, shipping_address_name=None, master_doctype=None)` L3170
- `update_address(doc, address_field, address_display_field, address_name)` L3197
- `get_loyalty_programs(customer: str)` [W] — sets applicable loyalty program to the customer or returns a list of applicable programs L3208
- `create_invoice_discounting(source_name, target_doc=None)` [W] L3227
- `update_multi_mode_option(doc, pos_profile)` L3247
- `get_all_mode_of_payments(doc)` L3284
- `get_mode_of_payments_info(mode_of_payments, company)` L3295
- `get_mode_of_payment_info(mode_of_payment, company)` L3317
- `create_dunning(source_name, target_doc=None, ignore_permissions=False)` [W] L3329
- `check_if_return_invoice_linked_with_payment_entry(self)` L3393
- `get_stored_asset_disposal_values(item)` — Asset values stored on the row at submit, so a repost does not pick up later changes to th L3437

### erpnext.accounts.doctype.sales_invoice.sales_invoice_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.sales_invoice_advance.sales_invoice_advance
- **class SalesInvoiceAdvance**(Document) L8

### erpnext.accounts.doctype.sales_invoice_item.sales_invoice_item
- **class SalesInvoiceItem**(Document) L8

### erpnext.accounts.doctype.sales_invoice_payment.sales_invoice_payment
- **class SalesInvoicePayment**(Document) L8

### erpnext.accounts.doctype.sales_invoice_timesheet.sales_invoice_timesheet
- **class SalesInvoiceTimesheet**(Document) L8

### erpnext.accounts.doctype.sales_partner_item.sales_partner_item
- **class SalesPartnerItem**(Document) L8

### erpnext.accounts.doctype.sales_taxes_and_charges.sales_taxes_and_charges
- **class SalesTaxesandCharges**(Document) L8

### erpnext.accounts.doctype.sales_taxes_and_charges_template.sales_taxes_and_charges_template
- **class SalesTaxesandChargesTemplate**(Document) L19
  - `validate(self)` L40
  - `autoname(self)` L43
  - `set_missing_values(self)` L48
- `valdiate_taxes_and_charges_template(doc)` L54
- `validate_disabled(doc)` L79
- `validate_for_tax_category(doc)` L84

### erpnext.accounts.doctype.sales_taxes_and_charges_template.sales_taxes_and_charges_template_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.share_balance.share_balance
- **class ShareBalance**(Document) L10
  - `validate(self)` L32
  - `on_trash(self)` L35

### erpnext.accounts.doctype.share_transfer.share_transfer
- **class ShareDontExists**(ValidationError) L13
- **class ShareTransfer**(Document) L17
  - `on_submit(self)` L45
  - `on_cancel(self)` L100
  - `validate(self)` L157
  - `basic_validations(self)` L175
  - `share_exists(self, shareholder)` L210
  - `folio_no_validation(self)` L226
  - `autoname_folio(self, shareholder, is_company=False)` L246
  - `remove_shares(self, shareholder)` L255
  - `return_share_balance_entry(self, from_no, to_no, rate)` L311
  - `get_shareholder_doc(self, shareholder)` L322
  - `get_company_shareholder(self)` L331
- `make_jv_entry(company, account, amount, payment_account, credit_applicant_type, credit_applicant, debit_applicant_type, debit_applicant)` [W] L349

### erpnext.accounts.doctype.share_type.share_type
- **class ShareType**(Document) L8

### erpnext.accounts.doctype.share_type.share_type_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.shareholder.shareholder
- **class Shareholder**(Document) L14
  - `onload(self)` — Load address and contacts in `__onload` L34
  - `validate(self)` L38
  - `on_trash(self)` L59
  - `before_save(self)` L68
  - `has_submitted_share_transfers(self)` L72

### erpnext.accounts.doctype.shareholder.shareholder_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.shipping_rule.shipping_rule
- **class OverlappingConditionError**(frappe.ValidationError) L15
- **class FromGreaterThanToError**(frappe.ValidationError) L19
- **class ManyBlankToValuesError**(frappe.ValidationError) L23
- **class ShippingRule**(Document) L27
  - `validate(self)` L54
  - `validate_account_company(self)` L60
  - `validate_from_to_values(self)` L72
  - `apply(self, doc)` — Apply shipping rule on given doc. Called from accounts controller L102
  - `get_shipping_amount_from_rules(self, value)` L133
  - `validate_countries(self, doc)` L140
  - `add_shipping_rule_to_tax_table(self, doc, shipping_amount)` L155
  - `sort_shipping_rule_conditions(self)` — Sort Shipping Rule Conditions based on increasing From Value L193
  - `validate_overlapping_shipping_rule_conditions(self)` L199

### erpnext.accounts.doctype.shipping_rule.shipping_rule_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.shipping_rule_condition.shipping_rule_condition
- **class ShippingRuleCondition**(Document) L10

### erpnext.accounts.doctype.shipping_rule_country.shipping_rule_country
- **class ShippingRuleCountry**(Document) L8

### erpnext.accounts.doctype.south_africa_vat_account.south_africa_vat_account
- **class SouthAfricaVATAccount**(Document) L8

### erpnext.accounts.doctype.subscription.subscription
- **class InvoiceCancelled**(frappe.ValidationError) L32
- **class InvoiceNotCancelled**(frappe.ValidationError) L36
- **class Subscription**(Document) L43
  - `before_insert(self)` L87
  - `update_subscription_period(self, date: DateTimeLikeObject | None=None)` — Subscription period is the period to be billed. This method updates the L91
  - `get_current_invoice_start(self, date: DateTimeLikeObject | None=None)` — This returns the date of the beginning of the current billing period. L108
  - `get_current_invoice_end(self, date: DateTimeLikeObject | None=None)` — This returns the date of the end of the current billing period. L127
  - `validate_plans_billing_cycle(billing_cycle_data: list[dict[str, str]])` — Makes sure that all `Subscription Plan` in the `Subscription` have the L169
  - `get_billing_cycle_and_interval(self)` — Returns a dict representing the billing interval and cycle for this `Subscription`. L177
  - `get_billing_cycle_data(self)` — Returns dict contain the billing cycle data. L194
  - `set_subscription_status(self, posting_date: DateTimeLikeObject | None=None)` — Sets the status of the `Subscription` L221
  - `is_trialling(self)` — Returns `True` if the `Subscription` is in trial period. L240
  - `period_has_passed(end_date: DateTimeLikeObject, posting_date: DateTimeLikeObject | None=None)` — Returns true if the given `end_date` has passed L247
  - `get_status_for_past_grace_period(self)` L259
  - `is_past_grace_period(self, posting_date: DateTimeLikeObject | None=None)` — Returns `True` if the grace period for the `Subscription` has passed L268
  - `current_invoice_is_past_due(self, posting_date: DateTimeLikeObject | None=None)` — Returns `True` if the current generated invoice is overdue L278
  - `invoice_document_type(self)` L288
  - `validate(self)` L291
  - `validate_party_billing_currency(self)` — Subscription should be of the same currency as the Party's default billing currency or com L304
  - `validate_trial_period(self)` — Runs sanity checks on trial period dates for the `Subscription` L334
  - `validate_end_date(self)` L348
  - `validate_to_follow_calendar_months(self)` L357
  - `generate_invoice(self, from_date: DateTimeLikeObject | None=None, to_date: DateTimeLikeObject | None=None, posting_date: DateTimeLikeObject | None=None)` — Creates a `Invoice` for the `Subscription`, updates `self.invoices` and L369
  - `create_invoice(self, from_date: DateTimeLikeObject | None=None, to_date: DateTimeLikeObject | None=None, posting_date: DateTimeLikeObject | None=None)` — Creates a `Invoice`, submits it and returns it L382
  - `get_items_from_plans(self, plans: list[dict[str, str]], prorate: int=0, to_date: DateTimeLikeObject | None=None)` — Returns the `Item`s linked to `Subscription Plan` L490
  - `process(self, posting_date: DateTimeLikeObject | None=None)` [W] — To be called by task periodically. It checks the subscription and takes appropriate action L559
  - `can_generate_new_invoice(self, posting_date: DateTimeLikeObject | None=None)` L589
  - `is_current_invoice_generated(self, _current_start_date: DateTimeLikeObject | None=None, _current_end_date: DateTimeLikeObject | None=None)` L609
  - `current_invoice(self)` — Adds property for accessing the current_invoice L627
  - `get_current_invoice(self)` — Returns the most recent generated invoice. L633
  - `cancel_subscription_at_period_end(self)` — Called when `Subscription.cancel_at_period_end` is truthy L648
  - `invoices(self)` L656
  - `is_paid(invoice: Document)` — Return `True` if the given invoice is paid L664
  - `has_outstanding_invoice(self)` — Returns `True` if the most recent invoice for the `Subscription` is not paid L670
  - `cancel_subscription(self)` [W] — This sets the subscription as cancelled. It will stop invoices from being generated L684
  - `restart_subscription(self, posting_date: DateTimeLikeObject | None=None)` [W] — This sets the subscription as active. The subscription will be made to be like a new L707
  - `force_fetch_subscription_updates(self)` [W] — Process Subscription and create Invoices even if current date doesn't lie between current_ L722
- `is_prorate()` L744
- `get_prorata_factor(period_end: DateTimeLikeObject, period_start: DateTimeLikeObject, is_prepaid: int | None=None)` L748
- `get_plan_dimensions(plan: str, company: str | None=None, party_type: str | None=None)` [W] — Resolve a plan's accounting dimensions, falling back to the plan item's company defaults. L762
- `get_item_dimension(item_code: str, dimension: str, company: str | None, party_type: str | None)` L777
- `process_all(subscription: list, posting_date: DateTimeLikeObject | None=None)` — Task to updates the status of all `Subscription` apart from those that are cancelled L794

### erpnext.accounts.doctype.subscription_invoice.subscription_invoice
- **class SubscriptionInvoice**(Document) L8

### erpnext.accounts.doctype.subscription_plan.subscription_plan
- **class SubscriptionPlan**(Document) L14
  - `validate(self)` L36
  - `validate_interval_count(self)` L39
- `get_plan_rate(plan, quantity=1, customer=None, start_date=None, end_date=None, prorate_factor=1, party=None)` [W] L45
- `get_prorate_factor(start_date, end_date)` L87

### erpnext.accounts.doctype.subscription_plan.subscription_plan_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.subscription_plan_detail.subscription_plan_detail
- **class SubscriptionPlanDetail**(Document) L8

### erpnext.accounts.doctype.subscription_settings.subscription_settings
- **class SubscriptionSettings**(Document) L8

### erpnext.accounts.doctype.supplier_group_item.supplier_group_item
- **class SupplierGroupItem**(Document) L8

### erpnext.accounts.doctype.supplier_item.supplier_item
- **class SupplierItem**(Document) L8

### erpnext.accounts.doctype.tax_category.tax_category
- **class TaxCategory**(Document) L8

### erpnext.accounts.doctype.tax_category.tax_category_dashboard
- `get_data()` L4

### erpnext.accounts.doctype.tax_rule.tax_rule
- **class IncorrectCustomerGroup**(frappe.ValidationError) L21
- **class IncorrectSupplierType**(frappe.ValidationError) L25
- **class ConflictingTaxRule**(frappe.ValidationError) L29
- **class TaxRule**(Document) L33
  - `validate(self)` L72
  - `validate_tax_template(self)` L77
  - `validate_filters(self)` L92
- `get_party_details(party, party_type, args=None)` [W] L145
- `get_tax_rule_party_details(party, party_type, args=None)` L161
- `get_party_address_names(party, party_type, args=None)` L165
- `get_address_details(billing_address_name=None, shipping_address_name=None)` L179
- `get_address_fields(address_name, prefix)` L190
- `get_tax_template(posting_date, args)` — Get matching tax rule L201

### erpnext.accounts.doctype.tax_withheld_vouchers.tax_withheld_vouchers
- **class TaxWithheldVouchers**(Document) L8

### erpnext.accounts.doctype.tax_withholding_account.tax_withholding_account
- **class TaxWithholdingAccount**(Document) L8

### erpnext.accounts.doctype.tax_withholding_category.tax_withholding_category
- **class TaxWithholdingCategory**(Document) L15
  - `validate(self)` L37
  - `validate_dates(self)` L42
  - `validate_companies_and_accounts(self)` L56
  - `validate_thresholds(self)` L72
- `get_party_details(inv)` L82
- `get_party_tax_withholding_details(inv, tax_withholding_category=None)` L101
- `get_cost_center(inv)` L183
- `get_tax_withholding_details(tax_withholding_category, posting_date, company)` L192
- `get_tax_withholding_rates(tax_withholding, posting_date)` L218
- `get_tax_row_for_tcs(inv, tax_details, tax_amount, tax_deducted)` L227
- `get_tax_row_for_tds(tax_details, tax_amount)` L257
- `get_lower_deduction_certificate(company, posting_date, tax_details, pan_no)` L268
- `get_tax_amount(party_type, parties, inv, tax_details, posting_date, pan_no=None)` L285
- `is_tax_deducted_on_the_basis_of_inv(vouchers)` L369
- `get_invoice_vouchers(parties, tax_details, company, party_type='Supplier')` L381
- `get_payment_entry_vouchers(parties, tax_details, company, party_type='Supplier')` L477
- `get_advance_vouchers(parties, company=None, from_date=None, to_date=None, party_type='Supplier')` — Use Payment Ledger to fetch unallocated Advance Payments L491
- `get_taxes_deducted_on_advances_allocated(inv, tax_details)` L522
- `get_deducted_tax(taxable_vouchers, tax_details)` L546
- `get_advance_tax_across_fiscal_year(tax_deducted_on_advances, tax_details)` — Only applies for Taxes deducted on Advance Payments L561
- `get_tds_amount(ldc, parties, inv, tax_details, voucher_wise_amount)` L571
- `get_tcs_amount(parties, inv, tax_details, vouchers, adv_vouchers)` L653
- `get_advance_adjusted_in_invoice(inv)` L720
- `get_invoice_total_without_tcs(inv, tax_details)` L728
- `get_limit_consumed(ldc, parties, created_before=None)` L735
- `is_return_against_invoice(inv)` L750
- `get_tax_amount_on_return(inv, tax_details, parties: list, pan_no: str | None)` — Reverse a debit note at the certificate rate applied on the original invoice, up to the L759
- `get_certificate_amount_to_reverse(inv, tax_details, parties: list, pan_no: str | None)` — Rate of the certificate valid on the original invoice's date, and the amount of the origin L769
- `get_lower_deduction_amount(current_amount, limit_consumed, certificate_limit, rate, tax_details)` L797
- `is_valid_certificate(ldc, posting_date, limit_consumed)` L807
- `normal_round(number)` — Rounds a number to the nearest integer. L815

### erpnext.accounts.doctype.tax_withholding_category.tax_withholding_category_dashboard
- `get_data()` L1

### erpnext.accounts.doctype.tax_withholding_rate.tax_withholding_rate
- **class TaxWithholdingRate**(Document) L8

### erpnext.accounts.doctype.territory_item.territory_item
- **class TerritoryItem**(Document) L8

### erpnext.accounts.doctype.transaction_deletion_record_details.transaction_deletion_record_details
- **class TransactionDeletionRecordDetails**(Document) L8

### erpnext.accounts.doctype.unreconcile_payment.unreconcile_payment
- **class UnreconcilePayment**(Document) L25
  - `validate(self)` L45
  - `validate_voucher_permissions(self)` L52
  - `before_submit(self)` L61
  - `set_allocations_from_ledger(self)` L64
  - `get_allocations_from_payment(self)` [W] L83
  - `add_references(self)` L90
  - `on_submit(self)` L96
  - `cancel_legacy_return_exchange_journal(self)` L116
  - `get_legacy_return_exchange_journals(self, journal, invoice_row, return_row)` L175
  - `validate_legacy_return_exchange_journal(self, journal, invoice_row, return_row, legacy_journals)` L211
- `doc_has_references(doctype: str | None=None, docname: str | None=None)` [W] L257
- `get_linked_payments_for_doc(company: str | None=None, doctype: str | None=None, docname: str | None=None)` [W] L292
- `get_linked_advances(company, docname)` L361
- `create_unreconcile_doc_for_selection(selections=None)` [W] L387

### erpnext.accounts.doctype.unreconcile_payment_entries.unreconcile_payment_entries
- **class UnreconcilePaymentEntries**(Document) L8
