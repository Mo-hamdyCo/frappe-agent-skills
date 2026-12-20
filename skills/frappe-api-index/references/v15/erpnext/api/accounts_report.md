# API: accounts.report

### erpnext.accounts.report.account_balance.account_balance
- `execute(filters=None)` L11
- `get_columns(filters)` L18
- `get_conditions(filters)` L47
- `get_data(filters)` L62
- `get_year_start_date(report_date: str, company: str)` L87

### erpnext.accounts.report.accounts_payable.accounts_payable
- `execute(filters=None)` L8

### erpnext.accounts.report.accounts_payable_summary.accounts_payable_summary
- `execute(filters=None)` L10

### erpnext.accounts.report.accounts_receivable.accounts_receivable
- `execute(filters=None)` L42
- **class ReceivablePayableReport**() L50
  - `run(self, args)` L72
  - `set_defaults(self)` L81
  - `get_data(self)` L107
  - `fetch_ple_in_buffered_cursor(self)` L138
  - `fetch_ple_in_unbuffered_cursor(self)` L150
  - `build_voucher_dict(self, ple)` L162
  - `init_voucher_balance(self, ple)` L182
  - `get_invoices(self, ple)` L206
  - `init_subtotal_row(self, party)` L216
  - `get_currency_fields(self)` L223
  - `get_voucher_balance(self, ple)` L234
  - `update_voucher_balance(self, ple)` L291
  - `update_sub_total_row(self, row, party)` L327
  - `append_subtotal_row(self, party)` L335
  - `build_data(self)` L343
  - `append_row(self, row)` L396
  - `set_invoice_details(self, row)` L410
  - `set_delivery_notes(self, row)` L424
  - `build_delivery_note_map(self)` L429
  - `get_invoice_details(self)` L465
  - `set_party_details(self, row)` L528
  - `allocate_outstanding_based_on_payment_terms(self, row)` L540
  - `get_payment_terms(self, row)` L553
  - `get_advance_in_report_currency(self, invoice, company_currency)` — The invoice's total advance is in the party account currency. L596
  - `append_payment_term(self, row, d, term, company_currency)` L608
  - `is_historical_report(self)` L647
  - `allocate_closing_to_term(self, row, term, key)` L650
  - `allocate_extra_payments_or_credits(self, row)` L660
  - `get_future_payments(self)` L676
  - `get_future_payments_from_payment_entry(self)` L686
  - `get_future_payments_from_journal_entry(self)` L715
  - `allocate_future_payments(self, row)` L766
  - `get_return_entries(self)` L794
  - `set_ageing(self, row)` L816
  - `get_ageing_data(self, entry_date, row)` L835
  - `prepare_ple_query(self)` L849
  - `get_sales_invoices_or_customers_based_on_sales_person(self)` L898
  - `get_invoices_based_on_sales_partner(self)` L918
  - `prepare_conditions(self)` L934
  - `add_user_permission_filters(self)` L958
  - `get_cost_center_conditions(self)` L976
  - `add_common_filters(self)` L980
  - `add_customer_filters(self)` L1007
  - `exclude_employee_transaction(self)` L1042
  - `add_supplier_filters(self)` L1045
  - `add_payment_term_template_filters(self, dtype)` L1068
  - `add_accounting_dimensions_filters(self)` L1103
  - `is_invoice(self, ple)` L1121
  - `get_party_details(self, party)` L1125
  - `get_columns(self)` L1143
  - `add_column(self, label, fieldname=None, fieldtype='Currency', options=None, width=120)` L1269
  - `setup_ageing_columns(self)` L1281
  - `get_chart_data(self)` L1296
  - `get_exchange_rate_revaluations(self)` L1310
- `get_party_group_with_children(party, party_groups)` L1328
- `get_nested_set_children(doctype, values)` L1335

### erpnext.accounts.report.accounts_receivable_summary.accounts_receivable_summary
- `execute(filters=None)` L15
- **class AccountsReceivableSummary**(ReceivablePayableReport) L24
  - `run(self, args)` L25
  - `get_data(self, args)` L33
  - `get_party_total(self, args)` L77
  - `get_unallocated_credit(self, row: frappe._dict)` — Credit left on a non invoice voucher after settling its own debit. L97
  - `init_party_total(self, row)` L104
  - `set_party_details(self, row)` L124
  - `get_columns(self)` L136
  - `get_gl_balance(self)` L206
  - `get_party_accounts(self)` L228

### erpnext.accounts.report.asset_depreciation_ledger.asset_depreciation_ledger
- `execute(filters=None)` L12
- `get_data(filters)` L18
- `get_finance_book_filters(filters)` L103
- `get_depreciation_before_from_date(filters_data, or_filters_data, from_date)` — Net depreciation booked per asset before the From Date, for the selected finance book. L122
- `get_cost_adjustments(filters, or_filters_data, assets_details)` — Revaluations and capitalised repairs posted to the fixed asset account of each asset, excl L139
- `get_repair_stock_entries(common_filters: list, or_filters_data: list, assets: list)` — Stock consumed in asset repairs, which is posted against the Stock Entry instead of the as L160
- `get_fixed_asset_entries(filters_data: list, or_filters_data: list)` L185
- `get_cost_adjustment_till(cost_adjustments: list, date)` L204
- `get_assets_details(assets)` L208
- `get_columns()` L230

### erpnext.accounts.report.asset_depreciations_and_balances.asset_depreciations_and_balances
- `execute(filters=None)` L19
- `get_data(filters)` L27
- `get_group_by_asset_category_data(filters)` L34
- `get_asset_categories_for_grouped_by_category(filters)` L83
- `get_assets_for_grouped_by_category(filters)` L162
- `get_finance_book_condition(filters)` — GL rows with no finance book, plus the selected book or else the company's default book. L247
- `get_asset_value_adjustment_map_by_category(filters)` L255
- `get_group_by_asset_data(filters)` L284
- `get_asset_details_for_grouped_by_category(filters)` L326
- `get_permitted_assets(asset_details: list)` — Keep only the assets the user may read. L407
- `get_assets_for_grouped_by_asset(filters)` L417
- `get_asset_value_adjustment_map(filters)` L502
- `get_value_adjustment_columns()` — Fixed asset GL rows other than the disposal entry, summed before the period, till its end  L531
- `get_adjustment_sum(condition: str, alias: str)` L557
- `apply_value_adjustments(row, adjustments: dict)` — Add value adjustments to the opening value, to the period, and to the value of assets disp L561
- `get_columns(filters)` L571

### erpnext.accounts.report.balance_sheet.balance_sheet
- `execute(filters=None)` L28
- `get_provisional_profit_loss(asset, liability, equity, period_list, company, currency=None, consolidated=False)` L109
- `set_provisional_profit_loss_labels(provisional_profit_loss: dict, currency: str)` L153
- `get_unclosed_profit_loss(opening_balance, provisional_profit_loss, period_list, currency)` — Row for profit or loss of earlier years not yet closed, taken out of the provisional profi L164
- `check_opening_balance(asset, liability, equity)` L184
- `get_total_row(rows: list)` — The total row, which add_total_row follows with a blank row. L201
- `get_report_summary(period_list, asset, liability, equity, provisional_profit_loss, currency, filters, consolidated=False)` L206
- `get_chart_data(filters, chart_columns, asset, liability, equity, currency)` L255
- `execute_snapshot_report(filters)` L291

### erpnext.accounts.report.bank_clearance_summary.bank_clearance_summary
- `execute(filters=None)` L15
- `get_columns()` L27
- `get_entries(filters)` L58
- `get_entries_for_bank_clearance_summary(filters)` L76
- `get_pos_entries(filters: dict)` L160
- `get_amount_in_bank_currency(bank_account: str, invoice: Table, amount: Field, base_amount: Field)` — Invoice amount as posted to the bank: the base amount unless the bank is in the invoice cu L187

### erpnext.accounts.report.bank_reconciliation_statement.bank_reconciliation_statement
- `execute(filters=None)` L16
- `get_columns()` L63
- `get_entries(filters)` L113
- `get_entries_for_bank_reconciliation_statement(filters)` L125
- `get_journal_entries(filters)` L139
- `get_payment_entries(filters)` L171
- `get_purchase_invoices(filters)` L205
- `get_pos_entries(filters)` L238
- `get_amounts_not_reflected_in_system(filters)` L270
- `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement(filters)` L282
- `get_amount_in_bank_currency(filters: dict, amount: Field, base_amount: Field)` — Invoice amount as posted to the bank: the base amount when the bank is in company currency L347
- `get_balance_row(label, amount, account_currency)` L354

### erpnext.accounts.report.billed_items_to_be_received.billed_items_to_be_received
- `execute(filters=None)` L14
- `get_data(report_filters)` L22
- `get_received_as_on(as_on_date)` — Qty received per invoice row by receipts posted on or before the date. L86
- `get_returned_as_on(as_on_date)` — Qty cancelled and stock sent back per invoice row by debit notes posted on or before the d L101
- `get_receipt_first_received_as_on(as_on_date)` — Qty received per invoice row made from a receipt, as on the date. L142
- `get_billed_through(invoice, invoice_item, billed_qty)` — Running total of qty billed against the receipt row, up to and including this invoice row. L178
- `get_receipt_returns_as_on(as_on_date, linked_by: str, alias: str)` — Qty sent back by receipt returns posted on or before the date. L188
- `get_columns()` L216

### erpnext.accounts.report.budget_variance_report.budget_variance_report
- `execute(filters=None)` L15
- `validate_filters(filters)` L42
- `validate_budget_dimensions(filters)` L46
- `get_final_data(dimension, dimension_items, filters, period_month_ranges, data, DCC_allocation)` L57
- `get_columns(filters)` L92
- `get_cost_centers(filters)` L156
- `get_permitted_dimensions(budget_against: str, dimensions: list)` — Keep only the dimensions the user may read, in their original order. L185
- `get_dimension_target_details(filters)` L194
- `get_target_distribution_details(filters)` L237
- `get_actual_details(name, filters)` L263
- `get_dimension_account_month_map(filters)` L322
- `get_fiscal_years(filters)` L353
- `get_chart_data(filters, columns, data)` L369

### erpnext.accounts.report.calculated_discount_mismatch.calculated_discount_mismatch
- `execute(filters=None)` L27
- `get_columns()` L34
- `get_data()` L70
- `get_transactions_with_discount_percentage(doctype)` L155

### erpnext.accounts.report.cash_flow.cash_flow
- `execute(filters=None)` L24
- `get_cash_flow_accounts()` L145
- `get_row_accounts(company: str, account_type: str)` L180
- `get_row_account_condition(account_type: str)` — SQL condition on Account for the accounts of a cash flow row; uses the %(account_type)s pa L188
- `get_mapped_account_types()` L203
- `get_account_type_based_data(company, account_type, period_list, accumulated_values, filters)` L212
- `get_total_keys(period_list: list[dict], accumulated_values: bool, company: str, consolidated: bool=False)` — Period keys whose values add up to the total. L231
- `get_account_type_based_gl_data(company, filters=None)` L250
- `get_gl_conditions(company, filters)` — Finance book and cost center conditions of the report's filters. L273
- `get_start_date(period, accumulated_values, company)` L294
- `add_total_row_account(out, data, label, period_list, currency, summary_data, filters, consolidated=False)` L306
- `show_opening_and_closing_balance(out, period_list, currency, net_change_in_cash, filters)` L341
- `get_opening_balance(company, period_list, filters)` — Balance of the Cash and Bank accounts before the first period, plus their opening entries. L375
- `get_report_summary(summary_data, currency)` L400
- `get_chart_data(period_list, data, currency)` L409

### erpnext.accounts.report.cheques_and_deposits_incorrectly_cleared.cheques_and_deposits_incorrectly_cleared
- `execute(filters=None)` L15
- `build_data(filters)` L21
- `build_voucher_dict(row: dict)` L26
- `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement(filters)` L39
- `get_paid_purchase_invoices(filters)` L90
- `get_columns()` L114

### erpnext.accounts.report.consolidated_financial_statement.consolidated_financial_statement
- `execute(filters=None)` L46
- `get_balance_sheet_data(fiscal_year, companies, company_columns, filters)` L74
- `prepare_companywise_opening_balance(asset_data, liability_data, equity_data, companies)` L133
- `get_opening_balance(account_name, data, company)` L153
- `get_root_account_name(root_type, company)` L159
- `get_profit_loss_data(fiscal_year, companies, company_columns, filters)` L176
- `get_summary_companies(companies, filters)` — Company columns that can be added up in the summary cards without mixing currencies. L202
- `get_income_expense_data(companies, fiscal_year, filters, translator=None)` L211
- `get_cash_flow_data(fiscal_year, companies, filters)` L222
- `get_translation_difference_row(translator, companies, filters)` — Profit is translated at the transaction rate and cash flows at the closing rate; this row  L295
- `add_cash_flow_total_row(out: list, rows: list, label: str, companies: dict, currency: str, summary_data: dict, filters: dict)` — Total every company column; the summary card shows only the group company when accumulatin L311
- `get_account_type_based_data(account_type, companies, fiscal_year, filters)` L324
- `get_period_dates(fiscal_year, filters)` L339
- `get_company_account_type_amount(company, filters)` L346
- `convert_to_presentation_currency_amount(amount, company, filters)` L355
- `get_column_amount(company, companies, own_amounts, filters)` — Amount for a company column, including its subsidiaries when accumulating into group compa L365
- `convert_to_column_currency(amount, company, column_company, filters)` L377
- `get_company_columns(companies, filters)` L387
- `get_columns(company_columns)` L410
- `get_data(companies, root_type, balance_must_be, fiscal_year, filters=None, ignore_closing_entries=False, translator=None)` L433
- `get_company_currency(filters=None)` L497
- `calculate_values(accounts_by_name, gl_entries_by_account, translator)` L503
- `add_entry_to_columns(account, entry, translator)` L515
- **class CurrencyTranslator**() L529
  - `get_column_companies(self, entry)` L543
  - `get_column_scope(self, company: str)` L546
  - `get_target_currency(self, company: str)` L551
  - `is_opening(self, entry)` L554
  - `translate(self, entry, company: str)` — Debit minus credit of `entry` in the currency of the `company` column. L557
  - `add_profit_and_loss_difference(self)` — Balance Sheet does not fetch income and expense, but their translation difference is in th L575
  - `get_unclosed_from_date(self, company: str)` — Closed income and expense are in retained earnings, which is translated as equity. L583
  - `get_foreign_companies(self)` L602
- `uses_transaction_rate(entry)` L611
- `get_profit_and_loss_totals(company: str, from_date, to_date, filters: dict)` — Income and expense of `company` in the period, per posting date. L615
- `add_translation_reserve_account(accounts, translator)` — Show the reserve as the first child of the equity root. L649
- `accumulate_values_into_parents(accounts, accounts_by_name, companies)` — accumulate children's values in parent accounts L671
- `get_account_heads(root_type, companies, filters)` L691
- `update_parent_account_names(accounts)` — Update parent_account_name in accounts list. L704
- `get_companies(filters)` L730
- `get_subsidiary_companies(company)` L743
- `get_accounts(root_type, companies)` L752
- `prepare_data(accounts, start_date, end_date, balance_must_be, companies, company_currency, filters)` L778
- `set_gl_entries_by_account(from_date, to_date, root_lft, root_rgt, filters, gl_entries_by_account, accounts_by_name, accounts, ignore_closing_entries=False, root_type=None)` — Returns a dict like { "account": [gl entries], ... } L822
- `convert_closing_rate_entries(gl_entries, currency_info)` — Convert balances at the closing rate; `CurrencyTranslator` handles the rest at the transac L916
- `get_account_details(account)` L924
- `validate_entries(key, entry, accounts_by_name, accounts)` L944
- `get_additional_conditions(from_date, ignore_closing_entries, filters, d)` L976
- `add_total_row(out, root_type, balance_must_be, companies, company_currency)` L1002
- `filter_accounts(accounts, depth=10)` L1026

### erpnext.accounts.report.customer_ledger_summary.customer_ledger_summary
- **class PartyLedgerSummaryReport**() L25
  - `run(self, args)` L31
  - `validate_filters(self)` L50
  - `update_hierarchical_filters(self)` L60
  - `get_party_details(self)` — Additional Columns for 'User Permission' based access control L66
  - `get_party_conditions(self, doctype)` L101
  - `get_columns(self)` L142
  - `get_data(self)` L252
  - `get_gl_entries(self)` L325
  - `prepare_conditions(self, query)` L353
  - `get_return_invoices(self)` L391
  - `get_party_adjustment_amounts(self)` L405
- `get_children(doctype, value)` L485
- `execute(filters=None)` L498

### erpnext.accounts.report.deferred_revenue_and_expense.deferred_revenue_and_expense
- **class Deferred_Item**() L15
  - `report_data(self)` — Generate report data for output L48
  - `get_amount(self, entry)` — For a given GL/Journal posting, get balance based on item type L61
  - `get_item_total(self)` — Helper method - calculate booked amount. Includes simulated postings as well L71
  - `calculate_amount(self, start_date, end_date)` — start_date, end_date - datetime.datetime.date L81
  - `calculate_monthly_amount(self, start_date, end_date)` L94
  - `calculate_days_amount(self, start_date, end_date)` L121
  - `make_dummy_gle(self, name, date, amount)` — return - frappe._dict() of a dummy gle entry L134
  - `simulate_future_posting(self)` — simulate future posting by creating dummy gl entries. starts from the last posting date. L147
  - `calculate_item_revenue_expense_for_period(self)` — calculate item postings for each period and update period_total list L171
- **class Deferred_Invoice**() L189
  - `calculate_invoice_revenue_expense_for_period(self)` — calculate deferred revenue/expense for all items in invoice L217
  - `estimate_future(self)` — create dummy GL entries for upcoming months for all items in invoice L233
  - `report_data(self)` — generate report data for invoice, includes invoice total L239
- **class Deferred_Revenue_and_Expense_Report**() L253
  - `get_period_list(self)` — Figure out selected period based on filters L287
  - `get_invoices(self)` — Get all sales and purchase invoices which has deferred revenue/expense items L301
  - `estimate_future(self)` — For all Invoices estimate upcoming postings L378
  - `calculate_revenue_and_expense(self)` — calculate the deferred revenue/expense for all invoices L385
  - `get_columns(self)` L400
  - `generate_report_data(self)` — Generate report data for all invoices. Adds total rows for revenue and expense L432
  - `prepare_chart(self)` L458
  - `run(self, *args, **kwargs)` — Run report and generate data L483
- `execute(filters=None)` L496

### erpnext.accounts.report.delivered_items_to_be_billed.delivered_items_to_be_billed
- `execute(filters=None)` L11
- `get_column()` L18
- `get_args()` L83

### erpnext.accounts.report.dimension_wise_accounts_balance_report.dimension_wise_accounts_balance_report
- `execute(filters=None)` L18
- `get_data(filters, dimension_list)` L31
- `set_gl_entries_by_account(dimension_list, filters, account, gl_entries_by_account)` L77
- `format_gl_entries(gl_entries_by_account, accounts_by_name, dimension_list, dimension_type)` L121
- `prepare_data(accounts, filters, company_currency, dimension_list)` L139
- `accumulate_values_into_parents(accounts, accounts_by_name, dimension_list)` — accumulate children's values in parent accounts L172
- `get_condition(dimension)` L182
- `get_dimensions(filters)` L190
- `get_columns(dimension_list)` L200

### erpnext.accounts.report.financial_ratios.financial_ratios
- `execute(filters=None)` L12
- `setup_filters(filters)` L34
- `get_columns(period_list)` L44
- `get_ratios_data(filters, period_list, years)` L69
- `get_gl_data(filters, period_list, years)` L120
- `add_liquidity_ratios(data, years, current_asset, current_liability, quick_asset)` L155
- `add_solvency_ratios(data, years, total_asset, total_liability, net_sales, cogs, total_income, total_expense)` L171
- `add_turnover_ratios(data, years, period_list, filters, total_asset, net_sales, cogs, direct_expense)` L203
- `update_balances(ratio_dict, total_dict, account_type, year, root_type_data, root_type, net_dict=None, total_net=0)` L231
- `avg_ratio_balance(account_type, period_list, precision, filters)` L265
- `calculate_ratio(value, denominator, precision)` L288

### erpnext.accounts.report.financial_statements
- `get_period_list(from_fiscal_year, to_fiscal_year, period_start_date, period_end_date, filter_based_on, periodicity, accumulated_values=False, company=None, reset_period_on_fy_change=True, ignore_fiscal_year=False, split_on_fiscal_year=False)` — Get a list of dict {"from_date": from_date, "to_date": to_date, "key": key, "label": label L28
- `get_fiscal_year_data(from_fiscal_year, to_fiscal_year)` L122
- `validate_fiscal_year(fiscal_year, from_fiscal_year, to_fiscal_year)` L139
- `validate_dates(from_date, to_date)` L147
- `get_months(start_date, end_date)` L154
- `get_label(periodicity, from_date, to_date)` L159
- `get_data(company, root_type, balance_must_be, period_list, filters=None, accumulated_values=1, only_current_fiscal_year=True, ignore_closing_entries=False, ignore_accumulated_values_for_fy=False, total=True)` L171
- `get_appropriate_currency(company, filters=None)` L233
- `calculate_values(accounts_by_name, gl_entries_by_account, period_list, accumulated_values, ignore_accumulated_values_for_fy)` L240
- `accumulate_values_into_parents(accounts, accounts_by_name, period_list)` — accumulate children's values in parent accounts L270
- `prepare_data(accounts, balance_must_be, period_list, company_currency, accumulated_values)` L284
- `filter_out_zero_value_rows(data, parent_children_map, show_zero_values=False)` L335
- `add_total_row(out, root_type, balance_must_be, period_list, company_currency)` L358
- `get_accounts(company, root_type)` L383
- `filter_accounts(accounts, depth=20)` L394
- `sort_accounts(accounts, is_root=False, key='name')` — Sort root types as Asset, Liability, Equity, Income, Expense L418
- `set_gl_entries_by_account(company, from_date, to_date, filters, gl_entries_by_account, root_lft=None, root_rgt=None, root_type=None, ignore_closing_entries=False, ignore_opening_entries=False, group_by_account=False)` — Returns a dict like { "account": [gl entries], ... } L442
- `get_accounting_entries(doctype, from_date, to_date, filters, root_lft=None, root_rgt=None, root_type=None, ignore_closing_entries=None, period_closing_voucher=None, ignore_opening_entries=False, group_by_account=False)` L513
- `get_account_filter_query(root_lft, root_rgt, root_type, gl_entry)` L580
- `apply_additional_conditions(doctype, query, from_date, ignore_closing_entries, filters)` L594
- `get_cost_centers_with_children(cost_centers)` L649
- `get_columns(periodicity, period_list, accumulated_values=1, company=None, cash_flow=False)` L665
- `get_filtered_list_for_consolidated_report(filters, period_list)` L710
- `compute_growth_view_data(data, columns)` L719
- `compute_margin_view_data(data, columns, accumulated_values, base_row: dict | None)` — Express every row as a percentage of `base_row`, the income total row. L745

### erpnext.accounts.report.general_and_payment_ledger_comparison.general_and_payment_ledger_comparison
- **class General_Payment_Ledger_Comparison**() L14
  - `get_accounts(self)` L24
  - `generate_filters(self)` L47
  - `get_gle(self)` L60
  - `get_ple(self)` L116
  - `compare(self)` L161
  - `get_account_currencies(self)` L186
  - `remove_restricted_parties(self)` L198
  - `get_permitted_parties(self)` L204
  - `generate_data(self)` L217
  - `get_columns(self)` L239
  - `run(self)` L339
- `execute(filters=None)` L352

### erpnext.accounts.report.general_ledger.general_ledger
- `execute(filters=None)` L28
- `validate_filters(filters, account_details)` L56
- `validate_party(filters)` L93
- `set_account_currency(filters)` L102
- `get_result(filters, account_details)` L144
- `get_gl_entries(filters, accounting_dimensions)` L158
- `convert_gl_entries_currency(gl_entries, currency_map, filters)` L220
- `get_conditions(filters)` L232
- `get_party_name_map()` L368
- `get_accounts_with_children(accounts)` L382
- `set_bill_no(gl_entries)` L404
- `get_data_with_opening_closing(filters, account_details, accounting_dimensions, gl_entries)` L410
- `get_totals_dict()` L465
- `get_group_by_fields(group_by: str | None)` L484
- `get_group_by_value(gle: dict, group_by_fields: tuple[str, ...])` L493
- `initialize_gle_map(gl_entries, filters, totals_dict)` L497
- `get_accountwise_gle(filters, accounting_dimensions, gl_entries, gle_map, totals)` L508
- `get_account_type_map(company)` L619
- `get_result_as_list(data, filters)` L627
- `get_supplier_invoice_details()` L645
- `get_balance(row, balance, debit_field, credit_field)` L657
- `get_columns(filters)` L663
- `execute_snapshot_report(filters)` L835
- `get_result_duckdb(filters, account_details, conn)` L870
- `get_gl_entries_duckdb(filters, accounting_dimensions, conn)` L880

### erpnext.accounts.report.gross_and_net_profit_report.gross_and_net_profit_report
- `execute(filters=None)` L14
- `get_revenue(data, period_list, include_in_gross=1)` L120
- `remove_parent_with_no_child(data)` L132
- `adjust_account_totals(data, period_list)` L149
- `set_total(node, value, complete_list, totals)` L164
- `get_profit(gross_income, gross_expense, period_list, company, profit_type, currency=None, consolidated=False)` L176
- `get_net_profit(non_gross_income, gross_income, gross_expense, non_gross_expense, period_list, company, currency=None, consolidated=False)` L204

### erpnext.accounts.report.gross_profit.gross_profit
- `execute(filters=None)` L24
- `get_data_when_grouped_by_invoice(columns, gross_profit_data, filters, group_wise_columns, data)` L180
- `get_data_when_not_grouped_by_invoice(gross_profit_data, filters, group_wise_columns, data)` L242
- `get_columns(group_wise_columns, filters)` L286
- `get_column_names()` L486
- **class GrossProfitGenerator**() L512
  - `process(self)` L534
  - `update_return_invoices(self, row, sales_invoice_item)` L646
  - `get_average_rate_based_on_group_by(self)` L673
  - `set_average_based_on_payment_term_portion(self, new_row, row, invoice_portion, aggr=False)` L714
  - `is_not_invoice_row(self, row)` L722
  - `set_average_rate(self, new_row)` L727
  - `set_average_gross_profit(self, new_row)` L735
  - `get_returned_invoice_items(self)` L748
  - `allocate_legacy_return_items(self)` L785
  - `get_legacy_return_targets(self, source_invoice_items, returned_invoice_items)` L802
  - `allocate_legacy_return_item(self, legacy_item_row, targets, returned_invoice_items)` L814
  - `skip_row(self, row)` L837
  - `get_buying_amount_from_product_bundle(self, row, product_bundle, billed_share=None)` L844
  - `get_buying_amount_from_delivered_bundles(self, row)` — Buying amount of a bundle row delivered by Delivery Notes made from the invoice. L858
  - `get_buying_amount_from_so_delivered_bundles(self, row)` — Buying amount of a bundle row delivered by Delivery Notes linked through the Sales Order. L876
  - `get_billed_share_of_bundle(self, row)` — Share of the delivered bundle qty billed by this invoice row; packed item qty is the deliv L909
  - `calculate_buying_amount_from_sle(self, row, my_sle, sle_positions, voucher, item_code)` L917
  - `get_buying_amount(self, row, item_code)` L930
  - `load_drop_ship_buying_rates(self)` L975
  - `load_drop_ship_order_rates(self, sales_order_items)` — Purchase Order rates for drop-ship rows the supplier has not invoiced yet. L1015
  - `get_drop_ship_buying_amount(self, row)` L1043
  - `get_buying_amount_from_so_dn(self, sales_order, so_detail, item_code)` L1049
  - `get_average_buying_rate(self, row, item_code)` L1070
  - `get_last_purchase_rate(self, item_code, row)` L1099
  - `query_last_purchase_rate(self, item_code, row)` L1106
  - `load_invoice_items(self)` L1135
  - `prepare_invoice_query(self)` L1162
  - `apply_common_filters(self, query, SalesInvoice, SalesInvoiceItem, SalesTeam, Item)` L1248
  - `prepare_vouchers_to_ignore(self)` L1307
  - `get_delivery_notes(self)` L1310
  - `group_items_by_invoice(self)` — Turns list of Sales Invoice Items to a tree of Sales Invoices with their Items as children L1337
  - `get_invoice_row(self, row)` L1364
  - `get_bundle_item_row(self, row, item)` L1396
  - `get_stock_ledger_entries(self, item_code, warehouse)` L1429
  - `get_sle_positions(self, item_code, warehouse)` — Index of the first stock ledger entry of each voucher row. L1460
  - `load_product_bundle(self)` L1472
  - `load_bundle_deliveries(self)` — Bundle rows of Delivery Notes made from the invoices, keyed by the invoice row. L1499
  - `load_non_stock_items(self)` L1558

### erpnext.accounts.report.inactive_sales_items.inactive_sales_items
- `execute(filters=None)` L12
- `get_columns()` L18
- `get_data(filters)` L61
- `get_last_sale(last_sales: dict, item_code: str, territories: set[str])` L96
- `get_sales_details(filters)` L101
- `get_territories(filters)` L146
- `get_items(filters)` L156

### erpnext.accounts.report.invalid_ledger_entries.invalid_ledger_entries
- `execute(filters: dict | None=None)` — Return columns and data for the report. L12
- `get_columns()` — Return columns for the report. L27
- `get_data(filters)` — Return data for the report. L43
- `identify_cancelled_vouchers(active_vouchers: list[dict] | list | None=None)` L54
- `validate_filters(filters: dict | None=None)` L74
- `build_query_filters(filters: dict, voucher_no: Field)` L84
- `get_active_vouchers_for_period(filters: dict | None=None)` L96
- `get_ledger_vouchers(ledger, is_active, voucher_type, voucher_no, filters: dict)` — Return distinct vouchers referenced by the given type/number fields of active ledger rows. L113

### erpnext.accounts.report.item_wise_purchase_register.item_wise_purchase_register
- `execute(filters=None)` L19
- `get_columns(additional_table_columns, filters)` L121
- `apply_conditions(query, pi, pii, filters)` L269
- `get_items(filters, additional_table_columns)` L293
- `get_aii_accounts()` L365
- `get_purchase_receipts_against_purchase_order(item_list)` L369

### erpnext.accounts.report.item_wise_sales_register.item_wise_sales_register
- `execute(filters=None)` L23
- `get_grouped_data(filters: dict, rows: list[tuple[dict, dict]], tax_columns: list[str])` L135
- `get_percent(value: float, grand_total: float)` L167
- `get_income_account(row)` L171
- `get_columns(additional_table_columns, filters)` L180
- `apply_conditions(query, si, sii, sip, filters, additional_conditions=None)` L363
- `apply_order_by_conditions(doctype, query, filters)` L420
- `get_items(filters, additional_query_columns, additional_conditions=None)` L439
- `get_delivery_notes_against_sales_order(item_list)` L523
- `get_grand_total(filters, doctype)` L544
- `get_tax_accounts(item_list, columns, company_currency, doctype='Sales Invoice', tax_doctype='Sales Taxes and Charges')` L557
- `add_item_tax(item_taxes: dict, column_key: str, tax: frappe._dict)` — Add a tax row's share to the item, summing rows that book to the same account. L751
- `get_column_key(account: str, column_keys: dict)` — Return a column key for the account that does not depend on the other accounts in the repo L761
- `has_scrubbed_name_clash(account: str)` L775
- `combine_tax_rates(existing_rate: float | str, rate: float | str)` — Sum rates of tax rows booked to the same account; "NA" if any of them has no rate. L782
- `add_total_row(data, filters, prev_group_by_value, item, total_row_map, group_by_field, subtotal_display_field, grand_total, tax_columns)` L790
- `get_display_value(filters, group_by_field, item)` L839
- `get_group_by_and_display_fields(filters)` L857
- `add_sub_total_row(item, total_row_map, group_by_value, tax_columns)` L871

### erpnext.accounts.report.non_billed_report
- `get_ordered_to_be_billed_data(args, filters=None)` L40
- `deduct_order_billed_later(data: list, order_billed_later: dict[str, float], precision: int)` — Take order-level billing spread on a row after the date out of it, dropping rows it leaves L119
- `exclude_billed_in_full_by_qty(query: QueryBuilder, child_doctype: Table, returned: QueryBuilder, links: frappe._dict, as_on_date: str)` — Drop rows whose qty, net of returns, was fully invoiced on the date, even at a lower rate. L133
- `get_billed_after(links, as_on_date)` — Amount billed per row by invoices posted after the date, to take out of the stored billed_ L148
- `get_billed_against_rows(links: frappe._dict, field: str='amount')` — `field` billed per row by invoices made against it, skipping notes that don't update billi L154
- `get_returned_as_on(doctype, child_tab, links, as_on_date)` — Accepted qty returned per row by returns posted on or before the date. L170
- `get_project_field(doctype, child_doctype, party)` L188

### erpnext.accounts.report.order_billing_as_on
- **class OrderBillingAsOn**() L13
  - `get_billed_later(self)` — Part of each row's billed_amt (in company currency) that order-level billing spread on L26
  - `get_line_billed_later(self, rows: list[frappe._dict], billed: frappe._dict, billed_against_rows: dict)` L43
  - `spread(self, rows: list, amount: float, billed_against_rows: dict, billed_field: str)` — Order-level share of each row when `amount` was billed against the order line. L55
  - `get_order_lines_billed_after(self)` L65
  - `get_billed_against_order_lines(self, order_lines: list[str])` L78
  - `get_billed_against_rows(self, row_names: list[str])` L89
  - `get_billed_query(self, link_field)` — Amount billed per `link_field`, in all and up to the date, skipping notes that don't updat L96
  - `sum_till_date(self, field)` L113
  - `get_rows(self, order_lines: list[str])` — Delivery / receipt rows of the order lines, in the order the billing is spread over them. L116
- **class OrderBillingPool**() L139
  - `take(self, row: frappe._dict, billed: float)` — Same first in, first out fill by amount as update_billed_amount_based_on_so / _po. L145
- `group_by_order_line(rows: list[frappe._dict])` L157

### erpnext.accounts.report.payment_ledger.payment_ledger
- **class PaymentLedger**() L15
  - `init_voucher_dict(self)` L23
  - `build_data(self)` L61
  - `build_conditions(self)` L102
  - `get_data(self)` L154
  - `get_columns(self)` L169
  - `run(self)` L260
- `execute(filters=None)` L273

### erpnext.accounts.report.payment_period_based_on_invoice_date.payment_period_based_on_invoice_date
- `execute(filters=None)` L18
- `validate_filters(filters)` L65
- `get_columns(filters)` L76
- `get_conditions(filters)` L137
- `get_allowed_parties(party_type: str)` — Parties the user is restricted to; the party is a dynamic link, which match conditions ski L170
- `get_entries(filters)` L176
- `get_paid_invoice_entries(filters)` — Payments recorded on the invoice itself: POS sales invoices and paid purchase invoices. L198
- `get_invoice_posting_date_map(filters)` L246

### erpnext.accounts.report.pos_register.pos_register
- `execute(filters=None)` L18
- `get_pos_entries(filters, group_by_field)` — POS sales from POS Invoices and from Sales Invoices made directly at the POS. L55
- `get_invoice_entries(doctype, filters, group_by_field)` L66
- `show_grand_total_once(entries)` — An invoice has a row per payment; keep its grand total on the first so group totals add up L112
- `concat_mode_of_payments(pos_entries)` L122
- `add_subtotal_row(data, group_invoices, group_by_field, group_by_value)` L129
- `validate_filters(filters)` L143
- `get_conditions(filters, p)` L167
- `get_group_by_field(group_by)` L199
- `get_columns(filters)` L214

### erpnext.accounts.report.profit_and_loss_statement.profit_and_loss_statement
- `execute(filters=None)` L28
- `get_report_summary(period_list, periodicity, income, expense, net_profit_loss, currency, filters, consolidated=False)` L91
- `get_net_profit_loss(income, expense, period_list, company, currency=None, consolidated=False)` L144
- `get_chart_data(filters, chart_columns, income, expense, net_profit_loss, currency)` L172
- `execute_snapshot_report(filters)` L209

### erpnext.accounts.report.profitability_analysis.profitability_analysis
- `execute(filters=None)` L24
- `get_accounts_data(based_on, company)` L38
- `get_data(accounts, filters, based_on)` L72
- `calculate_values(accounts, gl_entries_by_account, filters)` L107
- `accumulate_values_into_parents(accounts, accounts_by_name)` L145
- `prepare_data(accounts, filters, total_row, parent_children_map, based_on)` L152
- `get_columns(filters)` L183
- `set_gl_entries_by_account(company, from_date, to_date, based_on, gl_entries_by_account, ignore_closing_entries=False, finance_books=None)` — Returns a dict like { "account": [gl entries], ... } L223
- `get_finance_books(filters)` — Finance books whose entries are included besides those without a book. L275

### erpnext.accounts.report.purchase_invoice_trends.purchase_invoice_trends
- `execute(filters=None)` L8

### erpnext.accounts.report.purchase_register.purchase_register
- `execute(filters=None)` L28
- `get_outstanding_in_company_currency(inv, company_currency)` — Outstanding is in the party account currency. L172
- `get_payable_credit(inv)` — Amount the invoice credits to its payable, rounded like its GL entry. L180
- `is_internal_transfer(inv)` — Transfers within the company post nothing to the payable or to expenses. L191
- `get_in_invoice_payable_debit(inv)` — Amount the invoice settles against its own payable, as in its GL entries. L196
- `get_columns(invoice_list, additional_table_columns, include_payments=False)` — return columns based on filters L205
- `get_account_columns(invoice_list, include_payments)` L352
- `get_invoices(filters, additional_query_columns)` L431
- `get_conditions(filters, query, doctype)` L510
- `get_payments(filters)` L519
- `get_invoice_expense_map(invoice_list)` L531
- `get_internal_invoice_map(invoice_list)` L552
- `get_invoice_tax_map(invoice_list, invoice_expense_map, expense_accounts, include_payments=False)` L570
- `get_invoice_po_pr_map(invoice_list)` L602
- `get_account_details(invoice_list)` L640

### erpnext.accounts.report.received_items_to_be_billed.received_items_to_be_billed
- `execute(filters=None)` L11
- `get_column()` L18
- `get_args()` L83

### erpnext.accounts.report.sales_invoice_trends.sales_invoice_trends
- `execute(filters=None)` L8

### erpnext.accounts.report.sales_partners_commission.sales_partners_commission
- `execute(filters: dict | None=None)` L11
- `get_data(filters: frappe._dict)` L15
- `get_partner_totals(doctype: str, filters: frappe._dict)` — Commission per sales partner from the invoices the user is allowed to read. L29
- `get_row(partner: str, amounts: dict)` L45
- `get_columns()` L51

### erpnext.accounts.report.sales_payment_summary.sales_payment_summary
- `execute(filters=None)` L12
- `get_pos_columns()` L28
- `get_columns(filters)` L41
- `get_pos_sales_payment_data(filters)` L55
- `get_sales_payment_data(filters, columns)` L74
- `get_conditions(filters)` L111
- `get_pos_invoice_data(filters)` L132
- `get_sales_invoice_data(filters)` L169
- `get_mode_of_payments(filters)` L190
- `get_invoices(filters)` L226
- `get_mode_of_payment_details(filters)` L237
- `is_restricted_user()` — Whether the session user may read only some Sales Invoices. L314
- `get_permitted_invoices(filters)` — Submitted Sales Invoices of the period that the session user may read. L321

### erpnext.accounts.report.sales_register.sales_register
- `execute(filters=None)` L28
- `get_receivable_debit(inv)` — Amount the invoice debits to its receivable, rounded like its GL entry. L189
- `get_outstanding_in_company_currency(inv, company_currency)` — Outstanding is in the party account currency. L197
- `get_in_invoice_receivable_credit(inv)` L205
- `get_columns(invoice_list, additional_table_columns, include_payments=False)` — return columns based on filters L213
- `get_account_columns(invoice_list, include_payments)` L383
- `get_invoices(filters, additional_query_columns)` L460
- `get_conditions(filters, query, doctype)` L528
- `get_payments(filters)` L541
- `get_invoice_income_map(invoice_list)` L553
- `get_internal_invoice_map(invoice_list)` L570
- `get_invoice_tax_map(invoice_list, invoice_income_map, income_accounts, include_payments=False)` L588
- `get_invoice_so_dn_map(invoice_list)` L616
- `get_invoice_cc_wh_map(invoice_list)` L651
- `get_mode_of_payments(invoice_list)` L676

### erpnext.accounts.report.share_balance.share_balance
- `execute(filters=None)` L9
- `get_columns(filters)` L55
- `get_all_shares(shareholder)` L66

### erpnext.accounts.report.share_ledger.share_ledger
- `execute(filters=None)` L9
- `get_columns(filters)` L49
- `get_all_transfers(date, shareholder)` L64

### erpnext.accounts.report.supplier_ledger_summary.supplier_ledger_summary
- `execute(filters=None)` L10

### erpnext.accounts.report.tax_withholding_details.tax_withholding_details
- `execute(filters=None)` L14
- `validate_filters(filters)` — Validate if dates are properly set L35
- `get_result(filters, tds_accounts, tax_category_map, net_total_map)` L40
- `remove_rows_of_restricted_parties(rows: list[dict], party_type: str | None)` — Keep only rows whose Customer or Supplier the user can read. L148
- `get_permitted_parties(party_type: str | None, parties: set[str])` L154
- `get_party_pan_map(party_type, party_names)` L161
- `get_gle_map(net_total_map)` L185
- `get_columns(filters)` L216
- `get_tds_docs(filters)` L340
- `get_tds_docs_query(filters, bank_accounts, tds_accounts)` L374
- `get_journal_entry_party_map(journal_entries, party_type)` L415
- `get_doc_info(vouchers, doctype, tax_category_map, net_total_map=None, filters=None)` L431
- `get_tax_rate_map(filters)` L524
- `get_tax_withholding_rates(tax_withholding, posting_date)` L539

### erpnext.accounts.report.tds_computation_summary.tds_computation_summary
- `execute(filters=None)` L12
- `validate_filters(filters)` — Validate if dates are properly set and lie in the same fiscal year L35
- `group_by_party_and_category(data, filters)` L47
- `get_final_result(party_category_wise_map)` L82
- `get_columns(filters)` L90

### erpnext.accounts.report.trial_balance.trial_balance
- `execute(filters=None)` L43
- `validate_company_permission(company: str | None)` — Check role access to Company and the user's User Permissions that apply to Company. L51
- `validate_filters(filters)` L69
- `get_data(filters)` L111
- `get_opening_balances(filters, ignore_is_opening)` L164
- `get_rootwise_opening_balances(filters, report_type, ignore_is_opening)` L172
- `get_opening_balance(doctype, filters, report_type, accounting_dimensions, period_closing_voucher=None, start_date=None, ignore_is_opening=0)` L234
- `calculate_values(accounts, gl_entries_by_account, opening_balances, show_net_values, ignore_is_opening=0)` L350
- `calculate_total_row(data, company_currency, show_group_accounts=True)` L379
- `accumulate_values_into_parents(accounts, accounts_by_name)` L410
- `prepare_data(accounts, filters, parent_children_map, company_currency)` L417
- `get_columns()` L461
- `prepare_opening_closing(row)` L521
- `hide_group_accounts(data)` L536
- `execute_snapshot_report(filters)` L545
- `get_data_duckdb(filters, conn)` L560
- `get_period_gl_entries_duckdb(conn, filters, ignore_is_opening)` L653
- `get_opening_balances_duckdb(conn, filters, ignore_is_opening)` L676

### erpnext.accounts.report.trial_balance_for_party.trial_balance_for_party
- `execute(filters=None)` L20
- `get_data(filters, show_party_name)` L32
- `get_opening_balances(filters, account_filter=None)` L110
- `get_balances_within_period(filters, account_filter=None)` L152
- `get_finance_book_condition(gl_entry, filters)` — Limit entries to the selected and blank finance books, as Trial Balance does. L192
- `toggle_debit_credit(debit, credit)` L207
- `get_columns(filters, show_party_name)` L218
- `is_party_name_visible(filters)` L292

### erpnext.accounts.report.utils
- `validate_mandatory_date_range(filters, from_field='from_date', to_field='to_date')` L23
- `validate_date_range(filters, from_field='from_date', to_field='to_date')` L35
- `get_currency(filters)` — Returns a dictionary containing currency information. The keys of the dict are L46
- `convert(value, from_, to, date)` — convert `value` from `from_` to `to` on `date` L82
- `get_rate_as_at(date, from_currency, to_currency)` — Gets exchange rate as at `date` for `from_currency` - `to_currency` exchange rate. L96
- `throw_missing_exchange_rate(date: DateTimeLikeObject, from_currency: str, to_currency: str)` L120
- `convert_to_presentation_currency(gl_entries, currency_info, filters=None, use_account_currency: bool=False)` — Take a list of GL Entries and change the 'debit' and 'credit' values to currencies L134
- `get_appropriate_company(filters)` L191
- `get_invoiced_item_gross_margin(sales_invoice=None, item_code=None, company=None, with_item_data=False)` L200
- `get_query_columns(report_columns)` L222
- `get_values_for_columns(report_columns, report_row)` L238
- `get_party_details(party_type, party_list)` L251
- `get_taxes_query(invoice_list, doctype, parenttype)` L266
- `get_journal_entries(filters, args)` L289
- `get_payment_entries(filters, args)` L328
- `set_party_ledger_amounts(payment_entries, party, party_account)` — Set each entry's debit and credit to the party account, in company currency, from its GL. L380
- `apply_common_conditions(filters, query, doctype, child_doctype=None, payments=False)` L402
- `get_with_descendants(doctype: str, name: str)` — The tree node and all nodes under it. L458
- `get_advance_taxes_and_charges(invoice_list)` L463
- `filter_invoices_based_on_dimensions(filters, query, parent_doc)` L485
- `get_opening_row(party_type, party, from_date, company)` L499
- `has_gl_entry_restrictions()` — Snapshot reports read a DuckDB copy that cannot apply the user's GL Entry permission condi L520

### erpnext.accounts.report.voucher_wise_balance.voucher_wise_balance
- `execute(filters=None)` L12
- `get_columns()` L23
- `get_data(filters)` L55
- `apply_filters(query, filters, gle)` L72
