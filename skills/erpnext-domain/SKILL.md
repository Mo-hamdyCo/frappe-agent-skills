---
name: erpnext-domain
description: ERPNext v15 accounting, stock and document-lifecycle rules for customizations. Use whenever code or config touches Sales/Purchase Invoice, Payment Entry, Journal Entry, GL Entry, Payment Ledger, Stock Entry, Stock Ledger, valuation, submit/cancel/amend, frozen dates or accounting periods, reposting, accounting dimensions, mapped documents (make_*), workflows, or reports on financial or stock data in ERPNext.
---

# ERPNext v15 Domain Rules

Verified against the v15 source (paths in brackets). Use with `frappe-api-index` (exact signatures), `frappe-document-lifecycle` and `frappe-conventions`.

## Ledgers are outputs, never inputs

- Accounting documents post **GL Entries** when submitted: e.g. `SalesInvoice.on_submit` calls `self.make_gl_entries()` [`accounts/doctype/sales_invoice/sales_invoice.py`]. Each document builds its own GL map (`get_gl_entries()`) and posts it through `erpnext.accounts.general_ledger.make_gl_entries`.
- Cancelling reverses them via `make_reverse_gl_entries` [`accounts/general_ledger.py`]. GL Entry rows carry an `is_cancelled` flag, so reports must filter `is_cancelled = 0`.
- Payment Ledger Entries are written by `create_payment_ledger_entry` [`accounts/utils.py`]. Stock documents write **Stock Ledger Entries** through `make_sl_entries` [`stock/stock_ledger.py`], which also updates **Bin**.
- **Never insert, update or delete GL Entry, Payment Ledger Entry, Stock Ledger Entry or Bin directly** (SQL, ORM or `db.set_value`). Fix data by cancel and amend, a correcting document (Journal Entry, Stock Reconciliation), or the standard repost tools below.

## Standard repost / correction tools (use these instead of SQL)

| Need | Standard feature (DocType) |
|---|---|
| Recalculate stock valuation / SLE after a change | Repost Item Valuation |
| Rebuild GL for documents | Repost Accounting Ledger |
| Rebuild Payment Ledger | Repost Payment Ledger |
| Fix quantities | Stock Reconciliation |

Backdated stock postings trigger repost of later entries (`repost_future_sle`, `update_qty_in_future_sle` in `stock/stock_ledger.py`). Warn the user: it is expensive on large item histories and changes valuation of later documents.

## Submit / cancel / amend

- `docstatus`: 0 draft, 1 submitted, 2 cancelled. Submitted documents only allow edits to `allow_on_submit` fields.
- To change a submitted document: cancel, then amend (new document `-1`). Cancel is blocked while dependent documents exist.
- `db_set` / `frappe.db.set_value` on a submitted document does not repost ledgers. Only for non-financial flags.
- Event order and what each hook sees: see `frappe-document-lifecycle`.

## Accounting rules

- Outstanding comes from the Payment Ledger. Use the helpers (`get_outstanding_invoices`, `get_balance_on` in `erpnext.accounts.utils`; `get_party_account` in `erpnext.accounts.party`) instead of recomputing.
- Posting date checks: `check_freezing_date` (Accounts Settings `acc_frozen_upto`) and `validate_accounting_period` live in `accounts/general_ledger.py`. Do not bypass them with `ignore_*` flags.
- Custom analytics: prefer **Accounting Dimensions** over custom fields on GL (`get_accounting_dimensions` in the index). Dimensions propagate to ledger entries.
- Multi-currency: documents carry amounts in transaction and base currency plus a conversion rate. Use the document's rate, never a separately fetched one. Exchange gain/loss is a separate flow (`make_exchange_gain_loss_journal` in `controllers/accounts_controller.py`).
- Custom posting logic: extend the document's GL map through a `doc_events` hook or a controller override, keep debit equal to credit, and test submit, cancel and amend.
- Rounding differences go to the configured rounding account. Do not "fix" by editing amounts.

## Stock rules

- Stock effects are written on submit when the document updates stock; valuation (FIFO or Moving Average) comes from SLE order.
- Negative stock, batch/serial and valuation method come from Stock Settings and Item. Read them; do not hardcode.
- Correct quantities with Stock Reconciliation or a stock document, never by editing Bin or SLE.

## Reuse standard flows

- Document-to-document creation: use the existing `make_*` functions (e.g. `make_sales_invoice`, `make_delivery_note`, `make_purchase_invoice` in the selling/buying/stock modules) built on `frappe.model.mapper.get_mapped_doc`. Do not copy fields by hand.
- Approvals: use **Workflow**, not hardcoded status checks.
- Reports: Script Report with `frappe.qb`; ledgers: filter `is_cancelled = 0`; documents: `docstatus = 1`.

## Review checklist

1. Does it change ledgers or stock directly? Redesign.
2. What happens on cancel and amend?
3. Multi-currency, backdated dates, frozen period?
4. Idempotent if saved or submitted twice?
5. Is there an existing function or standard feature (check the index)?
6. Performance at volume (loops, per-row queries, reposting)?
