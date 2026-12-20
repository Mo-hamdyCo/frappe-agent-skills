# API: selling

### erpnext.selling.doctype.customer.customer
- **class Customer**(TransactionBase) L38
  - `onload(self)` — Load address and contacts in `__onload` L106
  - `load_dashboard_info(self)` L111
  - `autoname(self)` L115
  - `get_customer_name(self)` L124
  - `after_insert(self)` — If customer created from Lead, update customer id in quotations, opportunities L152
  - `validate(self)` L156
  - `validate_lead_not_converted(self)` L188
  - `get_customer_group_details(self)` [W] L201
  - `check_customer_group_change(self)` L227
  - `validate_default_bank_account(self)` L234
  - `validate_internal_customer(self)` L244
  - `validate_primary_contact_and_address(self)` L274
  - `is_linked_to_self(self, doctype, name)` L287
  - `on_update(self)` L304
  - `add_role_for_user(self)` L320
  - `update_customer_groups(self)` L324
  - `create_primary_contact(self)` L331
  - `create_primary_address(self)` L339
  - `update_lead_status(self)` — If Customer created from Lead, update lead status to "Converted" L349
  - `link_lead_records(self, doctype: str, party_type_field: str)` L359
  - `link_address_and_contact(self)` L374
  - `copy_communication(self)` L401
  - `validate_name_with_customer_group(self, name=None)` L412
  - `validate_customer_group(self)` L421
  - `validate_duplicate_credit_limit_company(self)` L432
  - `validate_credit_limit_on_change(self)` L439
  - `on_trash(self)` L469
  - `before_rename(self, olddn, newdn, merge=False)` L479
  - `after_rename(self, olddn, newdn, merge=False)` L484
  - `set_loyalty_program(self)` L488
- `create_contact(contact, party_type, party, email)` — Create contact based on given contact name L507
- `make_quotation(source_name, target_doc=None)` [W] L525
- `make_opportunity(source_name, target_doc=None)` [W] L550
- `get_loyalty_programs(doc)` [W] — returns applicable loyalty programs for a customer L593
- `get_nested_links(link_doctype, link_name, ignore_permissions=False)` L620
- `check_credit_limit(customer, company, ignore_outstanding_sales_order=False, extra_amount=0)` L625
- `send_emails(args)` [W] L690
- `get_credit_controller_users()` L709
- `get_customer_outstanding(customer, company, ignore_outstanding_sales_order=False, cost_center=None)` L714
- `get_sales_order_outstanding(customer, company, delivered_only=False)` L815
- `get_credit_limit(customer, company)` L857
- `is_sales_order_credit_check_bypassed(customer, company)` L861
- `get_credit_limit_settings(customer, company)` L865
- `make_contact(args, is_primary_contact=1)` L897
- `make_address(args, is_primary_address=1, is_shipping_address=1)` L942
- `get_customer_primary(doctype, txt, searchfield, start, page_len, filters)` [W] L983
- `parse_full_name(full_name: str)` — Parse full name into first name, middle name and last name L1016

### erpnext.selling.doctype.customer.customer_dashboard
- `get_data()` L4

### erpnext.selling.doctype.customer_credit_limit.customer_credit_limit
- **class CustomerCreditLimit**(Document) L9

### erpnext.selling.doctype.industry_type.industry_type
- **class IndustryType**(Document) L8

### erpnext.selling.doctype.installation_note.installation_note
- **class InstallationNote**(TransactionBase) L13
  - `validate(self)` L65
  - `validate_with_previous_doc(self)` L75
  - `validate_prevdoc_references(self)` L92
  - `is_serial_no_added(self, item_code, serial_no)` L116
  - `is_serial_no_exist(self, item_code, serial_no)` L123
  - `get_prevdoc_serial_no(self, prevdoc_detail_docname)` L128
  - `is_serial_no_match(self, cur_s_no, prevdoc_s_no, prevdoc_docname)` L132
  - `validate_serial_no(self)` L139
  - `validate_installation_date(self)` L151
  - `check_item_table(self)` L160
  - `on_update(self)` L164
  - `on_submit(self)` L167
  - `on_cancel(self)` L172

### erpnext.selling.doctype.installation_note_item.installation_note_item
- **class InstallationNoteItem**(Document) L8

### erpnext.selling.doctype.party_specific_item.party_specific_item
- **class PartySpecificItem**(Document) L11
  - `validate(self)` L26
- `get_party_specific_items(party)` — Return the item values each rule field allows for this party. L41

### erpnext.selling.doctype.product_bundle.product_bundle
- **class ProductBundle**(Document) L12
  - `autoname(self)` L29
  - `validate(self)` L32
  - `on_trash(self)` L42
  - `validate_main_item(self)` — Validates, main Item is not a stock item L78
  - `validate_child_items(self)` L85
  - `validate_not_nested(self)` L100
  - `validate_child_items_uom(self)` L121
  - `validate_child_items_qty_non_zero(self)` L144
- `get_new_item_code(doctype, txt, searchfield, start, page_len, filters)` [W] L156

### erpnext.selling.doctype.product_bundle_item.product_bundle_item
- **class ProductBundleItem**(Document) L8

### erpnext.selling.doctype.quotation.quotation
- **class Quotation**(SellingController) L23
  - `set_indicator(self)` L130
  - `before_validate(self)` L138
  - `validate(self)` L143
  - `after_insert(self)` L162
  - `before_submit(self)` L165
  - `validate_valid_till(self)` L168
  - `set_has_alternative_item(self)` — Mark 'Has Alternative Item' for rows. L172
  - `set_has_unit_price_items(self)` — If permitted in settings and any item has 0 qty, the SO has unit price items. L182
  - `get_ordered_status(self)` L193
  - `get_valid_items(self)` — Collapse each alternatives set to its ordered row, or keep the main row if none was ordere L211
  - `is_fully_ordered(self)` L245
  - `is_partially_ordered(self)` L248
  - `update_lead(self)` L251
  - `set_customer_name(self)` L255
  - `update_opportunity(self, status)` L268
  - `update_opportunity_status(self, status, opportunity=None)` L276
  - `declare_enquiry_lost(self, lost_reasons_list: list, competitors: list, detailed_reason: str | None=None)` [W] L284
  - `on_submit(self)` L323
  - `before_cancel(self)` L333
  - `on_cancel(self)` L338
  - `carry_forward_communication(self)` L346
  - `print_other_charges(self, docname)` L358
  - `on_recurring(self, reference_doc, auto_repeat_doc)` L367
  - `get_rows_with_alternatives(self)` L370
- `get_list_context(context=None)` L387
- `validate_quotation_expiry(source_name)` L403
- `make_sales_order(source_name: str, target_doc=None, args=None)` [W] L417
- `set_expired_status()` L539
- `get_opportunities_of_quotations(quotations: list[str])` — Opportunities linked in the header or the items of the quotations. L570
- `make_sales_invoice(source_name, target_doc=None, args=None)` [W] L587
- `get_existing_customer_name(quotation_to, party_name)` L663
- `create_customer_from_lead(lead_name, ignore_permissions=False)` L677
- `create_customer_from_prospect(prospect_name, ignore_permissions=False)` L690
- `handle_mandatory_error(e, customer, lead_name)` L703
- `get_ordered_items(quotation: str)` [W] L718

### erpnext.selling.doctype.quotation.quotation_dashboard
- `get_data()` L4

### erpnext.selling.doctype.quotation_item.quotation_item
- **class QuotationItem**(Document) L8

### erpnext.selling.doctype.sales_order.sales_order
- **class WarehouseRequired**(frappe.ValidationError) L69
- **class SalesOrder**(SellingController) L73
  - `onload(self)` L226
  - `before_validate(self)` L242
  - `validate(self)` L247
  - `reset_skip_delivery_note(self)` — Clear the flag carried over when the order type changes from Maintenance. L284
  - `set_has_unit_price_items(self)` — If permitted in settings and any item has 0 qty, the SO has unit price items. L295
  - `validate_po(self)` L306
  - `validate_for_items(self)` L348
  - `product_bundle_has_stock_item(self, product_bundle)` — Returns true if product bundle has stock item L360
  - `validate_sales_mntc_quotation(self)` L371
  - `validate_delivery_date(self)` L383
  - `validate_proj_cust(self)` L407
  - `validate_warehouse(self)` L419
  - `validate_with_previous_doc(self)` L438
  - `validate_maintain_same_rate(self)` L453
  - `update_enquiry_status(self, prevdoc, flag)` L457
  - `update_prevdoc_status(self, flag=None)` L465
  - `validate_drop_ship(self)` L475
  - `on_submit(self)` L480
  - `on_cancel(self)` L502
  - `update_project(self, previous_projects: set[str] | None=None)` — Refresh the sales amount of every project the order names, and of `previous_projects`: the L533
  - `get_projects(self)` — The order's project and the projects its rows name. L544
  - `check_credit_limit(self)` L548
  - `check_nextdoc_docstatus(self)` L552
  - `check_modified_date(self)` L568
  - `update_status(self, status)` L574
  - `validate_no_reserved_stock(self)` — Closing must not strand reserved stock; the user unreserves it deliberately (like row clos L596
  - `update_reserved_qty(self, so_item_rows=None)` — update requested qty (before ordered_qty is updated) L605
  - `on_update(self)` L630
  - `on_update_after_submit(self)` L633
  - `before_update_after_submit(self)` L639
  - `validate_supplier_after_submit(self)` — Check that supplier is the same after submit if PO is already made L646
  - `update_delivery_status(self)` — Update delivery status from Purchase Order for drop shipping L665
  - `get_drop_ship_delivered_qty(self, item)` — Qty of the delivered drop-ship Purchase Orders of `item`, in the Sales Order UOM. L679
  - `update_picking_status(self)` L699
  - `update_billing_percentage(self, update_modified=True)` L727
  - `set_indicator(self)` — Set indicator for portal L742
  - `on_recurring(self, reference_doc, auto_repeat_doc)` L756
  - `validate_serial_no_based_delivery(self)` L787
  - `validate_reserved_stock(self)` — Uncheck Reserve Stock when stock reservation is disabled, and on non-stock items. L822
  - `has_unreserved_stock(self)` — Returns True if there is any unreserved item in the Sales Order. L835
  - `create_stock_reservation_entries(self, items_details: list[dict] | None=None, from_voucher_type: Literal['Pick List', 'Purchase Receipt']=None, notify=True)` [W] — Whitelisted entry point: authorise the caller, then reserve. L851
  - `cancel_stock_reservation_entries(self, sre_list=None, notify=True)` [W] — Cancel Stock Reservation Entries for Sales Order Items. L884
  - `set_missing_values(self, for_validate=False)` L897
- `get_unreserved_qty(item: object, reserved_qty_details: dict)` — Returns the unreserved quantity for the Sales Order Item. L906
- `get_list_context(context=None)` L918
- `close_or_unclose_sales_orders(names, status)` [W] L935
- `get_requested_item_qty(sales_order)` L961
- `make_material_request(source_name: str, target_doc: str | dict | Document | None=None)` [W] L975
- `make_project(source_name, target_doc=None)` [W] L1053
- `make_delivery_note(source_name, target_doc=None, kwargs=None)` [W] L1081
- `get_qty_net_of_returns(so_item, credit_note_returned_qty: float=0)` — Return the ordered quantity billable after returns and re-deliveries. L1242
- `make_sales_invoice(source_name: str, target_doc: str | dict | Document | None=None, args: str | dict | None=None, ignore_permissions: bool=False)` [W] L1251
- `make_maintenance_schedule(source_name, target_doc=None)` [W] L1442
- `make_maintenance_visit(source_name, target_doc=None)` [W] L1468
- `get_events(start, end, filters=None)` [W] — Returns events for Gantt / Calendar view rendering. L1495
- `make_purchase_order_for_default_supplier(source_name: str, selected_items: str | list | None=None, target_doc: str | Document | None=None)` [W] — Creates Purchase Order for each Supplier. Returns a list of doc objects. L1538
- `make_purchase_order(source_name: str, selected_items: str | list | None=None, target_doc: str | Document | None=None)` [W] L1690
- `get_purchase_order_item_map(source_name, selected_items)` L1821
- `set_delivery_date(items, sales_order)` L1840
- `is_product_bundle(item_code)` L1856
- `make_work_orders(items: str, sales_order: str, company: str, project: str | None=None)` [W] — Make Work Orders against the given Sales Order for the given `items` L1861
- `update_status(status, name)` [W] L1897
- `make_raw_material_request(items, company, sales_order, project=None)` [W] L1911
- `make_inter_company_purchase_order(source_name, target_doc=None)` [W] L1972
- `create_pick_list(source_name: str, target_doc: str | dict | Document | None=None)` [W] L1979
- `get_qty_delivered_by_pick_lists(sales_order: str)` — Stock qty delivered from what submitted pick lists picked, by order row or bundle componen L2092
- `update_produced_qty_in_so_item(sales_order, sales_order_item)` L2108
- `get_work_order_items(sales_order, for_raw_material_request=0)` [W] — Returns items with BOM that already do not have a linked work order L2127
- `get_stock_reservation_status()` [W] L2192
- `get_credit_note_return_criterion(invoice)` — Match return invoices that reverse both the delivery and the billing of Sales Order rows. L2196
- `get_billed_qty_query(sales_order_item)` — Return the qty billed against a Sales Order Item by submitted Sales Invoices. L2205
- `get_pending_qty_criterion(sales_order_item, billed_qty)` — Mirror the mapper's pending quantity check. L2218
- `get_qty_billed_below_amount_criterion(sales_order_item, billed_qty)` — Mirror the mapper's check for a fully billed qty that is billed below the row amount. L2247
- `get_potentially_billable_item_criterion(sales_order, sales_order_item, item)` — Return the row level checks the Sales Invoice mapper applies. L2255
- `has_potentially_billable_items(sales_order: str)` — Return whether a Sales Order has an item with billing amount headroom. L2275
- `get_text_search_criterion(sales_order, txt: str)` — Match the search text the way the Sales Order link search does. L2294
- `get_potentially_billable_sales_orders(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict)` [W] — Return Sales Orders that have an item with billing amount headroom. L2312

### erpnext.selling.doctype.sales_order.sales_order_dashboard
- `get_data()` L4

### erpnext.selling.doctype.sales_order_item.sales_order_item
- **class SalesOrderItem**(Document) L9
- `on_doctype_update()` L104

### erpnext.selling.doctype.sales_partner_type.sales_partner_type
- **class SalesPartnerType**(Document) L8

### erpnext.selling.doctype.sales_team.sales_team
- **class SalesTeam**(Document) L8

### erpnext.selling.doctype.selling_settings.selling_settings
- **class SellingSettings**(Document) L14
  - `on_update(self)` L50
  - `validate(self)` L55
  - `validate_fallback_to_default_price_list(self)` L78
  - `toggle_hide_tax_id(self)` L95
  - `toggle_editable_rate_for_bundle_items(self)` L107
  - `toggle_discount_accounting_fields(self)` L119

### erpnext.selling.doctype.sms_center.sms_center
- **class SMSCenter**(Document) L13
  - `create_receiver_list(self)` [W] L44
  - `get_contact_query_for_all_contacts(self)` L74
  - `get_contact_query_for_all_open_leads(self)` L117
  - `get_contact_query_for_all_active_employee(self)` L126
  - `get_contact_query_for_all_sales_person(self)` L146
  - `get_receiver_nos(self)` L164
  - `send_sms(self)` [W] L178

### erpnext.selling.page.point_of_sale.point_of_sale
- `search_by_term(search_term, warehouse, price_list)` L18
- `filter_result_items(result, pos_profile)` L115
- `check_pos_profile_access(pos_profile)` — The POS Profile is what entitles a caller to POS data — see the Bin/Item analysis on L124
- `get_parent_item_group()` [W] L139
- `get_items(start, page_length, price_list, item_group, pos_profile, search_term='')` [W] L150
- `search_for_serial_or_batch_or_barcode_number(search_value: str)` [W] L278
- `get_conditions(search_term)` L288
- `add_search_fields_condition(search_term)` L298
- `get_item_group_condition(pos_profile)` L309
- `item_group_query(doctype, txt, searchfield, start, page_len, filters)` [W] L320
- `check_opening_entry(user)` [W] L343
- `create_opening_voucher(pos_profile: str, company: str, balance_details: str | list)` [W] L359
- `get_past_order_list(search_term, status, limit=20)` [W] L383
- `set_customer_info(fieldname: str, customer: str, value: str='')` [W] L415
- `get_pos_profile_data(pos_profile)` [W] L493

### erpnext.selling.page.sales_funnel.sales_funnel
- `validate_filters(from_date, to_date, company)` L12
- `base_amount(opportunity)` L22
- `get_funnel_data(from_date: str, to_date: str, company: str)` [W] L30
- `get_opp_by_lead_source(from_date: str, to_date: str, company: str)` [W] L91
- `get_pipeline_data(from_date: str, to_date: str, company: str)` [W] L142

### erpnext.selling.report.address_and_contacts.address_and_contacts
- `execute(filters=None)` L32
- `get_columns(filters)` L37
- `get_data(filters)` L67
- `get_party_addresses_and_contact(party_type, party, party_group)` L75
- `get_party_details(party_type, party_list, doctype, party_details)` L126
- `add_blank_columns_for(doctype)` L141
- `get_party_group(party_type)` L145

### erpnext.selling.report.available_stock_for_packing_items.available_stock_for_packing_items
- `execute(filters=None)` L13
- `get_columns()` L47
- `get_item_details(item_codes)` L60
- `get_item_warehouse_quantity_map()` L73
- `get_component_bins(component_items)` L124
- `get_user_permitted_warehouses()` L138

### erpnext.selling.report.customer_acquisition_and_loyalty.customer_acquisition_and_loyalty
- `execute(filters=None)` L13
- `get_data_by_time(filters, common_columns)` L60
- `get_data_by_territory(filters, common_columns)` L103
- `get_customer_stats(filters, tree_view=False)` — Count distinct new and repeat customers and their revenue per period. L159
- `get_companies(company)` — Companies to report on: the selected one, else the user's permitted ones (None for all). L214
- `get_permitted_customers()` — Customers the current user is restricted to, or None when unrestricted. L227
- `get_permitted_values(doctype)` — Records of `doctype` the current user is restricted to, or None when unrestricted. L232

### erpnext.selling.report.customer_credit_balance.customer_credit_balance
- `execute(filters=None)` L13
- `get_columns(customer_naming_type)` L63
- `get_details(filters)` L80

### erpnext.selling.report.customer_wise_item_price.customer_wise_item_price
- `execute(filters=None)` L14
- `get_columns(filters=None)` L27
- `get_data(filters=None)` L54
- `get_item_selling_rate(item, customer, price_lists)` — Resolve the rate the given customer would get, scoped and filtered as a transaction is. L81
- `get_item_stock_map()` L97
- `get_customer_details(filters)` L104
- `get_selling_items(filters)` L113

### erpnext.selling.report.customers_without_any_sales_transactions.customers_without_any_sales_transactions
- `execute(filters=None)` L11
- `get_columns()` L15
- `get_data(filters=None)` L42
- `get_submitted_sales(customer, doctype, company=None)` L61

### erpnext.selling.report.inactive_customers.inactive_customers
- `execute(filters=None)` L14
- `get_data(doctype, days_since_last_order)` L30
- `get_sales_details(doctype)` L42
- `get_last_order_amounts(doctype, customers)` L105
- `check_doctype_access(doctype)` L129
- `get_permitted_customers()` L138
- `get_sales_permitted_customers(doctype)` L152
- `get_columns(doctype)` L161

### erpnext.selling.report.item_wise_sales_history.item_wise_sales_history
- `execute(filters=None)` L14
- `get_columns(filters)` L26
- `get_data(filters)` L132
- `get_customer_details()` L175
- `get_item_details()` L185
- `get_sales_order_details(company_list, filters)` L193
- `get_permitted_sales_orders(company_list, filters)` L236
- `get_chart_data(data)` L252

### erpnext.selling.report.lost_quotations.lost_quotations
- `execute(filters=None)` L13
- `get_columns(group_by: Literal['Lost Reason', 'Competitor'])` L23
- `get_lost_quotations(company: str, from_date: str, to_date: str)` L67
- `get_data(lost_quotations: list[str], group_by: Literal['Lost Reason', 'Competitor'], currency: str)` — Return quotation value grouped by lost reason or competitor L82
- `get_report_summary(lost_quotations: list[str], currency: str)` L148

### erpnext.selling.report.payment_terms_status_for_sales_order.payment_terms_status_for_sales_order
- `get_columns()` L13
- `get_descendants_of(doctype, group_name)` L80
- `get_customers_or_items(doctype, txt, searchfield, start, page_len, filters)` [W] L99
- `get_conditions(filters)` — Convert filter options to conditions used in query L129
- `build_filter_criterions(filters)` L143
- `get_so_with_invoices(filters)` — Get Sales Order with payment terms template with their associated Invoices L176
- `set_payment_terms_statuses(sales_orders, invoices, filters)` — compute status for payment terms with associated sales invoice using FIFO L248
- `prepare_chart(s_orders)` L274
- `filter_on_calculated_status(filters, sales_orders)` L295
- `filter_for_immediate_upcoming_term(filters, sales_orders)` L301
- `execute(filters=None)` L313

### erpnext.selling.report.pending_so_items_for_purchase_request.pending_so_items_for_purchase_request
- `execute(filters=None)` L12
- `get_columns()` L21
- `get_data(filters)` L62
- `build_line(so_row, item_row, ordered_qty, delivered_qty, linked, is_packed)` L119
- `line_pending_qty(line)` L132
- `allocate_requests(pending, lines, bucket)` L138
- `add_pending_row(pending, line, pending_qty)` L161
- `get_permitted_sales_orders(filters)` L181
- `get_requested_qty(sales_orders)` L205
- `get_packed_items(sales_orders)` L229

### erpnext.selling.report.quotation_trends.quotation_trends
- `execute(filters=None)` L9
- `get_chart_data(data, conditions, filters)` L21

### erpnext.selling.report.sales_analytics.sales_analytics
- `execute(filters=None)` L14
- **class Analytics**() L19
  - `update_company_list_for_parent_company(self)` L44
  - `run(self)` L62
  - `get_columns(self)` L83
  - `get_data(self)` L122
  - `document_filters(self)` L151
  - `value_field(self)` L164
  - `get_sales_transactions_based_on_order_type(self)` L178
  - `get_sales_transactions_based_on_customers_or_suppliers(self)` L188
  - `get_sales_transactions_based_on_items(self)` L208
  - `get_sales_transactions_based_on_customer_or_territory_group(self)` L241
  - `get_sales_transactions_based_on_item_group(self)` L257
  - `get_sales_transactions_based_on_project(self)` L286
  - `filter_data_by_entities(self)` L299
  - `get_rows(self)` L316
  - `get_rows_by_group(self)` L339
  - `get_periodic_data(self)` L360
  - `get_period(self, posting_date)` L373
  - `get_period_date_ranges(self)` L388
  - `get_groups(self)` L418
  - `get_teams(self)` L444
  - `get_supplier_parent_child_map(self)` L464
  - `get_chart_data(self)` L469

### erpnext.selling.report.sales_order_analysis.sales_order_analysis
- `execute(filters=None)` L18
- `validate_filters(filters)` L39
- `get_data(filters)` L53
- `get_permitted_sales_orders(filters)` L125
- `get_so_elapsed_time(data)` — query SO's elapsed time till latest delivery note L143
- `prepare_data(data, so_elapsed_time, filters)` L207
- `group_by_sales_order(data)` L232
- `least_delay(*delays)` L247
- `group_by_item(data)` — Group on company and UOM as well as the item. L253
- `add_aggregated_fields(group, row)` L273
- `prepare_chart_data(pending, completed)` L278
- `get_columns(filters)` L288
- `get_grouped_by_item_columns()` L307
- `get_sales_order_columns()` L315
- `get_item_columns()` L336
- `get_item_code_column()` L343
- `get_uom_column()` L353
- `get_quantity_columns()` L363
- `get_amount_columns()` L403
- `get_delivery_columns()` L440
- `get_warehouse_column()` L453
- `get_company_column()` L463

### erpnext.selling.report.sales_order_trends.sales_order_trends
- `execute(filters=None)` L10
- `get_chart_data(data, conditions, filters)` L21

### erpnext.selling.report.sales_partner_commission_summary.sales_partner_commission_summary
- `execute(filters=None)` L16
- **class SalesPartnerSummaryReport**() L23
  - `run(self)` L40
  - `validate_filters(self)` L47
  - `prepare_columns(self)` — Extend this method to add columns on the report. Use `make_column` to add more columns. L73
  - `get_data(self)` L79
  - `build_report_query(self)` L84
  - `extend_report_query(self)` — Extend this method to select more columns on the query. L113
  - `apply_filters(self)` — Extend this method to add more conditions on the query. L149
  - `make_column(self, label: str, fieldname: str, fieldtype: str, width: int=140, options: str='', hidden: int=0)` L155
- **class SalesPartnerCommissionSummaryReport**(SalesPartnerSummaryReport) L170
  - `prepare_columns(self)` L171
  - `extend_report_query(self)` L190

### erpnext.selling.report.sales_partner_target_variance_based_on_item_group.item_group_wise_sales_target_variance
- `get_data_column(filters, partner_doctype)` L15
- `get_data(filters, period_list, partner_doctype)` L41
- `get_sales_user_map(partner_doctype, sales_users)` L76
- `get_columns(filters, period_list, partner_doctype)` L89
- `prepare_data(filters, sales_users_data, sales_user_wise_item_groups, actual_data, date_field, period_list, sales_field, sales_user_map=None)` L171
- `get_item_group_parent_child_map()` — Returns a dict of all item group parents and leaf children associated with them. L219
- `get_actual_data(filters, sales_users_or_territory_data, date_field, sales_field)` L238
- `get_parents_data(filters, partner_doctype)` L288

### erpnext.selling.report.sales_partner_target_variance_based_on_item_group.sales_partner_target_variance_based_on_item_group
- `execute(filters=None)` L10

### erpnext.selling.report.sales_partner_transaction_summary.sales_partner_transaction_summary
- `execute(filters=None)` L14
- **class SalesPartnerTransactionSummaryReport**(SalesPartnerSummaryReport) L21
  - `prepare_columns(self)` L22
  - `extend_report_query(self)` L51
  - `apply_filters(self)` L74

### erpnext.selling.report.sales_person_commission_summary.sales_person_commission_summary
- `execute(filters=None)` L12
- `get_columns(filters)` L44
- `get_entries(filters)` L103
- `get_conditions(dt, st, filters, date_field)` L133

### erpnext.selling.report.sales_person_target_variance_based_on_item_group.sales_person_target_variance_based_on_item_group
- `execute(filters=None)` L10

### erpnext.selling.report.sales_person_wise_transaction_summary.sales_person_wise_transaction_summary
- `execute(filters=None)` L15
- `validate_filters(filters)` L60
- `get_columns(filters)` L70
- `get_entries(filters)` L163
- `get_items(filters)` L256
- `get_item_details()` L279

### erpnext.selling.report.territory_target_variance_based_on_item_group.territory_target_variance_based_on_item_group
- `execute(filters=None)` L10

### erpnext.selling.report.territory_wise_sales.territory_wise_sales
- `execute(filters=None)` L13
- `get_columns(filters=None)` L20
- `get_data(filters=None)` L66
- `restrict(rows, doctype, filters, user_permissions, party_field, party_type_field=None)` L128
- `get_opportunities(filters)` L151
- `get_quotations(opportunities)` L183
- `get_sales_orders(quotations)` L196
- `get_sales_invoice(sales_orders)` L223
