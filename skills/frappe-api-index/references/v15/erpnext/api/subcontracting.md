# API: subcontracting

### erpnext.subcontracting.doctype.subcontracting_bom.subcontracting_bom
- **class SubcontractingBOM**(Document) L10
  - `validate(self)` L30
  - `before_save(self)` L37
  - `validate_finished_good(self)` L40
  - `validate_finished_good_bom(self)` L60
  - `validate_service_item(self)` L67
  - `validate_quantities(self)` L79
  - `validate_is_active(self)` L84
  - `set_conversion_factor(self)` L96
- `check_order_read_permission()` — Subcontracting BOMs are looked up from Purchase and Sales Orders. L111
- `sync_service_and_finished_good_qty(doc)` — Keep each row's service qty and finished good qty at its Subcontracting BOM's ratio. L117
- `sync_row_qty(row, saved_row, bom)` L145
- `has_qty_changed(row, saved_row, fieldname: str)` L165
- `get_subcontracting_boms_for_finished_goods(fg_items: str | list)` [W] L171
- `get_subcontracting_boms_for_service_item(service_item: str)` [W] L191

### erpnext.subcontracting.doctype.subcontracting_order.subcontracting_order
- **class SubcontractingOrder**(SubcontractingController) L19
  - `onload(self)` L88
  - `before_validate(self)` L94
  - `validate(self)` L98
  - `on_submit(self)` L112
  - `on_cancel(self)` L116
  - `validate_with_previous_doc(self)` L120
  - `get_purchase_order_items(self)` L131
  - `set_subcontracting_conversion_factor(self)` L141
  - `validate_purchase_order_for_subcontracting(self)` L151
  - `validate_service_items(self)` L179
  - `validate_header_with_purchase_order(self)` L207
  - `validate_rows_with_purchase_order(self)` L217
  - `validate_supplied_items(self)` L242
  - `set_missing_values(self)` L249
  - `calculate_service_costs(self)` L259
  - `calculate_supplied_items_qty_and_amount(self)` L263
  - `calculate_items_qty_and_amount(self)` L269
  - `update_ordered_qty_for_subcontracting(self, sco_item_rows=None)` L280
  - `update_reserved_qty_for_subcontracting(self, sco_item_rows=None)` L293
  - `populate_items_table(self)` L302
  - `update_status(self, status=None, update_modified=True, update_bin=True)` L364
  - `get_transfer_status(self)` — Material Transferred only when each raw material is fully supplied, counted across rows. L389
  - `update_subcontracted_quantity_in_po(self)` L406
  - `get_raw_material_qty_at_supplier(self)` — Qty of each raw material sent for this order and not yet consumed or returned. L445
- `make_subcontracting_receipt(source_name, target_doc=None)` [W] L459
- `get_mapped_subcontracting_receipt(source_name, target_doc=None)` L463
- `set_subcontracting_order_status(sco: str | Document, status: str | None=None)` L506
- `update_subcontracting_order_status(sco: str | Document, status: str | None=None)` [W] — Whitelisted boundary for direct API/UI calls — enforces write permission, then delegates. L514

### erpnext.subcontracting.doctype.subcontracting_order.subcontracting_order_dashboard
- `get_data()` L4

### erpnext.subcontracting.doctype.subcontracting_order_item.subcontracting_order_item
- **class SubcontractingOrderItem**(Document) L8

### erpnext.subcontracting.doctype.subcontracting_order_service_item.subcontracting_order_service_item
- **class SubcontractingOrderServiceItem**(Document) L8

### erpnext.subcontracting.doctype.subcontracting_order_supplied_item.subcontracting_order_supplied_item
- **class SubcontractingOrderSuppliedItem**(Document) L8

### erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt
- **class BOMQuantityError**(frappe.ValidationError) L29
- **class SubcontractingReceipt**(SubcontractingController) L33
  - `onload(self)` L121
  - `has_rejected_qty_to_return(self)` L137
  - `before_validate(self)` L160
  - `set_items_accounting_defaults(self)` L166
  - `validate(self)` L176
  - `validate_purchase_orders_share_terms(self)` L225
  - `validate_return_supplier_warehouse(self)` L229
  - `validate_with_previous_doc(self)` L244
  - `on_submit(self)` L262
  - `validate_consumed_batches(self)` L283
  - `on_update(self)` L299
  - `on_cancel(self)` L304
  - `reset_raw_materials(self)` [W] L324
  - `validate_closed_subcontracting_order(self)` L329
  - `set_service_expense_account(self, default_expense_account)` L333
  - `set_expense_account_for_subcontracted_items(self, default_expense_account)` L352
  - `validate_items_qty(self)` L366
  - `set_items_bom(self)` L375
  - `set_items_cost_center(self)` L393
  - `set_supplied_items_cost_center(self)` L401
  - `set_supplied_items_expense_account(self)` L412
  - `reset_supplied_items(self)` L428
  - `get_scrap_items(self, recalculate_rate=False)` [W] L443
  - `get_valuation_rate_at_posting(self, item_code, warehouse)` L452
  - `add_scrap_items(self)` L464
  - `set_scrap_item_references_for_return(self)` — Point each returned scrap row at the return row of its finished good. L497
  - `remove_scrap_items(self, recalculate_rate=False)` L519
  - `set_missing_values(self)` [W] L530
  - `set_additional_costs(self)` L535
  - `set_additional_costs_base_amount(self)` L543
  - `validate_order_costs_are_not_repeated(self)` — Each order cost row is recomputed in full, so it can be mapped only once. L549
  - `set_order_additional_costs(self)` — Give each cost row mapped from a Subcontracting Order its share of what the order's row ha L564
  - `get_order_costs_left(self, order_costs: list[str])` — Order and amount each order cost row has left after the submitted receipts. L576
  - `get_order_costs_taken_by_unlinked_receipts(self, orders: list[str])` — Additional costs each order's submitted receipts booked without cost rows linked to the or L612
  - `get_order_additional_cost_shares(self)` — Share of each order's pending additional costs that this receipt's qty takes. L647
  - `set_additional_costs_for_return(self)` — Take back the original receipt's additional costs allocated to the accepted qty returned. L670
  - `get_order_costs_kept_by_return(self, original: Document, returned_orders: set[str])` — Original cost rows of orders none of whose goods are returned; no later receipt books them L718
  - `set_available_qty_for_consumption(self)` L741
  - `calculate_items_qty_and_amount(self)` L778
  - `get_returned_costs(self)` — Service and scrap cost per qty of the returned receipt row, for each return row. L841
  - `validate_scrap_items(self)` L860
  - `validate_accepted_warehouse(self)` L890
  - `validate_bom_required_qty(self)` L907
  - `get_rm_wise_required_qty(self, precision: int)` L936
  - `get_rm_wise_consumed_qty(self)` L955
  - `update_status_updater_args(self)` L963
  - `update_status(self, status=None, update_modified=False)` L990
  - `get_gl_entries(self, warehouse_account=None)` L1015
  - `make_item_gl_entries(self, gl_entries, warehouse_account=None)` L1026
  - `auto_create_purchase_receipt(self)` L1214
- `make_subcontract_return_against_rejected_warehouse(source_name)` [W] L1220
- `make_subcontract_return(source_name, target_doc=None)` [W] L1227
- `make_purchase_receipt(source_name: Document | str, target_doc: str | dict | Document | None=None, save: bool=False, submit: bool=False, notify: bool=False)` [W] L1234
- `get_purchase_orders(scr_doc)` L1365
- `can_combine_purchase_orders(purchase_orders: list[str])` — One Purchase Receipt carries one currency, one set of rate-based taxes and one header disc L1369
- `get_purchase_order_terms(purchase_orders: list[str])` L1374
- `get_purchase_order_taxes(purchase_orders: list[str], key_fields: list[str])` L1393
- `get_discount_terms(order)` — A percentage discount can be shared by orders; an amount discount belongs to its order alo L1410
- `get_tax_terms(taxes: list, key_fields: list[str])` — Rate-based taxes, plus the Actual charges when a tax is calculated on a previous row. L1419
- `get_charge_key_fields()` L1436
- `get_uncombinable_orders_message(purchase_orders: list[str])` L1447
- `merge_order_charges(target_doc, first_order_charges: int, order_charges_start: int)` — Fold an order's Actual charges into the first order's rows, matching repeated charges by p L1453
- `validate_no_purchase_receipt_made(scr_doc)` L1475
- `validate_single_purchase_receipt(subcontracting_receipt, purchase_receipt=None)` L1484
- `add_po_items_to_pr(scr_doc, target_doc)` L1501

### erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt_dashboard
- `get_data()` L4

### erpnext.subcontracting.doctype.subcontracting_receipt_item.subcontracting_receipt_item
- **class SubcontractingReceiptItem**(Document) L8

### erpnext.subcontracting.doctype.subcontracting_receipt_supplied_item.subcontracting_receipt_supplied_item
- **class SubcontractingReceiptSuppliedItem**(Document) L8
