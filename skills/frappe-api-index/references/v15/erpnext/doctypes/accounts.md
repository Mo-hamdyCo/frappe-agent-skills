# DocTypes: Accounts
(`*` = mandatory, `→` = Link/Table target)

## Account [is_tree]
account_name:Data*, account_number:Data, is_group:Check, company:Link→Company*, root_type:Select(|Asset|Liability|Income|Expense|Equity), report_type:Select(|Balance Sheet|Profit and Loss), account_currency:Link→Currency, parent_account:Link→Account*, account_type:Select(|Accumulated Depreciation|Asset Received But Not Billed|Bank|Cash|Chargeable|Cap), tax_rate:Float, freeze_account:Select(No|Yes), balance_must_be:Select(|Debit|Credit), lft:Int, rgt:Int, old_parent:Data, include_in_gross:Check, disabled:Check

## Account Closing Balance
closing_date:Date, account:Link→Account, cost_center:Link→Cost Center, debit:Currency, credit:Currency, account_currency:Link→Currency, debit_in_account_currency:Currency, credit_in_account_currency:Currency, project:Link→Project, company:Link→Company, finance_book:Link→Finance Book, period_closing_voucher:Link→Period Closing Voucher, is_period_closing_voucher_entry:Check

## Accounting Dimension
autoname=field:label
label:Data, fieldname:Data, document_type:Link→DocType*, disabled:Check, dimension_defaults:Table→Accounting Dimension Detail

## Accounting Dimension Detail [istable]
company:Link→Company, reference_document:Link→DocType, default_dimension:Dynamic Link→reference_document, mandatory_for_bs:Check, mandatory_for_pl:Check, automatically_post_balancing_accounting_entry:Check, offsetting_account:Link→Account

## Accounting Dimension Filter
autoname=format:{accounting_dimension}-{#####}
accounting_dimension:Select(|Cost Center|Project)*, allow_or_restrict:Select(Allow|Restrict)*, accounts:Table→Applicable On Account*, dimensions:Table→Allowed Dimension, disabled:Check, company:Link→Company*, apply_restriction_on_values:Check, fieldname:Data

## Accounting Period
autoname=field:period_name
period_name:Data*, start_date:Date*, end_date:Date*, company:Link→Company*, closed_documents:Table→Closed Document*

## Accounts Settings [issingle]
acc_frozen_upto:Date, frozen_accounts_modifier:Link→Role, determine_address_tax_category_from:Select(Billing Address|Shipping Address), credit_controller:Link→Role, check_supplier_invoice_uniqueness:Check, make_payment_via_journal_entry:Check, unlink_payment_on_cancellation_of_invoice:Check, unlink_advance_payment_on_cancelation_of_order:Check, book_asset_depreciation_entry_automatically:Check, add_taxes_from_item_tax_template:Check, show_inclusive_tax_in_print:Check, show_payment_schedule_in_print:Check, allow_stale:Check, stale_days:Int, automatically_fetch_payment_terms:Check, over_billing_allowance:Currency, automatically_process_deferred_accounting_entry:Check, book_deferred_entries_via_journal_entry:Check, submit_journal_entries:Check, book_deferred_entries_based_on:Select(Days|Months), delete_linked_ledger_entries:Check, role_allowed_to_over_bill:Link→Role, post_change_gl_entries:Check, enable_common_party_accounting:Check, allow_multi_currency_invoices_against_single_party_account:Check, show_balance_in_coa:Check, book_tax_discount_loss:Check, merge_similar_account_heads:Check, auto_reconcile_payments:Check, show_taxes_as_table_in_print:Check, enable_party_matching:Check, enable_fuzzy_matching:Check, ignore_account_closing_balance:Check, round_row_wise_tax:Check, general_ledger_remarks_length:Int, receivable_payable_remarks_length:Int, enable_immutable_ledger:Check, calculate_depr_using_total_days:Check, create_pr_in_draft_status:Check, auto_reconciliation_job_trigger:Int, reconciliation_queue_size:Int, ignore_is_opening_check_for_reporting:Check, exchange_gain_loss_posting_date:Select(Invoice|Payment|Reconciliation Date), receivable_payable_fetch_method:Select(Buffered Cursor|UnBuffered Cursor), maintain_same_internal_transaction_rate:Check, maintain_same_rate_action:Select(Stop|Warn), role_to_override_stop_action:Link→Role, allow_pegged_currencies_exchange_rates:Check, add_taxes_from_taxes_and_charges_template:Check, fetch_valuation_rate_for_internal_transaction:Check, use_legacy_controller_for_pcv:Check, show_account_balance:Check, show_party_balance:Check, pcv_job_timeout:Int, default_ageing_range:Data, disable_include_dimensions:Check

## Advance Payment Ledger Entry
voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, against_voucher_type:Link→DocType, against_voucher_no:Dynamic Link→against_voucher_type, amount:Currency, currency:Link→Currency, event:Data, company:Link→Company, delinked:Check

## Advance Tax [istable]
reference_type:Link→DocType, reference_name:Dynamic Link→reference_type, reference_detail:Data, account_head:Link→Account, allocated_amount:Currency

## Advance Taxes and Charges [istable]
charge_type:Select(|Actual|On Paid Amount|On Previous Row Amount|On Previous Row Total)*, row_id:Data, account_head:Link→Account*, description:Small Text*, cost_center:Link→Cost Center, project:Link→Project, rate:Float, tax_amount:Currency, total:Currency, base_tax_amount:Currency, base_total:Currency, add_deduct_tax:Select(Add|Deduct)*, included_in_paid_amount:Check, allocated_amount:Currency, currency:Link→Currency

## Allowed Dimension [istable]
accounting_dimension:Link→DocType, dimension_value:Dynamic Link→accounting_dimension

## Allowed To Transact With [istable]
company:Link→Company*

## Applicable On Account [istable]
applicable_on_account:Link→Account*, is_mandatory:Check

## Bank
autoname=field:bank_name
bank_name:Data*, swift_number:Data, website:Data, bank_transaction_mapping:Table→Bank Transaction Mapping, plaid_access_token:Password

## Bank Account
account_name:Data*, account:Link→Account, bank:Link→Bank*, account_type:Link→Bank Account Type, account_subtype:Link→Bank Account Subtype, is_default:Check, is_company_account:Check, company:Link→Company, party_type:Link→DocType, party:Dynamic Link→party_type, iban:Data, bank_account_no:Data, integration_id:Data, last_integration_date:Date, mask:Data, branch_code:Data, disabled:Check

## Bank Account Subtype
autoname=field:account_subtype
account_subtype:Data

## Bank Account Type
autoname=field:account_type
account_type:Data

## Bank Clearance [issingle]
account:Link→Account*, account_currency:Link→Currency, from_date:Date*, to_date:Date*, bank_account:Link→Bank Account, include_reconciled_entries:Check, include_pos_transactions:Check, payment_entries:Table→Bank Clearance Detail

## Bank Clearance Detail [istable]
payment_document:Link→DocType, payment_entry:Dynamic Link→payment_document, against_account:Data, amount:Data, posting_date:Date, cheque_number:Data, cheque_date:Date, clearance_date:Date

## Bank Guarantee [is_submittable]
autoname=ACC-BG-.YYYY.-.##### title_field=customer
bg_type:Select(|Receiving|Providing)*, reference_doctype:Link→DocType, reference_docname:Dynamic Link→reference_doctype, customer:Link→Customer, supplier:Link→Supplier, project:Link→Project, amount:Currency*, start_date:Date*, validity:Int, end_date:Date, bank:Link→Bank, bank_account:Link→Bank Account, account:Link→Account, bank_account_no:Data, iban:Data, branch_code:Data, swift_number:Data, more_information:Text Editor, bank_guarantee_number:Data, name_of_beneficiary:Data, margin_money:Currency, charges:Currency, fixed_deposit_number:Data, amended_from:Link→Bank Guarantee

## Bank Reconciliation Tool [issingle]
company:Link→Company, bank_account:Link→Bank Account, bank_statement_from_date:Date, bank_statement_to_date:Date, account_opening_balance:Currency, bank_statement_closing_balance:Currency, from_reference_date:Date, to_reference_date:Date, filter_by_reference_date:Check, account_currency:Link→Currency

## Bank Statement Import
autoname=format:Bank Statement Import on {creation}
company:Link→Company*, bank_account:Link→Bank Account*, bank:Link→Bank, download_template:Button, import_file:Attach, template_options:Code, status:Select(Pending|Success|Partial Success|Error), template_warnings:Code, show_failed_logs:Check, google_sheets_url:Data, refresh_google_sheet:Button, reference_doctype:Link→DocType*, import_type:Select(|Insert New Records|Update Existing Records)*, submit_after_import:Check, mute_emails:Check, custom_delimiters:Check, delimiter_options:Data

## Bank Transaction [is_submittable]
autoname=naming_series: title_field=bank_account
naming_series:Select(ACC-BTN-.YYYY.-)*, date:Date, status:Select(|Pending|Settled|Unreconciled|Reconciled|Cancelled), bank_account:Link→Bank Account, company:Link→Company, currency:Link→Currency, description:Small Text, reference_number:Small Text, transaction_id:Data, payment_entries:Table→Bank Transaction Payments, allocated_amount:Currency, amended_from:Link→Bank Transaction, unallocated_amount:Currency, party_type:Link→DocType, party:Dynamic Link→party_type, deposit:Currency, withdrawal:Currency, transaction_type:Data, bank_party_name:Data, bank_party_iban:Data, bank_party_account_number:Data, included_fee:Currency, excluded_fee:Currency

## Bank Transaction Mapping [istable]
bank_transaction_field:Select*, file_field:Data*

## Bank Transaction Payments [istable]
payment_document:Link→DocType*, payment_entry:Dynamic Link→payment_document*, allocated_amount:Currency*, clearance_date:Date

## Bisect Accounting Statements [issingle]
from_date:Datetime, to_date:Datetime, algorithm:Select(BFS|DFS), current_node:Link→Bisect Nodes, current_from_date:Datetime, current_to_date:Datetime, p_l_summary:Float, b_s_summary:Float, difference:Float, company:Link→Company

## Bisect Nodes
autoname=autoincrement
root:Link→Bisect Nodes, left_child:Link→Bisect Nodes, right_child:Link→Bisect Nodes, period_from_date:Datetime, period_to_date:Datetime, difference:Float, balance_sheet_summary:Float, profit_loss_summary:Float, generated:Check

## Budget [is_submittable]
autoname=naming_series:
budget_against:Select(|Cost Center|Project)*, company:Link→Company*, cost_center:Link→Cost Center, project:Link→Project, fiscal_year:Link→Fiscal Year*, monthly_distribution:Link→Monthly Distribution, amended_from:Link→Budget, applicable_on_material_request:Check, action_if_annual_budget_exceeded_on_mr:Select(|Stop|Warn|Ignore), action_if_accumulated_monthly_budget_exceeded_on_mr:Select(|Stop|Warn|Ignore), applicable_on_purchase_order:Check, action_if_annual_budget_exceeded_on_po:Select(|Stop|Warn|Ignore), action_if_accumulated_monthly_budget_exceeded_on_po:Select(|Stop|Warn|Ignore), applicable_on_booking_actual_expenses:Check, action_if_annual_budget_exceeded:Select(|Stop|Warn|Ignore), action_if_accumulated_monthly_budget_exceeded:Select(|Stop|Warn|Ignore), accounts:Table→Budget Account*, commitment_version:Int, naming_series:Select(BUDGET-.YYYY.-)*

## Budget Account [istable]
account:Link→Account*, budget_amount:Currency*

## Campaign Item [istable]
campaign:Link→Campaign

## Cashier Closing [is_submittable]
autoname=naming_series:
naming_series:Select(POS-CLO-), user:Link→User*, date:Date, from_time:Time*, time:Time*, expense:Float, custody:Float, returns:Float, outstanding_amount:Float, payments:Table→Cashier Closing Payments, net_amount:Float, amended_from:Link→Cashier Closing

## Cashier Closing Payments [istable]
mode_of_payment:Link→Mode of Payment*, amount:Float

## Chart of Accounts Importer [issingle]
company:Link→Company, import_file:Attach, download_template:Button

## Cheque Print Template
autoname=field:bank_name
has_print_format:Check, print_format_creation:Datetime, bank_name:Data*, cheque_size:Select(|Regular|A4), starting_position_from_top_edge:Float, cheque_width:Float, cheque_height:Float, scanned_cheque:Attach, is_account_payable:Check, acc_pay_dist_from_top_edge:Float, acc_pay_dist_from_left_edge:Float, message_to_show:Data, date_dist_from_top_edge:Float, date_dist_from_left_edge:Float, payer_name_from_top_edge:Float, payer_name_from_left_edge:Float, amt_in_words_from_top_edge:Float, amt_in_words_from_left_edge:Float, amt_in_word_width:Float, amt_in_words_line_spacing:Float, amt_in_figures_from_top_edge:Float, amt_in_figures_from_left_edge:Float, acc_no_dist_from_top_edge:Float, acc_no_dist_from_left_edge:Float, signatory_from_top_edge:Float, signatory_from_left_edge:Float

## Closed Document [istable]
document_type:Link→DocType*, closed:Check

## Cost Center [is_tree]
cost_center_name:Data*, cost_center_number:Data, parent_cost_center:Link→Cost Center*, company:Link→Company*, is_group:Check, lft:Int, rgt:Int, old_parent:Link→Cost Center, disabled:Check

## Cost Center Allocation [is_submittable]
autoname=CC-ALLOC-.#####
main_cost_center:Link→Cost Center*, valid_from:Date*, company:Link→Company*, allocation_percentages:Table→Cost Center Allocation Percentage*, amended_from:Link→Cost Center Allocation

## Cost Center Allocation Percentage [istable]
cost_center:Link→Cost Center*, percentage:Percent*

## Coupon Code
autoname=field:coupon_name title_field=coupon_name
coupon_name:Data*, coupon_type:Select(Promotional|Gift Card)*, customer:Link→Customer, coupon_code:Data, pricing_rule:Link→Pricing Rule*, valid_from:Date, valid_upto:Date, maximum_use:Int, used:Int, description:Text Editor, amended_from:Link→Coupon Code

## Currency Exchange Settings [issingle]
api_endpoint:Data*, url:Data, req_params:Table→Currency Exchange Settings Details*, result_key:Table→Currency Exchange Settings Result*, service_provider:Select(frankfurter.dev|exchangerate.host|frankfurter.dev - v2|Custom)*, disabled:Check, access_key:Data, use_http:Check

## Currency Exchange Settings Details [istable]
key:Data*, value:Data*

## Currency Exchange Settings Result [istable]
key:Data*

## Customer Group Item [istable]
customer_group:Link→Customer Group

## Customer Item [istable]
customer:Link→Customer

## Discounted Invoice [istable]
sales_invoice:Link→Sales Invoice*, customer:Link→Customer, posting_date:Date, outstanding_amount:Currency, debit_to:Link→Account

## Dunning [is_submittable]
autoname=naming_series: title_field=customer_name
company:Link→Company*, naming_series:Select(DUNN-.MM.-.YY.-), customer_name:Data, posting_date:Date*, dunning_type:Link→Dunning Type, dunning_fee:Currency, language:Link→Language, letter_head:Link→Letter Head, amended_from:Link→Dunning, body_text:Text Editor, closing_text:Text Editor, posting_time:Time, rate_of_interest:Float, address_display:Small Text, contact_display:Small Text, contact_mobile:Small Text, company_address_display:Small Text, contact_email:Data, customer:Link→Customer*, grand_total:Currency, status:Select(Draft|Resolved|Unresolved|Cancelled), superseded_by:Link→Dunning, income_account:Link→Account, overdue_payments:Table→Overdue Payment, total_interest:Currency, total_outstanding:Currency, customer_address:Link→Address, contact_person:Link→Contact, dunning_amount:Currency, cost_center:Link→Cost Center, spacer:Data, company_address:Link→Address, currency:Link→Currency, conversion_rate:Float, base_dunning_amount:Currency

## Dunning Letter Text [istable]
language:Link→Language, is_default_language:Check, body_text:Text Editor, closing_text:Text Editor

## Dunning Type
dunning_type:Data*, dunning_fee:Currency, dunning_letter_text:Table→Dunning Letter Text, rate_of_interest:Float, is_default:Check, income_account:Link→Account, cost_center:Link→Cost Center, company:Link→Company*

## Exchange Rate Revaluation [is_submittable]
autoname=ACC-ERR-.YYYY.-.#####
posting_date:Date*, company:Link→Company*, get_entries:Button, accounts:Table→Exchange Rate Revaluation Account*, amended_from:Link→Exchange Rate Revaluation, gain_loss_unbooked:Currency, gain_loss_booked:Currency, total_gain_loss:Currency, rounding_loss_allowance:Float

## Exchange Rate Revaluation Account [istable]
account:Link→Account*, party_type:Link→DocType, party:Dynamic Link→party_type, account_currency:Link→Currency, balance_in_account_currency:Currency, current_exchange_rate:Float, balance_in_base_currency:Currency, new_exchange_rate:Float*, new_balance_in_base_currency:Currency, gain_loss:Currency, zero_balance:Check, new_balance_in_account_currency:Currency

## Finance Book
autoname=field:finance_book_name
finance_book_name:Data

## Fiscal Year
autoname=field:year
year:Data*, disabled:Check, year_start_date:Date*, year_end_date:Date*, companies:Table→Fiscal Year Company, auto_created:Check, is_short_year:Check

## Fiscal Year Company [istable]
company:Link→Company*

## GL Entry
autoname=hash
posting_date:Date, transaction_date:Date, account:Link→Account, party_type:Link→DocType, party:Dynamic Link→party_type, cost_center:Link→Cost Center, debit:Currency, credit:Currency, account_currency:Link→Currency, debit_in_account_currency:Currency, credit_in_account_currency:Currency, against:Text, against_voucher_type:Link→DocType, against_voucher:Dynamic Link→against_voucher_type, voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, voucher_detail_no:Data, project:Link→Project, remarks:Text, is_opening:Select(No|Yes), is_advance:Select(No|Yes), fiscal_year:Link→Fiscal Year, company:Link→Company, finance_book:Link→Finance Book, due_date:Date, is_cancelled:Check, transaction_currency:Link→Currency, transaction_exchange_rate:Float, debit_in_transaction_currency:Currency, credit_in_transaction_currency:Currency, voucher_subtype:Small Text

## Invoice Discounting [is_submittable]
autoname=ACC-INV-DISC-.YYYY.-.#####
posting_date:Date*, loan_start_date:Date, loan_period:Int, loan_end_date:Date, status:Select(Draft|Sanctioned|Disbursed|Settled|Cancelled), company:Link→Company*, invoices:Table→Discounted Invoice*, total_amount:Currency, bank_charges:Currency, short_term_loan:Link→Account*, bank_account:Link→Account*, bank_charges_account:Link→Account*, accounts_receivable_credit:Link→Account*, accounts_receivable_discounted:Link→Account*, accounts_receivable_unpaid:Link→Account*, amended_from:Link→Invoice Discounting

## Item Tax Template
title_field=title
title:Data*, taxes:Table→Item Tax Template Detail*, company:Link→Company*, disabled:Check

## Item Tax Template Detail [istable]
tax_type:Link→Account*, tax_rate:Float, not_applicable:Check

## Journal Entry [is_submittable]
autoname=naming_series: title_field=title
title:Data, voucher_type:Select(Journal Entry|Inter Company Journal Entry|Bank Entry|Cash Entry|Credit Card Entr)*, naming_series:Select(ACC-JV-.YYYY.-)*, posting_date:Date*, company:Link→Company*, finance_book:Link→Finance Book, accounts:Table→Journal Entry Account*, cheque_no:Data, cheque_date:Date, user_remark:Small Text, total_debit:Currency, total_credit:Currency, difference:Currency, get_balance:Button, multi_currency:Check, total_amount_currency:Link→Currency, total_amount:Currency, total_amount_in_words:Data, clearance_date:Date, remark:Small Text, paid_loan:Data, inter_company_journal_entry_reference:Link→Journal Entry, bill_no:Data, bill_date:Date, due_date:Date, write_off_based_on:Select(Accounts Receivable|Accounts Payable), get_outstanding_invoices:Button, write_off_amount:Currency, pay_to_recd_from:Data, letter_head:Link→Letter Head, select_print_heading:Link→Print Heading, mode_of_payment:Link→Mode of Payment, payment_order:Link→Payment Order, is_opening:Select(No|Yes), stock_entry:Link→Stock Entry, auto_repeat:Link→Auto Repeat, amended_from:Link→Journal Entry, from_template:Link→Journal Entry Template, tax_withholding_category:Link→Tax Withholding Category, apply_tds:Check, reversal_of:Link→Journal Entry, process_deferred_accounting:Link→Process Deferred Accounting, is_system_generated:Check, party_not_required:Check

## Journal Entry Account [istable]
autoname=hash
account:Link→Account*, account_type:Data, cost_center:Link→Cost Center, party_type:Link→DocType, party:Dynamic Link→party_type, account_currency:Link→Currency, exchange_rate:Float, debit_in_account_currency:Currency, debit:Currency, credit_in_account_currency:Currency, credit:Currency, reference_type:Select(|Sales Invoice|Purchase Invoice|Journal Entry|Sales Order|Purchase Order|Expense), reference_name:Dynamic Link→reference_type, reference_due_date:Date, project:Link→Project, is_advance:Select(No|Yes), user_remark:Small Text, against_account:Text, bank_account:Link→Bank Account, reference_detail_no:Data, advance_voucher_type:Link→DocType, advance_voucher_no:Dynamic Link→advance_voucher_type, is_tax_withholding_account:Check

## Journal Entry Template
autoname=field:template_title title_field=template_title
voucher_type:Select(Journal Entry|Inter Company Journal Entry|Bank Entry|Cash Entry|Credit Card Entr)*, company:Link→Company*, is_opening:Select(No|Yes), accounts:Table→Journal Entry Template Account, naming_series:Select*, template_title:Data*, multi_currency:Check

## Journal Entry Template Account [istable]
account:Link→Account*

## Ledger Health
autoname=autoincrement
voucher_type:Data, voucher_no:Data, debit_credit_mismatch:Check, checked_on:Datetime, general_and_payment_ledger_mismatch:Check

## Ledger Health Monitor [issingle]
enable_health_monitor:Check, debit_credit_mismatch:Check, general_and_payment_ledger_mismatch:Check, monitor_for_last_x_days:Int*, companies:Table→Ledger Health Monitor Company

## Ledger Health Monitor Company [istable]
company:Link→Company

## Ledger Merge
autoname=format:{account_name} merger on {creation}
account:Link→Account*, merge_accounts:Table→Ledger Merge Accounts*, company:Link→Company*, status:Select(Pending|Success|Partial Success|Error), root_type:Select(|Asset|Liability|Income|Expense|Equity)*, account_name:Data*, is_group:Check, account_type:Data

## Ledger Merge Accounts [istable]
account:Link→Account*, merged:Check, account_name:Data*

## Loyalty Point Entry
title_field=customer
loyalty_program:Link→Loyalty Program, loyalty_program_tier:Data, customer:Link→Customer, redeem_against:Link→Loyalty Point Entry, loyalty_points:Int, purchase_amount:Currency, expiry_date:Date, posting_date:Date, company:Link→Company, invoice_type:Link→DocType, invoice:Dynamic Link→invoice_type

## Loyalty Point Entry Redemption [istable]
sales_invoice:Data, redemption_date:Date, redeemed_points:Int

## Loyalty Program
autoname=field:loyalty_program_name
loyalty_program_name:Data*, loyalty_program_type:Select(Single Tier Program|Multiple Tier Program), from_date:Date*, to_date:Date, customer_group:Link→Customer Group, customer_territory:Link→Territory, auto_opt_in:Check, collection_rules:Table→Loyalty Program Collection*, conversion_factor:Float, expiry_duration:Int, expense_account:Link→Account, cost_center:Link→Cost Center, company:Link→Company, project:Link→Project

## Loyalty Program Collection [istable]
tier_name:Data*, min_spent:Currency, collection_factor:Currency*

## Mode of Payment
autoname=field:mode_of_payment
mode_of_payment:Data*, type:Select(Cash|Bank|General|Phone), accounts:Table→Mode of Payment Account, enabled:Check

## Mode of Payment Account [istable]
company:Link→Company, default_account:Link→Account

## Monthly Distribution
autoname=field:distribution_id
distribution_id:Data*, fiscal_year:Link→Fiscal Year, percentages:Table→Monthly Distribution Percentage

## Monthly Distribution Percentage [istable]
autoname=hash
month:Data*, percentage_allocation:Float

## Opening Invoice Creation Tool [issingle]
company:Link→Company*, create_missing_party:Check, invoice_type:Select(Sales|Purchase)*, invoices:Table→Opening Invoice Creation Tool Item*, cost_center:Link→Cost Center, project:Link→Project

## Opening Invoice Creation Tool Item [istable]
party_type:Link→DocType, party:Dynamic Link→party_type*, temporary_opening_account:Link→Account, posting_date:Date, due_date:Date, item_name:Data, outstanding_amount:Currency*, qty:Data, cost_center:Link→Cost Center, invoice_number:Data, project:Link→Project

## Overdue Payment [istable]
payment_term:Link→Payment Term, description:Small Text, due_date:Date, mode_of_payment:Link→Mode of Payment, invoice_portion:Percent, payment_amount:Currency, outstanding:Currency, paid_amount:Currency, discounted_amount:Currency, sales_invoice:Link→Sales Invoice*, payment_schedule:Data, overdue_days:Data, dunning_level:Int, interest:Currency

## Party Account [istable]
company:Link→Company*, account:Link→Account, advance_account:Link→Account

## Party Link
autoname=ACC-PT-LNK-.###. title_field=primary_party
primary_role:Link→DocType*, secondary_role:Link→DocType, primary_party:Dynamic Link→primary_role, secondary_party:Dynamic Link→secondary_role

## Payment Entry [is_submittable]
autoname=naming_series: title_field=title
naming_series:Select(ACC-PAY-.YYYY.-)*, payment_type:Select(Receive|Pay|Internal Transfer)*, posting_date:Date*, company:Link→Company*, cost_center:Link→Cost Center, mode_of_payment:Link→Mode of Payment, party_type:Link→DocType, party:Dynamic Link→party_type, party_name:Data, contact_person:Link→Contact, contact_email:Data, party_balance:Currency, paid_from:Link→Account*, paid_from_account_currency:Link→Currency*, paid_from_account_balance:Currency, paid_to:Link→Account*, paid_to_account_currency:Link→Currency*, paid_to_account_balance:Currency, paid_amount:Currency*, source_exchange_rate:Float*, base_paid_amount:Currency*, received_amount:Currency*, target_exchange_rate:Float*, base_received_amount:Currency*, references:Table→Payment Entry Reference, total_allocated_amount:Currency, base_total_allocated_amount:Currency, unallocated_amount:Currency, difference_amount:Currency, write_off_difference_amount:Button, deductions:Table→Payment Entry Deduction, reference_no:Data, reference_date:Date, clearance_date:Date, project:Link→Project, remarks:Small Text, letter_head:Link→Letter Head, print_heading:Link→Print Heading, bank:Read Only, bank_account_no:Read Only, payment_order:Link→Payment Order, auto_repeat:Link→Auto Repeat, amended_from:Link→Payment Entry, title:Data, bank_account:Link→Bank Account, party_bank_account:Link→Bank Account, payment_order_status:Select(Initiated|Payment Ordered), status:Select(|Draft|Submitted|Cancelled), custom_remarks:Check, tax_withholding_category:Link→Tax Withholding Category, apply_tax_withholding_amount:Check, purchase_taxes_and_charges_template:Link→Purchase Taxes and Charges Template, sales_taxes_and_charges_template:Link→Sales Taxes and Charges Template, taxes:Table→Advance Taxes and Charges, base_total_taxes_and_charges:Currency, total_taxes_and_charges:Currency, paid_amount_after_tax:Currency, base_paid_amount_after_tax:Currency, received_amount_after_tax:Currency, base_received_amount_after_tax:Currency, paid_from_account_type:Data, paid_to_account_type:Data, get_outstanding_invoices:Button, get_outstanding_orders:Button, book_advance_payments_in_separate_party_account:Check, base_in_words:Small Text, in_words:Small Text, reconcile_on_advance_payment_date:Check, is_opening:Select(No|Yes), payment_term_discounts_calculated:Check

## Payment Entry Deduction [istable]
account:Link→Account*, cost_center:Link→Cost Center*, amount:Currency*, description:Small Text, is_exchange_gain_loss:Check, dunning:Link→Dunning

## Payment Entry Reference [istable]
reference_doctype:Link→DocType*, reference_name:Dynamic Link→reference_doctype*, due_date:Date, bill_no:Data, total_amount:Currency, outstanding_amount:Currency, allocated_amount:Currency, exchange_rate:Float, payment_term:Link→Payment Term, exchange_gain_loss:Currency, account:Link→Account, account_type:Data, payment_type:Data, payment_request:Link→Payment Request, payment_term_outstanding:Float, payment_request_outstanding:Float, reconcile_effect_on:Date, advance_voucher_type:Link→DocType, advance_voucher_no:Dynamic Link→advance_voucher_type, payment_term_discount:Currency

## Payment Gateway Account
payment_gateway:Link→Payment Gateway*, is_default:Check, payment_account:Link→Account*, currency:Read Only, message:Small Text, payment_channel:Select(|Email|Phone), company:Link→Company*

## Payment Ledger Entry
posting_date:Date, account_type:Select(Receivable|Payable), account:Link→Account, party_type:Link→DocType, party:Dynamic Link→party_type, voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, against_voucher_type:Link→DocType, against_voucher_no:Dynamic Link→against_voucher_type, amount:Currency, account_currency:Link→Currency, amount_in_account_currency:Currency, delinked:Check, company:Link→Company, cost_center:Link→Cost Center, project:Link→Project, due_date:Date, finance_book:Link→Finance Book, remarks:Text, voucher_detail_no:Data

## Payment Order [is_submittable]
autoname=naming_series:
naming_series:Select(PMO-)*, company:Link→Company*, party:Link→Supplier, posting_date:Date, references:Table→Payment Order Reference*, amended_from:Link→Payment Order, payment_order_type:Select(|Payment Request|Payment Entry)*, company_bank_account:Link→Bank Account*, company_bank:Link→Bank, account:Data

## Payment Order Reference [istable]
reference_doctype:Link→DocType*, reference_name:Dynamic Link→reference_doctype*, amount:Currency*, supplier:Link→Supplier, payment_request:Link→Payment Request, mode_of_payment:Link→Mode of Payment, bank_account:Link→Bank Account*, account:Link→Account, payment_reference:Data

## Payment Reconciliation [issingle, is_virtual]
company:Link→Company*, party_type:Link→DocType*, party:Dynamic Link→party_type*, receivable_payable_account:Link→Account*, bank_cash_account:Link→Account, payments:Table→Payment Reconciliation Payment, invoices:Table→Payment Reconciliation Invoice, allocation:Table→Payment Reconciliation Allocation, from_invoice_date:Date, to_invoice_date:Date, minimum_invoice_amount:Currency, invoice_limit:Int, from_payment_date:Date, to_payment_date:Date, minimum_payment_amount:Currency, maximum_payment_amount:Currency, payment_limit:Int, maximum_invoice_amount:Currency, cost_center:Link→Cost Center, project:Link→Project, default_advance_account:Link→Account, invoice_name:Data, payment_name:Data

## Payment Reconciliation Allocation [istable, is_virtual]
invoice_number:Dynamic Link→invoice_type*, allocated_amount:Currency*, difference_account:Link→Account, difference_amount:Currency, reference_name:Dynamic Link→reference_type*, is_advance:Data, reference_type:Link→DocType*, invoice_type:Link→DocType*, unreconciled_amount:Currency, amount:Currency, reference_row:Data, currency:Link→Currency, exchange_rate:Float, cost_center:Link→Cost Center, gain_loss_posting_date:Date, debit_or_credit_note_posting_date:Date

## Payment Reconciliation Invoice [istable, is_virtual]
invoice_type:Select(Sales Invoice|Purchase Invoice|Journal Entry), invoice_number:Dynamic Link→invoice_type, invoice_date:Date, amount:Currency, outstanding_amount:Currency, currency:Link→Currency, exchange_rate:Float

## Payment Reconciliation Payment [istable, is_virtual]
reference_type:Link→DocType, reference_name:Dynamic Link→reference_type, posting_date:Date, is_advance:Data, reference_row:Data, amount:Currency, currency:Link→Currency, difference_amount:Currency, exchange_rate:Float, cost_center:Link→Cost Center, remarks:Small Text

## Payment Request [is_submittable]
autoname=naming_series:
payment_request_type:Select(Outward|Inward)*, transaction_date:Date, naming_series:Select(ACC-PRQ-.YYYY.-)*, mode_of_payment:Link→Mode of Payment, party_type:Link→DocType, party:Dynamic Link→party_type, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, grand_total:Currency*, is_a_subscription:Check, currency:Link→Currency, subscription_plans:Table→Subscription Plan Detail, bank_account:Link→Bank Account, bank:Link→Bank, bank_account_no:Read Only, account:Read Only, iban:Read Only, branch_code:Read Only, swift_number:Read Only, cost_center:Link→Cost Center, project:Link→Project, print_format:Select, email_to:Data, subject:Data, payment_gateway_account:Link→Payment Gateway Account, status:Select(|Draft|Requested|Initiated|Partially Paid|Payment Ordered|Paid|Failed|Cancelled), make_sales_invoice:Check, message:Text, mute_email:Check, payment_url:Data, payment_gateway:Read Only, payment_account:Read Only, payment_channel:Select(|Email|Phone), payment_order:Link→Payment Order, amended_from:Link→Payment Request, outstanding_amount:Currency, company:Link→Company, party_account_currency:Link→Currency, party_name:Data, phone_number:Data

## Payment Schedule [istable]
payment_term:Link→Payment Term, description:Small Text, due_date:Date*, invoice_portion:Percent, payment_amount:Currency*, mode_of_payment:Link→Mode of Payment, paid_amount:Currency, discounted_amount:Currency, outstanding:Currency, discount_date:Date, discount_type:Select(Percentage|Amount), discount:Float, base_payment_amount:Currency, base_outstanding:Currency, base_paid_amount:Currency, due_date_based_on:Select(|Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) af), credit_days:Int, credit_months:Int, discount_validity_based_on:Select(|Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) af), discount_validity:Int

## Payment Term
autoname=field:payment_term_name
payment_term_name:Data, invoice_portion:Float, mode_of_payment:Link→Mode of Payment, due_date_based_on:Select(Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) aft), credit_days:Int, credit_months:Int, description:Small Text, discount_type:Select(Percentage|Amount), discount:Float, discount_validity_based_on:Select(Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) aft), discount_validity:Int

## Payment Terms Template
autoname=field:template_name
template_name:Data, terms:Table→Payment Terms Template Detail*, allocate_payment_based_on_payment_terms:Check

## Payment Terms Template Detail [istable]
payment_term:Link→Payment Term, description:Small Text, invoice_portion:Float*, due_date_based_on:Select(Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) aft)*, credit_days:Int, credit_months:Int, mode_of_payment:Link→Mode of Payment, discount_type:Select(Percentage|Amount), discount:Float, discount_validity_based_on:Select(Day(s) after invoice date|Day(s) after the end of the invoice month|Month(s) aft), discount_validity:Int

## Pegged Currencies [issingle]
pegged_currency_item:Table→Pegged Currency Details

## Pegged Currency Details [istable]
source_currency:Link→Currency, pegged_exchange_rate:Data, pegged_against:Link→Currency

## Period Closing Voucher [is_submittable]
autoname=ACC-PCV-.YYYY.-.##### title_field=closing_account_head
transaction_date:Date, fiscal_year:Link→Fiscal Year*, amended_from:Link→Period Closing Voucher, company:Link→Company*, closing_account_head:Link→Account*, remarks:Small Text*, gle_processing_status:Select(In Progress|Completed|Failed), error_message:Text, period_end_date:Date*, period_start_date:Date*

## POS Closing Entry [is_submittable]
autoname=POS-CLO-.YYYY.-.#####
period_start_date:Datetime*, period_end_date:Datetime*, posting_date:Date*, company:Link→Company*, pos_profile:Link→POS Profile*, user:Link→User*, payment_reconciliation:Table→POS Closing Entry Detail, grand_total:Currency, net_total:Currency, total_quantity:Float, taxes:Table→POS Closing Entry Taxes, amended_from:Link→POS Closing Entry, pos_transactions:Table→POS Invoice Reference, pos_opening_entry:Link→POS Opening Entry*, status:Select(Draft|Submitted|Queued|Failed|Cancelled), error_message:Small Text, posting_time:Time*

## POS Closing Entry Detail [istable]
mode_of_payment:Link→Mode of Payment*, expected_amount:Currency, difference:Currency, opening_amount:Currency*, closing_amount:Currency*

## POS Closing Entry Taxes [istable]
rate:Percent, amount:Currency, account_head:Link→Account

## POS Customer Group [istable]
customer_group:Link→Customer Group*

## POS Field [istable]
fieldname:Select, fieldtype:Data, label:Data, options:Text, reqd:Check, read_only:Check, default_value:Data

## POS Invoice [is_submittable]
autoname=naming_series: title_field=title
title:Data, naming_series:Select(ACC-PSINV-.YYYY.-)*, customer:Link→Customer, customer_name:Data, tax_id:Data, is_pos:Check*, pos_profile:Link→POS Profile, is_return:Check, company:Link→Company*, posting_date:Date*, posting_time:Time, set_posting_time:Check, due_date:Date, amended_from:Link→POS Invoice, return_against:Link→POS Invoice, update_billed_amount_in_sales_order:Check, project:Link→Project, cost_center:Link→Cost Center, po_no:Data, po_date:Date, customer_address:Link→Address, address_display:Small Text, contact_person:Link→Contact, contact_display:Small Text, contact_mobile:Data, contact_email:Data, territory:Link→Territory, shipping_address_name:Link→Address, shipping_address:Small Text, company_address:Link→Address, company_address_display:Small Text, currency:Link→Currency*, conversion_rate:Float*, selling_price_list:Link→Price List*, price_list_currency:Link→Currency*, plc_conversion_rate:Float*, ignore_pricing_rule:Check, set_warehouse:Link→Warehouse, scan_barcode:Data, items:Table→POS Invoice Item*, pricing_rules:Table→Pricing Rule Detail, packed_items:Table→Packed Item, timesheets:Table→Sales Invoice Timesheet, total_billing_amount:Currency, total_qty:Float, base_total:Currency, base_net_total:Currency*, total:Currency, net_total:Currency, total_net_weight:Float, taxes_and_charges:Link→Sales Taxes and Charges Template, shipping_rule:Link→Shipping Rule, tax_category:Link→Tax Category, taxes:Table→Sales Taxes and Charges, other_charges_calculation:Text Editor, base_total_taxes_and_charges:Currency, total_taxes_and_charges:Currency, loyalty_points:Int, loyalty_amount:Currency, redeem_loyalty_points:Check, loyalty_program:Link→Loyalty Program, loyalty_redemption_account:Link→Account, loyalty_redemption_cost_center:Link→Cost Center, apply_discount_on:Select(|Grand Total|Net Total), base_discount_amount:Currency, additional_discount_percentage:Float, discount_amount:Currency, base_grand_total:Currency*, base_rounding_adjustment:Currency, base_rounded_total:Currency, base_in_words:Data, grand_total:Currency*, rounding_adjustment:Currency, rounded_total:Currency, in_words:Data, total_advance:Currency, outstanding_amount:Currency, allocate_advances_automatically:Check, get_advances:Button, advances:Table→Sales Invoice Advance, payment_terms_template:Link→Payment Terms Template, payment_schedule:Table→Payment Schedule, cash_bank_account:Link→Account, payments:Table→Sales Invoice Payment, base_paid_amount:Currency, paid_amount:Currency, base_change_amount:Currency, change_amount:Currency, account_for_change_amount:Link→Account, write_off_amount:Currency, base_write_off_amount:Currency, write_off_outstanding_amount_automatically:Check, write_off_account:Link→Account, write_off_cost_center:Link→Cost Center, tc_name:Link→Terms and Conditions, terms:Text Editor, letter_head:Link→Letter Head, group_same_items:Check, language:Data, select_print_heading:Link→Print Heading, inter_company_invoice_reference:Link→Purchase Invoice, customer_group:Link→Customer Group, campaign:Link→Campaign, is_discounted:Check, status:Select(|Draft|Return|Credit Note Issued|Consolidated|Submitted|Paid|Unpaid|Unpaid and D), source:Link→Lead Source, debit_to:Link→Account*, party_account_currency:Link→Currency, is_opening:Select(No|Yes), remarks:Small Text, sales_partner:Link→Sales Partner, commission_rate:Float, total_commission:Currency, sales_team:Table→Sales Team, from_date:Date, to_date:Date, auto_repeat:Link→Auto Repeat, update_auto_repeat_reference:Button, against_income_account:Small Text, consolidated_invoice:Link→Sales Invoice, coupon_code:Link→Coupon Code, amount_eligible_for_commission:Currency, update_billed_amount_in_delivery_note:Check, company_contact_person:Link→Contact, last_scanned_warehouse:Data

## POS Invoice Item [istable]
autoname=hash
barcode:Data, item_code:Link→Item, item_name:Data*, customer_item_code:Data, description:Text Editor*, item_group:Link→Item Group, brand:Data, image:Attach, image_view:Image, qty:Float, stock_uom:Link→UOM, uom:Link→UOM*, conversion_factor:Float*, stock_qty:Float, price_list_rate:Currency, base_price_list_rate:Currency, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_with_margin:Currency, discount_percentage:Percent, discount_amount:Currency, base_rate_with_margin:Currency, rate:Currency*, amount:Currency*, item_tax_template:Link→Item Tax Template, base_rate:Currency*, base_amount:Currency*, pricing_rules:Small Text, is_free_item:Check, net_rate:Currency, net_amount:Currency, base_net_rate:Currency, base_net_amount:Currency, delivered_by_supplier:Check, income_account:Link→Account*, is_fixed_asset:Check, asset:Link→Asset, finance_book:Link→Finance Book, expense_account:Link→Account, deferred_revenue_account:Link→Account, service_stop_date:Date, enable_deferred_revenue:Check, service_start_date:Date, service_end_date:Date, weight_per_unit:Float, total_weight:Float, weight_uom:Link→UOM, warehouse:Link→Warehouse, target_warehouse:Link→Warehouse, quality_inspection:Link→Quality Inspection, batch_no:Link→Batch, incoming_rate:Currency, allow_zero_valuation_rate:Check, serial_no:Text, item_tax_rate:Small Text, actual_batch_qty:Float, actual_qty:Float, sales_order:Link→Sales Order, so_detail:Data, delivery_note:Link→Delivery Note, dn_detail:Data, delivered_qty:Float, cost_center:Link→Cost Center*, page_break:Check, project:Link→Project, pos_invoice_item:Data, grant_commission:Check, has_item_scanned:Check, serial_and_batch_bundle:Link→Serial and Batch Bundle, use_serial_batch_fields:Check, distributed_discount_amount:Currency, mapped_additional_discount_amount:Currency

## POS Invoice Merge Log [is_submittable]
posting_date:Date*, customer:Link→Customer*, pos_invoices:Table→POS Invoice Reference*, amended_from:Link→POS Invoice Merge Log, consolidated_invoice:Link→Sales Invoice, consolidated_credit_note:Link→Sales Invoice, pos_closing_entry:Link→POS Closing Entry, merge_invoices_based_on:Select(Customer|Customer Group)*, customer_group:Link→Customer Group, posting_time:Time*, company:Link→Company*

## POS Invoice Reference [istable]
pos_invoice:Link→POS Invoice*, customer:Link→Customer*, posting_date:Date*, grand_total:Currency*, is_return:Check, return_against:Link→POS Invoice

## POS Item Group [istable]
item_group:Link→Item Group*

## POS Opening Entry [is_submittable]
autoname=POS-OPE-.YYYY.-.#####
period_start_date:Datetime*, period_end_date:Date, posting_date:Date*, company:Link→Company*, pos_profile:Link→POS Profile*, user:Link→User*, amended_from:Link→POS Opening Entry, set_posting_date:Check, status:Select(Draft|Open|Closed|Cancelled), pos_closing_entry:Data, balance_details:Table→POS Opening Entry Detail*

## POS Opening Entry Detail [istable]
mode_of_payment:Link→Mode of Payment*, opening_amount:Currency*

## POS Payment Method [istable]
default:Check, mode_of_payment:Link→Mode of Payment*, allow_in_returns:Check

## POS Profile
autoname=Prompt
disabled:Check, customer:Link→Customer, company:Link→Company*, country:Read Only, campaign:Link→Campaign, company_address:Link→Address, applicable_for_users:Table→POS Profile User, payments:Table→POS Payment Method*, item_groups:Table→POS Item Group, customer_groups:Table→POS Customer Group, letter_head:Link→Letter Head, tc_name:Link→Terms and Conditions, select_print_heading:Link→Print Heading, selling_price_list:Link→Price List, currency:Link→Currency*, write_off_account:Link→Account*, write_off_cost_center:Link→Cost Center*, account_for_change_amount:Link→Account, income_account:Link→Account, expense_account:Link→Account, cost_center:Link→Cost Center, taxes_and_charges:Link→Sales Taxes and Charges Template, apply_discount_on:Select(Grand Total|Net Total), tax_category:Link→Tax Category, print_format:Link→Print Format, warehouse:Link→Warehouse*, ignore_pricing_rule:Check, hide_unavailable_items:Check, hide_images:Check, auto_add_item_to_cart:Check, allow_rate_change:Check, allow_discount_change:Check, validate_stock_on_save:Check, write_off_limit:Currency*, disable_rounded_total:Check, print_receipt_on_order_complete:Check, disable_grand_total_to_default_mop:Check, project:Link→Project, allow_partial_payment:Check

## POS Profile User [istable]
default:Check, user:Link→User

## POS Search Fields [istable]
fieldname:Data, field:Select*

## POS Settings [issingle]
invoice_fields:Table→POS Field, pos_search_fields:Table→POS Search Fields

## Pricing Rule
autoname=naming_series: title_field=title
title:Data*, disable:Check, apply_on:Select(Item Code|Item Group|Brand|Transaction)*, price_or_product_discount:Select(Price|Product)*, warehouse:Link→Warehouse, items:Table→Pricing Rule Item Code, item_groups:Table→Pricing Rule Item Group, brands:Table→Pricing Rule Brand, mixed_conditions:Check, is_cumulative:Check, coupon_code_based:Check, apply_rule_on_other:Select(|Item Code|Item Group|Brand), other_item_code:Link→Item, other_item_group:Link→Item Group, other_brand:Link→Brand, selling:Check, buying:Check, applicable_for:Select(|Customer|Customer Group|Territory|Sales Partner|Campaign|Supplier|Supplier Grou), customer:Link→Customer, customer_group:Link→Customer Group, territory:Link→Territory, sales_partner:Link→Sales Partner, campaign:Link→Campaign, supplier:Link→Supplier, supplier_group:Link→Supplier Group, min_qty:Float, max_qty:Float, min_amt:Currency, max_amt:Currency, valid_from:Date, valid_upto:Date, company:Link→Company, currency:Link→Currency*, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_or_discount:Select(|Rate|Discount Percentage|Discount Amount), apply_discount_on:Select(Grand Total|Net Total), rate:Currency, discount_amount:Currency, discount_percentage:Float, for_price_list:Link→Price List, same_item:Check, free_item:Link→Item, free_qty:Float, free_item_uom:Link→UOM, free_item_rate:Currency, threshold_percentage:Percent, priority:Select(|1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20), apply_multiple_pricing_rules:Check, apply_discount_on_rate:Check, validate_applied_rule:Check, rule_description:Small Text, promotional_scheme_id:Data, promotional_scheme:Link→Promotional Scheme, condition:Code, is_recursive:Check, naming_series:Select(PRLE-.####), round_free_qty:Check, recurse_for:Float, apply_recursion_over:Float, has_priority:Check, dont_enforce_free_item_qty:Check

## Pricing Rule Brand [istable]
brand:Link→Brand, uom:Link→UOM

## Pricing Rule Detail [istable]
pricing_rule:Link→Pricing Rule, item_code:Data, margin_type:Data, rate_or_discount:Data, child_docname:Data, rule_applied:Check

## Pricing Rule Item Code [istable]
item_code:Link→Item, uom:Link→UOM

## Pricing Rule Item Group [istable]
item_group:Link→Item Group, uom:Link→UOM

## Process Deferred Accounting [is_submittable]
autoname=ACC-PDA-.#####
type:Select(|Income|Expense)*, amended_from:Link→Process Deferred Accounting, start_date:Date*, end_date:Date*, posting_date:Date*, account:Link→Account, company:Link→Company*

## Process Payment Reconciliation [is_submittable]
autoname=format:ACC-PPR-{#####} title_field=company
status:Select(|Queued|Running|Paused|Completed|Partially Reconciled|Failed|Cancelled), company:Link→Company*, party_type:Link→DocType*, party:Dynamic Link→party_type*, receivable_payable_account:Link→Account*, from_invoice_date:Date, to_invoice_date:Date, from_payment_date:Date, to_payment_date:Date, cost_center:Link→Cost Center, bank_cash_account:Link→Account, error_log:Long Text, amended_from:Link→Process Payment Reconciliation, default_advance_account:Link→Account

## Process Payment Reconciliation Log
autoname=format:PPR-LOG-{##}
allocations:Table→Process Payment Reconciliation Log Allocations, reconciled:Check, total_allocations:Int, allocated:Check, reconciled_entries:Int, error_log:Long Text, process_pr:Link→Process Payment Reconciliation*, status:Select(Running|Paused|Reconciled|Partially Reconciled|Failed|Cancelled)

## Process Payment Reconciliation Log Allocations [istable]
reference_type:Link→DocType*, reference_name:Dynamic Link→reference_type*, reference_row:Data, invoice_type:Link→DocType*, invoice_number:Dynamic Link→invoice_type*, allocated_amount:Currency*, unreconciled_amount:Currency, amount:Currency, is_advance:Data, difference_amount:Currency, difference_account:Link→Account, exchange_rate:Float, currency:Link→Currency, reconciled:Check, gain_loss_posting_date:Date

## Process Period Closing Voucher [is_submittable]
autoname=format:Process-PCV-{###}
parent_pcv:Link→Period Closing Voucher*, status:Select(Queued|Running|Paused|Completed|Cancelled), amended_from:Link→Process Period Closing Voucher, p_l_closing_balance:JSON, normal_balances:Table→Process Period Closing Voucher Detail, z_opening_balances:Table→Process Period Closing Voucher Detail, bs_closing_balance:JSON

## Process Period Closing Voucher Detail [istable]
processing_date:Date, status:Select(Queued|Running|Paused|Completed|Cancelled), closing_balance:JSON, report_type:Select(Profit and Loss|Balance Sheet)

## Process Statement Of Accounts
autoname=Prompt
frequency:Select(Daily|Weekly|Biweekly|Monthly|Quarterly), company:Link→Company*, from_date:Date, to_date:Date, cost_center:Table MultiSelect→PSOA Cost Center, project:Table MultiSelect→PSOA Project, customer_collection:Select(|Customer Group|Territory|Sales Partner|Sales Person), collection_name:Dynamic Link→customer_collection, account:Link→Account, finance_book:Link→Finance Book, orientation:Select(Landscape|Portrait), start_date:Date, currency:Link→Currency, include_ageing:Check, ageing_based_on:Select(Due Date|Posting Date), enable_auto_email:Check, fetch_customers:Button, primary_mandatory:Check, cc_to:Table MultiSelect→Process Statement Of Accounts CC, filter_duration:Int, customers:Table→Process Statement Of Accounts Customer*, subject:Data, body:Text Editor, letter_head:Link→Letter Head, terms_and_conditions:Link→Terms and Conditions, include_break:Check, show_net_values_in_party_account:Check, sender:Link→Email Account, report:Select(General Ledger|Accounts Receivable)*, posting_date:Date, payment_terms_template:Link→Payment Terms Template, sales_partner:Link→Sales Partner, sales_person:Link→Sales Person, territory:Link→Territory, based_on_payment_terms:Check, pdf_name:Data, ignore_exchange_rate_revaluation_journals:Check, ignore_cr_dr_notes:Check, show_remarks:Check, categorize_by:Select(|Categorize by Voucher|Categorize by Voucher (Consolidated))

## Process Statement Of Accounts CC [istable]
cc:Link→User

## Process Statement Of Accounts Customer [istable]
customer:Link→Customer*, primary_email:Read Only, billing_email:Data, customer_name:Data

## Process Subscription [is_submittable]
amended_from:Link→Process Subscription, posting_date:Date*, subscription:Link→Subscription

## Promotional Scheme
autoname=Prompt
apply_on:Select(|Item Code|Item Group|Brand|Transaction)*, disable:Check, items:Table→Pricing Rule Item Code, item_groups:Table→Pricing Rule Item Group, brands:Table→Pricing Rule Brand, mixed_conditions:Check, is_cumulative:Check, apply_rule_on_other:Select(|Item Code|Item Group|Brand), other_item_code:Link→Item, other_item_group:Link→Item Group, other_brand:Link→Brand, selling:Check, buying:Check, applicable_for:Select(|Customer|Customer Group|Territory|Sales Partner|Campaign|Supplier|Supplier Grou), customer:Table MultiSelect→Customer Item, customer_group:Table MultiSelect→Customer Group Item, territory:Table MultiSelect→Territory Item, sales_partner:Table MultiSelect→Sales Partner Item, campaign:Table MultiSelect→Campaign Item, supplier:Table MultiSelect→Supplier Item, supplier_group:Table MultiSelect→Supplier Group Item, valid_from:Date, valid_upto:Date, company:Link→Company*, currency:Link→Currency, price_discount_slabs:Table→Promotional Scheme Price Discount, product_discount_slabs:Table→Promotional Scheme Product Discount

## Promotional Scheme Price Discount [istable]
disable:Check, rule_description:Small Text*, min_qty:Float, max_qty:Float, min_amount:Currency, max_amount:Currency, rate_or_discount:Select(|Rate|Discount Percentage|Discount Amount), rate:Currency, discount_amount:Currency, discount_percentage:Float, for_price_list:Link→Price List, warehouse:Link→Warehouse, threshold_percentage:Percent, validate_applied_rule:Check, priority:Select(|1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20), apply_multiple_pricing_rules:Check, apply_discount_on_rate:Check

## Promotional Scheme Product Discount [istable]
disable:Check, rule_description:Small Text*, min_qty:Float, max_qty:Float, min_amount:Currency, max_amount:Currency, same_item:Check, free_item:Link→Item, free_qty:Float, free_item_uom:Link→UOM, free_item_rate:Currency, warehouse:Link→Warehouse, threshold_percentage:Percent, priority:Select(|1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20), apply_multiple_pricing_rules:Check, is_recursive:Check, recurse_for:Float, apply_recursion_over:Float, round_free_qty:Check

## PSOA Cost Center [istable]
cost_center_name:Link→Cost Center*

## PSOA Project [istable]
project_name:Link→Project

## Purchase Invoice [is_submittable]
autoname=naming_series: title_field=title
title:Data, naming_series:Select(ACC-PINV-.YYYY.-|ACC-PINV-RET-.YYYY.-)*, supplier:Link→Supplier*, supplier_name:Data, tax_id:Read Only, due_date:Date, is_paid:Check, is_return:Check, apply_tds:Check, company:Link→Company, cost_center:Link→Cost Center, posting_date:Date*, posting_time:Time, set_posting_time:Check, amended_from:Link→Purchase Invoice, on_hold:Check, release_date:Date, hold_comment:Small Text, bill_no:Data, bill_date:Date, return_against:Link→Purchase Invoice, update_billed_amount_in_purchase_order:Check, update_billed_amount_in_purchase_receipt:Check, supplier_address:Link→Address, address_display:Small Text, contact_person:Link→Contact, contact_display:Small Text, contact_mobile:Small Text, contact_email:Small Text, shipping_address:Link→Address, shipping_address_display:Small Text, currency:Link→Currency, conversion_rate:Float, buying_price_list:Link→Price List, price_list_currency:Link→Currency, plc_conversion_rate:Float, ignore_pricing_rule:Check, set_warehouse:Link→Warehouse, rejected_warehouse:Link→Warehouse, is_subcontracted:Check, update_stock:Check, scan_barcode:Data, items:Table→Purchase Invoice Item*, pricing_rules:Table→Pricing Rule Detail, supplied_items:Table→Purchase Receipt Item Supplied, total_qty:Float, base_total:Currency, base_net_total:Currency, total:Currency, net_total:Currency, total_net_weight:Float, tax_category:Link→Tax Category, shipping_rule:Link→Shipping Rule, taxes_and_charges:Link→Purchase Taxes and Charges Template, taxes:Table→Purchase Taxes and Charges, other_charges_calculation:Text Editor, base_taxes_and_charges_added:Currency, base_taxes_and_charges_deducted:Currency, base_total_taxes_and_charges:Currency, taxes_and_charges_added:Currency, taxes_and_charges_deducted:Currency, total_taxes_and_charges:Currency, apply_discount_on:Select(|Grand Total|Net Total), base_discount_amount:Currency, additional_discount_percentage:Float, discount_amount:Currency, base_grand_total:Currency, base_rounding_adjustment:Currency, base_rounded_total:Currency, base_in_words:Data, grand_total:Currency, rounding_adjustment:Currency, rounded_total:Currency, in_words:Data, total_advance:Currency, outstanding_amount:Currency, disable_rounded_total:Check, mode_of_payment:Link→Mode of Payment, cash_bank_account:Link→Account, clearance_date:Date, paid_amount:Currency, base_paid_amount:Currency, write_off_amount:Currency, base_write_off_amount:Currency, write_off_account:Link→Account, write_off_cost_center:Link→Cost Center, allocate_advances_automatically:Check, get_advances:Button, advances:Table→Purchase Invoice Advance, payment_terms_template:Link→Payment Terms Template, payment_schedule:Table→Payment Schedule, tc_name:Link→Terms and Conditions, terms:Text Editor, letter_head:Link→Letter Head, group_same_items:Check, select_print_heading:Link→Print Heading, language:Data, is_internal_supplier:Check, credit_to:Link→Account*, party_account_currency:Link→Currency, is_opening:Select(No|Yes), against_expense_account:Small Text, status:Select(|Draft|Return|Debit Note Issued|Submitted|Paid|Partly Paid|Unpaid|Overdue|Cancel), inter_company_invoice_reference:Link→Sales Invoice, remarks:Small Text, from_date:Date, to_date:Date, auto_repeat:Link→Auto Repeat, update_auto_repeat_reference:Button, tax_withholding_category:Link→Tax Withholding Category, billing_address:Link→Address, billing_address_display:Small Text, project:Link→Project, unrealized_profit_loss_account:Link→Account, represents_company:Link→Company, set_from_warehouse:Link→Warehouse, supplier_warehouse:Link→Warehouse, per_received:Percent, ignore_default_payment_terms_template:Check, advance_tax:Table→Advance Tax, subscription:Link→Subscription, is_old_subcontracting_flow:Check, tax_withholding_net_total:Currency, base_tax_withholding_net_total:Currency, tax_withheld_vouchers:Table→Tax Withheld Vouchers, incoterm:Link→Incoterm, named_place:Data, only_include_allocated_payments:Check, use_company_roundoff_cost_center:Check, use_transaction_date_exchange_rate:Check, supplier_group:Link→Supplier Group, update_outstanding_for_self:Check, dispatch_address_display:Text Editor, dispatch_address:Link→Address, last_scanned_warehouse:Data

## Purchase Invoice Advance [istable]
reference_type:Link→DocType, reference_name:Dynamic Link→reference_type, remarks:Text, reference_row:Data, advance_amount:Currency, allocated_amount:Currency, exchange_gain_loss:Currency, ref_exchange_rate:Float, difference_posting_date:Date

## Purchase Invoice Item [istable]
autoname=hash
item_code:Link→Item, item_name:Data*, description:Text Editor, image:Attach, image_view:Image, received_qty:Float, qty:Float*, rejected_qty:Float, stock_uom:Link→UOM, uom:Link→UOM*, conversion_factor:Float*, stock_qty:Float*, price_list_rate:Currency, discount_percentage:Percent, discount_amount:Currency, base_price_list_rate:Currency, rate:Currency*, amount:Currency*, base_rate:Currency*, base_amount:Currency*, pricing_rules:Small Text, is_free_item:Check, net_rate:Currency, net_amount:Currency, base_net_rate:Currency, base_net_amount:Currency, weight_per_unit:Float, total_weight:Float, weight_uom:Link→UOM, warehouse:Link→Warehouse, rejected_warehouse:Link→Warehouse, quality_inspection:Link→Quality Inspection, batch_no:Link→Batch, serial_no:Text, rejected_serial_no:Text, expense_account:Link→Account, item_tax_template:Link→Item Tax Template, project:Link→Project, cost_center:Link→Cost Center, deferred_expense_account:Link→Account, service_stop_date:Date, enable_deferred_expense:Check, service_start_date:Date, service_end_date:Date, allow_zero_valuation_rate:Check, brand:Link→Brand, item_group:Link→Item Group, item_tax_rate:Code, item_tax_amount:Currency, purchase_order:Link→Purchase Order, bom:Link→BOM, include_exploded_items:Check, is_fixed_asset:Check, asset_location:Link→Location, po_detail:Data, purchase_receipt:Link→Purchase Receipt, page_break:Check, pr_detail:Data, valuation_rate:Currency, rm_supp_cost:Currency, landed_cost_voucher_amount:Currency, manufacturer:Link→Manufacturer, manufacturer_part_no:Data, asset_category:Link→Asset Category, from_warehouse:Link→Warehouse, purchase_invoice_item:Data, stock_uom_rate:Currency, sales_invoice_item:Data, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_with_margin:Currency, base_rate_with_margin:Currency, product_bundle:Link→Product Bundle, apply_tds:Check, serial_and_batch_bundle:Link→Serial and Batch Bundle, rejected_serial_and_batch_bundle:Link→Serial and Batch Bundle, wip_composite_asset:Link→Asset, add_serial_batch_bundle:Button, use_serial_batch_fields:Check, material_request:Link→Material Request, material_request_item:Data, sales_incoming_rate:Currency, distributed_discount_amount:Currency, mapped_additional_discount_amount:Currency, delivered_by_supplier:Check

## Purchase Taxes and Charges [istable]
autoname=hash
category:Select(Valuation and Total|Valuation|Total)*, add_deduct_tax:Select(Add|Deduct)*, charge_type:Select(|Actual|On Net Total|On Previous Row Amount|On Previous Row Total|On Item Quanti)*, row_id:Data, included_in_print_rate:Check, account_head:Link→Account*, cost_center:Link→Cost Center, description:Small Text*, rate:Float, tax_amount:Currency, tax_amount_after_discount_amount:Currency, total:Currency, base_tax_amount:Currency, base_total:Currency, base_tax_amount_after_discount_amount:Currency, item_wise_tax_detail:Code, project:Link→Project, included_in_paid_amount:Check, account_currency:Link→Currency, is_tax_withholding_account:Check, net_amount:Currency, base_net_amount:Currency

## Purchase Taxes and Charges Template
title_field=title
title:Data*, is_default:Check, disabled:Check, company:Link→Company*, taxes:Table→Purchase Taxes and Charges, tax_category:Link→Tax Category

## Repost Accounting Ledger [is_submittable]
company:Link→Company, amended_from:Link→Repost Accounting Ledger, vouchers:Table→Repost Accounting Ledger Items, delete_cancelled_entries:Check, error_log:Code, status:Select(|Queued|In Progress|Partially Reposted|Completed|Failed|Cancelled), scheduled_job:Link→RQ Job

## Repost Accounting Ledger Items [istable]
voucher_type:Link→DocType*, voucher_no:Dynamic Link→voucher_type*, status:Select(Pending|Reposted|Skipped|Failed), traceback:Code

## Repost Accounting Ledger Settings [issingle]
allowed_types:Table→Repost Allowed Types

## Repost Allowed Types [istable]
document_type:Link→DocType, allowed:Check

## Repost Payment Ledger [is_submittable]
posting_date:Date*, voucher_type:Link→DocType, amended_from:Link→Repost Payment Ledger, company:Link→Company*, repost_vouchers:Table→Repost Payment Ledger Items, repost_status:Select(|Queued|Failed|Completed), add_manually:Check, repost_error_log:Long Text

## Repost Payment Ledger Items [istable]
voucher_type:Link→DocType*, voucher_no:Dynamic Link→voucher_type*

## Sales Invoice [is_submittable]
autoname=naming_series: title_field=title
title:Data, naming_series:Select(ACC-SINV-.YYYY.-|ACC-SINV-RET-.YYYY.-)*, customer:Link→Customer, customer_name:Small Text, tax_id:Data, project:Link→Project, is_pos:Check, pos_profile:Link→POS Profile, is_return:Check, company:Link→Company*, cost_center:Link→Cost Center, posting_date:Date*, posting_time:Time, set_posting_time:Check, due_date:Date, amended_from:Link→Sales Invoice, return_against:Link→Sales Invoice, update_billed_amount_in_sales_order:Check, po_no:Data, po_date:Date, customer_address:Link→Address, address_display:Small Text, contact_person:Link→Contact, contact_display:Small Text, contact_mobile:Small Text, contact_email:Data, territory:Link→Territory, shipping_address_name:Link→Address, shipping_address:Small Text, company_address:Link→Address, company_address_display:Small Text, currency:Link→Currency*, conversion_rate:Float*, selling_price_list:Link→Price List*, price_list_currency:Link→Currency*, plc_conversion_rate:Float*, ignore_pricing_rule:Check, set_warehouse:Link→Warehouse, update_stock:Check, scan_barcode:Data, items:Table→Sales Invoice Item*, pricing_rules:Table→Pricing Rule Detail, packed_items:Table→Packed Item, timesheets:Table→Sales Invoice Timesheet, total_billing_amount:Currency, total_qty:Float, base_total:Currency, base_net_total:Currency*, total:Currency, net_total:Currency, total_net_weight:Float, taxes_and_charges:Link→Sales Taxes and Charges Template, shipping_rule:Link→Shipping Rule, tax_category:Link→Tax Category, taxes:Table→Sales Taxes and Charges, other_charges_calculation:Text Editor, base_total_taxes_and_charges:Currency, total_taxes_and_charges:Currency, loyalty_points:Int, loyalty_amount:Currency, redeem_loyalty_points:Check, loyalty_program:Link→Loyalty Program, loyalty_redemption_account:Link→Account, loyalty_redemption_cost_center:Link→Cost Center, apply_discount_on:Select(|Grand Total|Net Total), base_discount_amount:Currency, additional_discount_percentage:Float, discount_amount:Currency, base_grand_total:Currency*, base_rounding_adjustment:Currency, base_rounded_total:Currency, base_in_words:Small Text, grand_total:Currency*, rounding_adjustment:Currency, rounded_total:Currency, in_words:Small Text, total_advance:Currency, outstanding_amount:Currency, allocate_advances_automatically:Check, get_advances:Button, advances:Table→Sales Invoice Advance, payment_terms_template:Link→Payment Terms Template, payment_schedule:Table→Payment Schedule, cash_bank_account:Link→Account, payments:Table→Sales Invoice Payment, base_paid_amount:Currency, paid_amount:Currency, base_change_amount:Currency, change_amount:Currency, account_for_change_amount:Link→Account, write_off_amount:Currency, base_write_off_amount:Currency, write_off_outstanding_amount_automatically:Check, write_off_account:Link→Account, write_off_cost_center:Link→Cost Center, tc_name:Link→Terms and Conditions, terms:Text Editor, letter_head:Link→Letter Head, group_same_items:Check, language:Data, select_print_heading:Link→Print Heading, inter_company_invoice_reference:Link→Purchase Invoice, customer_group:Link→Customer Group, campaign:Link→Campaign, is_discounted:Check, status:Select(|Draft|Return|Credit Note Issued|Submitted|Paid|Partly Paid|Unpaid|Unpaid and Di), source:Link→Lead Source, debit_to:Link→Account*, party_account_currency:Link→Currency, is_opening:Select(No|Yes), remarks:Small Text, sales_partner:Link→Sales Partner, commission_rate:Float, total_commission:Currency, sales_team:Table→Sales Team, from_date:Date, to_date:Date, auto_repeat:Link→Auto Repeat, update_auto_repeat_reference:Button, against_income_account:Small Text, is_consolidated:Check, is_internal_customer:Check, company_tax_id:Data, unrealized_profit_loss_account:Link→Account, represents_company:Link→Company, set_target_warehouse:Link→Warehouse, is_debit_note:Check, disable_rounded_total:Check, additional_discount_account:Link→Account, dispatch_address_name:Link→Address, dispatch_address:Small Text, ignore_default_payment_terms_template:Check, total_billing_hours:Float, amount_eligible_for_commission:Currency, subscription:Link→Subscription, is_cash_or_non_trade_discount:Check, incoterm:Link→Incoterm, named_place:Data, only_include_allocated_payments:Check, use_company_roundoff_cost_center:Check, update_billed_amount_in_delivery_note:Check, update_outstanding_for_self:Check, company_contact_person:Link→Contact, last_scanned_warehouse:Data

## Sales Invoice Advance [istable]
reference_type:Link→DocType, reference_name:Dynamic Link→reference_type, remarks:Text, reference_row:Data, advance_amount:Currency, allocated_amount:Currency, exchange_gain_loss:Currency, ref_exchange_rate:Float, difference_posting_date:Date

## Sales Invoice Item [istable]
autoname=hash
barcode:Data, item_code:Link→Item, item_name:Data*, customer_item_code:Data, description:Text Editor, image_view:Image, image:Attach, qty:Float, stock_uom:Link→UOM, uom:Link→UOM*, conversion_factor:Float*, stock_qty:Float, price_list_rate:Currency, base_price_list_rate:Currency, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_with_margin:Currency, discount_percentage:Percent, discount_amount:Currency, base_rate_with_margin:Currency, rate:Currency*, amount:Currency*, base_rate:Currency*, base_amount:Currency*, pricing_rules:Small Text, is_free_item:Check, net_rate:Currency, net_amount:Currency, base_net_rate:Currency, base_net_amount:Currency, delivered_by_supplier:Check, income_account:Link→Account*, expense_account:Link→Account, item_tax_template:Link→Item Tax Template, cost_center:Link→Cost Center*, deferred_revenue_account:Link→Account, service_stop_date:Date, enable_deferred_revenue:Check, service_start_date:Date, service_end_date:Date, weight_per_unit:Float, total_weight:Float, weight_uom:Link→UOM, warehouse:Link→Warehouse, target_warehouse:Link→Warehouse, quality_inspection:Link→Quality Inspection, batch_no:Link→Batch, allow_zero_valuation_rate:Check, serial_no:Text, item_group:Link→Item Group, brand:Data, item_tax_rate:Small Text, actual_batch_qty:Float, actual_qty:Float, sales_order:Link→Sales Order, so_detail:Data, delivery_note:Link→Delivery Note, dn_detail:Data, delivered_qty:Float, is_fixed_asset:Check, asset:Link→Asset, page_break:Check, finance_book:Link→Finance Book, asset_gross_value:Currency, asset_value_after_depreciation:Currency, project:Link→Project, sales_invoice_item:Data, incoming_rate:Currency, stock_uom_rate:Currency, discount_account:Link→Account, grant_commission:Check, purchase_order:Link→Purchase Order, purchase_order_item:Data, has_item_scanned:Check, serial_and_batch_bundle:Link→Serial and Batch Bundle, pick_serial_and_batch:Button, use_serial_batch_fields:Check, distributed_discount_amount:Currency, mapped_additional_discount_amount:Currency, company_total_stock:Float, pos_invoice_item:Data, pos_invoice:Link→POS Invoice

## Sales Invoice Payment [istable]
mode_of_payment:Link→Mode of Payment*, amount:Currency*, account:Link→Account, type:Read Only, base_amount:Currency, clearance_date:Date, default:Check, reference_no:Data

## Sales Invoice Timesheet [istable]
time_sheet:Link→Timesheet, billing_hours:Float, billing_amount:Currency, timesheet_detail:Data, activity_type:Link→Activity Type, description:Small Text, from_time:Datetime, to_time:Datetime, project_name:Data

## Sales Partner Item [istable]
sales_partner:Link→Sales Partner

## Sales Taxes and Charges [istable]
charge_type:Select(|Actual|On Net Total|On Previous Row Amount|On Previous Row Total|On Item Quanti)*, row_id:Data, account_head:Link→Account*, cost_center:Link→Cost Center, description:Small Text*, included_in_print_rate:Check, rate:Float, tax_amount:Currency, total:Currency, tax_amount_after_discount_amount:Currency, base_tax_amount:Currency, base_total:Currency, base_tax_amount_after_discount_amount:Currency, item_wise_tax_detail:Code, project:Link→Project, included_in_paid_amount:Check, dont_recompute_tax:Check, account_currency:Link→Currency, net_amount:Currency, base_net_amount:Currency

## Sales Taxes and Charges Template
title_field=title
title:Data*, is_default:Check, disabled:Check, company:Link→Company*, taxes:Table→Sales Taxes and Charges, tax_category:Link→Tax Category

## Share Balance [istable]
share_type:Link→Share Type*, from_no:Int*, rate:Currency*, no_of_shares:Int*, to_no:Int*, amount:Currency*, is_company:Check, current_state:Select(|Issued|Purchased)

## Share Transfer [is_submittable]
autoname=ACC-SHT-.YYYY.-.#####
transfer_type:Select(|Issue|Purchase|Transfer)*, date:Date*, from_shareholder:Link→Shareholder, from_folio_no:Data, equity_or_liability_account:Link→Account*, asset_account:Link→Account, to_shareholder:Link→Shareholder, to_folio_no:Data, share_type:Link→Share Type*, from_no:Int*, rate:Currency*, no_of_shares:Int*, to_no:Int*, amount:Currency, company:Link→Company*, remarks:Long Text, amended_from:Link→Share Transfer

## Share Type
autoname=field:title
title:Data*, description:Long Text

## Shareholder
autoname=naming_series: title_field=title
title:Data*, naming_series:Select(ACC-SH-.YYYY.-), folio_no:Data, company:Link→Company*, is_company:Check, share_balance:Table→Share Balance, contact_list:Code

## Shipping Rule
autoname=field:label
label:Data*, disabled:Check, shipping_rule_type:Select(Selling|Buying), company:Link→Company*, account:Link→Account*, cost_center:Link→Cost Center, calculate_based_on:Select(Fixed|Net Total|Net Weight), shipping_amount:Currency, conditions:Table→Shipping Rule Condition, countries:Table→Shipping Rule Country, project:Link→Project

## Shipping Rule Condition [istable]
from_value:Float*, to_value:Float, shipping_amount:Currency*

## Shipping Rule Country [istable]
country:Link→Country*

## South Africa VAT Account [istable]
autoname=account
account:Link→Account

## Subscription
autoname=ACC-SUB-.YYYY.-.#####
status:Select(|Trialling|Active|Past Due Date|Cancelled|Unpaid|Completed), cancelation_date:Date, trial_period_start:Date, trial_period_end:Date, current_invoice_start:Date, current_invoice_end:Date, days_until_due:Int, cancel_at_period_end:Check, plans:Table→Subscription Plan Detail*, apply_additional_discount:Select(|Grand Total|Net Total), additional_discount_percentage:Percent, additional_discount_amount:Currency, party_type:Link→DocType*, party:Dynamic Link→party_type*, sales_tax_template:Link→Sales Taxes and Charges Template, purchase_tax_template:Link→Purchase Taxes and Charges Template, follow_calendar_months:Check, generate_new_invoices_past_due_date:Check, end_date:Date, start_date:Date, cost_center:Link→Cost Center, company:Link→Company, submit_invoice:Check, generate_invoice_at:Select(End of the current subscription period|Beginning of the current subscription per)*, number_of_days:Int

## Subscription Invoice [istable]
document_type:Link→DocType, invoice:Dynamic Link→document_type

## Subscription Plan
autoname=field:plan_name
plan_name:Data*, currency:Link→Currency*, item:Link→Item*, price_determination:Select(|Fixed Rate|Based On Price List|Monthly Rate)*, cost:Currency, price_list:Link→Price List, billing_interval:Select(Day|Week|Month|Year)*, billing_interval_count:Int*, payment_gateway:Link→Payment Gateway Account, cost_center:Link→Cost Center, product_price_id:Data

## Subscription Plan Detail [istable]
qty:Int*, plan:Link→Subscription Plan*

## Subscription Settings [issingle]
grace_period:Int, cancel_after_grace:Check, prorate:Check

## Supplier Group Item [istable]
supplier_group:Link→Supplier Group

## Supplier Item [istable]
supplier:Link→Supplier

## Tax Category
autoname=field:title
title:Data*, disabled:Check

## Tax Rule
autoname=ACC-TAX-RULE-.YYYY.-.#####
tax_type:Select(Sales|Purchase), use_for_shopping_cart:Check, sales_tax_template:Link→Sales Taxes and Charges Template, purchase_tax_template:Link→Purchase Taxes and Charges Template, customer:Link→Customer, supplier:Link→Supplier, item:Link→Item, billing_city:Data, billing_county:Data, billing_state:Data, billing_zipcode:Data, billing_country:Link→Country, tax_category:Link→Tax Category, customer_group:Link→Customer Group, supplier_group:Link→Supplier Group, item_group:Link→Item Group, shipping_city:Data, shipping_county:Data, shipping_state:Data, shipping_zipcode:Data, shipping_country:Link→Country, from_date:Date, to_date:Date, priority:Int, company:Link→Company

## Tax Withheld Vouchers [istable]
autoname=hash
voucher_type:Data, voucher_name:Data, taxable_amount:Currency

## Tax Withholding Account [istable]
company:Link→Company*, account:Link→Account*

## Tax Withholding Category
autoname=Prompt
category_name:Data, rates:Table→Tax Withholding Rate*, accounts:Table→Tax Withholding Account*, consider_party_ledger_amount:Check, tax_on_excess_amount:Check, round_off_tax_amount:Check

## Tax Withholding Rate [istable]
tax_withholding_rate:Float*, single_threshold:Float, cumulative_threshold:Float, from_date:Date*, to_date:Date*

## Territory Item [istable]
territory:Link→Territory

## Transaction Deletion Record Details [istable]
doctype_name:Link→DocType*, docfield_name:Data, no_of_docs:Int, done:Check

## Unreconcile Payment [is_submittable]
amended_from:Link→Unreconcile Payment, company:Link→Company, voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, get_allocations:Button, allocations:Table→Unreconcile Payment Entries

## Unreconcile Payment Entries [istable]
reference_name:Dynamic Link→reference_doctype, allocated_amount:Currency, unlinked:Check, reference_doctype:Link→DocType, account:Data, party_type:Data, party:Data, account_currency:Link→Currency
