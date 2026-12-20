# API: stock

### erpnext.stock
- **class WarehouseAccountMap**(frappe._dict) L19
- `get_warehouse_account_map(company=None)` L30
- `get_warehouse_account(warehouse, warehouse_account=None, *, raise_error=True, stock_accounts=None)` L78
- `get_company_default_inventory_account(company)` L118
- `get_company_stock_accounts(company)` L122

### erpnext.stock.dashboard.item_dashboard
- `make_stock_entry(item_code: str, source_warehouse: str | None=None, target_warehouse: str | None=None, stock_entry_type: str | None=None, qty: float | None=None, rate: float | None=None)` [W] — Return an unsaved Stock Entry for the item, with company taken from the warehouse L25
- `get_data(item_code: str | None=None, warehouse: str | None=None, item_group: str | None=None, start: int=0, sort_by: str='actual_qty', sort_order: str='desc')` [W] — Return data to render the item dashboard L70

### erpnext.stock.dashboard.warehouse_capacity_dashboard
- `get_data(item_code=None, warehouse=None, parent_warehouse=None, company=None, start=0, sort_by='stock_capacity', sort_order='desc')` [W] — Return data to render the warehouse capacity dashboard. L9
- `get_filters(item_code=None, warehouse=None, parent_warehouse=None, company=None)` L35
- `get_warehouse_filter_based_on_permissions(filters)` L56
- `get_warehouse_capacity_data(filters, start)` L67

### erpnext.stock.dashboard_chart_source.warehouse_wise_stock_value.warehouse_wise_stock_value
- `get(chart_name=None, chart=None, no_cache=None, filters=None, from_date=None, to_date=None, timespan=None, time_interval=None, heatmap_year=None)` [W] L12

### erpnext.stock.deprecated_serial_batch
- `has_legacy_batch_ledgers(batch_nos: tuple[str, ...])` — `False` when no Stock Ledger Entry of these batches uses the denormalized L16
- **class DeprecatedSerialNoValuation**() L39
  - `calculate_stock_value_from_deprecarated_ledgers(self)` L41
  - `get_incoming_value_for_serial_nos(self, serial_nos)` L56
- **class DeprecatedBatchNoValuation**() L118
  - `calculate_avg_rate_from_deprecarated_ledgers(self)` L120
  - `get_sle_for_batches(self)` L127
  - `calculate_avg_rate_for_non_batchwise_valuation(self)` L177
  - `get_non_batchwise_avg_rate(self, batch_no, fallback_rate)` L217
  - `get_pooled_fallback_rate(self)` — Moving average rate of the stock that is not valued batch wise. L232
  - `set_balance_value_for_non_batchwise_valuation_batches(self)` L260
  - `set_balance_value_from_sl_entries(self)` L275
  - `get_last_sle_for_non_batch(self)` L343
  - `set_balance_value_from_bundle(self)` L392
  - `get_valuation_method(self, item_code)` L485
  - `use_batch_pool_for_moving_average(self)` L490

### erpnext.stock.doctype.batch.batch
- **class UnableToSelectBatchError**(frappe.ValidationError) L23
- `get_name_from_hash()` — Get a name for a Batch by generating a unique hash. L27
- `batch_uses_naming_series()` — Verify if the Batch is to be named using a naming series L41
- `get_batch_naming_series()` — Get naming series key for a Batch. L79
- **class Batch**(Document) L95
  - `autoname(self)` — Generate random ID for batch if not specified L124
  - `onload(self)` L152
  - `after_delete(self)` L155
  - `validate(self)` L158
  - `item_has_batch_enabled(self)` L163
  - `recalculate_batch_qty(self)` [W] L168
  - `set_batchwise_valuation(self)` L189
  - `before_save(self)` L201
  - `set_manufacturing_date(self)` L205
  - `set_expiry_date(self)` L220
  - `get_name_from_naming_series(self)` — Get a name generated for a Batch from the Batch's naming series. L238
- `get_batch_qty(batch_no: str | None=None, warehouse: str | None=None, item_code: str | None=None, creation: DateTimeLikeObject | None=None, posting_datetime: DateTimeLikeObject | None=None, posting_date: DateTimeLikeObject | None=None, posting_time: datetime.timedelta | None=None, ignore_voucher_nos: list | None=None, for_stock_levels: bool=False, consider_negative_batches: bool=False, do_not_check_future_batches: bool=False, ignore_reserved_stock: bool=False)` [W] — Returns batch actual qty if warehouse is passed, L251
- `get_batches_by_oldest(item_code, warehouse)` [W] — Returns the oldest batch and qty for the given item_code and warehouse L310
- `split_batch(batch_no: str, item_code: str, warehouse: str, qty: float, new_batch_id: str | None=None)` [W] — Split the batch into a new batch L330
- `make_split_batch(batch_no, item_code, new_batch_id=None)` L384
- `make_batch_bundle(item_code: str, warehouse: str, batches: dict[str, float], company: str, type_of_transaction: str, qty: float)` L397
- `get_batches(item_code, warehouse, qty=1, throw=False, serial_no=None)` L426
- `make_split_serial_bundle(item_code, warehouse, company, from_bundle_id, batch_no)` L469
- `validate_serial_no_with_batch(serial_nos, item_code)` L490
- `make_batch(kwargs)` L504
- `get_pos_reserved_batch_qty(filters)` [W] L512
- `get_available_batches(kwargs)` L543
- `get_batch_no(bundle_id)` L568

### erpnext.stock.doctype.batch.batch_dashboard
- `get_data()` L4

### erpnext.stock.doctype.bin.bin
- **class Bin**(Document) L22
  - `recalculate_qty(self)` [W] L49
  - `before_save(self)` L75
  - `set_projected_qty(self)` L80
  - `update_reserved_qty_for_production_plan(self, skip_project_qty_update=False, update_qty=True)` — Update qty reserved for production from Production Plan tables L92
  - `update_reserved_qty_for_for_sub_assembly(self)` L119
  - `update_reserved_qty_for_production(self)` — Update qty reserved for production from Production Item tables L140
  - `update_reserved_qty_for_sub_contracting(self, subcontract_doctype='Subcontracting Order', update_qty=True)` L156
  - `update_reserved_stock(self)` — Update `Reserved Stock` on change in Reserved Qty of Stock Reservation Entry L199
- `on_doctype_update()` L211
- `get_bin_details(bin_name)` L215
- `update_bin_columns(bin_name, values)` L233
- `get_projected_qty_term(table, values)` L244
- `update_qty(bin_name, args)` L258
- `get_actual_qty(item_code, warehouse)` L302

### erpnext.stock.doctype.closing_stock_balance.closing_stock_balance
- **class ClosingStockBalance**(Document) L18
  - `before_save(self)` L40
  - `set_status(self, save=False)` L43
  - `validate(self)` L54
  - `validate_duplicate(self)` L57
  - `on_submit(self)` L85
  - `on_cancel(self)` L89
  - `enqueue_job(self)` [W] L94
  - `regenerate_closing_balance(self)` [W] L101
  - `validate_no_pending_reposts(self)` L104
  - `has_pending_reposts(self)` L112
  - `get_pending_reposts_message(self)` L125
  - `clear_attachment(self)` L130
  - `create_closing_stock_balance_entries(self)` L135
  - `get_prepared_data(self)` L157
- `prepare_closing_stock_balance(name)` L171

### erpnext.stock.doctype.customs_tariff_number.customs_tariff_number
- **class CustomsTariffNumber**(Document) L8

### erpnext.stock.doctype.delivery_note.delivery_note
- **class DeliveryNote**(SellingController) L31
  - `update_status_updater_args(self)` — Attach return updaters at submit/cancel, since `make_return_doc` sets `is_return` after `_ L214
  - `onload(self)` L256
  - `before_print(self, settings=None)` L262
  - `set_actual_qty(self)` L282
  - `so_required(self)` — check in manage account if sales order required or not L292
  - `validate(self)` L302
  - `set_internal_return_target_warehouse(self)` — An internal return brings material back from the warehouse the delivery put it in. L330
  - `validate_with_previous_doc(self)` L358
  - `validate_against_pick_list_items(self)` — Refuse a row whose item is not the item picked on its Pick List row. L405
  - `set_serial_and_batch_bundle_from_pick_list(self)` L428
  - `validate_references(self)` L461
  - `validate_sales_order_references(self)` L465
  - `validate_sales_invoice_references(self)` L470
  - `validate_proj_cust(self)` — check for does customer belong to same project as entered.. L497
  - `validate_warehouse(self)` L511
  - `update_current_stock(self)` L518
  - `on_submit(self)` L534
  - `on_cancel(self)` L577
  - `validate_reserved_stock(self)` L609
  - `get_reserved_stock_details(self)` — Create dict from bin based on item and warehouse: L645
  - `validate_against_stock_reservation_entries(self)` — Validates if Stock Reservation Entries are available for the Sales Order Item reference. L669
  - `check_credit_limit(self)` L711
  - `validate_packed_qty(self)` — Validate that if packed qty exists, it should be equal to qty L747
  - `update_pick_list_status(self)` L764
  - `check_next_docstatus(self)` L771
  - `cancel_packing_slips(self)` — Cancel submitted packing slips related to this delivery note L790
  - `update_status(self, status)` L807
  - `update_billing_status(self, update_modified=True)` L812
  - `make_return_invoice(self)` L834
  - `has_unpacked_items(self)` L857
  - `get_product_bundle_list(self)` L866
- `remove_delivered_entries(package, pick_list_item)` — Drop the serial nos and batch qty that earlier deliveries of the pick list row took. L875
- `get_creditable_qty(return_doc)` L899
- `get_original_rows(return_doc)` L922
- `take_credit(available: dict, sources: list, needed: float)` L944
- `apply_earlier_credits(available: dict, original_rows: list, return_doc)` L954
- `get_billed_stock_qty(original_rows: set)` L966
- `get_row_billed_qty(row, invoiced)` L997
- `get_earlier_credits(original_rows: list, return_doc)` L1007
- `limit_to_creditable_qty(return_invoice, creditable_qty: dict)` L1034
- `update_billed_amount_based_on_so(so_detail, update_modified=True)` L1045
- `get_list_context(context=None)` L1128
- `get_invoiced_qty_map(delivery_note)` — returns a map: {dn_detail: invoiced_qty} L1143
- `get_returned_qty_map(delivery_note)` — returns a map: {so_detail: returned_qty} L1162
- `make_sales_invoice(source_name: str, target_doc: Document | str | None=None, args: dict | str | None=None)` [W] L1193
- `make_delivery_trip(source_name, target_doc=None, kwargs=None)` [W] L1332
- `make_installation_note(source_name: str, target_doc: str | dict | Document | None=None, kwargs: dict | None=None)` [W] L1369
- `make_packing_slip(source_name, target_doc=None)` [W] L1411
- `make_shipment(source_name, target_doc=None)` [W] L1466
- `make_sales_return(source_name, target_doc=None)` [W] L1542
- `update_delivery_note_status(docname: str, status: str)` [W] L1549
- `make_inter_company_purchase_receipt(source_name, target_doc=None)` [W] L1559
- `make_inter_company_transaction(doctype, source_name, target_doc=None)` L1563
- `has_pending_inter_company_qty(item, doctype: str, accepted_returns: dict | None=None)` L1752
- `get_accepted_returned_qty(receipt)` L1759
- `get_pending_receipt_qty(item)` L1765
- `get_component_receipt_map(bundle_rows: dict)` L1770
- `get_pending_component_qty(packed_item, bundle_row)` L1787

### erpnext.stock.doctype.delivery_note.delivery_note_dashboard
- `get_data()` L4

### erpnext.stock.doctype.delivery_note_item.delivery_note_item
- **class DeliveryNoteItem**(Document) L8

### erpnext.stock.doctype.delivery_settings.delivery_settings
- **class DeliverySettings**(Document) L9
  - `validate(self)` L24
  - `validate_dispatch_attachment(self)` L27

### erpnext.stock.doctype.delivery_stop.delivery_stop
- **class DeliveryStop**(Document) L8

### erpnext.stock.doctype.delivery_trip.delivery_trip
- **class DeliveryTrip**(Document) L14
  - `after_mapping(self, source_doc)` L53
  - `validate(self)` L58
  - `validate_driver(self)` L68
  - `on_submit(self)` L75
  - `on_update_after_submit(self)` L79
  - `on_cancel(self)` L82
  - `validate_stop_addresses(self)` L86
  - `validate_stop_contacts(self)` L91
  - `validate_delivery_notes_not_on_other_trips(self)` L115
  - `update_status(self)` L142
  - `update_delivery_notes(self, delete=False)` L154
  - `get_delivery_note_values(self)` L179
  - `process_route(self, optimize)` [W] — Estimate the arrival times for each stop in the Delivery Trip. L189
  - `form_route_list(self, optimize)` — Form a list of address routes based on the delivery stops. If locks L248
  - `rearrange_stops(self, optimized_order, start)` — Re-arrange delivery stops based on order optimized L286
  - `get_directions(self, route, optimize)` — Retrieve map directions for a given route and departure time. L308
- `get_other_trips(names, trip_name)` L352
- `link_delivery_note(note, trip_values)` L360
- `release_delivery_note(note, trip_values)` L364
- `is_trip_value(note, field, trip_values)` L370
- `get_delivery_notes_on_other_trips(delivery_notes, trip_name)` L374
- `get_contact_and_address(name)` [W] L394
- `get_default_contact(out, name)` L406
- `get_default_address(out, name)` L432
- `get_contact_display(contact: str)` [W] L459
- `check_contact_customer_permission(contact)` L477
- `sanitize_address(address)` — Remove HTML breaks in a given address L496
- `notify_customers(delivery_trip: str)` [W] L517
- `get_attachments(delivery_stop)` L571
- `get_driver_email(driver: str)` [W] L590

### erpnext.stock.doctype.inventory_dimension.inventory_dimension
- **class DoNotChangeError**(frappe.ValidationError) L12
- **class CanNotBeChildDoc**(frappe.ValidationError) L16
- **class CanNotBeDefaultDimension**(frappe.ValidationError) L20
- **class InventoryDimension**(Document) L24
  - `onload(self)` L48
  - `has_stock_ledger(self)` L52
  - `validate(self)` L60
  - `validate_fetch_from_parent(self)` L64
  - `before_save(self)` L84
  - `set_type_of_transaction(self)` L90
  - `do_not_update_document(self)` L94
  - `on_trash(self)` L117
  - `delete_custom_fields(self)` L128
  - `get_dimension_doctypes(self)` L149
  - `reset_value(self)` L155
  - `validate_reference_document(self)` L164
  - `set_source_and_target_fieldname(self)` L179
  - `on_update(self)` L186
  - `get_insert_after_fieldname(doctype)` L190
  - `get_dimension_fields(self, doctype=None)` L199
  - `add_custom_fields(self)` L261
  - `add_transfer_field(self, doctype, dimension_fields)` L311
- `field_exists(doctype, fieldname)` L360
- `get_inventory_documents(doctype=None, txt=None, searchfield=None, start=None, page_len=None, filters=None)` [W] L365
- `get_evaluated_inventory_dimension(doc, sl_dict, parent_doc=None)` L388
- `get_condition_values(doc, parent_doc=None)` L414
- `get_field_values(doc)` L422
- `get_document_wise_inventory_dimensions(doctype)` L430
- `get_inventory_dimensions()` [W] L446
- `delete_dimension(dimension)` [W] L468
- `get_parent_fields(child_doctype, dimension_name)` [W] L474
- `create_dimension_custom_fields(custom_fields)` L500
- `save_dimension_custom_field(doctype, df)` L514
- `delete_dimension_custom_field(name)` L539
- `remove_field_from_doctype_layouts(doctype, fieldname)` L547

### erpnext.stock.doctype.item.item
- **class DuplicateReorderRows**(frappe.ValidationError) L43
- **class StockExistsForTemplate**(frappe.ValidationError) L47
- **class InvalidBarcode**(frappe.ValidationError) L51
- **class DataValidationError**(frappe.ValidationError) L55
- **class Item**(Document) L59
  - `onload(self)` L158
  - `autoname(self)` L164
  - `after_insert(self)` — set opening stock and item price L179
  - `validate(self)` L205
  - `on_update(self)` L252
  - `validate_description(self)` — Clean HTML description if set L256
  - `validate_customer_provided_part(self)` L278
  - `get_selling_price_list(self, price_list=None)` L286
  - `add_price(self, price_list=None, company=None)` — Add a new price L294
  - `validate_opening_stock(self)` L328
  - `set_opening_stock(self)` — set opening stock L342
  - `validate_fixed_asset(self)` L380
  - `validate_retain_sample(self)` L397
  - `validate_shelf_life(self)` L409
  - `clear_retain_sample(self)` L422
  - `add_default_uom_in_conversion_factor_table(self)` L429
  - `validate_item_tax_net_rate_range(self)` L442
  - `update_template_tables(self)` L453
  - `validate_conversion_factor(self)` L473
  - `validate_removed_uoms_not_in_item_price(self)` — An Item Price is per one of the Item's UOMs, so that UOM cannot be removed while one uses  L490
  - `validate_item_type(self)` L513
  - `validate_naming_series(self)` L525
  - `check_for_active_boms(self)` L528
  - `fill_customer_code(self)` — Append all the customer codes and insert into "customer_code" field of item table. L536
  - `check_item_tax(self)` — Check whether Tax Rate is not entered twice for same Tax Type L544
  - `validate_barcode(self)` L559
  - `validate_warehouse_for_reorder(self)` — Validate Reorder level table for duplicate and conditional mandatory L593
  - `stock_ledger_created(self)` L633
  - `has_submitted_assets(self)` L644
  - `update_item_price(self)` L647
  - `on_trash(self)` L665
  - `before_rename(self, old_name, new_name, merge=False)` L671
  - `after_rename(self, old_name, new_name, merge)` L680
  - `delete_old_bins(self, old_name, new_name=None)` L714
  - `validate_duplicate_item_in_stock_reconciliation(self, old_name, new_name)` L723
  - `validate_properties_before_merge(self, new_name)` L752
  - `validate_duplicate_product_bundles_before_merge(self, old_name, new_name)` — Block merge if both old and new items have product bundles. L773
  - `set_last_purchase_rate(self, new_name)` L787
  - `recalculate_bin_qty(self, new_name)` L791
  - `update_bom_item_desc(self)` L821
  - `validate_item_defaults(self)` L853
  - `update_defaults_from_item_group(self)` — Get defaults from Item Group L856
  - `update_variants(self)` L910
  - `validate_variant(self)` L931
  - `validate_has_variants(self)` L983
  - `validate_attributes_in_variants(self)` L988
  - `validate_stock_exists_for_template_item(self)` L1057
  - `validate_variant_based_on_change(self)` L1078
  - `validate_uom(self)` L1085
  - `validate_uom_conversion_factor(self)` L1101
  - `validate_default_uoms(self)` L1109
  - `validate_attributes(self)` L1127
  - `validate_variant_attributes(self)` L1146
  - `has_attribute_changes(self)` L1172
  - `cant_change(self)` L1182
  - `validate_serialized_change_with_bundle(self)` — Block turning a serialized item non-serialized while any Serial and Batch Bundle still exi L1228
  - `validate_auto_reorder_enabled_in_stock_settings(self)` L1309
- `convert_erpnext_to_barcodenumber(erpnext_number, barcode)` L1320
- `make_item_price(item, price_list_name, item_price)` L1340
- `get_timeline_data(doctype: str, name: str)` — get timeline data based on Stock Ledger Entry. This is displayed as heatmap on the item pa L1351
- `validate_end_of_life(item_code, end_of_life=None, disabled=None)` L1367
- `validate_is_stock_item(item_code, is_stock_item=None)` L1380
- `validate_cancelled_item(item_code, docstatus=None)` L1388
- `get_last_purchase_details(item_code, doc_name=None, conversion_rate=1.0, conversion_factor=1.0)` — returns last purchase details per stock uom, or per the uom of `conversion_factor` L1397
- `get_purchase_voucher_details(doctype, item_code, document_name=None)` L1437
- `rebuild_bin_reservations(item_code, warehouse)` L1477
- `check_stock_uom_with_bin(item, stock_uom)` L1486
- `get_item_defaults(item_code, company)` L1528
- `set_item_default(item_code, company, fieldname, value)` L1541
- `get_item_details(item_code, company=None)` [W] L1558
- `get_uom_conv_factor(uom, stock_uom)` [W] — Get UOM conversion factor from uom to stock_uom L1580
- `get_allowed_uoms(items: list)` — Map items to the UOMs Stock Settings allows them, with conversion factors: the stock UOM,  L1645
- `get_uom_conversions(item_codes: set)` L1661
- `validate_item_uoms(rows: list)` L1681
- `get_item_attribute(parent, attribute_value='')` [W] — Used for providing auto-completions in child table. L1710
- `update_variants(variants, template, publish_progress=True)` L1722
- `validate_item_defaults(item_defaults: list[ItemDefault])` L1732
- `validate_item_default_company_links(item_defaults: list[ItemDefault])` L1740
- `get_asset_naming_series()` [W] L1764
- `get_child_warehouses(warehouse)` L1771

### erpnext.stock.doctype.item.item_dashboard
- `get_data()` L4

### erpnext.stock.doctype.item.item_series
- `validate_item_series(item)` L19
- **class ItemSeries**() L27
  - `validate(self)` L37
  - `check_characters(self)` L47
  - `check_number_parts(self)` L56
  - `split_joined_number_parts(self)` L73
  - `check_field_parts(self)` L80
  - `split_joined_field_part(part)` L100
  - `check_field_exists(self, fieldname)` L104
  - `suggest_field(meta, fieldname)` L118
  - `check_prefix(self)` L125
  - `is_meaningful(part)` L143
  - `throw(self)` L151
- `get_field_location(meta, fieldname)` L162

### erpnext.stock.doctype.item_alternative.item_alternative
- **class ItemAlternative**(Document) L12
  - `validate(self)` L28
  - `has_alternative_item(self)` L36
  - `validate_alternative_item(self)` L40
  - `validate_duplicate(self)` L77
- `get_alternative_item_pairs(item_codes)` L89
- `get_alternative_items(doctype, txt, searchfield, start, page_len, filters)` [W] L114

### erpnext.stock.doctype.item_attribute.item_attribute
- **class ItemAttributeIncrementError**(frappe.ValidationError) L19
- **class ItemAttribute**(Document) L23
  - `validate(self)` L46
  - `on_update(self)` L52
  - `set_enabled_disabled_in_items(self)` L58
  - `get_variants_using_attribute(self, limit=None)` L70
  - `validate_exising_items(self)` — Validate that if there are existing items with attributes, they are valid L83
  - `get_removed_attribute_values(self, attributes_list)` L96
  - `validate_numeric_change(self)` L103
  - `validate_numeric(self)` L114
  - `validate_duplication(self)` L128

### erpnext.stock.doctype.item_attribute_value.item_attribute_value
- **class ItemAttributeValue**(Document) L8

### erpnext.stock.doctype.item_barcode.item_barcode
- **class ItemBarcode**(Document) L8

### erpnext.stock.doctype.item_customer_detail.item_customer_detail
- **class ItemCustomerDetail**(Document) L8

### erpnext.stock.doctype.item_default.item_default
- **class ItemDefault**(Document) L8

### erpnext.stock.doctype.item_manufacturer.item_manufacturer
- **class ItemManufacturer**(Document) L12
  - `validate(self)` L29
  - `on_trash(self)` L33
  - `validate_duplicate_entry(self)` L37
  - `manage_default_item_manufacturer(self)` L52
  - `has_default_changed(self, previous)` L63
  - `clear_item_default(self, row)` L67
  - `set_item_default(self, item_code, manufacturer, manufacturer_part_no)` L74
- `get_item_manufacturer_part_no(item_code, manufacturer)` [W] L84

### erpnext.stock.doctype.item_price.item_price
- **class ItemPriceDuplicateItem**(frappe.ValidationError) L12
- **class ItemPrice**(Document) L16
  - `validate(self)` L46
  - `validate_item(self)` L56
  - `update_price_list_details(self)` L65
  - `update_item_details(self)` L77
  - `validate_item_template(self)` L83
  - `check_duplicates(self)` L89
  - `get_duplicate_price_query(self)` L98
  - `get_match_condition(self, column, empty_condition)` L117
  - `clear_party_not_applicable(self)` L123
  - `validate_batch(self)` L129
  - `before_save(self)` L135

### erpnext.stock.doctype.item_quality_inspection_parameter.item_quality_inspection_parameter
- **class ItemQualityInspectionParameter**(Document) L8

### erpnext.stock.doctype.item_reorder.item_reorder
- **class ItemReorder**(Document) L10

### erpnext.stock.doctype.item_supplier.item_supplier
- **class ItemSupplier**(Document) L8

### erpnext.stock.doctype.item_tax.item_tax
- **class ItemTax**(Document) L8

### erpnext.stock.doctype.item_variant.item_variant
- **class ItemVariant**(Document) L8

### erpnext.stock.doctype.item_variant_attribute.item_variant_attribute
- **class ItemVariantAttribute**(Document) L8

### erpnext.stock.doctype.item_variant_settings.item_variant_settings
- **class ItemVariantSettings**(Document) L10
  - `set_default_fields(self)` L33
  - `remove_invalid_fields_for_copy_fields_in_variants(self)` L60
  - `validate(self)` L69

### erpnext.stock.doctype.item_website_specification.item_website_specification
- **class ItemWebsiteSpecification**(Document) L10

### erpnext.stock.doctype.landed_cost_item.landed_cost_item
- **class LandedCostItem**(Document) L8

### erpnext.stock.doctype.landed_cost_purchase_receipt.landed_cost_purchase_receipt
- **class LandedCostPurchaseReceipt**(Document) L8

### erpnext.stock.doctype.landed_cost_taxes_and_charges.landed_cost_taxes_and_charges
- **class LandedCostTaxesandCharges**(Document) L8

### erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher
- **class IncorrectCompanyValidationError**(frappe.ValidationError) L19
- **class LandedCostVoucher**(Document) L26
  - `get_items_from_purchase_receipts(self)` [W] L55
  - `validate(self)` L75
  - `validate_line_items(self)` L87
  - `check_mandatory(self)` L107
  - `validate_receipt_documents(self)` L111
  - `validate_expense_accounts(self)` L168
  - `validate_charge_account_types(self)` L190
  - `set_total_taxes_and_charges(self)` L206
  - `set_applicable_charges_on_item(self)` L209
  - `distribute_charges(self, items, based_on_field, total_item_cost)` L228
  - `validate_applicable_charges_for_item(self)` L242
  - `get_charge_sign_basis(self)` L287
  - `get_rows_following_the_basis_total(self)` L295
  - `validate_charges_follow_total_sign(self)` L299
  - `on_submit(self)` L314
  - `on_cancel(self)` L319
  - `update_project_purchase_cost(self)` L323
  - `update_landed_cost(self)` L341
  - `validate_asset_qty_and_status(self, receipt_document_type, receipt_document)` L380
  - `update_rate_in_serial_no_for_non_asset_items(self, receipt_document)` L418
- `check_receipt_document_access(receipt_document_type, receipt_document)` L431
- `get_pr_items(purchase_receipt)` L438
- `absorb_rounding_difference(items, diff, precision, total)` L466

### erpnext.stock.doctype.manufacturer.manufacturer
- **class Manufacturer**(Document) L9
  - `onload(self)` — Load address and contacts in `__onload` L26

### erpnext.stock.doctype.material_request.material_request
- **class MaterialRequest**(BuyingController) L31
  - `check_if_already_pulled(self)` L97
  - `validate_with_previous_doc(self)` L100
  - `validate_qty_against_so(self)` L116
  - `set_item_amounts(self)` L153
  - `validate(self)` L158
  - `set_buying_price_list(self)` L203
  - `on_update(self)` L216
  - `update_item_rates(self)` L224
  - `before_update_after_submit(self)` L260
  - `clear_source_warehouse(self)` — Source Warehouse is only used by Material Transfer, so it stays hidden and stale otherwise L263
  - `validate_material_request_type(self)` — Validate fields in accordance with selected type L271
  - `validate_customer_provided_items(self)` L279
  - `set_title(self)` — Set title as comma separated list of items L291
  - `on_submit(self)` L297
  - `before_save(self)` L307
  - `before_submit(self)` L310
  - `before_cancel(self)` L313
  - `check_modified_date(self)` L319
  - `update_status(self, status)` L326
  - `status_can_change(self, status)` — validates that `status` is acceptable for the present controller status L333
  - `on_cancel(self)` L358
  - `update_requested_qty_in_job_card(self)` L364
  - `get_mr_items_ordered_qty(self, mr_items)` L368
  - `update_completed_qty(self, mr_items=None, update_modified=True)` L402
  - `update_per_ordered(self, update_modified=True)` L447
  - `validate_work_order_qty(self, row, ordered_qty, mr_qty_allowance)` L460
  - `update_requested_qty(self, mr_item_rows=None)` — update requested qty (before ordered_qty is updated) L476
  - `update_requested_qty_in_production_plan(self)` L509
- `update_production_plan_status(production_plans)` L518
- `update_plan_item_requested_qty(plan_item_names)` L526
- `is_valid_buying_price_list(price_list: str | None)` L545
- `update_completed_and_requested_qty(stock_entry, method)` L549
- `set_missing_values(source, target_doc)` L571
- `update_item(obj, target, source_parent)` L578
- `validate_request_not_stopped(source_name)` L588
- `get_list_context(context=None)` L593
- `update_status(name, status)` [W] L610
- `make_purchase_order(source_name, target_doc=None, args=None)` [W] L617
- `make_request_for_quotation(source_name: str, target_doc: str | dict | Document | None=None)` [W] L678
- `make_purchase_order_based_on_supplier(source_name, target_doc=None, args=None)` [W] L716
- `get_items_based_on_default_supplier(supplier)` [W] L760
- `get_material_requests_based_on_supplier(doctype, txt, searchfield, start, page_len, filters)` [W] L773
- `get_default_supplier_query(doctype, txt, searchfield, start, page_len, filters)` [W] L819
- `make_supplier_quotation(source_name, target_doc=None)` [W] L849
- `make_stock_entry(source_name, target_doc=None)` [W] L882
- `raise_work_orders(material_request: str)` [W] L977
- `get_open_pick_qty(material_request: str)` — Stock qty picked on submitted pick lists but not yet transferred, per request row. L1054
- `get_pending_pick_qty(row, open_pick_qty: dict[str, float])` L1073
- `create_pick_list(source_name, target_doc=None)` [W] L1079
- `make_in_transit_stock_entry(source_name, in_transit_warehouse)` [W] L1116
- `get_draft_work_order_qty(material_request)` L1127

### erpnext.stock.doctype.material_request.material_request_dashboard
- `get_data()` L4

### erpnext.stock.doctype.material_request_item.material_request_item
- **class MaterialRequestItem**(Document) L11
- `on_doctype_update()` L64

### erpnext.stock.doctype.packed_item.packed_item
- **class PackedItem**(Document) L18
- `make_packing_list(doc, order_packed_items=None)` — Make/Update packing list for Product Bundle Item. L61
- `get_bundle_components(doc, item_row, order_packed_items)` — Components of ``item_row``'s bundle, each with the order's packed row it delivers. L108
- `get_kept_packed_items(doc)` — Yield (packed row, bundle row, stock qty per bundle unit) for each packed row of the last L119
- `is_product_bundle(item_code: str)` L140
- `get_indexed_packed_items_table(doc)` — Create dict from stale packed items table like: L144
- `reset_packing_list(doc)` — Conditionally reset the table and return if it was reset or not. L178
- `get_product_bundle_items(item_code)` L202
- `add_packed_item_row(doc, packing_item, main_item_row, packed_items_table, reset)` — Add and return packed item row. L222
- `set_incoming_rate_from_bundle(row, bundle)` — Rate of the serial or batch nos picked on submit; validate looked it up before they were p L248
- `get_stale_packed_rows(doc, main_item_row, packing_item, packed_items_table)` — Rows of the packed items table before save that ``main_item_row``'s component can reuse. L253
- `get_packed_item_details(item_code, company)` L263
- `update_packed_item_basic_data(main_item_row, pi_row, packing_item, item_data, so_packed_item=None)` L283
- `get_component_stock_qty_per_unit(packing_item, stock_uom, so_packed_item=None)` — Component stock qty per bundle stock unit; a Sales Order's packed row keeps the qty it was L301
- `get_ordered_qty_per_unit(qty_per_unit, so_packed_item=None)` — ``qty_per_unit``, or the order's own ratio if the conversion changed after the order was p L308
- `get_order_packed_items(doc)` — Packed rows of the rows this document is made from, by that row in idx order: L321
- `get_order_row(doc, item_row)` — Row whose packed rows ``item_row`` keeps the qty of. L330
- `get_packed_items_of_order_rows(order_rows, doctype='Sales Order')` — Packed rows of the given rows of ``doctype``, by row in idx order. L339
- `pop_order_packed_item(so_packed_items, parent_item, item_code)` — Take the order's packed row of a component; a component repeated in the bundle takes the n L372
- `get_component_conversion_factor(packing_item, stock_uom)` L379
- `update_packed_item_stock_data(main_item_row, pi_row, packing_item, item_data, doc)` L386
- `is_on_old_row_warehouse(doc, main_item_row, pi_row)` — The bundle row's warehouse changed since the last save and this packed row still has the o L408
- `update_packed_item_with_pick_list_info(main_item_row, pi_row, so_packed_item=None)` L419
- `get_packed_serial_nos(main_item_row, pi_row, pl_row)` — Serial nos kept on the packed row, topped up from the pick list row, up to the packed qty. L462
- `get_delivered_component_serial_nos(main_item_row, pl_row)` — Lower-cased serial nos that submitted deliveries of the pick list took from a component lo L480
- `update_packed_item_price_data(pi_row, item_data, doc)` — Set price as per price list or from the Item master. L489
- `update_packed_item_from_cancelled_doc(main_item_row, packing_item, pi_row, doc)` — Update packed item row details from cancelled doc into amended doc. L512
- `get_packed_item_bin_qty(item, warehouse)` L527
- `get_cancelled_doc_packed_item_details(old_packed_items)` L538
- `update_product_bundle_rate(parent_items_price, pi_row, item_row)` — Update the price dict of Product Bundles based on the rates of the Items in the bundle. L545
- `set_product_bundle_rate_amount(doc, parent_items_price)` — Set cumulative rate and amount in bundle item. L561
- `on_doctype_update()` L578
- `get_items_from_product_bundle(row)` [W] L583

### erpnext.stock.doctype.packing_slip.packing_slip
- **class PackingSlip**(StatusUpdater) L12
  - `validate(self)` L59
  - `on_submit(self)` L72
  - `before_cancel(self)` L75
  - `on_cancel(self)` L86
  - `validate_delivery_note(self)` — Raises an exception if the `Delivery Note` status is not Draft L89
  - `validate_case_nos(self)` — Validate if case nos overlap. If they do, recommend next case no. L97
  - `validate_items(self)` L131
  - `validate_total_qty_per_reference(self, references)` L151
  - `get_remaining_qty(self, item, reference)` L165
  - `get_reference_row(self, item)` L168
  - `validate_reference_row(self, item, reference)` L176
  - `validate_remaining_qty(self, item, remaining_qty)` L184
  - `set_missing_values(self)` L198
  - `get_conversion_factor(self, item)` L212
  - `get_recommended_case_no(self)` — Returns the next case no. for a new packing slip for a delivery note L218
  - `calculate_net_total_pkg(self)` L230
- `item_details(doctype, txt, searchfield, start, page_len, filters)` [W] L253

### erpnext.stock.doctype.packing_slip_item.packing_slip_item
- **class PackingSlipItem**(Document) L10

### erpnext.stock.doctype.pick_list.pick_list
- **class MissingWarehouseValidationError**(frappe.ValidationError) L47
- **class IncorrectWarehouseValidationError**(frappe.ValidationError) L51
- **class PickList**(TransactionBase) L58
  - `onload(self)` L94
  - `validate(self)` L111
  - `set_stock_qty(self)` L121
  - `get_ordered_conversion_factors(self)` — Conversion factors of the Sales Order and Material Request rows, keyed by row name, item a L146
  - `before_save(self)` L166
  - `validate_stock_qty(self)` L175
  - `get_qty_to_pick(self, row)` L217
  - `validate_warehouses(self)` L223
  - `check_serial_no_status(self)` L248
  - `validate_with_previous_doc(self)` L271
  - `validate_sales_order_percentage(self)` L283
  - `before_submit(self)` L294
  - `validate_sales_order(self)` — Raises an exception if the `Sales Order` has reserved stock. L299
  - `validate_picked_items(self)` L318
  - `validate_picked_serial_and_batch(self)` L332
  - `get_bundle_qty(self)` L347
  - `on_submit(self)` L361
  - `validate_expired_batches(self)` L369
  - `make_bundle_using_old_serial_batch_fields(self)` L396
  - `on_update_after_submit(self)` L426
  - `on_cancel(self)` L433
  - `delink_serial_and_batch_bundle(self)` L446
  - `on_update(self)` L458
  - `linked_serial_and_batch_bundle(self)` L462
  - `on_trash(self)` L469
  - `remove_serial_and_batch_bundle(self)` L472
  - `validate_serial_and_batch_bundle(self)` L477
  - `update_status(self, status=None, update_modified=True)` L484
  - `stock_entry_exists(self)` L490
  - `get_transfer_status(self)` — Return the pick list's transfer progress based on how much of the picked qty has been L499
  - `is_fully_transferred(self)` L521
  - `is_partially_transferred(self)` L524
  - `update_reference_qty(self)` L527
  - `update_packed_items_qty(self, packed_items)` L543
  - `update_sales_order_item_qty(self, so_items)` L554
  - `update_sales_order_picking_status(self)` L565
  - `create_stock_reservation_entries(self, notify=True)` [W] — Creates Stock Reservation Entries for Sales Order Items against Pick List. L575
  - `cancel_stock_reservation_entries(self, notify=True)` [W] — Cancel Stock Reservation Entries for Sales Order Items created against Pick List. L605
  - `validate_picked_qty(self, data, ordered_doctype='Sales Order Item')` L617
  - `set_item_locations(self, save=False)` [W] L640
  - `get_excluded_warehouses(self)` L773
  - `aggregate_item_qty(self)` L786
  - `validate_for_qty(self)` L827
  - `before_print(self, settings=None)` L833
  - `group_similar_items(self)` L837
  - `update_bundle_picked_qty(self)` — Set each bundle's Picked Qty to the whole bundles that all Pick Lists picked of its stock  L854
  - `get_own_vouchers(self)` — Vouchers whose stock reservations this pick list may pick. L872
  - `get_picked_items_details(self, items)` L876
  - `update_picked_item_from_current_pick_list(self, picked_items)` L924
  - `update_bundle_delivered_qty(self)` L1044
  - `has_unreserved_stock(self)` L1120
  - `has_reserved_stock(self)` L1132
- `update_pick_list_status(pick_list)` L1145
- `get_picked_items_qty(items, contains_packed_items=False)` L1152
- `get_uom_conversion_factors(item_codes)` L1183
- `validate_item_locations(pick_list)` L1197
- `get_whole_bundle_count(qty: float, qty_per_bundle: list[float])` — Most whole bundles that fit in ``qty``, with each packed row's qty rounded the way a deliv L1202
- `get_packed_bundle_qty(bundles: int, qty_per_bundle: list[float], precision: int)` L1216
- `get_items_with_location_and_quantity(item_doc, item_location_map, docstatus)` L1220
- `get_settled_sales_order_item_query(pi_item)` — Sales Order rows delivered in full or of a closed order, whose pick list rows no longer ho L1275
- `get_settled_material_request_item_query(pi_item)` — Material Request rows fully transferred or of a stopped request, whose pick list rows no l L1291
- `get_available_item_locations(item_code, from_warehouses, required_qty, company, ignore_validation=False, picked_item_details=None, consider_rejected_warehouses=False, priority_warehouses=None, own_vouchers=None, keep_all_locations=False, exclude_warehouses=None)` L1311
- `prioritize_locations(locations, priority_warehouses)` L1380
- `get_locations_based_on_required_qty(locations, required_qty, priority_warehouses)` L1389
- `validate_picked_materials(item_code, required_qty, locations, picked_item_details=None)` L1404
- `filter_locations_by_picked_materials(locations, picked_item_details)` L1429
- `remove_serial_nos_reserved_for_others(item_code, locations, own_vouchers=None)` L1461
- `get_available_item_locations_for_serial_and_batched_item(item_code, from_warehouses, required_qty, company, consider_rejected_warehouses=False)` L1483
- `get_available_item_locations_for_serialized_item(item_code, from_warehouses, company, consider_rejected_warehouses=False)` L1523
- `get_available_item_locations_for_batched_item(item_code, from_warehouses, company, consider_rejected_warehouses=False)` L1572
- `get_available_item_locations_for_other_item(item_code, from_warehouses, company, consider_rejected_warehouses=False)` L1618
- `get_existing_drafts(source_name: str)` [W] L1648
- `create_delivery_note(source_name: str, target_doc: str | dict | Document | None=None)` [W] L1661
- `get_header_key(sales_order)` L1716
- `has_order_specific_amounts(sales_order)` L1729
- `get_sales_order_headers(sales_orders)` L1736
- `get_sales_order_taxes(sales_orders)` L1753
- `create_dn_wo_so(pick_list, delivery_note=None, selected_locations=None)` L1770
- `create_dn_for_pick_lists(source_name: str, target_doc: str | dict | Document | None=None, kwargs: str | dict | None=None)` [W] — Get Items from Multiple Pick Lists and create a Delivery Note for filtered customer L1796
- `create_dn_with_so(sales_dict, pick_list)` — Create Delivery Note for each order header (based on SO) in a Pick List. L1841
- `create_dn_from_so(pick_list, sales_order_list, delivery_note=None, kwargs=None)` L1858
- `map_pl_locations(pick_list, item_mapper, delivery_note, sales_order=None, selected_locations=None)` L1888
- `get_moved_serial_nos(locations, moved_qty_field='delivered_qty')` — Return the lower-cased serial nos that earlier deliveries or transfers of the partly moved L1940
- `get_pending_serial_nos(location, moved_serial_nos, moved_qty_field='delivered_qty')` — Return the serial nos a partly moved row still has to move, capped at its pending qty. L1949
- `get_moved_entries(pick_list_items)` — Return the serial and batch entries that submitted vouchers of the pick list rows took, by L1962
- `add_product_bundles_to_delivery_note(pick_list: 'PickList', delivery_note, item_mapper, sales_order=None, selected_locations=None)` — Add product bundles found in pick list to delivery note. L2002
- `create_stock_entry(pick_list: str | dict)` [W] L2040
- `get_pending_work_orders(doctype, txt, searchfield, start, page_length, filters, as_dict)` [W] L2074
- `get_item_details(item_code, uom=None, warehouse=None, company=None)` [W] L2097
- `get_actual_qty(item_code, warehouse)` L2114
- `update_delivery_note_item(source, target, delivery_note)` L2122
- `get_cost_center(for_item, from_doctype, company)` — Returns Cost Center for Item or Item Group L2133
- `set_delivery_note_missing_values(target)` L2142
- `stock_entry_exists(pick_list_name)` L2148
- `update_stock_entry_based_on_job_card(pick_list, stock_entry, job_card)` L2152
- `get_job_card_items_by_material_request_item(pick_list)` L2184
- `update_stock_entry_based_on_work_order(pick_list, stock_entry)` L2201
- `update_stock_entry_based_on_material_request(pick_list, stock_entry)` L2236
- `update_stock_entry_items_with_no_reference(pick_list, stock_entry)` L2254
- `get_pending_transfer_stock_qty(location)` — Stock qty of this pick list row still to be moved into a Stock Entry. L2267
- `update_common_item_properties(item, location, moved_serial_nos)` L2272
- `get_rejected_warehouses()` L2290
- `check_pick_list_company(company: str | None)` L2302
- `get_pick_list_query(doctype, txt, searchfield, start, page_len, filters)` [W] L2318
- `get_delivered_bundle_component_qty(pick_list, sales_order_items)` — Return the delivered qty and the lower-cased delivered serial nos by bundle location key. L2373
- `get_delivered_packed_items(pick_list, sales_order_items)` L2384

### erpnext.stock.doctype.pick_list.pick_list_dashboard
- `get_data()` L1

### erpnext.stock.doctype.pick_list_item.pick_list_item
- **class PickListItem**(Document) L9

### erpnext.stock.doctype.price_list.price_list
- **class PriceList**(Document) L24
  - `validate(self)` L44
  - `validate_side_not_used_as_default(self, side)` L52
  - `get_doctype_using_as_default(self, side)` L63
  - `validate_currency_change(self)` L72
  - `on_update(self)` L88
  - `set_default_if_missing(self)` L93
  - `update_item_price(self)` L102
  - `on_trash(self)` L109
  - `delete_price_list_details_key(self)` L124
- `get_price_list_details(price_list)` L128
- `is_price_list_enabled(price_list: str | None)` L144
- `validate_default_price_list_side(price_list, side)` L148
- `get_price_list_side_label(side)` L157
- `validate_price_list_country(price_list, country)` L161

### erpnext.stock.doctype.price_list_country.price_list_country
- **class PriceListCountry**(Document) L8

### erpnext.stock.doctype.purchase_receipt.purchase_receipt
- **class PurchaseReceipt**(BuyingController) L41
  - `update_prevdoc_status(self)` L241
  - `get_return_status_updaters(self)` L247
  - `before_validate(self)` L277
  - `validate(self)` L283
  - `validate_uom_is_integer(self)` L310
  - `validate_cwip_accounts(self)` L314
  - `validate_provisional_expense_account(self)` L327
  - `validate_with_previous_doc(self)` L340
  - `po_required(self)` L361
  - `validate_items_quality_inspection(self)` L371
  - `get_already_received_qty(self, po, po_detail)` L377
  - `get_po_qty_and_warehouse(self, po_detail)` L387
  - `check_on_hold_or_closed_status(self)` L392
  - `on_submit(self)` L403
  - `on_cancel(self)` L428
  - `before_cancel(self)` L451
  - `remove_amount_difference_with_purchase_invoice(self)` L455
  - `get_gl_entries(self, warehouse_account=None, via_landed_cost_voucher=False)` L459
  - `is_rejected_material_valued(self)` L470
  - `has_booked_rejected_material(self, item)` — Rejected material gets its own stock entry when it is valued and leaves the in-transit L478
  - `make_item_gl_entries(self, gl_entries, warehouse_account=None)` L486
  - `add_provisional_gl_entry(self, item, gl_entries, posting_date, provisional_account, reverse=0, item_amount=None)` L848
  - `is_landed_cost_booked_for_any_item(self)` L855
  - `make_tax_gl_entries(self, gl_entries, via_landed_cost_voucher=False)` L862
  - `update_assets(self, item, valuation_rate)` L913
  - `update_status(self, status)` L935
  - `update_billing_status(self, update_modified=True)` L940
  - `reserve_stock_for_sales_order(self)` L959
  - `enable_recalculate_rate_in_sles(self)` L1001
- `get_rows_at_invoice_rate(doc, net_rate_map: dict)` — Rows received at the Purchase Invoice net rate; a return row follows its original row. L1016
- `get_stock_value_difference(voucher_no, voucher_detail_no, warehouse)` — Stock value the row moved in the warehouse. A row can have two entries in the in-transit L1035
- `update_billed_amount_based_on_po(po_details, update_modified=True, pr_doc=None)` L1051
- `get_billed_amounts(pr_details, po_billed_amt_details, pr_items_billed_amount)` L1086
- `set_amount_net_of_returns(pr_details)` L1111
- `get_purchase_receipts_against_po_details(po_details)` L1121
- `get_billed_amount_against_pr(pr_items)` L1154
- `get_billed_amount_against_po(po_items)` L1172
- `update_billing_percentage(pr_doc, update_modified=True, adjust_incoming_rate=False)` L1197
- `get_percent_billed_by_amount(pr_doc, items: list, bill_for_rejected: bool)` L1218
- `get_percent_billed_by_qty(pr_doc, items: list, bill_for_rejected: bool)` — Share of each row's qty that is invoiced, weighted by the row's value, or by qty when no r L1265
- `get_billable_qty_by_row(pr_doc, items: list, bill_for_rejected: bool)` — Qty left to bill per row; a receipt returned in full is measured against what it received. L1284
- `get_billable_qty(item, returned_qty: float | None, bill_for_rejected: bool)` L1296
- `get_receipt_invoiced_qty(pr_doc, bill_for_rejected: bool)` — Invoiced qty per Purchase Receipt Item, with Purchase Order invoices spread across receipt L1303
- `get_invoiced_qty_based_on_po(po_details: list, bill_for_rejected: bool)` — Fill receipts FIFO with the qty invoiced directly against the Purchase Order. L1321
- `get_qty_invoiced_against_po_for_receipts(po_details: list)` — Qty invoiced against the Purchase Order itself, leaving out debit notes that do not touch  L1343
- `set_amount_difference_with_purchase_invoice(pr_doc, items: list)` L1369
- `get_billed_qty_amount_against_purchase_receipt(pr_names: list, billing_only: bool=False)` — `billing_only` leaves out debit notes that do not update the receipt's billing. L1417
- `is_invoice_debit_note(invoice, invoice_item)` L1460
- `get_returned_qty_left_for_invoice_debit_notes(pr_names)` L1469
- `update_landed_cost_of_returned_receipts(return_receipts, update_modified=True)` L1504
- `get_returned_receipts_with_invoice_debit_notes(return_receipts)` L1516
- `get_billed_qty_amount_against_purchase_order(pr_doc)` L1545
- `adjust_incoming_rate_for_pr(doc)` L1588
- `get_item_wise_returned_qty(pr_doc)` L1600
- `get_returned_qty_of_rows(items)` — Qty returned per Purchase Receipt Item, in the receipt row's UOM. L1604
- `make_purchase_invoice(source_name, target_doc=None, args=None)` [W] L1635
- `set_internal_sales_invoice_references(purchase_receipt, purchase_invoice)` — Link an internal transfer's rows to the Sales Invoice rows that bill their Delivery Note r L1749
- `get_sales_invoice_items(delivery_note_items: list)` — Submitted Sales Invoice row of each Delivery Note row billed by exactly one. L1770
- `get_invoiced_qty_map(purchase_receipt)` — returns a map: {pr_detail: invoiced_qty} L1797
- `make_purchase_return_against_rejected_warehouse(source_name)` [W] L1814
- `make_purchase_return(source_name, target_doc=None)` [W] L1821
- `update_purchase_receipt_status(docname, status)` [W] L1828
- `make_stock_entry(source_name, target_doc=None)` [W] L1839
- `make_inter_company_delivery_note(source_name, target_doc=None)` [W] L1899
- `get_item_account_wise_additional_cost(purchase_document)` L1903
- `update_regional_gl_entries(gl_list, doc)` L1956
- `make_lcv(doctype, docname)` [W] L1961
- `post_provisional_gl_entry(doc, item, gl_entries, posting_date, provisional_account, reverse=0, item_amount=None, pr_detail=None)` L1991
- `get_order_billing_provisional_reversals(invoice)` L2040
- `get_posted_to_replayed_factors(receipt_rows, unreversed_qty, posted)` L2070
- `get_restore_factor(item, allocations, posted, factors)` L2086
- `get_ratio(posted_amount, replayed_amount)` L2095
- `get_unit_amount(row)` L2102
- `get_reversal_amount(allocations)` L2106
- `get_posted_provision(receipt_rows, invoice)` L2110
- `get_own_receipt_row_reversals(invoice, receipt_rows)` L2133
- `get_receipt_return_rows(booking_rows)` L2150
- `get_other_invoice_rows(booking_rows, invoice)` L2159
- `get_provisional_balances(names, accounts, invoice)` L2183
- `get_provisional_receipt_rows(company, po_details)` L2199
- `group_rows_with_provisional_entries(rows)` L2227
- `get_unreversed_receipt_qty(receipt_rows, invoice)` L2254
- `get_returned_receipt_qty(names)` L2270
- `get_invoiced_qty(fieldname, names, invoice=None)` L2284
- `allocate_receipt_rows(rows, unreversed_qty, qty)` L2302
- `release_receipt_rows(rows, unreversed_qty, qty)` L2317

### erpnext.stock.doctype.purchase_receipt.purchase_receipt_dashboard
- `get_data()` L4

### erpnext.stock.doctype.purchase_receipt_item.purchase_receipt_item
- **class PurchaseReceiptItem**(Document) L8

### erpnext.stock.doctype.putaway_rule.putaway_rule
- **class PutawayRule**(Document) L22
  - `validate(self)` L44
  - `validate_duplicate_rule(self)` L51
  - `validate_priority(self)` L63
  - `validate_warehouse_and_company(self)` L67
  - `validate_capacity(self)` L90
  - `set_stock_capacity(self)` L105
- `get_available_putaway_capacity(rule)` [W] L113
- `apply_putaway_rule(doctype: str, items: InstanceOf[list] | str, company: str, sync: str | bool | None=None, purpose: str | None=None)` [W] L129
- `get_row_conversion_factor(item)` L162
- `get_ordered_putaway_rules(item_code, company, source_warehouse=None)` — Returns an ordered list of putaway rules to apply on an item. L326
- `get_item_putaway_rules(item_code, company)` L331
- `select_vacant_rules(rules, source_warehouse=None)` L345
- `add_row(item, to_allocate, warehouse, updated_table, rule=None, serial_nos=None, keep_rejected=False)` L357
- `show_unassigned_items_message(items_not_accomodated)` L468
- `get_serial_nos_to_allocate(serial_nos, to_allocate)` L492

### erpnext.stock.doctype.quality_inspection.quality_inspection
- **class QualityInspection**(Document) L17
  - `validate(self)` L64
  - `validate_reference_permission(self)` — Only users who can read the reference document may inspect it. L85
  - `set_company(self)` L93
  - `set_child_row_reference(self)` L99
  - `has_inspected_rows(self, doctype)` L142
  - `validate_inspection_required(self)` L152
  - `before_submit(self)` L176
  - `get_item_specification_details(self)` [W] L180
  - `get_quality_inspection_template(self)` [W] L200
  - `on_update(self)` L211
  - `on_submit(self)` L219
  - `before_cancel(self)` L226
  - `validate_not_used_by_submitted_document(self)` L229
  - `is_linked_on_reference(self)` L247
  - `on_cancel(self)` L256
  - `on_trash(self)` L261
  - `validate_readings_status_mandatory(self)` L264
  - `update_qc_reference(self, remove_reference=False)` L269
  - `inspect_and_set_status(self)` L327
  - `set_status_based_on_acceptance_values(self, reading)` L346
  - `min_max_criteria_passed(self, reading)` — Determine whether all readings fall in the acceptable range. L357
  - `set_status_based_on_acceptance_formula(self, reading)` L373
  - `get_formula_evaluation_data(self, reading)` L400
  - `calculate_mean(self, reading)` — Calculate mean of all non-empty readings. L417
- `item_query(doctype, txt, searchfield, start, page_len, filters)` [W] L434
- `quality_inspection_query(doctype, txt, searchfield, start, page_len, filters)` [W] L492
- `make_quality_inspection(source_name, target_doc=None)` [W] L509
- `parse_float(num: str)` — Since reading_# fields are `Data` field they might contain number which L531
- `validate_qi_reference(doc, row, item_code=None)` L547

### erpnext.stock.doctype.quality_inspection_parameter.quality_inspection_parameter
- **class QualityInspectionParameter**(Document) L9

### erpnext.stock.doctype.quality_inspection_parameter_group.quality_inspection_parameter_group
- **class QualityInspectionParameterGroup**(Document) L9

### erpnext.stock.doctype.quality_inspection_reading.quality_inspection_reading
- **class QualityInspectionReading**(Document) L8

### erpnext.stock.doctype.quality_inspection_template.quality_inspection_template
- **class QualityInspectionTemplate**(Document) L11
  - `validate(self)` L28
  - `validate_duplicate_parameters(self)` L34
  - `validate_acceptance_values(self, row)` L46
  - `validate_acceptance_formula(self, row)` L64
- `get_template_details(template)` L73

### erpnext.stock.doctype.quick_stock_balance.quick_stock_balance
- **class QuickStockBalance**(Document) L19
- `get_stock_item_details(warehouse, date, item=None, barcode=None)` [W] L42
- `get_balance_qty(item_code, warehouse, date)` L74
- `get_leaf_warehouses(warehouse)` L97

### erpnext.stock.doctype.repost_item_valuation.repost_item_valuation
- **class RepostItemValuation**(Document) L48
  - `clear_old_logs(days=None)` L86
  - `repost_now(self)` L96
  - `validate(self)` L99
  - `set_default_posting_time(self)` L113
  - `validate_update_stock(self)` L120
  - `validate_recalculate_valuation_rate(self)` L129
  - `can_recalculate_valuation_rate(self)` L137
  - `validate_recreate_stock_ledgers(self)` L149
  - `validate_period_closing_voucher(self)` L180
  - `validate_later_vouchers_in_closed_period(self)` L210
  - `get_item_warehouses_to_repost(self)` L231
  - `get_later_voucher_in_closed_period(self, item_warehouses)` L241
  - `reset_recreate_stock_ledgers(self)` L272
  - `get_closing_stock_balance(self)` L276
  - `get_max_period_closing_date(company)` L291
  - `validate_accounts_freeze(self)` L302
  - `reset_field_values(self)` L319
  - `on_cancel(self)` L326
  - `on_trash(self)` L329
  - `set_company(self)` [W] L333
  - `set_status(self, status=None, write=True)` L341
  - `clear_attachment(self)` L350
  - `on_submit(self)` — During tests reposts are executed immediately. L357
  - `before_cancel(self)` L374
  - `check_pending_repost_against_cancelled_transaction(self)` L377
  - `restart_reposting(self)` [W] L386
  - `deduplicate_similar_repost(self)` — Deduplicate similar reposts based on item-warehouse-posting combination. L403
  - `get_item_wh_reposted_till(self)` L432
  - `get_repost_started_at(self)` L435
  - `get_saved_repost_started_at(self)` L438
  - `merge_queued_item_reposts(self)` — Carry later queued Item and Warehouse reposts of the company in this repost's walk. L442
  - `can_merge_queued_item_reposts(self)` L458
  - `get_item_reposts(self)` — This repost's item-warehouse, followed by those of the reposts merged into it. L467
  - `skip_merged_reposts(self)` L475
  - `recreate_stock_ledger_entries(self)` — Recreate Stock Ledger Entries for the transaction. L496
- `has_failed_merged_repost(company)` L507
- `get_mergeable_item_reposts(doc)` L522
- `get_repost_item(row)` L549
- `on_doctype_update()` L560
- `repost(doc)` L564
- `remove_attached_file(docname)` L654
- `get_reposting_data_file_names(docname)` L659
- `repost_sl_entries(doc)` L671
- `repost_gl_entries(doc, transactions: list)` L691
- `get_reposted_vouchers(doc)` L703
- `get_reposted_till(doc, repost_items)` L738
- `notify_error_to_stock_managers(doc, traceback)` L749
- `get_recipients()` L767
- `repost_entries()` — Reposts 'Repost Item Valuation' entries in queue. L778
- `get_repost_item_valuation_entries()` L800
- `in_configured_timeslot(repost_settings=None, current_time=None)` — Check if current time is in configured timeslot for reposting. L811
- `execute_repost_item_valuation()` [W] — Execute repost item valuation via scheduler. L835

### erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle
- **class SerialNoExistsInFutureTransactionError**(frappe.ValidationError) L51
- **class BatchNegativeStockError**(frappe.ValidationError) L55
- **class SerialNoDuplicateError**(frappe.ValidationError) L59
- **class SerialNoWarehouseError**(frappe.ValidationError) L63
- **class SerialandBatchBundle**(Document) L67
  - `autoname(self)` L101
  - `validate(self)` L119
  - `set_child_details(self)` L157
  - `validate_serial_no_status(self)` L163
  - `validate_voucher_detail_no(self)` L182
  - `allow_existing_serial_nos(self)` L211
  - `reset_serial_batch_bundle(self)` L271
  - `set_batch_no(self)` L280
  - `validate_serial_nos_inventory(self)` L300
  - `validate_serial_nos_duplicate(self)` L366
  - `validate_serial_nos_in_same_row(self, serial_nos)` — Check the row's other inward bundles (e.g. accepted and rejected), which the ledger check  L426
  - `throw_duplicate_serial_no(self, serial_no, warehouse)` L455
  - `throw_error_message(self, message, exception=frappe.ValidationError)` L463
  - `set_incoming_rate(self, parent=None, row=None, save=False, allow_negative_stock=False, prev_sle=None)` L466
  - `set_valuation_rate_for_return_entry(self, return_against, row, save=False, prev_sle=None)` L484
  - `get_batchwise_return_avg_rates(self)` L567
  - `validate_returned_serial_batch_no(self, return_against, row, original_inv_details)` L602
  - `get_valuation_rate_for_return_entry(self, return_against)` L620
  - `get_valuation_rate_for_returned_supplied_item(self, return_against)` — Rates of the serial nos and batches the returned receipt consumed for this raw material ro L680
  - `get_valuation_details(bundle_data)` L713
  - `get_return_against_packed_item(self, field)` — Resolve the original DN/SI Item when a return bundle's voucher_detail_no is the Packed Ite L731
  - `get_legacy_valuation_rate_for_return_entry(self, return_against, return_against_voucher_detail_no, return_warehouse=None)` — Return the original line's rate per serial no / batch from the SLE, for legacy entries wit L741
  - `calculate_total_qty(self, save=True)` L789
  - `get_serial_nos(self)` L803
  - `update_valuation_rate(self, valuation_rate=None, save=False)` L806
  - `set_incoming_rate_for_outward_transaction(self, row=None, save=False, allow_negative_stock=False)` L816
  - `validate_negative_batch(self, batch_no, available_qty)` L887
  - `is_stock_reco_for_valuation_adjustment(self, available_qty)` L896
  - `get_sle_for_outward_transaction(self)` L910
  - `get_return_against(self, parent=None)` L935
  - `set_incoming_rate_for_inward_transaction(self, row=None, save=False, prev_sle=None)` L962
  - `set_serial_and_batch_values(self, parent, row, qty_field=None)` L1066
  - `validate_not_linked_to_another_draft(self, parent, row)` — A draft voucher can't take over the bundle of another draft voucher. L1115
  - `validate_voucher_no(self)` L1137
  - `get_future_reconciliation_entries(self, future_entries)` L1161
  - `check_future_entries_exists(self, is_cancelled=False)` L1186
  - `get_serial_nos_for_validate(self, is_cancelled=False)` L1267
  - `get_skip_serial_nos_for_stock_reconciliation(self, is_cancelled=False)` L1280
  - `reset_qty(self, row, qty_field=None)` L1323
  - `get_row_qty(self, row, qty_field)` — What the row holds in the units a package counts in. L1352
  - `validate_quantity(self, row, qty_field=None)` L1362
  - `get_transfer_rates(self)` — Rate of each serial/batch where the same transfer row took it out, plus the row's added co L1383
  - `get_transfer_added_cost_per_unit(self)` — Cost a transfer row adds to each stock unit it moves, None when the row is no transfer. L1415
  - `get_subcontracting_return_rates(self)` — Rate the returned Subcontracting Receipt consumed each serial/batch of a supplied item at. L1447
  - `get_transit_rate(self, row)` — What one stock unit of the material was worth on its way into the in-transit warehouse. L1470
  - `get_qty_field(self, row, qty_field=None)` L1489
  - `set_is_outward(self)` L1502
  - `set_warehouse(self)` [W] L1512
  - `calculate_qty_and_amount(self, save=False)` L1517
  - `calculate_outgoing_rate(self)` L1540
  - `validate_serial_and_batch_no(self)` L1556
  - `validate_serial_batch_no(self, serial_batches)` L1610
  - `validate_incorrect_serial_nos(self, serial_nos)` L1626
  - `get_serial_nos_consumed_in_same_entry(self)` — Return (item_code, serial_no) pairs that the same Repack or Manufacture entry consumes. L1662
  - `validate_incorrect_batch_nos(self, batch_nos)` L1710
  - `validate_serial_and_batch_no_for_returned(self)` L1723
  - `validate_returned_batch_qty(self)` L1771
  - `get_batch_qty_left_to_return(self, child_doctype, reference_field, original_row)` L1806
  - `get_returned_batch_qty(self, child_doctype, reference_field, original_row)` L1824
  - `get_orignal_document_data(self)` L1845
  - `validate_duplicate_serial_and_batch_no(self)` L1856
  - `before_cancel(self)` L1877
  - `delink_serial_and_batch_bundle(self)` L1880
  - `child_table(self)` L1887
  - `delink_refernce_from_voucher(self)` L1904
  - `delink_reference_from_batch(self)` L1956
  - `validate_serial_and_batch_data(self)` L1966
  - `before_submit(self)` L1970
  - `validate_submitted_with_its_voucher(self)` L1977
  - `on_submit(self)` L2003
  - `set_purchase_document_no(self)` L2007
  - `validate_serial_and_batch_inventory(self)` L2026
  - `validate_batch_inventory(self)` L2034
  - `on_cancel(self)` L2068
  - `validate_batch_quantity(self)` L2073
  - `validate_future_batch_quantity(self)` L2080
  - `remove_source_document_no(self)` L2092
  - `throw_negative_batch(self, batch_no, available_qty, precision, posting_datetime=None)` L2105
  - `get_batchwise_available_qty(self)` L2136
  - `get_batchwise_qty_before(self, posting_datetime)` L2157
  - `get_available_qty_from_stock_ledger(self, posting_datetime=None)` L2182
  - `get_available_qty_from_sabb(self, posting_datetime=None)` L2190
  - `get_batch_query_from_stock_ledger(self)` L2198
  - `get_batch_query_from_sabb(self)` L2219
  - `validate_voucher_no_docstatus(self)` L2241
  - `on_trash(self)` L2282
  - `add_serial_batch(self, data)` [W] L2288
  - `delete_serial_batch_entries(self)` L2306
  - `get_sre_against_dn(self)` L2313
- `download_blank_csv_template(content)` [W] L2331
- `upload_csv_file(item_code, file_path)` [W] L2345
- `get_batch_no_index()` L2358
- `get_serial_batch_from_csv(item_code, file_path)` L2363
- `parse_csv_file_to_get_serial_batch(reader)` L2404
- `get_serial_batch_from_data(item_code, kwargs)` L2451
- `create_serial_nos(item_code, serial_nos)` [W] L2470
- `make_serial_nos(item_code, serial_nos)` L2484
- `make_batch_nos(item_code, batch_nos)` L2538
- `item_query(doctype, txt, searchfield, start, page_len, filters, as_dict=False)` [W] L2597
- `get_serial_batch_ledgers(item_code=None, docstatus=None, voucher_no=None, name=None, child_row=None)` [W] L2613
- `get_filters_for_bundle(item_code=None, docstatus=None, voucher_no=None, name=None, child_row=None)` L2688
- `get_reference_serial_and_batch_bundle(child_row)` L2725
- `add_serial_batch_ledgers(entries: list | str, child_row: PurchaseReceiptItem | dict | str, doc: Document | dict | str, warehouse: str | None=None, do_not_save: bool=False)` [W] L2746
- `create_serial_batch_no_ledgers(entries, child_row, parent_doc, warehouse=None, do_not_save=False)` L2799
- `combine_datetime(date, time=None)` L2856
- `allow_negative_stock_for_batch(batch_no)` — Return whether negative stock is allowed for the given batch. L2862
- `get_batch(item_code)` L2875
- `get_type_of_transaction(parent_doc, child_row)` L2887
- `update_serial_batch_no_ledgers(bundle, entries, child_row, parent_doc, warehouse=None)` L2915
- `get_serial_and_batch_ledger(**kwargs)` L2952
- `get_auto_data(**kwargs)` [W] L2990
- `get_auto_data_rows(kwargs)` L3003
- `get_auto_data_rows_in_warehouses(kwargs, warehouses)` L3011
- `get_available_batches_qty(available_batches)` L3031
- `get_available_serial_nos(kwargs)` L3039
- `has_serial_no_filter(kwargs)` L3086
- `get_serial_nos_in_stock_on(filters, fields, order_by, kwargs, ignore_serial_nos)` — First `qty` serial nos in `order_by` order that were in stock at `posting_datetime`. L3090
- `set_batch_filter(filters, kwargs)` — Limit the filters to the batches asked for, non-expired unless `include_expired_batches`;  L3114
- `get_serial_nos_reserved_for_row(filters, fields, order_by, kwargs)` — Available serial nos reserved for the Sales Order row in `kwargs.sales_order_item`. L3127
- `set_unreserved_serial_no_filter(filters, kwargs)` — Limit the filters to serial nos in stock and not reserved; returns False when none are. L3141
- `get_serial_nos_to_ignore(kwargs)` — Serial nos reserved elsewhere or already picked in the same draft record. L3159
- `get_batch_expiry_date_column(serial_no)` L3171
- `get_serial_nos_based_on_filters(filters, fields, order_by, kwargs, start=0)` L3176
- `get_non_expired_batches(batches)` L3224
- `get_serial_nos_based_on_posting_date(kwargs, ignore_serial_nos)` L3241
- `get_in_stock_serial_nos(data, kwargs, ignore_serial_nos)` L3245
- `get_bundle_wise_serial_nos(data, kwargs)` L3268
- `get_reserved_serial_nos(kwargs)` — Returns a list of `Serial No` reserved in POS Invoice and Stock Reservation Entry. L3294
- `get_reserved_serial_nos_for_pos(kwargs)` L3308
- `get_reserved_serial_nos_for_sre(kwargs)` — Returns a list of `Serial No` reserved in Stock Reservation Entry. L3378
- `get_serial_no_reservation(item_code: str, serial_no: str, warehouse: str)` — Returns the Stock Reservation Entry that has reserved the given serial number, if any. L3412
- `get_reserved_batches_for_pos(kwargs)` — Returns a dict of `Batch No` followed by the `Qty` reserved in POS Invoices. L3438
- `get_reserved_batches_for_sre(kwargs)` — Returns a dict of `Batch No` followed by the `Qty` reserved in Stock Reservation Entry. L3525
- `get_batch_qty_for_stock(batch_no=None, warehouse=None, posting_date=None, posting_time=None, **kwargs)` — Internal stock calculations must include quantities in all relevant warehouses. L3580
- `get_auto_batch_nos(kwargs)` L3598
- `filter_zero_near_batches(available_batches, kwargs)` L3646
- `get_qty_based_available_batches(available_batches, qty)` L3666
- `update_available_batches(available_batches, *reserved_batches, add_missing=True)` — Add each batch's qty to its available row; with add_missing, a batch with no row is append L3700
- `get_available_batches(kwargs)` L3717
- `get_voucher_wise_serial_batch_from_bundle(**kwargs)` L3788
- `get_picked_batches(kwargs)` L3823
- `get_picked_serial_nos(item_code, warehouse=None)` L3879
- `get_ledgers_from_serial_batch_bundle(**kwargs)` L3916
- `get_stock_ledgers_for_serial_nos(kwargs)` L3969
- `get_stock_ledgers_batches(kwargs)` L4015
- `get_batch_no_from_serial_no(serial_no)` [W] L4084
- `is_serial_batch_no_exists(item_code, type_of_transaction, serial_no=None, batch_no=None)` [W] L4089
- `make_serial_no(serial_no, item_code)` L4107
- `make_batch_no(batch_no, item_code)` L4114
- `is_duplicate_serial_no(bundle_id, serial_no)` [W] L4122
- `parse_serial_nos(serial_no)` L4126
- `get_stock_reco_details(voucher_detail_no)` L4134
- `save_entry_rates(entries)` L4151
- `group_by_rate(entries)` L4171
- `on_doctype_update()` L4180

### erpnext.stock.doctype.serial_and_batch_entry.serial_and_batch_entry
- **class SerialandBatchEntry**(Document) L8
- `on_doctype_update()` L42

### erpnext.stock.doctype.serial_no.serial_no
- **class SerialNoCannotCreateDirectError**(ValidationError) L17
- **class SerialNoCannotCannotChangeError**(ValidationError) L21
- **class SerialNoWarehouseError**(ValidationError) L25
- **class SerialNo**(StockController) L40
  - `validate(self)` L77
  - `validate_warehouse(self)` L89
  - `set_maintenance_status(self)` L100
  - `on_trash(self)` L116
- `get_available_serial_nos(serial_no_series, qty)` L137
- `get_new_serial_number(series)` L145
- `get_items_html(serial_nos, item_code)` L152
- `get_serial_nos(serial_no)` L161
- `get_serial_nos_from_sle_list(bundles)` L168
- `clean_serial_no_string(serial_no: str)` L179
- `update_maintenance_status()` L187
- `auto_fetch_serial_number(qty: int, item_code: str, warehouse: str, posting_date: str | None=None, batch_nos: str | list[str] | None=None, for_doctype: str | None=None, exclude_sr_nos=None)` [W] L200
- `get_pos_reserved_serial_nos(filters)` [W] L238
- `fetch_serial_numbers(filters, qty, do_not_include=None)` L279
- `get_serial_nos_for_outward(kwargs)` L313
- `on_doctype_update()` L326

### erpnext.stock.doctype.shipment.shipment
- **class Shipment**(Document) L14
  - `validate(self)` L73
  - `before_update_after_submit(self)` L83
  - `on_submit(self)` L86
  - `on_cancel(self)` L93
  - `validate_weight(self)` L96
  - `set_total_weight(self)` L112
  - `get_total_weight(self)` L115
  - `validate_pickup_time(self)` L118
  - `validate_parties(self)` L125
  - `has_party_details_changed(self, side)` L139
  - `validate_party_links(self, side, party_type, party)` L145
  - `validate_delivery_notes(self)` L155
  - `validate_delivery_note_row(self, row)` L168
  - `set_value_of_goods(self)` L185
  - `is_value_of_goods_calculated(self)` L192
- `get_delivery_notes_value(shipment)` L201
- `is_linked_to_party(doctype, name, party_type, party)` L205
- `get_address_name(ref_doctype, docname)` [W] L215
- `get_contact_name(ref_doctype, docname)` [W] L221
- `get_company_contact(user: str)` [W] L227

### erpnext.stock.doctype.shipment_delivery_note.shipment_delivery_note
- **class ShipmentDeliveryNote**(Document) L9

### erpnext.stock.doctype.shipment_parcel.shipment_parcel
- **class ShipmentParcel**(Document) L9

### erpnext.stock.doctype.shipment_parcel_template.shipment_parcel_template
- **class ShipmentParcelTemplate**(Document) L11
  - `validate(self)` L27

### erpnext.stock.doctype.stock_entry.stock_entry
- **class FinishedGoodError**(frappe.ValidationError) L71
- **class IncorrectValuationRateError**(frappe.ValidationError) L75
- **class DuplicateEntryForWorkOrderError**(frappe.ValidationError) L79
- **class OperationsNotCompleteError**(frappe.ValidationError) L83
- **class MaxSampleAlreadyRetainedError**(frappe.ValidationError) L87
- **class StockEntry**(StockController) L106
  - `onload(self)` L217
  - `before_print(self, settings=None)` L220
  - `update_items_from_bin_details(self)` L224
  - `before_validate(self)` L228
  - `clear_links_hidden_for_purpose(self)` L246
  - `set_bom_from_work_order(self)` — The form locks the BOM to the Work Order's; a Job Card brings its own. L255
  - `set_allow_alternative_item(self)` — Raw materials of a work order can be swapped only when both the work order and the item al L263
  - `validate(self)` L282
  - `validate_reference_companies(self)` L361
  - `validate_row_reference_parents(self)` L375
  - `get_referenced_documents(self)` L399
  - `get_item_warehouses(self)` L421
  - `validate_finished_good_serial_batch_for_work_order(self)` L438
  - `check_invalid_serial_batch_nos_for_finished_good_item(self, row)` L467
  - `reset_serial_batch_on_fg_row(self, row)` L499
  - `validate_repack_entry(self)` L522
  - `validate_raw_materials_exists(self)` L536
  - `set_serial_batch_for_disassembly(self)` L556
  - `get_serial_batches_used_by_earlier_disassemblies(self)` — Serial nos and batch qty by source warehouse that submitted disassemblies of the source en L621
  - `on_submit(self)` L725
  - `on_cancel(self)` L749
  - `on_update(self)` L786
  - `set_job_card_data(self)` L789
  - `validate_job_card_item(self)` L799
  - `validate_work_order_status(self)` L817
  - `validate_purpose(self)` L822
  - `delete_linked_stock_entry(self)` L845
  - `validate_asset_repair_is_cancelled(self)` L857
  - `delink_asset_repair_sabb(self)` L865
  - `set_transfer_qty(self)` L886
  - `validate_item(self)` L899
  - `validate_fg_completed_qty(self)` L950
  - `validate_finished_good_qty_against_fg_completed_qty(self)` L982
  - `get_bom_item_finished_qty(self)` — Received stock qty of the BOM item and its variants. Other Repack outputs do not count. L1004
  - `validate_difference_account(self)` L1016
  - `validate_warehouse(self)` — perform various (sometimes conditional) validations on warehouse L1061
  - `validate_stock_in_rows(self)` L1140
  - `validate_transit_warehouses(self)` L1174
  - `validate_work_order(self)` L1212
  - `validate_material_consumption_enabled(self)` L1231
  - `validate_qty_against_transferred_qty(self)` — Once material is transferred to the Work Order, refuse to manufacture more than it covers, L1238
  - `validate_alternative_items(self)` L1280
  - `validate_alternative_item_rows(self, rows)` L1306
  - `get_transferred_alternative_pairs(self)` L1318
  - `validate_work_order_status_for_return(self)` L1342
  - `validate_source_stock_entry(self)` L1359
  - `validate_returned_qty_within_work_order(self)` L1389
  - `validate_returned_qty_within(self, returned_qty_by_item, doctype, name, returnable_qty)` L1403
  - `validate_returned_fg_qty_within_job_card(self)` L1419
  - `validate_returned_fg_qty_within_components(self, transferred_qty)` — A Job Card return's Finished Good Quantity cannot be more than its returned components cov L1438
  - `get_returned_qty_by_job_card_item(self)` — Returned stock qty and transferred qty per Job Card Item of the return. L1460
  - `validate_returned_qty_within_subcontracting_order(self)` — A Return of Components takes back at most what the order still has at the supplier. L1477
  - `get_returnable_qty(self, job_card=None)` L1496
  - `get_returned_qty_by_item(self)` L1527
  - `validate_disassembly_quantities(self)` L1535
  - `validate_materials_against_bom(self)` L1539
  - `get_bom_component_qty(self)` L1562
  - `get_received_component_qty(self)` L1573
  - `validate_finished_good_consumption(self)` — The finished good consumed (in stock UOM) must equal the quantity to disassemble. L1581
  - `validate_materials_against_source(self)` — Every non-finished-good row's posted stock qty must equal the qty derived from the source. L1599
  - `validate_no_missing_components(self, expected_rows, precision, tolerance)` — A draft made before another disassembly was submitted can lack a component it now owes. L1655
  - `get_source_fg_qty(self)` L1668
  - `get_disassembly_progress(self, source_fg_qty)` — Share of the source disassembled up to this entry, and component stock qty that submitted L1679
  - `get_component_stock_qty(self, source_row, progress)` — Stock qty of a source row this disassembly moves, taken off the running total so the L1706
  - `check_if_operations_completed(self)` — Check if Time Sheets are completed against before manufacturing to capture operating costs L1719
  - `check_duplicate_entry_for_work_order(self)` L1764
  - `validate_posting_datetime_with_outgoing_entry(self)` — The stock-in takes the cost of the outgoing entry, so it cannot be posted before it. L1806
  - `validate_posting_datetime_with_source_entry(self)` — The components take the rates of the source manufacture entry, so it cannot be posted befo L1832
  - `validate_warehouses_company(self)` L1856
  - `set_actual_qty(self)` L1861
  - `validate_component_and_quantities(self)` L1905
  - `validate_same_source_target_warehouse_during_material_transfer(self)` — Validate Material Transfer entries where source and target warehouses are identical. L1992
  - `get_matched_items(self, item_code)` — Raw material rows consumed against the BOM item, including its alternatives. L2041
  - `get_consumed_items(self)` L2050
  - `get_stock_and_rate(self)` [W] — Updates rate and availability of all the items. L2075
  - `calculate_rate_and_amount(self, reset_outgoing_rate=True, raise_error_if_no_rate=True)` L2088
  - `set_basic_rate(self, reset_outgoing_rate=True, raise_error_if_no_rate=True)` — Set rate for outgoing, scrapped and finished items L2096
  - `has_consumption_basis(self)` — Whether the cost of the consumed items is known, even when that cost is zero. L2173
  - `is_rm_cost_from_consumption_entries(self)` L2180
  - `get_consumption_entries(self)` L2187
  - `set_rate_for_outgoing_items(self, reset_outgoing_rate=True, raise_error_if_no_rate=True)` L2201
  - `get_args_for_incoming_rate(self, item)` L2217
  - `get_finished_items_qty(self)` — Qty of the received finished good rows whose rate is derived from the consumed cost. L2238
  - `has_manually_rated_finished_items(self)` — Whether hand rated finished goods took part of the cost, so a zero left for the rest is re L2251
  - `get_manually_rated_finished_items(self)` — Qty and value of the received finished good rows whose rate was set by hand. L2255
  - `get_basic_rate_for_repacked_items(self, finished_item_qty, outgoing_items_cost)` L2267
  - `get_basic_rate_for_manufactured_item(self, finished_item_qty, outgoing_items_cost=0, has_consumption_basis=False)` L2274
  - `distribute_additional_costs(self)` L2345
  - `get_additional_cost_split(self)` — (row, expense account, amount, base amount) for each expense account's share of each L2358
  - `get_additional_costs_by_account(self)` — (amount, base amount) of the additional costs per expense account. L2377
  - `get_additional_cost_allocation(self)` L2386
  - `update_valuation_rate(self)` L2398
  - `set_total_incoming_outgoing_value(self)` L2405
  - `set_total_amount(self)` L2415
  - `set_stock_entry_type(self)` L2420
  - `set_purpose_for_stock_entry(self)` L2426
  - `make_serial_and_batch_bundle_for_outward(self)` L2430
  - `validate_subcontract_order(self)` — Throw exception if more raw material is transferred against Subcontract Order than in L2500
  - `get_order_finished_goods(self)` L2676
  - `get_finished_good_of_order_rows(self)` — Finished good of each raw material row of the order. L2685
  - `validate_bom(self)` L2696
  - `validate_purchase_order(self)` L2702
  - `validate_closed_subcontracting_order(self)` L2715
  - `mark_finished_and_scrap_items(self)` L2719
  - `get_finished_item(self)` L2742
  - `validate_finished_goods(self)` — 1. Check if FG exists (mfg, repack) L2751
  - `update_stock_ledger(self, allow_negative_stock=False)` — On submit, post the source legs, recalculate once for bundles picked while posting them, L2809
  - `recalculate_for_bundles_picked_while_posting(self)` — Reload first: posting wrote the picked bundles and their outgoing rates to the rows. L2832
  - `get_finished_item_row(self)` L2851
  - `validate_serial_batch_bundle_type(self, serial_and_batch_bundle)` L2860
  - `get_sle_for_source_warehouse(self, sl_entries, finished_item_row)` L2872
  - `make_serial_and_batch_bundle_for_transfer(self)` L2911
  - `get_serial_batch_received_from_transit(self, outward_rows)` — Serial nos and batch qty that earlier end transit entries took out, per outward row. L2942
  - `get_sle_for_target_warehouse(self, sl_entries, finished_item_row)` L2964
  - `get_gl_entries(self, warehouse_account)` L3008
  - `is_new_entry_against_closed_work_order(self, pro_doc)` L3063
  - `update_work_order(self)` L3072
  - `update_disassembled_order(self, is_cancel=False)` L3105
  - `get_item_details(self, args: dict | None=None, for_update: bool=False)` [W] L3113
  - `set_items_for_stock_in(self)` [W] L3235
  - `get_items_for_disassembly(self)` — Get items for Disassembly Order. L3260
  - `get_items_from_manufacture_stock_entry(self)` L3398
  - `get_items(self)` [W] L3444
  - `set_scrap_items(self)` L3584
  - `set_process_loss_qty(self)` L3593
  - `check_source_documents_permission(self)` L3628
  - `set_work_order_details(self)` L3637
  - `load_items_from_bom(self)` L3652
  - `set_batchwise_finished_goods(self, args, item, existing_row=None)` L3705
  - `add_batchwise_finished_good(self, batches, args, item, existing_row=None)` L3714
  - `add_finished_goods(self, args, item)` L3743
  - `get_bom_raw_materials(self, qty, split_alternative_items=True)` L3746
  - `split_alternative_items(self, item_dict)` — Split each raw material across the item and the alternatives transferred against it. L3786
  - `get_work_order_raw_materials(self, qty)` L3825
  - `get_bom_scrap_material(self, qty)` L3884
  - `get_scrap_items_from_job_card(self)` L3933
  - `get_completed_job_card_qty(self)` L3989
  - `get_used_scrap_items(self)` L3992
  - `get_unconsumed_raw_materials(self)` L4010
  - `add_transfered_raw_materials_in_items(self)` L4080
  - `update_batches_to_be_consume(self, batches, row, qty)` L4130
  - `update_item_in_stock_entry_detail(self, row, item, qty)` L4156
  - `get_serial_nos_based_on_transferred_batch(batch_no, serial_nos)` L4198
  - `get_pending_raw_materials(self, backflush_based_on=None)` — issue (item quantity) that is pending to issue or desire to transfer, L4207
  - `get_pro_order_required_items(self, backflush_based_on=None)` — Gets Work Order Required Items only if Stock Entry purpose is **Material Transferred for M L4258
  - `get_job_card_item_codes(self, job_card=None)` L4309
  - `add_to_stock_entry_detail(self, item_dict, bom_no=None)` L4318
  - `validate_with_material_request(self)` L4374
  - `validate_against_pick_list(self)` L4404
  - `validate_batch(self)` L4470
  - `update_consumed_qty_in_order(self)` — Count the order's consumption again on the transfers left, and block a cancel that leaves  L4494
  - `validate_consumed_batches_are_supplied(self, order_doc)` — The order's other transfers must still supply what its receipts consumed of the batches th L4518
  - `get_batches_sent(self)` — Batches this entry sent to the supplier. L4531
  - `get_net_qty_sent(self, order, item_codes)` — Net qty of each item the order's transfers and their returns still supply. L4536
  - `update_subcontract_order_supplied_items(self)` L4560
  - `get_stock_in_transferred_qty(self)` L4600
  - `update_transferred_qty(self)` L4623
  - `update_quality_inspection(self)` L4664
  - `set_material_request_transfer_status(self, status)` L4679
  - `set_serial_no_batch_for_finished_good(self)` L4702
  - `get_available_serial_nos(self)` L4733
  - `update_subcontracting_order_status(self)` L4752
  - `update_pick_list_status(self)` L4762
  - `set_missing_values(self)` — Updates rate and availability of all the items of mapped doc. L4770
- `split_by_weights(amount: float, weights: list[float], precision: int)` — `amount` split by `weights`. Rounds the running total, so the shares add up to `amount` L4777
- `move_sample_to_retention_warehouse(company, items)` [W] L4791
- `get_whole_number_units(row)` — Row qty in its coarser whole-number UOM and the stock qty of one such unit, or None when a L4850
- `make_stock_in_entry(source_name: str, target_doc: str | dict | Document | None=None)` [W] L4863
- `get_work_order_details(work_order: str, company: str, purpose: str | None=None)` [W] L4951
- `get_pending_fg_qty(work_order, purpose)` — Default Finished Good Quantity of a new entry of this purpose for the Work Order. L4965
- `get_consumed_operating_cost(work_order, bom_no, operation_id=None)` L4984
- `get_operating_cost_per_unit(work_order=None, bom_no=None)` L5011
- `get_used_alternative_items(subcontract_order=None, subcontract_order_field='subcontracting_order', work_order=None)` L5041
- `get_bom_stock_qty_by_item(raw_materials)` L5072
- `ceil_qty_if_uom_has_whole_number(qty, stock_uom)` L5088
- `get_alternative_items_for_work_order(work_order, item_codes, exclude_stock_entry=None)` — Items transferred against each work order item, for the items that had an alternative tran L5096
- `split_qty_by_alternative_items(qty, materials)` — Split the qty of an item across the item and its alternatives in the ratio they were trans L5188
- `get_valuation_rate_for_finished_good_entry(work_order)` L5220
- `get_uom_details(item_code, uom, qty)` [W] — Returns dict `{"conversion_factor": [value], "transfer_qty": qty * [value]}` L5242
- `get_expired_batch_items()` [W] L5259
- `get_outward_rows(ste_details)` L5289
- `get_transferred_qty_map(ste_details)` L5300
- `get_expired_batches()` L5311
- `get_warehouse_details(args)` [W] L5330
- `check_stock_entry_warehouse_permission(warehouse: str)` L5356
- `validate_sample_quantity(item_code: str, sample_quantity: int, qty: float, batch_no: str | None=None)` [W] L5366
- `get_supplied_items(subcontract_order, rm_detail_field='sco_rm_detail', subcontract_order_field='subcontracting_order')` L5399
- `get_items_from_subcontract_order(source_name, target_doc=None)` [W] L5438
- `get_available_materials(work_order, stock_entry_doc=None)` L5452
- `get_available_material_bucket(row)` L5492
- `add_transferred_material(item_data, row)` L5504
- `get_available_buckets(available_materials, row, warehouse)` — Use exact attribution when present; otherwise drain the direct item first. L5522
- `deduct_consumed_material(buckets, row)` L5541
- `deduct_consumed_qty(buckets, consumed_qty)` L5564
- `get_serial_no_bucket(buckets, serial_no)` L5572
- `deduct_consumed_batch_qty(buckets, batch_no, consumed_qty, remaining_qty)` L5579
- `get_stock_entry_data(work_order, stock_entry_doc=None)` L5609
- `create_serial_and_batch_bundle(parent_doc, row, child, type_of_transaction=None)` L5696
- `get_batchwise_serial_nos(item_code, row)` L5756
- `get_transferred_qty(material_request)` L5771
- `get_consumed_qty_by_item(order, item_codes)` — Qty of each item the order's subcontracting receipts consumed, net of their returns. L5792

### erpnext.stock.doctype.stock_entry.stock_entry_dashboard
- `get_data()` L5

### erpnext.stock.doctype.stock_entry.stock_entry_utils
- `make_stock_entry(*, item_code: str, qty: float, company: str | None=None, from_warehouse: str | None=None, to_warehouse: str | None=None, rate: float | None=None, serial_no: str | None=None, batch_no: str | None=None, posting_date: str | None=None, posting_time: str | None=None, purpose: str | None=None, do_not_save: bool=False, do_not_submit: bool=False, inspection_required: bool=False)` L18
- `make_stock_entry(**args)` [W] — Helper function to make a Stock Entry L39

### erpnext.stock.doctype.stock_entry_detail.stock_entry_detail
- **class StockEntryDetail**(Document) L8

### erpnext.stock.doctype.stock_entry_type.stock_entry_type
- **class StockEntryType**(Document) L10
  - `validate(self)` L35
  - `on_trash(self)` L41
  - `validate_add_to_transit(self)` L45
  - `validate_standard_type(self)` L53

### erpnext.stock.doctype.stock_ledger_entry.stock_ledger_entry
- **class StockFreezeError**(frappe.ValidationError) L24
- **class BackDatedStockTransaction**(frappe.ValidationError) L28
- **class InventoryDimensionNegativeStockError**(frappe.ValidationError) L32
- **class SerialNoInventoryDimensionError**(frappe.ValidationError) L36
- **class StockLedgerEntry**(Document) L43
  - `autoname(self)` — Hash even when a v11 Property Setter sets a series: a series locks its counter row on ever L84
  - `validate(self)` L89
  - `set_posting_datetime(self)` L105
  - `validate_inventory_dimension_negative_stock(self)` L110
  - `validate_future_dimension_balance_after_voucher(self)` L128
  - `validate_future_inventory_dimension_balance(self, balance, dimensions, precision)` L142
  - `get_available_qty_after_prev_transaction(self, dimensions, include_same_time=False)` L148
  - `get_future_dimension_qty(self, dimensions)` L164
  - `get_dimension_sle_query(self, sle, dimensions)` L176
  - `throw_validation_error(self, diff, dimensions)` L189
  - `validate_serial_no_inventory_dimension(self)` L220
  - `get_last_inward_dimensions(self, serial_nos, dimensions)` L260
  - `on_submit(self)` L303
  - `validate_mandatory(self)` L323
  - `validate_serial_batch_no_bundle(self)` L332
  - `check_stock_frozen_date(self)` L372
  - `scrub_posting_time(self)` L375
  - `validate_batch(self)` L379
  - `validate_and_set_fiscal_year(self)` L393
  - `block_transactions_against_group_warehouse(self)` L403
  - `validate_with_last_transaction_posting_time(self)` L408
  - `on_cancel(self)` L446
- `on_doctype_update()` L452
- `check_stock_frozen_date(posting_date)` L458

### erpnext.stock.doctype.stock_reconciliation.stock_reconciliation
- **class OpeningEntryAccountError**(frappe.ValidationError) L31
- **class EmptyStockReconciliationItemsError**(frappe.ValidationError) L35
- **class StockReconciliation**(StockController) L39
  - `validate(self)` L72
  - `on_update(self)` L100
  - `validate_inventory_dimension(self)` L103
  - `on_submit(self)` L114
  - `validate_future_batch_quantity(self)` — Block a batch this reconciliation lowers from going negative in later entries. L122
  - `on_cancel(self)` L130
  - `make_bundle_for_current_qty(self)` L143
  - `set_current_serial_and_batch_bundle(self, voucher_detail_no=None, save=False)` — Set Serial and Batch Bundle for each item L183
  - `get_bundle_for_specific_serial_batch(self, row)` L357
  - `get_serial_nos_in_stock(self, row, entries)` — Serial nos of the row that hold stock in the warehouse as of the posting datetime. L420
  - `has_change_in_serial_batch(self, row)` L442
  - `set_new_bundle_from_current(self, item)` L466
  - `set_new_serial_and_batch_bundle(self)` L494
  - `update_existing_serial_and_batch_bundle(self, item)` L518
  - `remove_items_with_no_change(self)` — Remove items if qty or rate is not changed L537
  - `calculate_difference_amount(self, item, item_dict)` L620
  - `validate_data(self)` L639
  - `change_row_indexes(self)` L735
  - `validate_item(self, item_code, row)` L740
  - `validate_reserved_stock(self)` — Raises an exception if there is any reserved stock for the items in the Stock Reconciliati L762
  - `update_stock_ledger(self, allow_negative_stock=False)` — find difference between current and expected entries L802
  - `get_balance_before_reconciliation(self, row)` L875
  - `get_stranded_stock_value(self, row, previous_sle=None)` — Stock value the ledger still carries for an item-warehouse that has no quantity on hand. L887
  - `make_adjustment_entry(self, row, sl_entries)` L908
  - `get_sle_for_serialized_items(self, row, sl_entries)` L929
  - `get_sle_for_items(self, row, serial_nos=None, current_bundle=True)` — Insert Stock Ledger Entries L954
  - `make_sle_on_cancel(self, allow_negative_stock=False)` L1021
  - `merge_similar_item_serial_nos(self, sl_entries)` L1040
  - `get_gl_entries(self, warehouse_account=None)` L1068
  - `validate_expense_account(self)` L1074
  - `validate_opening_stock(self)` L1097
  - `get_existing_ledger_entries(self, dimensions)` L1121
  - `set_zero_value_for_customer_provided_items(self)` L1146
  - `set_total_qty_and_amount(self)` L1163
  - `recalculate_difference_amount_from_ledger(self, voucher_detail_no: str | None=None)` — Sync the displayed current qty/rate and difference amount with the (reposted) ledger. L1173
  - `set_row_values_from_ledger(self, row)` L1195
  - `is_adjustment_row(self, row)` L1223
  - `set_adjustment_row_values(self, row, amount_difference)` — Refresh a value-only row: it moves no stock, so both sides carry the ledger's own figures L1242
  - `get_current_qty_from_ledger(self, row)` — Current (pre-reconciliation) qty for a row, recomputed from the ledger after reposting. L1267
  - `get_previous_ledger_entry(self, row)` — Balance, rate and value carried just before this row's own entries, or None if it has none L1287
  - `submit(self)` L1326
  - `cancel(self)` L1341
- `get_items(warehouse, posting_date, posting_time, company, item_code=None, ignore_empty_stock=False)` [W] L1354
- `get_item_and_warehouses(item_code, warehouse)` L1406
- `get_items_for_stock_reco(warehouse, company)` L1423
- `get_item_data(row, qty, valuation_rate, serial_no=None)` L1482
- `get_itemwise_batch(warehouse, posting_date, company, item_code=None, posting_time=None)` L1498
- `get_row_stock_value_difference(voucher_type: str, voucher_no: str, voucher_detail_no: str)` — Net stock value change posted to the GL by a reconciliation row (sum of its SLEs). L1532
- `get_stock_balance_for(item_code: str, warehouse: str, posting_date, posting_time, batch_no: str | None=None, with_valuation_rate: bool=True, inventory_dimensions_dict=None, row=None, company=None)` [W] L1551
- `get_difference_account(purpose, company)` [W] L1672

### erpnext.stock.doctype.stock_reconciliation_item.stock_reconciliation_item
- **class StockReconciliationItem**(Document) L8

### erpnext.stock.doctype.stock_reposting_settings.stock_reposting_settings
- **class StockRepostingSettings**(Document) L10
  - `validate(self)` L31
  - `set_minimum_reposting_time_slot(self)` — Ensure that timeslot for reposting is at least 12 hours. L34
  - `convert_to_item_wh_reposting(self)` [W] — Convert Transaction reposting to Item Warehouse based reposting if Item Based Reposting ha L51
- `get_reposting_entries()` L80
- `get_stock_ledgers(vouchers)` L88
- `create_repost_item_valuation(item_code, warehouse, posting_date)` L96

### erpnext.stock.doctype.stock_reservation_entry.stock_reservation_entry
- **class StockReservationEntry**(Document) L16
  - `validate(self)` L54
  - `before_submit(self)` L64
  - `on_submit(self)` L70
  - `on_update_after_submit(self)` L76
  - `on_cancel(self)` L87
  - `validate_amended_doc(self)` — Raises an exception if document is amended. L93
  - `validate_mandatory(self)` — Raises an exception if mandatory fields are not set. L102
  - `validate_group_warehouse(self)` — Raises an exception if `Warehouse` is a Group Warehouse. L122
  - `validate_uom_is_integer(self)` — Validates `Reserved Qty` with Stock UOM. L129
  - `set_reservation_based_on(self)` — Sets `Reservation Based On` based on `Has Serial No` and `Has Batch No`. L143
  - `validate_reservation_based_on_qty(self)` — Validates `Reserved Qty` when `Reservation Based On` is `Qty`. L151
  - `auto_reserve_serial_and_batch(self, based_on: str | None=None)` — Auto pick Serial and Batch Nos to reserve when `Reservation Based On` is `Serial and Batch L157
  - `validate_reservation_based_on_serial_and_batch(self)` — Validates `Reserved Qty`, `Serial and Batch Nos` when `Reservation Based On` is `Serial an L215
  - `update_reserved_qty_in_voucher(self, reserved_qty_field: str='stock_reserved_qty', update_modified: bool=True)` — Updates total reserved qty in the voucher. L329
  - `update_reserved_qty_in_pick_list(self, reserved_qty_field: str='stock_reserved_qty', update_modified: bool=True)` — Updates total reserved qty in the Pick List. L357
  - `update_reserved_stock_in_bin(self)` — Updates `Reserved Stock` in Bin. L383
  - `update_status(self, status: str | None=None, update_modified: bool=True)` — Updates status based on Voucher Qty, Reserved Qty and Delivered Qty. L390
  - `can_be_updated(self)` — Raises an exception if `Stock Reservation Entry` is not allowed to be updated. L413
  - `validate_with_allowed_qty(self, qty_to_be_reserved: float)` — Validates `Reserved Qty` with `Max Reserved Qty`. L432
- `clear_reserve_stock_if_disabled(doc: Document)` — Uncheck Reserve Stock on a voucher when stock reservation is disabled. L501
- `validate_stock_reservation_settings(voucher: object)` — Raises an exception if `Stock Reservation` is not enabled or `Voucher Type` is not allowed L507
- `get_available_qty_to_reserve(item_code: str, warehouse: str, batch_no: str | None=None, ignore_sre=None)` — Returns `Available Qty to Reserve (Actual Qty - Reserved Qty)` for Item, Warehouse and Bat L525
- `get_available_serial_nos_to_reserve(item_code: str, warehouse: str, has_batch_no: bool=False, ignore_sre=None)` — Returns Available Serial Nos to Reserve (Available Serial Nos - Reserved Serial Nos)` for  L566
- `get_sre_reserved_qty_for_item_and_warehouse(item_code: str, warehouse: str | None=None)` — Returns current `Reserved Qty` for Item and Warehouse combination. L622
- `get_sre_reserved_qty_for_items_and_warehouses(item_code_list: list, warehouse_list: list | None=None)` — Returns a dict like {("item_code", "warehouse"): "reserved_qty", ... }. L645
- `get_sre_reserved_qty_details_for_voucher(voucher_type: str, voucher_no: str)` — Returns a dict like {"voucher_detail_no": "reserved_qty", ... }. L677
- `get_undelivered_picked_qty_details(sales_order: str)` — Returns the undelivered picked qty per Sales Order Item from submitted Pick Lists. L699
- `get_sre_reserved_warehouses_for_voucher(voucher_type: str, voucher_no: str, voucher_detail_no: str | None=None)` — Returns a list of warehouses where the stock is reserved for the provided voucher. L720
- `get_sre_reserved_qty_for_voucher_detail_no(voucher_type: str, voucher_no: str, voucher_detail_no: str, ignore_sre=None)` — Returns `Reserved Qty` against the Voucher. L747
- `get_sre_reserved_serial_nos_details(item_code: str, warehouse: str, serial_nos: list | None=None, ignore_voucher_nos: list | None=None)` — Returns a dict of `Serial No` reserved in Stock Reservation Entry. The dict is like {seria L775
- `get_sre_reserved_serial_nos_for_voucher_detail_nos(voucher_type: str, voucher_detail_nos: list)` — Returns {voucher_detail_no: set of reserved Serial Nos}, including the delivered ones. L806
- `get_sre_reserved_batch_nos_details(item_code: str, warehouse: str, batch_nos: list | None=None, ignore_voucher_nos: list | None=None)` — Returns a dict of `Batch Qty` reserved in Stock Reservation Entry. The dict is like {batch L833
- `get_sre_details_for_voucher(voucher_type: str, voucher_no: str)` — Returns a list of SREs for the provided voucher. L869
- `get_serial_batch_entries_for_voucher(sre_name: str)` — Returns a list of `Serial and Batch Entries` for the provided voucher. L899
- `get_ssb_bundle_for_voucher(sre: dict)` — Returns a new `Serial and Batch Bundle` against the provided SRE. L920
- `round_to_ledger_qty(sb_entries: list[dict])` — Round the reserved total as the stock ledger posts it, on the last entry. L944
- `get_qty_up_to_rounding(qty: float, full_qty: float)` — ``full_qty`` when ``qty`` falls short of it only by rounding. L956
- `get_qty_to_undeliver(delivered_qty: float, qty: float)` — Undeliver ``qty`` and leave the delivered qty as the stock ledger posts it, with no roundi L962
- `has_reserved_stock(voucher_type: str, voucher_no: str, voucher_detail_no: str | None=None)` — Returns True if there is any Stock Reservation Entry for the given voucher. L968
- `create_stock_reservation_entries_for_so_items(sales_order: object, items_details: list[dict] | None=None, from_voucher_type: Literal['Pick List', 'Purchase Receipt']=None, notify=True)` — Creates Stock Reservation Entries for Sales Order Items. L979
- `cancel_stock_reservation_entries(voucher_type: str | None=None, voucher_no: str | None=None, voucher_detail_no: str | None=None, from_voucher_type: Literal['Pick List', 'Purchase Receipt']=None, from_voucher_no: str | None=None, from_voucher_detail_no: str | None=None, sre_list: list | None=None, notify: bool=True)` — Cancel Stock Reservation Entries. L1205
- `get_stock_reservation_entries_for_voucher(voucher_type: str, voucher_no: str, voucher_detail_no: str | None=None, fields: list[str] | None=None, ignore_status: bool=False)` [W] — Returns list of Stock Reservation Entries against a Voucher. L1255
- `get_sre_against_so_for_dn(so_name: str, so_detail_no: str)` — Returns list of Stock Reservation Entries against Delivery Note with Sales Order Reference L1310

### erpnext.stock.doctype.stock_settings.stock_settings
- **class StockSettings**(Document) L23
  - `validate(self)` L79
  - `on_update(self)` L123
  - `clear_boot_cache(self)` — Boot sends `BOOT_FIELDS` in sysdefaults. L126
  - `validate_do_not_use_batchwise_valuation(self)` L133
  - `validate_warehouses(self)` L148
  - `cant_change_valuation_method(self)` L159
  - `validate_clean_description_html(self)` L183
  - `validate_pending_reposts(self)` L192
  - `validate_stock_reservation(self)` — Raises an exception if the user tries to enable/disable `Stock Reservation` with `Negative L196
  - `validate_auto_insert_price_list_rate_if_missing(self)` L239
  - `change_precision_for_for_sales(self)` L256
  - `change_precision_for_purchase(self)` L268
  - `make_property_setter_for_precision(doctypes)` L288
- `clean_all_descriptions()` L300
- `get_enable_stock_uom_editing()` [W] L309
- `get_transaction_barcode_fields()` L317

### erpnext.stock.doctype.uom_category.uom_category
- **class UOMCategory**(Document) L8

### erpnext.stock.doctype.uom_conversion_detail.uom_conversion_detail
- **class UOMConversionDetail**(Document) L8

### erpnext.stock.doctype.variant_field.variant_field
- **class VariantField**(Document) L8

### erpnext.stock.doctype.warehouse.warehouse
- **class Warehouse**(NestedSet) L14
  - `autoname(self)` L46
  - `onload(self)` — load account name for General Ledger Report L55
  - `validate(self)` L64
  - `validate_default_in_transit_warehouse(self)` L74
  - `validate_disable_with_stock(self)` L91
  - `validate_parent_warehouse(self)` L104
  - `validate_company_change(self)` L118
  - `validate_group_conversion(self)` L136
  - `validate_warehouse_account(self)` L160
  - `validate_inventory_account(self)` L179
  - `on_update(self)` L198
  - `update_nsm_model(self)` L201
  - `on_trash(self)` L204
  - `get_bin_with_quantity(self)` L222
  - `warn_about_multiple_warehouse_account(self)` — If Warehouse value is split across multiple accounts, warn. L235
  - `check_if_sle_exists(self)` L256
  - `check_if_child_exists(self)` L259
  - `convert_to_group_or_ledger(self)` L262
  - `convert_to_ledger(self)` L268
  - `convert_to_group(self)` L278
  - `unlink_from_items(self)` L286
- `get_children(doctype, parent=None, company=None, is_root=False)` [W] L291
- `add_node()` [W] L305
- `convert_to_group_or_ledger(docname=None)` [W] L317
- `get_child_warehouses(warehouse)` L329
- `get_warehouses_based_on_account(account, company=None)` L336
- `apply_warehouse_filter(query, sle, filters)` L351

### erpnext.stock.doctype.warehouse_type.warehouse_type
- **class WarehouseType**(Document) L10
  - `on_trash(self)` L22

### erpnext.stock.get_item_details
- `get_item_details(args: dict | str, doc: Document | dict | str | None=None, for_validate: bool | str | None=False, overwrite_warehouse: bool | str=True)` [W] L63
- `remove_standard_fields(details)` L204
- `has_source_doc_permission(doctype: str, docname: str, user: str)` L211
- `get_rate_locked_source_row(args, doc)` — Reads the source row from the DB, not the mutable target row, so an unsaved edit can't ove L215
- `maintain_same_rate_enabled(transaction_args, doc)` L244
- `lock_source_rate(out, source_row)` — Copies the full pricing block so a manual discount or margin on the source row survives. L258
- `set_valuation_rate(out, args)` L268
- `update_bin_details(args, out, doc)` L289
- `needs_company_total_stock(args)` L302
- `update_stock(ctx, out, doc=None, has_locked_rate=False)` L309
- `needs_serial_nos(ctx, out)` L358
- `set_serial_nos_for_outward(ctx, out, kwargs, doc)` L368
- `has_incorrect_serial_nos(ctx, out)` L381
- `get_batch_no_covering_qty(kwargs, doc, qty)` L394
- `filter_batches(batches, doc, item_code, warehouse)` L408
- `get_batch_qty_taken_by_rows(doc, item_code, warehouse)` — (batch_no, stock_qty) the warehouse's rows take by batch_no or, without one, by Serial and L417
- `get_current_packed_items(doc)` — Packed rows at the qty this save gives them; the rows of a removed bundle row are left out L443
- `get_bundle_row_stock_qty(item_row)` — The stock_qty set_qty_as_per_stock_uom gives a bundle row, which packing scales its compon L463
- `get_row_stock_qty(row, item_code)` — A row's stock_qty and conversion_factor can be missing or stale until validate resets them L472
- `get_uom_conversion_factor(item_code, uom)` L485
- `get_filtered_serial_nos(serial_nos, doc, table=None)` L489
- `get_used_serial_nos(doc, table=None)` — Serial nos held by the rows of ``table``, or of the items and packed items. L494
- `process_args(args)` L507
- `process_string_args(args)` L525
- `get_item_code(barcode=None, serial_no=None)` L531
- `validate_item_details(args, item)` L544
- `get_basic_details(args, item, overwrite_warehouse=True)` — :param args: { L567
- `get_item_warehouse(item, args, overwrite_warehouse, defaults=None)` L811
- `get_accessible_warehouse(*warehouses: str | None)` — First of `warehouses` the user's Warehouse User Permissions allow. L846
- `update_barcode_value(out)` L862
- `get_barcode_data(items_list=None, item_code=None)` L870
- `get_item_tax_info(company, tax_category, item_codes, item_rates=None, item_tax_templates=None)` [W] L897
- `get_item_tax_template(args, item=None, out=None)` [W] L948
- `get_applicable_item_taxes(args, taxes)` L1004
- `get_latest_item_taxes(taxes)` L1024
- `get_item_tax_priority(tax)` L1036
- `get_item_tax_valid_from(tax)` L1040
- `is_within_valid_range(args, tax)` L1044
- `get_item_tax_map(company, item_tax_template, as_json=True)` [W] L1055
- `calculate_service_end_date(args, item=None)` [W] L1077
- `get_default_income_account(args, item, item_group, brand)` L1107
- `get_default_expense_account(args, item, item_group, brand)` L1116
- `get_provisional_account(args, item, item_group, brand)` L1125
- `get_default_discount_account(args, item, item_group, brand)` L1134
- `get_default_deferred_account(args, item, fieldname=None)` L1143
- `get_default_cost_center(args, item=None, item_group=None, brand=None, company=None)` L1156
- `get_default_supplier(args, item, item_group, brand)` L1205
- `get_price_list_rate(args, item_doc, out=None)` L1209
- `get_item_prices_to_auto_update(args)` L1269
- `insert_item_price(args)` — Insert Item Price if Price List and Price List Rate are specified and currency is the same L1293
- `get_item_price(args, item_code, ignore_party=False, force_batch_no=False)` — Get name, price_list_rate from Item Price based on conditions L1402
- `get_batch_based_item_price(params, item_code)` [W] L1456
- `get_price_list_rate_for(args, item_code)` — :param customer: link to Customer DocType L1481
- `get_party_price_in_stock_uom(args, item_price_args, item_code)` — A party's own price in the stock UOM comes before a general price in the row UOM. L1533
- `get_stock_qty_precision(args)` L1547
- `is_party_price(item_prices)` L1562
- `get_prices_fitting_packing_unit(item_prices, desired_qty)` L1567
- `check_packing_list(price_list_rate_name, desired_qty, item_code)` — Check if the desired qty is within the increment of the packing list. L1577
- `validate_conversion_rate(args, meta)` L1597
- `get_party_item_code(args, item_doc, out)` L1649
- `get_pos_profile_item_details(company, args, pos_profile=None, update_data=False)` L1671
- `get_pos_profile(company, pos_profile=None, user=None)` [W] L1691
- `get_conversion_factor(item_code, uom, throw_if_missing: bool=False)` [W] L1735
- `get_projected_qty(item_code: str, warehouse: str)` [W] L1771
- `get_bin_details(item_code: str, warehouse: str | None, company: str | None=None, include_child_warehouses: bool=False)` [W] L1785
- `get_company_total_stock(item_code, company)` L1826
- `get_batch_qty(batch_no: str, warehouse: str, item_code: str)` [W] L1840
- `apply_price_list(args, as_doc=False, doc=None)` [W] L1849
- `apply_price_list_on_item(args, doc=None)` L1912
- `get_price_list_currency_and_exchange_rate(args)` L1932
- `get_default_bom(item_code=None)` [W] L1970
- `get_valuation_rate(item_code, company, warehouse=None)` [W] — Whitelisted entry point: authorise the item, then return its cost price. L1988
- `get_default_warehouse(item_code: str, company: str)` L2001
- `get_serial_no(args, serial_nos=None, sales_order=None)` [W] L2038
- `update_party_blanket_order(args, out)` L2043
- `get_blanket_order_details(args)` [W] L2049

### erpnext.stock.reorder_item
- `reorder_item()` — Reorder item if stock reaches reorder level L29
- `get_items_for_reorder()` L123
- `get_reorder_levels_for_variants(itemwise_reorder)` L160
- `get_item_warehouse_projected_qty(items_to_consider)` L189
- `create_material_request(material_requests)` — Create indent on reaching reorder level L223
- `send_email_notification(company_wise_mr)` — Notify user about auto creation of indent L316
- `get_email_list(company)` L330
- `get_comapny_wise_users(company)` L358
- `get_company_restricted_users(company)` L368
- `notify_errors(exceptions_list)` L387

### erpnext.stock.report.available_batch_report.available_batch_report
- `execute(filters=None)` L12
- `get_columns(filters)` L19
- `get_data(filters)` L70
- `parse_batchwise_data(batchwise_data)` L80
- `get_batchwise_data_from_stock_ledger(filters)` L92
- `get_batchwise_data_from_serial_batch_bundle(batchwise_data, filters)` L122
- `get_query_based_on_filters(query, batch, table, filters)` L156

### erpnext.stock.report.available_serial_no.available_serial_no
- `execute(filters=None)` L21
- `process_stock_ledger_entries(sl_entries, item_details, opening_row, precision, filters=None, opening_entries=None)` L46
- `get_serial_nos_in_stock(filters, sl_entries)` L69
- `get_bundle_serial_qty(sle, conditions)` L97
- `get_legacy_serial_entries(sle, conditions)` L109
- `update_stock_ledger_entry(sle, item_details, precision)` L121
- `update_available_serial_nos(balance_serial_nos, bundle_serial_nos, sle)` L133
- `get_columns(filters)` L151
- `get_items(filters)` L282

### erpnext.stock.report.batch_item_expiry_status.batch_item_expiry_status
- `execute(filters=None)` L17
- `validate_filters(filters)` L27
- `get_columns()` L38
- `get_data(filters)` L50
- `get_batch_details(filters)` L69
- `set_permitted_batch_qty(batches)` L101
- `get_batch_qty_in_warehouses(batch_nos, warehouses)` L113

### erpnext.stock.report.batch_wise_balance_history.batch_wise_balance_history
- `execute(filters=None)` L20
- `get_columns(filters)` — return columns based on filters L74
- `get_stock_ledger_entries(filters)` L95
- `get_stock_ledger_entries_for_batch_no(filters)` L103
- `get_stock_ledger_entries_for_batch_bundle(filters)` L152
- `get_item_warehouse_batch_map(filters, float_precision)` L203
- `set_pooled_batch_values(filters, iwb_map)` L237
- `get_last_valuation_rates(items, warehouses, cutoff)` L254
- `is_pooled(item, moving_average_is_pooled)` L283
- `get_item_details(filters)` L290

### erpnext.stock.report.bom_search.bom_search
- `execute(filters=None)` L9
- `get_items(doctype)` L48

### erpnext.stock.report.cogs_by_item_group.cogs_by_item_group
- `execute(filters: Filters)` L34
- `update_filters_with_account(filters: Filters)` L42
- `validate_filters(filters: Filters)` L47
- `get_columns()` L51
- `get_data(filters: Filters)` L58
- `get_filtered_entries(filters: Filters)` L78
- `get_stock_value_difference_list(filtered_entries: FilteredEntries, account: str)` L90
- `is_booked_to_account(row: frappe._dict, booked_rows: set[str], booked_reconciliations: set[str])` L104
- `get_rows_booked_to_account(svd_list: SVDList, account: str)` L114
- `get_reconciliations_booked_to_account(svd_list: SVDList, account: str)` L133
- `get_leveled_dict()` L147
- `assign_self_values(leveled_dict: OrderedDict, svd_list: SVDList)` L172
- `assign_agg_values(leveled_dict: OrderedDict)` L179
- `get_row(name: str, value: float, is_bold: int, indent: int)` L204
- `assign_item_groups_to_svd_list(svd_list: SVDList)` L211
- `get_item_groups_map(svd_list: SVDList)` L217
- `get_item_groups_dict()` L226
- `update_leveled_dict(leveled_dict: OrderedDict)` L231

### erpnext.stock.report.delayed_item_report.delayed_item_report
- `execute(filters=None, consolidated=False)` L12
- **class DelayedItemReport**() L20
  - `run(self)` L24
  - `get_data(self, consolidated=False)` L27
  - `filter_transactions_data(self, consolidated=False)` L82
  - `get_columns(self)` L113

### erpnext.stock.report.delayed_order_report.delayed_order_report
- `execute(filters=None)` L11
- **class DelayedOrderReport**(DelayedItemReport) L21
  - `run(self)` L22
  - `get_data(self, consolidated=False)` L25
  - `get_columns(self)` L37

### erpnext.stock.report.delivery_note_trends.delivery_note_trends
- `execute(filters=None)` L10
- `get_chart_data(data, conditions, filters)` L22

### erpnext.stock.report.fifo_queue_vs_qty_after_transaction_comparison.fifo_queue_vs_qty_after_transaction_comparison
- `execute(filters=None)` L37
- `get_data(filters)` L44
- `get_stock_ledger_entries(filters)` L51
- `find_first_bad_queue(sles)` L84
- `set_queue_totals(sle)` L116
- `get_columns()` L127

### erpnext.stock.report.incorrect_balance_qty_after_transaction.incorrect_balance_qty_after_transaction
- `execute(filters=None)` L9
- `get_data(filters)` L16
- `validate_data(itewise_balance_qty)` L28
- `get_reconciled_qty(itewise_balance_qty)` L41
- `get_incorrect_data(data, precision, reconciled_qty)` L61
- `get_stock_ledger_entries(report_filters)` L77
- `get_columns()` L107

### erpnext.stock.report.incorrect_serial_and_batch_bundle.incorrect_serial_and_batch_bundle
- `execute(filters: dict | None=None)` — Return columns and data for the report. L10
- `get_columns()` — Return columns for the report. L26
- `get_unlinked_serial_batch_bundles(filters)` L67
- `get_linked_cancelled_sabb(filters)` L110
- `fix_sabb_entries(selected_rows: str | list)` [W] L143
- `is_pending_pos_invoice_bundle(doc)` L165
- `set_bundle_docstatus(doc, docstatus)` L172

### erpnext.stock.report.incorrect_serial_no_valuation.incorrect_serial_no_valuation
- `execute(filters=None)` L14
- `get_data(filters)` L22
- `get_bundles(data)` L31
- `prepare_serial_nos(data, bundles)` L46
- `get_incorrect_serial_nos(serial_nos_data, from_date)` L71
- `check_incorrect_serial_data(data, total_dict, from_date)` L96
- `get_stock_ledger_entries(report_filters)` L111
- `get_items_moved_in_period(report_filters, filters, or_filters)` L147
- `get_columns()` L158

### erpnext.stock.report.incorrect_stock_value_report.incorrect_stock_value_report
- `execute(filters=None)` L16
- `get_unsync_date(filters)` L31
- `get_data(report_filters)` L51
- `get_account_warehouses(company, account)` L77
- `get_entries_from(from_date, company, warehouses=None)` L98
- `get_stock_values_before(from_date, company, entries)` L122
- `get_columns(filters)` L143

### erpnext.stock.report.item_price_stock.item_price_stock
- `execute(filters=None)` L9
- `get_columns()` L18
- `get_data(filters, columns)` L101
- `get_item_price_qty_data(filters)` L107
- `get_price_map(price_list_names, buying=0, selling=0)` L180

### erpnext.stock.report.item_prices.item_prices
- `execute(filters=None)` L11
- `get_columns(filters)` — return columns based on filters L46
- `get_item_details(filters)` — returns all items details L66
- `get_price_list()` — Get selling & buying price list of every item L89
- `get_price_label(price)` L142
- `get_last_purchase_rate()` L153
- `get_item_bom_rate()` — Get BOM rate of an item from BOM L214
- `get_valuation_rate()` — Get an average valuation rate of an item from all warehouses L232

### erpnext.stock.report.item_shortage_report.item_shortage_report
- `execute(filters=None)` L9
- `get_data(filters)` L21
- `get_chart_data(data)` L61
- `get_columns()` L78

### erpnext.stock.report.item_variant_details.item_variant_details
- `execute(filters=None)` L15
- `get_data(item)` L21
- `get_columns(item)` L78
- `get_open_sales_orders_count(variants_list)` L130
- `get_stock_details_map(variant_list)` L154
- `get_buying_price_map(variant_list)` L182
- `get_selling_price_map(variant_list)` L186
- `get_price_map(variant_list, price_type)` L190
- `get_report_currency()` L214
- `get_attribute_values_map(variant_list)` L219

### erpnext.stock.report.itemwise_recommended_reorder_level.itemwise_recommended_reorder_level
- `execute(filters=None)` L12
- `get_columns()` L53
- `get_item_info(filters)` L70
- `get_consumed_items(filters)` L97
- `get_delivered_items(filters)` L142
- `get_filtered_query(filters, table, query)` L155

### erpnext.stock.report.negative_batch_report.negative_batch_report
- `execute(filters: dict | None=None)` — Return columns and data for the report. L11
- `get_columns()` L24
- `get_data(filters)` L87
- `get_warehouses(filters, company)` L141
- `get_batches(filters)` L149
- `get_companies(filters)` L157

### erpnext.stock.report.product_bundle_balance.product_bundle_balance
- `execute(filters=None)` L18
- `get_columns()` L92
- `get_items(filters)` L138
- `get_stock_balance(filters, items)` L213
- `get_stock_ledger_entries(filters, items)` L221
- `get_item_wise_max_posting_datetime(filters, items)` — Get the maximum Stock Ledger Entry name for the given filters and items. L265

### erpnext.stock.report.purchase_receipt_trends.purchase_receipt_trends
- `execute(filters=None)` L10
- `get_chart_data(data, conditions, filters)` L22

### erpnext.stock.report.reserved_stock.reserved_stock
- `execute(filters=None)` L13
- `validate_filters(filters)` L24
- `get_data(filters)` L37
- `set_available_qty(data)` L91
- `get_columns()` L113

### erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary
- `execute(filters=None)` L11
- `get_data(filters)` L19
- `get_filter_conditions(filters)` L44
- `get_columns(filters, data)` L85
- `get_voucher_type(doctype, txt, searchfield, start, page_len, filters)` [W] L186
- `get_serial_nos(doctype, txt, searchfield, start, page_len, filters)` [W] L202
- `get_batch_nos(doctype, txt, searchfield, start, page_len, filters)` [W] L241
- `has_filter_permissions(filters)` L281

### erpnext.stock.report.serial_no_ledger.serial_no_ledger
- `execute(filters=None)` L17
- `get_columns(filters)` L23
- `get_data(filters)` L97
- `get_serial_nos(filters, serial_bundle_ids)` L172

### erpnext.stock.report.stock_ageing.stock_ageing
- `execute(filters: Filters=None)` L39
- `get_age_ranges(age_range: str | None)` L52
- `get_float_precision()` L57
- `format_report_data(filters: Filters, item_details: dict, to_date: str)` — Returns ordered, formatted data with ranges. L61
- `normalize_fifo_queue(fifo_queue: list)` — Convert batch valuation slots to the standard [qty, posting_date, value] shape. L81
- `get_report_fifo_queue(fifo_queue: list, has_batch_no: bool)` L86
- `get_batch_report_slot(slot: list)` L96
- `get_report_row(filters: Filters, item_dict: dict, fifo_queue: list, to_date: str, precision: int)` L103
- `get_average_age(fifo_queue: list, to_date: str)` L125
- `get_slot_qty(slot: list)` L135
- `get_range_age(filters: Filters, fifo_queue: list, to_date: str, item_dict: dict, precision: int | None=None)` L142
- `get_age_bucket_index(age_ranges: list, slot: list, to_date: str)` L157
- `add_to_range_bucket(range_values: list, bucket_index: int, qty: float, stock_value: float, precision: int)` L167
- `get_columns(filters: Filters)` L177
- `get_chart_data(data: list, filters: Filters)` L235
- `setup_ageing_columns(filters: Filters, range_columns: list)` L259
- `add_column(range_columns: list, label: str, fieldname: str, fieldtype: str='Float', width: int=140)` L274
- `is_batch_slot(slot: list)` L278
- `is_qty_slot(slot: list)` L282
- **class FIFOSlots**() L286
  - `generate(self)` — Returns dict of the following structure: L301
  - `uppercase_serial_nos(self, serial_nos)` — Convert serial nos to uppercase for uniformity. L495
  - `prepare_stock_reco_voucher_wise_count(self)` L1243

### erpnext.stock.report.stock_analytics.stock_analytics
- `execute(filters=None)` L23
- `get_period_columns(filters)` L36
- `get_columns(period_columns)` L50
- `get_period_date_ranges(filters)` L76
- `round_down_to_nearest_frequency(date: str, frequency: str)` — Rounds down the date to nearest frequency unit. L102
- `get_period(posting_date, filters)` L126
- `get_period_of_date(posting_date, ranges, periods, filters)` L143
- `get_periodic_data(entry, filters)` — Structured as: L152
- `fill_intermediate_periods(periodic_data, item_code: str, current_period: str, all_periods: list[str])` — There might be intermediate periods where no stock ledger entry exists, copy previous prev L223
- `get_data(filters)` L253
- `get_chart_data(period_columns)` L285
- `get_items(filters)` — Get items based on item code, item group or brand. L293
- `get_stock_ledger_entries(filters, items)` L308
- `apply_conditions(query, filters)` L340
- `get_item_details(items, sle)` L376

### erpnext.stock.report.stock_and_account_value_comparison.stock_and_account_value_comparison
- `execute(filters=None)` L15
- `get_data(report_filters)` L27
- `get_gl_ledgers_with_no_stock_ledger_entries(voucher_wise_gl_data)` L58
- `get_stock_ledger_data(report_filters, filters)` L79
- `get_gl_data(report_filters, filters)` L101
- `get_columns(filters)` L133
- `create_reposting_entries(rows: str | list, company: str)` [W] L179
- `repost_based_on_transaction(rows, company=None, entries=None)` L227

### erpnext.stock.report.stock_balance.stock_balance
- **class StockBalanceFilter**(TypedDict) L28
- `execute(filters: StockBalanceFilter | None=None)` L44
- **class StockBalanceReport**() L49
  - `set_company_currency(self)` L62
  - `run(self)` L68
  - `prepare_opening_data_from_closing_balance(self)` L83
  - `prepare_new_data(self)` L101
  - `get_item_warehouse_map(self)` L151
  - `set_pool_rate_on_dimension_rows(self)` L190
  - `get_pool_balances(self, rows)` — Whole item and warehouse balances, read before the rows are revalued. L209
  - `add_stranded_pool_values(self, pools, rates)` — Keep pool value its qty does not carry, like a residue at zero qty, on the row without dim L223
  - `has_dimension_filter(self)` L236
  - `shows_whole_pools(self)` L240
  - `get_pool_valuation_details(self, item_codes: set)` L243
  - `is_valued_in_pool(self, row, items: dict)` L254
  - `get_latest_valuation_rates(self, rows)` L269
  - `prepare_stock_reco_voucher_wise_count(self)` L299
  - `get_sre_reserved_qty_details(self)` L361
  - `prepare_item_warehouse_map(self, item_warehouse_map, entry, group_by_key)` L373
  - `get_item_warehouse_balance(self, entry, qty_dict)` — Balance of the whole item and warehouse, which a dimension-wise row holds only part of. L426
  - `add_to_item_warehouse_opening(self, entry)` — Closing rows carry the dimensions of their last entry, so add each to its item and warehou L434
  - `initialize_data(self, item_warehouse_map, group_by_key, entry)` L444
  - `get_group_by_key(self, row)` L469
  - `get_closing_balance(self)` L481
  - `prepare_stock_ledger_entries(self)` L509
  - `apply_inventory_dimensions_filters(self, query, sle)` L556
  - `apply_warehouse_filters(self, query, sle)` L566
  - `apply_items_filters(self, query, item_table)` L583
  - `apply_date_filters(self, query, sle)` L596
  - `get_columns(self)` L605
  - `add_additional_uom_columns(self)` L738
  - `get_itemwise_conversion_factor(self)` L745
  - `get_variant_values_for(self)` — Returns variant values for items. L769
  - `get_opening_vouchers(self)` L792
  - `get_inventory_dimension_fields()` L824
  - `get_opening_fifo_queue(report_data)` L828
- `get_stock_ageing_data(fifo_queue: list, to_date: str)` L836
- `filter_items_with_no_transactions(iwb_map, float_precision: float, inventory_dimensions: list | None=None)` L851
- `get_variants_attributes()` — Return all item variant attributes. L890

### erpnext.stock.report.stock_ledger.stock_ledger
- `execute(filters=None)` L26
- `set_opening_row_for_inv_dimension(inv_dimension_wise_dict, inv_dimension_key, inv_dimension_opening)` L152
- `set_balance_value_for_inv_dimesion(inv_dimension_key, inv_dimension_wise_dict, sle)` L161
- `get_segregated_bundle_entries(sle, bundle_details, batch_balance_dict, filters)` L180
- `get_serial_batch_bundle_details(sl_entries, filters=None)` L227
- `get_opening_conversion_factor(filters, item_details)` L253
- `get_columns(filters)` L261
- `set_reconciliation_in_out_qty(sle, prev_sle)` L433
- `get_qty_before_entry(entry)` L443
- `get_stock_ledger_entries(filters, items)` L465
- `get_serial_and_batch_bundles(filters)` L527
- `get_inventory_dimension_fields()` L547
- `get_items(filters)` L551
- `get_item_details(items, sl_entries, include_uom)` L578
- `get_sle_conditions(filters)` L610
- `get_opening_balance_from_batch(filters, columns, sl_entries)` L630
- `get_opening_balance(filters, columns, sl_entries, inv_dimension_wise_value=None)` L716
- `apply_permitted_warehouses(filters)` L807
- `get_matching_warehouses(warehouses)` L824
- `get_warehouse_condition(warehouses)` L851
- `get_item_group_condition(item_group, item_table=None)` L881
- `get_opening_balance_for_inv_dimension(filters, inv_dimension_wise_value, items=None)` L900
- `get_inv_dimension_opening_row(inv_dimension_opening)` L943
- `get_inv_dimension_wise_value(filters)` L959

### erpnext.stock.report.stock_ledger_entries_of_cancelled_vouchers.stock_ledger_entries_of_cancelled_vouchers
- `execute(filters: dict | None=None)` L11
- `validate_company_permission(company)` L23
- `get_allowed_values()` — Values allowed by the user's User Permissions on the links of Stock Ledger Entry. L32
- `get_columns()` L61
- `get_data(filters)` L125
- `get_voucher_types(filters)` L134
- `get_uncancelled_entries(voucher_type, filters)` L145
- `apply_filters(query, sle, filters)` L180
- `fix_uncancelled_entries(selected_rows: str | list)` [W] L205
- `validate_voucher_permission(voucher_type, voucher_no)` L230
- `fix_voucher(voucher_type, voucher_no)` L260
- `get_bundles_to_cancel(voucher_type, voucher_no)` L276
- `cancel_serial_and_batch_bundles(voucher_type, voucher_no)` L286
- `repost_future_entries(entries)` L308

### erpnext.stock.report.stock_ledger_invariant_check.stock_ledger_invariant_check
- `execute(filters=None)` L35
- `get_data(filters)` L41
- `get_stock_ledger_entries(filters)` L46
- `add_invariant_check_fields(sles, filters, opening_sle=None)` L55
- `maintains_fifo_queue(sle, valuation_method)` L111
- `add_fifo_fields(sle, prev_sle, currency_precision=None)` L120
- `is_sle_has_correct_data(sle, float_precision, currency_precision)` L145
- `get_columns()` L156
- `create_reposting_entries(rows: str | list, item_code: str | None=None, warehouse: str | None=None)` [W] L321

### erpnext.stock.report.stock_ledger_variance.stock_ledger_variance
- `execute(filters=None)` L14
- `get_columns()` L24
- `get_data(filters=None)` L199
- `get_item_warehouse_combinations(filters: dict | None=None)` L238
- `has_difference(row, float_precision, currency_precision, difference_in, valuation_method)` L269

### erpnext.stock.report.stock_projected_qty.stock_projected_qty
- `execute(filters=None)` L18
- `get_columns()` L93
- `get_bin_list(filters)` L233
- `get_item_map(item_code, include_uom)` — Optimization: get only the item doc and re_order_levels table L289

### erpnext.stock.report.stock_qty_vs_batch_qty.stock_qty_vs_batch_qty
- `execute(filters=None)` L12
- `get_columns()` L22
- `get_data(filters=None)` L41
- `update_batch_qty(selected_batches=None)` [W] L103

### erpnext.stock.report.stock_qty_vs_serial_no_count.stock_qty_vs_serial_no_count
- `execute(filters=None)` L15
- `validate_warehouse(filters)` L22
- `get_columns()` L29
- `get_warehouses(warehouse)` L47
- `get_data(warehouse, show_disabled_items)` L56
- `sync_serial_no_status(warehouse: str, item_code: str | None=None)` [W] L112
- `sync_serial_no_status_for_warehouse(warehouse, item_code=None)` L136
- `restore_serial_nos_in_stock(item_code, warehouses)` L147
- `get_serial_nos_received_in(item_code, warehouses)` L164
- `sync_serial_no_status_for_item(item_code, warehouses)` — Correct Serial No records this report counts in the warehouse but whose last L188
- `set_serial_no_state_from_ledger(serial_no, row)` L214
- `get_last_ledger_moves(item_code, serial_nos)` L236
- `get_last_bundle_moves(item_code, serial_nos)` L244
- `get_last_bundle_moves_chunk(item_code, serial_nos)` — A bundle can be created much before its Stock Ledger Entry, so same-posting-datetime L253
- `set_legacy_last_moves(item_code, serial_nos, last_moves)` — Movements posted before Serial and Batch Bundle exist only as newline-separated L299

### erpnext.stock.report.supplier_wise_sales_analytics.supplier_wise_sales_analytics
- `execute(filters=None)` L11
- `get_columns(filters)` — return columns based on filters L53
- `get_consumed_details(filters)` L73
- `get_suppliers_details(filters)` L105
- `get_material_transfer_vouchers()` L172

### erpnext.stock.report.total_stock_summary.total_stock_summary
- `execute(filters=None)` L12
- `get_columns(filters)` L21
- `get_total_stock(filters)` L36

### erpnext.stock.report.warehouse_wise_item_balance_age_and_value.warehouse_wise_item_balance_age_and_value
- `execute(filters=None)` L31
- `apply_permitted_warehouses(filters)` L101
- `get_itemwise_brand(items)` L121
- `get_columns(filters)` — return columns L125
- `validate_filters(filters)` L139
- `get_warehouse_list(filters)` L149
- `add_warehouse_column(columns, warehouse_list)` L178
- `get_item_warehouse_map(filters, sle)` L186
- `get_group_by_key(row)` L238

### erpnext.stock.report.warehouse_wise_stock_balance.warehouse_wise_stock_balance
- **class StockBalanceFilter**(TypedDict) L13
- `execute(filters=None)` L22
- `get_warehouse_wise_balance(filters: StockBalanceFilter)` L30
- `get_warehouses(report_filters: StockBalanceFilter)` L47
- `get_data(filters: StockBalanceFilter)` L60
- `remove_empty_disabled_warehouses(warehouses)` L76
- `update_indent(warehouses)` L85
- `set_balance_in_parent(warehouses)` L93
- `get_columns(filters: StockBalanceFilter)` L102

### erpnext.stock.serial_batch_bundle
- `set_bundle_header_values(bundles, values)` — Update bundles without saving them, and copy the values their entries also store. L54
- `set_entry_header_values(bundles, values)` — Copy the bundle values in `values` that the entries of `bundles` also store. L66
- `get_serial_no_status(sle)` L80
- `get_status_for_serial_nos(sle)` L94
- `get_serial_no_status_term(sn_table, sle, warehouse, status)` L112
- **class SerialBatchBundle**() L122
  - `process_serial_and_batch_bundle(self)` L134
  - `set_item_details(self)` L140
  - `process_serial_no(self)` L153
  - `is_material_transfer(self)` L163
  - `get_transit_package(self)` L177
  - `make_serial_batch_no_bundle_for_material_transfer(self, bundle)` L195
  - `make_serial_batch_no_bundle(self)` L213
  - `get_entries_held_by_voucher(self)` L258
  - `get_draft_outward_entries(self, bundles)` L284
  - `get_bundles_on_voucher_rows(self, doctype)` L300
  - `validate_actual_qty(self, sn_doc)` L313
  - `validate_item(self)` L352
  - `set_serial_and_batch_bundle(self, sn_doc)` L392
  - `child_doctype(self)` L449
  - `is_rejected_entry(self)` L473
  - `process_batch_no(self)` L476
  - `validate_item_and_warehouse(self)` L496
  - `delink_serial_and_batch_bundle(self)` L518
  - `post_process(self)` L543
  - `cancel_serial_and_batch_bundle(self)` L580
  - `is_pos_or_asset_repair_transaction(self)` L588
  - `submit_serial_and_batch_bundle(self)` L610
  - `set_warehouse_and_status_in_serial_nos(self)` L620
  - `get_status_for_serial_nos(self, sle)` L639
  - `update_serial_no_status_warehouse(self, sle, serial_nos)` L642
  - `update_item_in_serial_nos(self, sle, serial_nos)` — Move serial nos to the item of the inward entry. L680
  - `update_serial_no_status_for_stock_reco(self, serial_nos)` L706
  - `set_batch_no_in_serial_nos(self)` L739
- `get_serial_nos(serial_and_batch_bundle, serial_nos=None)` L759
- `get_batches_from_bundle(serial_and_batch_bundle, batches=None)` L775
- `get_serial_nos_from_bundle(serial_and_batch_bundle, serial_nos=None)` L795
- `get_serial_or_batch_nos(bundle)` L799
- **class SerialNoValuation**(DeprecatedSerialNoValuation) L831
  - `calculate_stock_value_change(self)` L839
  - `get_serial_no_wise_incoming_rate(self, serial_nos)` L863
  - `get_inward_serial_no_entries(self, serial_nos)` L876
  - `get_serial_nos(self)` L906
  - `calculate_valuation_rate(self)` L912
  - `is_rejected_entry(self)` L937
  - `get_incoming_rate(self)` L940
  - `get_incoming_rate_of_serial_no(self, serial_no)` L946
- `get_posted_before_sle_condition(sle, entry)` — Entries posted before the SLE; on the same posting datetime, those whose bundle's SLE was  L950
- `is_rejected(voucher_type, voucher_detail_no, warehouse)` L974
- **class BatchNoValuation**(DeprecatedBatchNoValuation) L983
  - `calculate_avg_rate(self)` L995
  - `get_batch_no_ledgers(self)` L1015
  - `get_batch_entry_conditions(self, child, batches: list)` — Entries of the batches in this warehouse posted before this ledger entry. L1035
  - `get_last_batch_rates(self, batches: list)` — Rate of each batch's latest entry in ledger order, to value a batch that has no stock left L1058
  - `prepare_batches(self)` L1081
  - `get_batch_nos(self)` L1111
  - `set_stock_value_difference(self)` L1117
  - `calculate_valuation_rate(self)` L1138
  - `get_incoming_rate(self)` L1148
  - `get_actual_qty(self)` L1157
- `get_batch_nos(serial_and_batch_bundle)` L1165
- `get_empty_batches_based_work_order(work_order, item_code)` L1182
- `get_batches_from_work_order(work_order, item_code)` L1205
- `get_batches_from_stock_entries(work_order, item_code)` L1216
- `set_batch_details_from_package(ids, batches)` L1234
- **class SerialBatchCreation**() L1245
  - `set(self, args)` L1251
  - `get(self, key)` L1257
  - `set_item_details(self)` L1260
  - `set_other_details(self)` L1278
  - `duplicate_package(self)` L1292
  - `remove_returned_serial_nos(self, package)` L1317
  - `make_serial_and_batch_bundle(self, serial_nos=None, batch_nos=None)` L1326
  - `add_serial_nos_for_batch_item(self)` L1384
  - `update_serial_and_batch_entries(self)` L1394
  - `validate_qty(self, doc)` L1406
  - `set_auto_serial_batch_entries_for_outward(self)` L1417
  - `get_sales_order_item(self)` — Sales Order row the delivered row is against, so its reserved serial nos are picked. L1463
  - `set_auto_serial_batch_entries_for_inward(self)` L1468
  - `make_serial_no_if_not_exists(self)` L1484
  - `make_serial_nos(self, serial_nos)` L1493
  - `set_serial_batch_entries(self, doc)` L1537
  - `create_batch(self)` L1576
  - `get_posting_date_for_new_batch(self)` L1608
  - `get_auto_created_serial_nos(self)` L1615
- `get_serial_or_batch_items(items)` L1685
- `get_serial_nos_batch(serial_nos)` L1700
- `update_batch_qty(voucher_type, voucher_no, docstatus, via_landed_cost_voucher=False)` L1711
- `get_batch_current_qty(batch)` L1727
- `throw_negative_batch_validation(batch_no, qty)` L1735
- `get_batchwise_qty(voucher_type, voucher_no)` L1745

### erpnext.stock.services.return_charges
- **class ReturnChargesService**() L8
  - `set_returned_valuation_charges(self)` — Set each Actual valuation charge to the share the returned stock carried on the original. L15
  - `is_traced_to_original(self)` — Only rows linked to the original row tell which charge the returned stock carried. L34
  - `get_returned_qty_by_original_row(self)` — Accepted and rejected stock qty returned, by original row. L38
  - `get_returned_share(self, original)` — Part of a valuation charge of the original that the returned stock carried. L53
- `get_charge_proportions(doc)` — Part of a valuation charge each stock row takes, as update_valuation_rate spreads it. L71
- `get_actual_valuation_charges(doc)` L93

### erpnext.stock.stock_balance
- `repost(only_actual=False, allow_negative_stock=False, allow_zero_rate=False, only_bin=False)` — Repost everything! L13
- `repost_stock(item_code, warehouse, allow_zero_rate=False, only_actual=False, only_bin=False, allow_negative_stock=False)` L44
- `repost_actual_qty(item_code, warehouse, allow_zero_rate=False, allow_negative_stock=False)` L68
- `get_balance_qty_from_sle(item_code, warehouse)` L81
- `get_reserved_qty(item_code, warehouse)` L93
- `get_indented_qty(item_code, warehouse)` L154
- `get_ordered_qty(item_code, warehouse)` — Return total pending ordered quantity for an item in a warehouse. L183
- `get_whole_number_qty_precision(item_code)` L194
- `get_purchase_order_qty(item_code, warehouse, precision=None)` L200
- `get_subcontracting_order_qty(item_code, warehouse, precision=None)` L229
- `get_planned_qty(item_code, warehouse)` L257
- `update_bin_qty(item_code, warehouse, qty_dict=None)` L275
- `set_stock_balance_as_per_serial_no(item_code=None, posting_date=None, posting_time=None, fiscal_year=None)` L288

### erpnext.stock.stock_ledger
- **class NegativeStockError**(frappe.ValidationError) L89
- **class RepostQueue**() L93
  - `extend(self, sles)` L104
  - `popleft(self)` L109
  - `first(self)` L112
  - `peek(self, n)` L115
- **class SerialNoExistsInFutureTransaction**(frappe.ValidationError) L122
- `make_sl_entries(sl_entries, allow_negative_stock=False, via_landed_cost_voucher=False, defer_dimension_checks=False)` — Create SL entries from SL entry dicts L126
- `validate_future_dimension_balances(sle_docs, defer=False)` L198
- `run_pending_dimension_checks(voucher_type, voucher_no)` L208
- `get_pending_dimension_checks()` L213
- `repost_current_voucher(args, allow_negative_stock=False, via_landed_cost_voucher=False)` L220
- `get_args_for_future_sle(row)` L250
- `validate_cancellation(kargs)` L261
- `set_as_cancel(voucher_type, voucher_no)` L289
- `make_entry(args, allow_negative_stock=False, via_landed_cost_voucher=False, defer_future_dimension_check=False)` L298
- `repost_future_sle(items_to_be_repost=None, voucher_type=None, voucher_no=None, allow_negative_stock=None, via_landed_cost_voucher=False, doc=None, allow_zero_rate=False)` L316
- `is_merged_repost(doc, items_to_be_repost)` — An Item and Warehouse repost carrying other queued reposts walks all of them in one pass. L384
- `get_pending_item_wh(reposting_data, items_to_be_repost)` L389
- `skip_reposts_covered_by_dependant_repost(doc, reposted_dependant_item_wh, item_wh_reposted_till=None)` — Skip queued reposts that a Manufacture/Repack dependant repost has already covered. L396
- `get_reposted_till_condition(riv, reposted_till)` L438
- `release_reposting_memory()` — Drop process local caches that keep growing over a long running repost. L444
- `update_args_in_repost_item_valuation(doc, index, items_to_be_repost, repost_affected_transaction, item_wh_wise_last_posted_sle=None, pending_item_wh=None, item_wh_reposted_till=None)` L468
- `get_spare_reposting_file_name(doc)` L517
- `write_reposting_data_file(doc, data)` L537
- `create_file(doc, compressed_content)` L559
- `validate_item_warehouse(args)` L577
- `get_items_to_be_repost(voucher_type=None, voucher_no=None, doc=None, reposting_data=None)` L584
- `get_affected_transactions(doc, reposting_data=None)` L605
- `get_item_wh_wise_last_posted_sle_from_reposting_data(doc, reposting_data=None)` L615
- `get_item_wh_reposted_till_from_reposting_data(doc, reposting_data=None)` L625
- `get_reposting_data(file_path)` L637
- `get_saved_gl_reposting_vouchers(doc)` L672
- `save_gl_reposting_vouchers(doc, vouchers)` L680
- `get_current_index(doc=None)` L687
- `get_resume_point(row)` L692
- **class update_entries_after**() L706
  - `set_item_settings(self, item_code)` — A repost also walks the items made from this one, so settings follow each entry's item. L764
  - `get_reserved_stock(self, item_code, warehouse)` L771
  - `set_precision(self)` L791
  - `initialize_previous_data(self, args)` — Get previous sl entries for current item for each related warehouse L797
  - `build(self)` L850
  - `initialize_reposting(self)` L869
  - `get_item_wh_wise_last_posted_sle(self)` L889
  - `repost_stock_ledgers(self, item_wh_sles=None)` L922
  - `prepare_item_wh_for_entry(self, queued_sle)` L967
  - `mark_walk_start(self, row)` L976
  - `is_paused(self, queued_sle)` L991
  - `is_settled(self, sle, saved_balance)` L995
  - `is_balance_reset(self, sle)` L1014
  - `has_serial_or_batch(self, sle)` L1020
  - `has_saved_balance(self, sle, saved_balance)` L1023
  - `get_comparable_balance(self, balance)` L1033
  - `is_ledger_shifted(self, item_wh_key, posting_datetime)` L1048
  - `get_change_datetimes(self, item_wh_key)` L1056
  - `pause_item_wh(self, sle)` L1069
  - `get_next_linked_rate_entry(self, sle)` L1086
  - `start_pending_item_wh(self)` — Queue each pending item-warehouse once the repost reaches its posting datetime. L1103
  - `get_sle_to_repost(self, queued_sle)` — Return the full stock ledger entry row for a queued entry. L1129
  - `sort_sles(self, sles)` L1149
  - `include_dependant_sle_in_reposting(self, sle)` L1158
  - `repost_stock_ledger_entry(self, sle)` L1189
  - `update_item_wh_wise_last_posted_sle(self, sle)` L1196
  - `reset_vouchers_and_idx(self)` L1203
  - `update_data_in_repost(self, total_sles=None, index=None)` L1209
  - `publish_real_time_progress(self, total_sles=None, index=None)` L1240
  - `get_future_entries_to_repost(self, kwargs)` L1252
  - `get_incoming_sles_of_entry(self, sle)` L1260
  - `has_stock_reco_with_serial_batch(self, sle)` L1283
  - `process_sle_against_current_timestamp(self)` L1292
  - `seed_previous_sle_for_cancellation(self, anchor_sle)` L1299
  - `get_future_entries_to_fix(self)` L1306
  - `validate_previous_sle_qty(self, sle)` L1314
  - `process_sle(self, sle)` L1332
  - `has_inventory_dimensions(self, sle)` L1513
  - `update_sle_valuation_fields(self, sle)` L1516
  - `get_serialized_values(self, sle)` L1536
  - `calculate_valuation_for_serial_batch_bundle(self, sle)` L1582
  - `update_serial_batch_no_valuation(self, sle, doc, prev_sle=None)` L1631
  - `get_outgoing_rate_for_batched_item(self, sle)` L1712
  - `validate_negative_stock(self, sle)` — validate negative stock for entries current datetime onwards L1718
  - `get_dynamic_incoming_outgoing_rate(self, sle)` L1738
  - `is_inward_transfer_leg(self, sle)` L1759
  - `is_outward_internal_transfer_leg(self, sle)` L1774
  - `get_incoming_rate_from_outward_leg(self, sle)` L1781
  - `is_produced_row(self, sle)` L1788
  - `update_bundle_rate(self, bundle, rate)` — Write the rate onto the bundle, so later withdrawals of its serials and batches take the s L1795
  - `get_produced_row_rate(self, sle)` — Outputs carry exactly the consumed value plus additional costs. Each output row is rounded L1805
  - `get_outward_leg_value(self, sle)` — Value that left the source warehouse for this transfer row, plus the row's additional cost L1849
  - `recalculates_voucher(self, sle)` L1872
  - `has_landed_cost_based_on_pi(self, sle)` L1880
  - `get_incoming_outgoing_rate_from_transaction(self, sle)` L1888
  - `is_returned_supplied_item(sle)` — Raw material a Subcontracting Receipt return brings back to the supplier warehouse. L1984
  - `get_returned_supplied_item_rate(sle)` L1993
  - `is_unvalued_rejected_material(self, sle)` — A receipt's rejected-warehouse entry carries no value unless Buying Settings values it. L1998
  - `get_moving_average_rate_for_return(self, sle)` — Rate just before this entry, taken from the in-memory running state so a L2011
  - `update_outgoing_rate_on_transaction(self, sle)` — Update outgoing rate in Stock Entry, Delivery Note, Sales Invoice and Sales Return L2035
  - `update_rate_on_stock_entry(self, sle, outgoing_rate)` L2063
  - `recalculate_amounts_in_stock_entry(self, voucher_no, voucher_detail_no)` L2071
  - `update_rate_on_delivery_and_sales_return(self, sle, outgoing_rate)` L2093
  - `update_rate_on_purchase_receipt(self, sle, outgoing_rate)` L2109
  - `get_internal_receipt_valuation_rate(self, sle)` — Rate of the stock an internal receipt row accepted: what its transit leg gives back plus L2138
  - `update_rate_on_subcontracting_receipt(self, sle, outgoing_rate)` L2148
  - `update_rate_on_stock_reconciliation(self, sle)` L2169
  - `get_incoming_value_for_serial_nos(self, sle, serial_nos)` L2178
  - `get_moving_average_values(self, sle)` L2212
  - `update_queue_values(self, sle)` L2252
  - `is_return_purchase_entry(self, sle)` L2304
  - `update_batched_values(self, sle)` L2310
  - `check_if_allow_zero_valuation_rate(self, voucher_type, voucher_detail_no)` L2348
  - `get_fallback_rate(self, sle)` — When exact incoming rate isn't available use any of other "average" rates as fallback. L2361
  - `get_sle_before_datetime(self, args)` — get previous stock ledger entry before current time-bucket L2376
  - `get_sle_after_datetime(self, args)` — get Stock Ledger Entries after a particular datetime, for reposting L2382
  - `raise_exceptions(self)` L2386
  - `update_bin_data(self, sle)` L2437
  - `update_bin(self)` L2449
  - `reset_bin_without_stock_ledger_entries(self)` — Reset the bin when its ledger has no entries left, a repost never covers that case. L2465
- `get_sle_against_current_voucher(kwargs)` L2483
- `get_previous_sle_of_current_voucher(args, operator='<', exclude_current_voucher=False)` — get stock ledger entries filtered by specific posting datetime conditions L2514
- `get_previous_sle(args, for_update=False, extra_cond=None, for_report=False)` — get the last sle on or before the current time-bucket, L2561
- `get_stock_ledger_entries(previous_sle, operator=None, order='desc', limit=None, for_update=False, debug=False, check_serial_no=True, extra_cond=None, for_report=False, fields=None)` — get stock ledger entries filtered by specific posting datetime conditions L2582
- `get_sle_entries_by_names(names)` — Fetch and lock complete stock ledger entry rows for the given names. L2675
- `get_sle_by_voucher_detail_no(voucher_detail_no)` L2692
- `get_batch_incoming_rate(item_code, warehouse, batch_no, posting_date, posting_time, creation=None)` L2704
- `get_next_linked_rate_entry(sle)` L2729
- `get_open_repost_datetimes(item_code, warehouse, exclude)` L2761
- `get_prior_ledger_condition(table, posting_datetime, creation)` — Restrict a ledger lookup to the entries that precede a voucher in ledger order. L2793
- `get_valuation_rate(item_code, warehouse, voucher_type, voucher_no, allow_zero_rate=False, currency=None, company=None, fallbacks=True, raise_error_if_no_rate=True, batch_no=None, serial_and_batch_bundle=None, posting_datetime=None, creation=None)` L2802
- `get_buying_price_per_stock_uom(item_code, currency)` — A buying Item Price of the item, converted from the price's UOM to the stock UOM. L2943
- `update_qty_in_future_sle(args, allow_negative_stock=False)` — Recalculate Qty after Transaction in future SLEs based on current SLE. L2959
- `set_value_shift_in_future_sle(query, sle, args, new_qty, valuation_method)` L3006
- `get_value_shift_for_future_sle(args)` L3020
- `get_stock_value_difference_of_cancelled_entry(args)` L3032
- `get_stock_reco_qty_shift(args)` L3054
- `get_next_reco_datetime_condition(sle, kwargs)` — Match stock recos that come strictly after the current entry in (posting_datetime, creatio L3084
- `get_next_stock_reco(kwargs)` — Returns next nearest stock reconciliaton's details. L3100
- `is_batch_reco(reco)` L3143
- `get_balance_setting_reco_condition(sle, kwargs)` L3147
- `get_batches_of_entry(kwargs)` L3167
- `get_datetime_limit_condition(sle, detail)` L3181
- `validate_negative_qty_in_future_sle(args, allow_negative_stock=False)` L3189
- `is_negative_with_precision(neg_sle, is_batch=False)` — Returns whether system precision rounded qty is insufficient. L3237
- `get_future_sle_with_negative_qty(sle_args)` L3253
- `get_future_sle_with_negative_batch_qty(sle_args)` L3275
- `validate_reserved_stock(kwargs)` L3301
- `validate_reserved_serial_nos(kwargs)` L3348
- `validate_reserved_batch_nos(kwargs)` L3368
- `is_negative_stock_allowed(*, item_code: str | None=None)` L3400
- `get_incoming_rate_for_inter_company_transfer(sle)` — For inter company transfer, incoming rate is the average of the outgoing rate L3408
- `get_landed_cost_rate(child_doctype, voucher_detail_no, stock_qty)` — Landed cost of a receipt row per unit of stock_qty. L3457
- `is_internal_transfer(sle)` L3466
- `get_stock_value_difference(item_code, warehouse, posting_date, posting_time, voucher_no=None, voucher_detail_no=None, creation=None)` L3478
- `get_serial_from_sabb(serial_and_batch_bundle)` L3511
- `get_incoming_rate_for_serial_and_batch(item_code, row, sn_obj)` L3520
- `is_repack_entry(stock_entry_id)` L3558
- `is_manufactured_finished_good(sle)` L3562
- `is_manufacture_or_repack_entry(stock_entry_id)` L3571
- `has_correct_data(sle)` L3575

### erpnext.stock.stock_ledger_audit
- `audit_stock_ledger_entries()` L16
- `audit_company_stock_ledger_entries(company)` L31
- **class StockLedgerAudit**() L37
  - `run(self)` L47
  - `audit(self, item_code, warehouse)` L51
  - `get_item_warehouses(self)` L59
  - `get_item_warehouses_in_repost(self)` L72
  - `get_first_incorrect_sle(self, item_code, warehouse)` L98
  - `get_opening_sle(self, item_code, warehouse)` L118
  - `has_scheduler_repost(self, sle)` L132
  - `create_repost(self, sle)` L145

### erpnext.stock.utils
- **class InvalidWarehouseCompany**(frappe.ValidationError) L27
- **class PendingRepostingError**(frappe.ValidationError) L31
- `get_stock_value_from_bin(warehouse=None, item_code=None)` L35
- `get_stock_value_on(warehouses: list | str | None=None, posting_date: str | None=None, item_code: str | None=None, company: str | None=None)` L64
- `get_stock_balance(item_code: str, warehouse: str | None, posting_date: DateTimeLikeObject | None=None, posting_time: DateTimeLikeObject | datetime.timedelta | None=None, with_valuation_rate: bool=False, with_serial_no: bool=False, inventory_dimensions_dict: dict | None=None)` [W] L101
- `get_serial_nos_data(serial_nos)` L199
- `get_latest_stock_qty(item_code: str, warehouse: str | None=None)` [W] L206
- `get_latest_stock_qty_for_items(items_by_warehouse: dict[str, set[str]])` L242
- `get_bin_warehouse_condition(warehouse)` L264
- `get_latest_stock_balance()` L274
- `get_bin_qty_map(rows)` L286
- `get_bin(item_code, warehouse)` L306
- `get_or_make_bin(item_code: str, warehouse: str)` L316
- `lock_bins(item_warehouses)` L325
- `get_bin_lock_wait_clause()` L345
- `get_incoming_rate(args: dict | str, raise_error_if_no_rate: bool=True, fallbacks: bool=True)` [W] — Whitelisted entry point: authorise the caller, then compute the rate. L370
- `get_batch_incoming_rate(item_code, warehouse, batch_no, posting_date, posting_time, creation=None)` L503
- `has_batchwise_valued_batch(batch_no: str | None, serial_and_batch_bundle: str | None)` — Pooling applies to Moving Average batches only; FIFO batches keep batch-wise valuation. L531
- `get_avg_purchase_rate(serial_nos)` — get average value of serial numbers L545
- `get_valuation_method(item_code)` — get valuation method from item or default L560
- `get_fifo_rate(previous_stock_queue, qty)` — get FIFO (average) Rate from Queue L568
- `get_lifo_rate(previous_stock_queue, qty)` — get LIFO (average) Rate from Queue L573
- `get_valid_serial_nos(sr_nos, qty=0, item_code='')` — split serial nos, validate and return list of valid serial nos L592
- `validate_warehouse_company(warehouse, company)` L612
- `is_group_warehouse(warehouse)` L621
- `validate_disabled_warehouse(warehouse)` L626
- `update_included_uom_in_report(columns, result, include_uom, conversion_factors)` L635
- `add_additional_uom_columns(columns, result, include_uom, conversion_factors)` L684
- `get_incoming_outgoing_rate_for_cancel(item_code, voucher_type, voucher_no, voucher_detail_no)` L716
- `is_reposting_item_valuation_in_progress()` L731
- `check_pending_reposting(posting_date: str, throw_error: bool=True)` — Check if there are pending reposting job till the specified posting date. L741
- `scan_barcode(search_value: str, ctx: dict | str | None=None)` [W] L771
- `get_combine_datetime(posting_date, posting_time)` L874

### erpnext.stock.valuation
- **class BinWiseValuation**(ABC) L14
  - `add_stock(self, qty: float, rate: float)` L16
  - `remove_stock(self, qty: float, outgoing_rate: float=0.0, rate_generator: Callable[[], float] | None=None, is_return_purchase_entry: bool=False)` L20
  - `state(self)` L30
  - `get_total_stock_and_value(self)` L33
- **class FIFOValuation**(BinWiseValuation) L55
  - `state(self)` — Get current state of queue. L74
  - `add_stock(self, qty: float, rate: float)` — Update fifo queue with new stock. L78
  - `remove_stock(self, qty: float, outgoing_rate: float=0.0, rate_generator: Callable[[], float] | None=None, is_return_purchase_entry: bool=False)` — Remove stock from the queue and return popped bins. L102
- **class LIFOValuation**(BinWiseValuation) L162
  - `state(self)` — Get current state of stack. L182
  - `add_stock(self, qty: float, rate: float)` — Update lifo stack with new stock. L186
  - `remove_stock(self, qty: float, outgoing_rate: float=0.0, rate_generator: Callable[[], float] | None=None, is_return_purchase_entry: bool=False)` — Remove stock from the stack and return popped bins. L212
- `round_rate(rate: float)` — Round a rate to database precision, to match bin rates without changing them. L270
- `round_off_if_near_zero(number: float, precision: int=7)` — Rounds off the number to zero only if number is close to zero for decimal L275
