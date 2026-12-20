# API: accounts.deferred_revenue

### erpnext.accounts.deferred_revenue
- `validate_service_stop_date(doc)` — Validates service_stop_date for Purchase Invoice and Sales Invoice L27
- `build_conditions(process_type, account, company)` L58
- `convert_deferred_expense_to_expense(deferred_process, start_date=None, end_date=None, conditions='')` L72
- `convert_deferred_revenue_to_income(deferred_process, start_date=None, end_date=None, conditions='')` L102
- `get_booking_dates(doc, item, posting_date=None, prev_posting_date=None)` L131
- `calculate_monthly_amount(doc, item, last_gl_entry, start_date, end_date, total_days, total_booking_days, account_currency)` L194
- `calculate_amount(doc, item, last_gl_entry, total_days, total_booking_days, account_currency)` L249
- `get_already_booked_amount(doc, item)` L275
- `get_already_booked_amounts(doc, items)` — Get recognized or reserved amounts for invoice rows in both currencies. L279
- `validate_deferred_revenue_return_cancellation(doc)` L355
- `get_deferred_revenue_returns(doc)` — Return net amounts of credit note rows posted to deferred revenue, grouped by original row L390
- `book_deferred_income_or_expense(doc, deferred_process, posting_date=None)` L430
- `process_deferred_accounting(posting_date=None)` — Converts deferred income/expense into income/expense L553
- `make_gl_entries(doc, credit_account, debit_account, against, amount, base_amount, posting_date, project, account_currency, cost_center, item, deferred_process=None)` L587
- `send_mail(deferred_process)` L660
- `book_revenue_via_journal_entry(doc, credit_account, debit_account, amount, base_amount, posting_date, project, account_currency, cost_center, item, deferred_process=None, submit='No')` L670
- `get_deferred_booking_accounts(doctype, voucher_detail_no, dr_or_cr)` L738
