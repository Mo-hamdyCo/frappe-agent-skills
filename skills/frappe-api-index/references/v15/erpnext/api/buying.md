# API: buying

### erpnext.buying.doctype.buying_settings.buying_settings
- **class BuyingSettings**(Document) L11
  - `validate(self)` L50
  - `before_save(self)` L67
  - `check_maintain_same_rate(self)` L70
- `is_rejected_material_valued(voucher_type: str, voucher_detail_no: str | None=None)` — Rejected material carries stock value only when something has paid for it. L75
- `is_material_from_in_transit_warehouse(voucher_type: str, voucher_detail_no: str | None)` L94
- `bills_rejected_quantity(doc)` — An invoice that moves stock itself has no receipt to bill the rejected material for it, so L101

### erpnext.buying.doctype.purchase_order.purchase_order
- **class PurchaseOrder**(BuyingController) L42
  - `onload(self)` L194
  - `before_validate(self)` L199
  - `validate(self)` L205
  - `set_last_purchase_rate(self)` L238
  - `set_has_unit_price_items(self)` — If permitted in settings and any item has 0 qty, the PO has unit price items. L251
  - `validate_with_previous_doc(self)` L262
  - `validate_maintain_same_rate(self)` L297
  - `set_tax_withholding(self)` L303
  - `validate_supplier(self)` L333
  - `validate_minimum_order_qty(self)` L357
  - `warn_marginal_min_order_qty(self, itemwise_qty, itemwise_min_order_qty)` — Toast when an item's ordered qty exceeds its minimum only by purchase UOM rounding. L386
  - `validate_bom_for_subcontracting_items(self)` L417
  - `validate_fg_item_for_subcontracting(self)` L426
  - `validate_finished_good_qty(self)` L458
  - `get_schedule_dates(self)` L476
  - `get_last_purchase_rate(self)` [W] — get last purchase rates for all items L484
  - `check_on_hold_or_closed_status(self)` L520
  - `update_ordered_qty(self, po_item_rows=None)` — update requested qty (before ordered_qty is updated) L531
  - `check_modified_date(self)` L546
  - `update_prevdoc_status(self)` L556
  - `update_status(self, status)` L565
  - `on_submit(self)` L586
  - `on_cancel(self)` L610
  - `on_update(self)` L645
  - `update_status_updater(self)` L648
  - `get_sales_order_status_updater()` L652
  - `update_delivered_qty_in_sales_order(self)` — Update delivered qty in Sales Order for drop ship L678
  - `has_drop_ship_item(self)` L692
  - `is_against_so(self)` L695
  - `set_received_qty_for_drop_ship_items(self)` L698
  - `update_reserved_qty_for_subcontract(self)` L703
  - `update_receiving_percentage(self)` L710
  - `set_service_items_for_finished_goods(self)` L720
  - `can_update_items(self)` L739
  - `update_ordered_qty_in_so_for_removed_items(self, removed_items)` — Recalculate the ordered qty of Sales Order rows linked to rows removed through Update Item L750
  - `auto_create_subcontracting_order(self)` L759
  - `close_subcontracting_orders(self)` L764
  - `set_missing_values(self, for_validate=False)` L775
- `item_last_purchase_rate(name, conversion_rate, item_code, conversion_factor=1.0)` — get last purchase rate for an item L784
- `close_or_unclose_purchase_orders(names, status)` [W] L802
- `set_missing_values(source, target)` L828
- `is_unit_price_row(po_item, has_unit_price_items)` L835
- `make_purchase_receipt(source_name, target_doc=None, args=None)` [W] L840
- `make_purchase_invoice(source_name, target_doc=None, args=None)` [W] L905
- `make_purchase_invoice_from_portal(purchase_order_name)` [W] L910
- `get_mapped_purchase_invoice(source_name, target_doc=None, ignore_permissions=False, args=None)` L923
- `get_list_context(context=None)` L1027
- `update_status(status, name)` [W] L1043
- `make_inter_company_sales_order(source_name, target_doc=None)` [W] L1058
- `make_subcontracting_order(source_name, target_doc=None, save=False, submit=False, notify=False)` [W] L1065
- `is_po_fully_subcontracted(po_name)` L1092
- `get_mapped_subcontracting_order(source_name, target_doc=None)` L1102

### erpnext.buying.doctype.purchase_order.purchase_order_dashboard
- `get_data()` L4

### erpnext.buying.doctype.purchase_order_item.purchase_order_item
- **class PurchaseOrderItem**(Document) L9
- `on_doctype_update()` L103

### erpnext.buying.doctype.purchase_order_item_supplied.purchase_order_item_supplied
- **class PurchaseOrderItemSupplied**(Document) L8

### erpnext.buying.doctype.purchase_receipt_item_supplied.purchase_receipt_item_supplied
- **class PurchaseReceiptItemSupplied**(Document) L8

### erpnext.buying.doctype.request_for_quotation.request_for_quotation
- **class RequestforQuotation**(BuyingController) L32
  - `before_validate(self)` L76
  - `validate(self)` L81
  - `set_missing_item_names(self)` L98
  - `set_has_unit_price_items(self)` — If permitted in settings and any item has 0 qty, the RFQ has unit price items. L103
  - `set_data_for_supplier(self)` L115
  - `validate_with_previous_doc(self)` L136
  - `validate_duplicate_supplier(self)` L152
  - `validate_supplier_list(self)` L157
  - `set_contact_and_email_id(self)` L180
  - `clear_previous_supplier_contact(self, rfq_supplier)` — Clear the contact and email left from the row's previous supplier. L190
  - `validate_email_id(self, args)` L204
  - `on_submit(self)` L212
  - `before_print(self, settings=None)` — Use the first suppliers data to render the print preview. L219
  - `on_cancel(self)` L228
  - `get_supplier_email_preview(self, supplier)` [W] — Returns formatted email preview as string. L232
  - `send_to_supplier(self)` — Sends RFQ mail to involved suppliers. L244
  - `get_link(self)` L260
  - `update_supplier_part_no(self, supplier)` L270
  - `update_supplier_contact(self, rfq_supplier, link)` — Create a new user for the supplier if not set in contact L277
  - `link_supplier_contact(self, rfq_supplier, user)` — If no Contact, create a new contact against Supplier. If Contact exists, check if email an L292
  - `update_user_in_supplier(self, supplier, user)` — Update user in Supplier. L315
  - `create_user(self, rfq_supplier, link)` L332
  - `supplier_rfq_mail(self, data, update_password_link, rfq_link, preview=False)` L355
  - `send_email(self, data, sender, subject, message, attachments)` L424
  - `get_attachments(self)` L438
  - `update_rfq_supplier_status(self, sup_name=None)` L441
- `can_link_portal_user(user, supplier)` — Only a Website User that is no other party's portal user may become the supplier's portal  L465
- `send_supplier_emails(rfq_name)` [W] L475
- `check_portal_enabled(reference_doctype)` L483
- `get_list_context(context=None)` L492
- `make_supplier_quotation_from_rfq(source_name, target_doc=None, for_supplier=None)` [W] L508
- `create_supplier_quotation(doc: str | Document | dict)` [W] L548
- `get_quotable_rfq(rfq_name, supplier)` — Return the submitted Request for Quotation `supplier` was invited to quote on. L582
- `validate_existing_supplier_quotation(supplier, request_for_quotation)` L591
- `add_items(sq_doc, supplier, rfq, items)` L619
- `create_rfq_items(sq_doc, supplier, rfq_row, data)` — Take the item and its UOM from the RFQ row; only the qty and rate come from the supplier. L631
- `get_pdf(name: str, supplier: str, print_format: str | None=None, language: str | None=None, letterhead: str | None=None)` [W] L668
- `get_item_from_material_requests_based_on_supplier(source_name, target_doc=None)` [W] L691
- `get_supplier_tag()` [W] L746
- `get_rfq_containing_supplier(doctype, txt, searchfield, start, page_len, filters)` [W] L755

### erpnext.buying.doctype.request_for_quotation.request_for_quotation_dashboard
- `get_data()` L1

### erpnext.buying.doctype.request_for_quotation_item.request_for_quotation_item
- **class RequestforQuotationItem**(Document) L8

### erpnext.buying.doctype.request_for_quotation_supplier.request_for_quotation_supplier
- **class RequestforQuotationSupplier**(Document) L8

### erpnext.buying.doctype.supplier.supplier
- **class Supplier**(TransactionBase) L29
  - `onload(self)` — Load address and contacts in `__onload` L84
  - `before_save(self)` L89
  - `is_blocked_for(self, hold_type: str)` — Whether transactions of `hold_type` ("Invoices", "Payments" or "All") are on hold today. L96
  - `load_dashboard_info(self)` L104
  - `autoname(self)` L108
  - `on_update(self)` L117
  - `add_role_for_user(self)` L122
  - `validate(self)` L146
  - `validate_supplier_group(self)` L166
  - `validate_primary_contact_and_address(self)` L176
  - `get_supplier_group_details(self)` [W] L201
  - `validate_internal_supplier(self)` L217
  - `create_primary_contact(self)` L247
  - `create_primary_address(self)` L257
  - `on_trash(self)` L269
  - `before_rename(self, olddn, newdn, merge=False)` L277
  - `after_rename(self, olddn, newdn, merge=False)` L281
- `get_supplier_primary(doctype, txt, searchfield, start, page_len, filters)` [W] L288

### erpnext.buying.doctype.supplier.supplier_dashboard
- `get_data()` L4

### erpnext.buying.doctype.supplier_quotation.supplier_quotation
- **class SupplierQuotation**(BuyingController) L20
  - `before_validate(self)` L111
  - `validate(self)` L115
  - `on_submit(self)` L131
  - `on_cancel(self)` L135
  - `on_trash(self)` L139
  - `set_has_unit_price_items(self)` — If permitted in settings and any item has 0 qty, the SQ has unit price items. L142
  - `validate_with_previous_doc(self)` L154
  - `validate_valid_till(self)` L169
  - `get_request_for_quotations(self)` L173
  - `update_rfq_supplier_status(self, include_me, previous_rfqs: set[str] | None=None)` L176
- `get_list_context(context=None)` L226
- `make_purchase_order(source_name, target_doc=None, args=None)` [W] L243
- `make_purchase_invoice(source_name, target_doc=None)` [W] L298
- `make_quotation(source_name, target_doc=None)` [W] L319
- `set_expired_status()` L343
- `get_purchased_items(supplier_quotation: str)` L355

### erpnext.buying.doctype.supplier_quotation.supplier_quotation_dashboard
- `get_data()` L4

### erpnext.buying.doctype.supplier_quotation_item.supplier_quotation_item
- **class SupplierQuotationItem**(Document) L8

### erpnext.buying.doctype.supplier_scorecard.supplier_scorecard
- **class SupplierScorecard**(Document) L23
  - `validate(self)` L56
  - `on_update(self)` L62
  - `notify_standing(self)` L75
  - `get_standing_recipients(self)` L89
  - `on_trash(self)` L95
  - `validate_standings(self)` L99
  - `validate_criteria_weights(self)` L120
  - `calculate_total_score(self)` L128
  - `update_standing(self)` L166
  - `score_within_standing(self, standing, highest_grade)` L181
- `get_timeline_data(doctype: str, name: str)` L189
- `daterange(start_date, end_date)` L216
- `refresh_scorecards()` L221
- `make_all_scorecards(docname: str)` L244
- `create_scorecard_periods(sc)` L252
- `get_scorecard_date(period, start_date)` L294
- `make_default_records()` L304

### erpnext.buying.doctype.supplier_scorecard.supplier_scorecard_dashboard
- `get_data()` L4

### erpnext.buying.doctype.supplier_scorecard_criteria.supplier_scorecard_criteria
- **class InvalidFormulaVariable**(frappe.ValidationError) L12
- **class SupplierScorecardCriteria**(Document) L16
  - `validate(self)` L31
  - `validate_variables(self)` L35
  - `validate_formula(self)` L39
- `get_criteria_list()` [W] — Get the list of criteria L53
- `get_variables(criteria_name)` L60

### erpnext.buying.doctype.supplier_scorecard_period.supplier_scorecard_period
- **class SupplierScorecardPeriod**(Document) L17
  - `validate(self)` L44
  - `validate_overlapping_period(self)` L53
  - `validate_criteria_weights(self)` L61
  - `calculate_variables(self)` L69
  - `calculate_criteria(self)` L78
  - `calculate_score(self)` L99
  - `calculate_weighted_score(self, weighing_function)` L106
  - `get_eval_statement(self, formula)` L119
- `has_overlapping_period(scorecard, start_date, end_date)` L135
- `get_overlapping_period_end(scorecard, start_date, end_date)` L139
- `import_string_path(path)` L155
- `make_supplier_scorecard(source_name, target_doc=None)` L163

### erpnext.buying.doctype.supplier_scorecard_scoring_criteria.supplier_scorecard_scoring_criteria
- **class SupplierScorecardScoringCriteria**(Document) L8

### erpnext.buying.doctype.supplier_scorecard_scoring_standing.supplier_scorecard_scoring_standing
- **class SupplierScorecardScoringStanding**(Document) L8

### erpnext.buying.doctype.supplier_scorecard_scoring_variable.supplier_scorecard_scoring_variable
- **class SupplierScorecardScoringVariable**(Document) L8

### erpnext.buying.doctype.supplier_scorecard_standing.supplier_scorecard_standing
- **class SupplierScorecardStanding**(Document) L9
- `get_scoring_standing(standing_name)` [W] L35
- `get_standings_list()` [W] L43

### erpnext.buying.doctype.supplier_scorecard_variable.supplier_scorecard_variable
- **class VariablePathNotFound**(frappe.ValidationError) L19
- **class SupplierScorecardVariable**(Document) L23
  - `validate(self)` L39
  - `validate_path_exists(self)` L42
- `get_total_workdays(scorecard)` — Gets the number of days in this period L58
- `get_item_workdays(scorecard)` — Gets the number of days in this period L63
- `get_total_cost_of_shipments(scorecard)` — Gets the total cost of all shipments in the period (based on Purchase Orders) L81
- `get_cost_of_delayed_shipments(scorecard)` — Gets the total cost of all delayed shipments in the period (based on Purchase Receipts - P L108
- `get_cost_of_on_time_shipments(scorecard)` — Gets the total cost of all on_time shipments in the period (based on Purchase Receipts) L113
- `get_total_days_late(scorecard)` — Gets the number of item days late in the period (based on Purchase Receipts vs POs) L146
- `get_on_time_shipments(scorecard)` — Counts PO lines (scheduled in the period) fully received, rejected qty included, on or bef L184
- `get_late_shipments(scorecard)` — Gets the number of late shipments (counting each item) in the period (based on Purchase Re L223
- `get_total_received(scorecard)` — Gets the total number of received shipments in the period (based on Purchase Receipts) L228
- `get_total_received_amount(scorecard)` — Gets the total amount (in company currency) received in the period (based on Purchase Rece L254
- `get_total_received_items(scorecard)` — Gets the total number of received shipments in the period (based on Purchase Receipts) L280
- `get_total_rejected_amount(scorecard)` — Gets the total amount (in company currency) rejected in the period (based on Purchase Rece L306
- `get_total_rejected_items(scorecard)` — Gets the total number of rejected items in the period (based on Purchase Receipts) L332
- `get_total_accepted_amount(scorecard)` — Gets the total amount (in company currency) accepted in the period (based on Purchase Rece L358
- `get_total_accepted_items(scorecard)` — Gets the total number of rejected items in the period (based on Purchase Receipts) L384
- `get_total_shipments(scorecard)` — Gets the total number of ordered shipments to arrive in the period (based on Purchase Rece L410
- `get_ordered_qty(scorecard)` — Returns the total number of ordered quantity (based on Purchase Orders) L436
- `get_rfq_total_number(scorecard)` — Gets the total number of RFQs sent to supplier L453
- `get_rfq_total_items(scorecard)` — Gets the total number of RFQ items sent to supplier L475
- `get_sq_total_number(scorecard)` — Gets the total number of RFQ items sent to supplier L502
- `get_sq_total_items(scorecard)` — Gets the total number of RFQ items sent to supplier L532
- `get_rfq_response_days(scorecard)` — Gets the total number of days it has taken a supplier to respond to rfqs in the period L565

### erpnext.buying.report.item_wise_purchase_history.item_wise_purchase_history
- `execute(filters=None)` L14
- `get_columns(filters)` L28
- `get_data(filters)` L153
- `get_supplier_details()` L191
- `get_item_details()` L202
- `get_purchase_order_details(company_list, filters)` L210
- `get_chart_data(data)` L259

### erpnext.buying.report.procurement_tracker.procurement_tracker
- `execute(filters=None)` L14
- `get_columns(filters)` L21
- `apply_filters_on_query(filters, parent, child, query)` L135
- `get_data(filters)` L154
- `get_ordered_qty_by_request_item(request_items)` L197
- `get_request_qty_column(parent, child)` — Order line quantity in its request's unit: finished goods for subcontracting. L214
- `get_actual_cost(po, pi_records)` — Invoiced amount, or the line amount while the order can still be billed. L223
- `get_estimated_cost(po, mr_record, ordered_qty_by_request_item)` — Request item amount shared across all its submitted Purchase Order lines by ordered qty. L230
- `get_mapped_mr_details(filters, request_items)` L238
- `get_hidden_order_statuses(filters)` L293
- `get_mapped_pi_records(filters)` L299
- `get_mapped_pr_records()` L318
- `get_po_entries(filters)` L337

### erpnext.buying.report.purchase_analytics.purchase_analytics
- `execute(filters=None)` L9

### erpnext.buying.report.purchase_order_analysis.purchase_order_analysis
- `execute(filters=None)` L17
- `validate_filters(filters)` L37
- `get_data(filters)` L47
- `update_received_amount(data)` L102
- `update_billed_qty(data)` L109
- `get_billed_qty_data(data)` L116
- `get_received_amount_data(data)` L139
- `prepare_data(data, filters)` L168
- `prepare_chart_data(pending, completed)` L223
- `get_columns(filters)` L233

### erpnext.buying.report.purchase_order_trends.purchase_order_trends
- `execute(filters=None)` L10
- `get_chart_data(data, conditions, filters)` L20

### erpnext.buying.report.requested_items_to_order_and_receive.requested_items_to_order_and_receive
- `execute(filters=None)` L15
- `validate_filters(filters)` L30
- `get_data(filters)` L40
- `get_conditions(filters, query, mr, mr_item)` L83
- `update_qty_columns(row_to_update, data_row)` L101
- `prepare_data(data, filters)` — Prepare consolidated Report data and Chart data L107
- `prepare_chart_data(item_data)` L153
- `get_columns(filters)` L184

### erpnext.buying.report.subcontract_order_summary.subcontract_order_summary
- `execute(filters=None)` L11
- `get_data(report_filters)` L21
- `get_subcontracted_orders(report_filters)` L33
- `get_filters(report_filters)` L50
- `get_supplied_items(orders, report_filters)` L71
- `prepare_subcontracted_data(orders, supplied_items)` L103
- `get_subcontracted_data(order_details, data)` L119
- `get_columns(filters)` L134

### erpnext.buying.report.subcontracted_item_to_be_received.subcontracted_item_to_be_received
- `execute(filters=None)` L11
- `get_columns(filters)` L22
- `get_data(data, filters)` L62
- `get_subcontract_orders(filters)` L82
- `get_subcontract_order_supplied_item(order_type, orders)` L99

### erpnext.buying.report.subcontracted_raw_materials_to_be_transferred.subcontracted_raw_materials_to_be_transferred
- `execute(filters=None)` L11
- `get_columns(filters)` L22
- `get_data(filters)` L52
- `get_order_items_to_supply(filters)` L66

### erpnext.buying.report.supplier_quotation_comparison.supplier_quotation_comparison
- `execute(filters=None)` L15
- `validate_filters(filters)` L31
- `get_data(filters)` L37
- `get_permitted_supplier_quotations(filters)` L104
- `prepare_data(supplier_quotation_data, filters)` L116
- `flag_cheapest_quotes(rows_by_item)` L187
- `get_price_per_stock_unit(amount, rate, data)` L195
- `prepare_chart_data(suppliers, qty_list, supplier_qty_price_map, company_currency)` L201
- `get_columns(filters)` L230
- `get_message()` L325
- `set_default_supplier(item_code: str, supplier: str, company: str)` [W] L339

### erpnext.buying.utils
- `update_last_purchase_rate(doc, is_submit)` — updates last_purchase_rate in item table for each item L15
- `validate_for_items(doc)` L54
- `validate_duplicate_items(doc)` L64
- `set_stock_levels(row)` L82
- `validate_item_and_get_basic_data(row)` L105
- `validate_stock_item_warehouse(row, item)` L118
- `check_on_hold_or_closed_status(doctype, docname)` L127
- `get_linked_material_requests(items)` [W] L135
- `get_qty_to_order(rows, link_field: str)` — Qty of each row left to order, in its UOM, from the unrounded stock qty of submitted Purch L190
