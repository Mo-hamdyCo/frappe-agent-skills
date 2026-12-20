# API: manufacturing

### erpnext.manufacturing.dashboard_fixtures
- `get_data()` L13
- `get_dashboards()` L23
- `get_charts()` L48
- `get_number_cards()` L181

### erpnext.manufacturing.doctype.blanket_order.blanket_order
- `get_effective_base_rate(item, price_list_rate)` — Blanket order rate in the row's UOM if the row has one, else the price list rate. L34
- **class BlanketOrder**(Document) L43
  - `validate(self)` L71
  - `validate_party(self)` L87
  - `before_update_after_submit(self)` L101
  - `validate_dates(self)` L104
  - `set_party_item_code(self)` L108
  - `get_customer_items_ref(self)` L121
  - `get_supplier_items_ref(self)` L133
  - `validate_duplicate_items(self)` L145
  - `update_ordered_qty(self)` L152
  - `validate_item_qty(self)` L179
  - `validate_qty_can_be_ordered(self, item_data: dict, order_doctype: str)` L184
  - `validate_order_matches(self, order_doc)` L204
  - `validate_order_items(self, order_doc)` L231
  - `set_order_rates(self, order_doc)` L241
- `make_order(source_name)` [W] L262
- `clear_unticked_blanket_orders(order_doc)` — Clear the blanket order of rows not ordered against it, as the form does. L307
- `validate_against_blanket_order(order_doc)` L314
- `validate_reopen_against_blanket_order(order_doc)` L331

### erpnext.manufacturing.doctype.blanket_order.blanket_order_dashboard
- `get_data()` L1

### erpnext.manufacturing.doctype.blanket_order_item.blanket_order_item
- **class BlanketOrderItem**(Document) L8

### erpnext.manufacturing.doctype.bom.bom
- **class BOMRecursionError**(frappe.ValidationError) L24
- **class BOMTree**() L28
  - `level_order_traversal(self)` — Get level order traversal of tree. L63
- **class BOM**(WebsiteGenerator) L102
  - `autoname(self)` L175
  - `get_index_for_bom(self, existing_boms)` L211
  - `onload(self)` L218
  - `set_onload_for_muulti_level_bom(self)` L223
  - `get_next_version_index(existing_boms: list[str])` L236
  - `before_validate(self)` L255
  - `validate(self)` L260
  - `set_default_uom(self)` L287
  - `get_context(self, context)` L304
  - `on_update(self)` L307
  - `on_submit(self)` L311
  - `on_cancel(self)` L315
  - `update_bom_creator_status(self)` L324
  - `on_update_after_submit(self)` L340
  - `get_item_det(self, item_code)` L344
  - `get_routing(self)` [W] L353
  - `set_operations_from_routing(self)` L359
  - `set_bom_material_details(self)` L388
  - `set_bom_scrap_items_detail(self)` L416
  - `get_bom_material_detail(self, args=None)` [W] — Get raw material details like uom, desc and rate L430
  - `validate_bom_currency(self, item)` L475
  - `get_rm_rate(self, arg, notify=True)` — Get raw material rate as per selected method, if bom exists takes bom cost L483
  - `update_cost(self, update_parent=True, from_child_bom=False, update_hour_rate=True, save=True)` [W] L519
  - `update_parent_cost(self)` L565
  - `get_bom_unitcost(self, bom_no)` L579
  - `manage_default_bom(self)` — Uncheck others if current one is selected as default or L588
  - `clear_operations(self)` L625
  - `clear_inspection(self)` L629
  - `validate_main_item(self)` — Validate main FG item L633
  - `validate_currency(self)` L647
  - `update_stock_qty(self)` L657
  - `has_stale_conversion_factor(self, row)` — Item or UOM changed but the conversion factor did not, e.g. through the API. L667
  - `validate_uom_is_interger(self)` L677
  - `set_conversion_rate(self)` L683
  - `has_stale_conversion_rate(self)` — Currency changed without a new conversion rate. L692
  - `set_plc_conversion_rate(self)` L702
  - `validate_materials(self)` — Validate raw material entries L725
  - `check_recursion(self, bom_list=None)` — Check whether recursion occurs in any bom L752
  - `traverse_tree(self, bom_list=None)` L786
  - `calculate_cost(self, save_updates=False, update_hour_rate=False)` — Calculate bom totals L813
  - `calculate_op_cost(self, update_hour_rate=False, save=True)` — Update workstation rate and calculates totals L833
  - `update_rate_and_time(self, row, update_hour_rate=False, save=True)` L860
  - `update_stale_hour_rate(self, row)` — Workstation or conversion rate changed but the hour rate did not, e.g. through the API. L883
  - `calculate_rm_cost(self, save=False)` — Fetch RM rate as per today's valuation rate and calculate totals L900
  - `calculate_sm_cost(self, save=False)` — Fetch RM rate as per today's valuation rate and calculate totals L940
  - `calculate_exploded_cost(self)` — Set exploded row cost from the BOM rows and sub-assembly BOMs. L964
  - `update_exploded_items(self, save=True)` — Update Flat BOM, following will be correct data L978
  - `get_exploded_items(self)` — Get all raw materials including items from child bom L983
  - `company_currency(self)` L1008
  - `add_to_cur_exploded_items(self, args)` L1011
  - `get_child_exploded_items(self, bom_no, stock_qty)` — Add all items from Flat BOM of child BOM L1022
  - `add_exploded_items(self, save=True)` — Add items to Flat BOM table L1067
  - `validate_child_boms_on_reactivation(self)` L1085
  - `validate_bom_links(self)` L1106
  - `validate_transfer_against(self)` L1129
  - `set_routing_operations(self)` L1138
  - `is_routing_changed_alone(self)` — The routing changed but the operations are as last saved. L1143
  - `get_operation_values(cls, doc)` — Caller-set operation values. Operating cost is recomputed on save, so it is left out. L1152
  - `get_typed_value(row, fieldname)` — Value cast to its field type and precision, so a string number or extra decimals are not a L1158
  - `validate_routing(self)` L1169
  - `validate_operations(self)` L1176
  - `get_tree_representation(self)` — Get a complete tree representation preserving order of child items. L1200
  - `set_process_loss_qty(self)` L1204
  - `validate_scrap_items(self)` L1209
- `get_bom_item_rate(args, bom_doc)` L1220
- `get_valuation_rate(data)` — 1) Get average valuation rate from all warehouses L1256
- `get_list_context(context)` L1312
- `get_bom_items_as_dict(bom, company, qty=1, fetch_exploded=1, fetch_scrap_items=0, include_non_stock_items=False, fetch_qty_in_stock_uom=True, ignore_permissions=True)` L1317
- `get_bom_items(bom, company, qty=1, fetch_exploded=1)` [W] L1440
- `validate_bom_no(item, bom_no)` — Validate BOM No of sub-contracted items L1451
- `validate_production_bom(item, bom_no)` — Validate that the BOM manufactures the item or its template. L1468
- `get_usable_bom(bom_no)` L1475
- `get_children(doctype=None, parent=None, is_root=False, **filters)` [W] L1493
- `add_additional_cost(stock_entry, work_order)` L1533
- `add_non_stock_items_cost(stock_entry, work_order, expense_account)` L1550
- `add_operations_cost(stock_entry, work_order=None, expense_account=None)` L1583
- `get_bom_diff(bom1: str, bom2: str)` [W] L1724
- `diff_table_field(df, doc1, doc2, out)` L1746
- `pop_unchanged_row(candidates, row)` L1775
- `collect_row_changes(df, identifier, old_rows, unmatched_rows, out)` L1781
- `item_query(doctype, txt, searchfield, start, page_len, filters)` [W] L1795
- `make_variant_bom(source_name, bom_no, item, variant_items, target_doc=None)` [W] L1846
- `get_op_cost_from_sub_assemblies(bom_no, op_cost=0)` L1886
- `get_good_qty(bom)` L1909
- `get_scrap_items_from_sub_assemblies(bom_no, company, qty, scrap_items=None)` L1914

### erpnext.manufacturing.doctype.bom.bom_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.bom_creator.bom_creator
- **class BOMCreator**(Document) L38
  - `before_save(self)` L72
  - `validate(self)` L75
  - `validate_parent_items(self)` L85
  - `validate_items(self)` L96
  - `set_status(self, save=False)` L113
  - `set_status_completed(self)` L124
  - `on_cancel(self)` L140
  - `set_conversion_factor(self)` L143
  - `before_submit(self)` L161
  - `set_reference_id(self)` L165
  - `get_rows_with_edited_parent(self)` L187
  - `add_boms(self)` [W] L200
  - `set_rate_for_items(self)` L204
  - `get_raw_material_cost(self, parent_id, children, visited)` L211
  - `convert_to_bom_currency(self, rate)` L243
  - `set_exchange_rates(self)` L249
  - `set_is_expandable(self)` L272
  - `validate_no_cycles(self)` L277
  - `validate_fields(self)` L293
  - `on_submit(self)` L302
  - `enqueue_create_boms(self)` [W] L306
  - `enqueue_bom_creation(self)` L310
  - `create_boms(self)` — Sample data structure of production_item_wise_rm L319
  - `get_production_item_wise_rm(self)` L352
  - `edit_qty(self, docname: str, qty: float)` [W] L377
  - `create_bom(self, row, production_item_wise_rm)` L396
  - `get_default_bom(self, item_code: str)` [W] L454
  - `add_item(self, **kwargs)` [W] L459
  - `add_sub_assembly(self, **kwargs)` [W] L493
  - `delete_node(self, **kwargs)` [W] L555
  - `delete_child_nodes(self, fg_reference_id: str)` L583
- `get_children(doctype: str | None=None, parent: str | None=None, **kwargs)` [W] L599
- `get_item_details(item_code)` L636
- `get_parent_row_no(doc, name)` L642

### erpnext.manufacturing.doctype.bom_creator_item.bom_creator_item
- **class BOMCreatorItem**(Document) L8

### erpnext.manufacturing.doctype.bom_explosion_item.bom_explosion_item
- **class BOMExplosionItem**(Document) L8

### erpnext.manufacturing.doctype.bom_item.bom_item
- **class BOMItem**(Document) L8

### erpnext.manufacturing.doctype.bom_operation.bom_operation
- **class BOMOperation**(Document) L8

### erpnext.manufacturing.doctype.bom_scrap_item.bom_scrap_item
- **class BOMScrapItem**(Document) L8

### erpnext.manufacturing.doctype.bom_update_batch.bom_update_batch
- **class BOMUpdateBatch**(Document) L8

### erpnext.manufacturing.doctype.bom_update_log.bom_update_log
- **class BOMMissingError**(frappe.ValidationError) L21
- **class BOMUpdateLog**(Document) L25
  - `clear_old_logs(days=None)` L48
  - `validate(self)` L58
  - `validate_boms_are_specified(self)` L68
  - `validate_same_bom(self)` L76
  - `validate_bom_items(self)` L80
  - `validate_bom_cost_update_in_progress(self)` — If another Cost Updation Log is still in progress, dont make new ones. L101
  - `on_submit(self)` L118
- `run_replace_bom_job(doc: 'BOMUpdateLog', boms: dict[str, str] | None=None)` L139
- `process_boms_cost_level_wise(update_doc: 'BOMUpdateLog', parent_boms: list[str] | None=None)` — Queue jobs at the start of new BOM Level in 'Update Cost' Jobs. L164
- `queue_bom_cost_jobs(current_boms_list: list[str], update_doc: 'BOMUpdateLog', current_level: int)` — Queue batches of 20k BOMs of the same level to process parallelly L203
- `resume_bom_cost_update_jobs()` — 1. Checks for In Progress BOM Update Log. L230
- `get_processed_current_boms(log: dict[str, Any], bom_batches: dict[str, Any])` — Aggregate all BOMs from BOM Update Batch rows into 'processed_boms' field L286

### erpnext.manufacturing.doctype.bom_update_log.bom_updation_utils
- `replace_bom(boms: dict, log_name: str)` — Replace current BOM with new BOM in parent BOMs. L17
- `update_cost_in_level(doc: 'BOMUpdateLog', bom_list: list[str], batch_name: int | str)` — Updates Cost for BOMs within a given level. Runs via background jobs. L45
- `get_ancestor_boms(new_bom: str, bom_list: list | None=None)` — Recursively get all ancestors of BOM. L69
- `update_new_bom_in_bom_items(current_bom: str, new_bom: str)` L94
- `sort_children_first(boms: list[str])` L103
- `update_cost_in_boms(bom_list: list[str])` — Updates cost in given BOMs. Returns current and total updated BOMs. L139
- `get_next_higher_level_boms(child_boms: list[str], processed_boms: dict[str, bool])` — Generate immediate higher level dependants with no unresolved dependencies (children). L151
- `get_leaf_boms()` — Get BOMs that have no dependencies. L177
- `set_values_in_log(log_name: str, values: dict[str, Any], commit: bool=False)` — Update BOM Update Log record. L242
- `handle_exception(doc: 'BOMUpdateLog')` — Rolls back and fails BOM Update Log. L259

### erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool
- **class BOMUpdateTool**(Document) L18
- `enqueue_replace_bom(boms: dict | str | None=None, args: dict | str | None=None)` [W] — Returns a BOM Update Log (that queues a job) for BOM Replacement. L35
- `enqueue_update_cost()` [W] — Returns a BOM Update Log (that queues a job) for BOM Cost Updation. L77
- `auto_update_latest_price_in_all_boms()` — Called via hooks.py. L83
- `is_older_log(log: dict)` L98
- `create_bom_update_log(boms: dict[str, str] | None=None, update_type: Literal['Replace BOM', 'Update Cost']='Replace BOM')` — Creates a BOM Update Log that handles the background job. L103

### erpnext.manufacturing.doctype.bom_website_item.bom_website_item
- **class BOMWebsiteItem**(Document) L8

### erpnext.manufacturing.doctype.bom_website_operation.bom_website_operation
- **class BOMWebsiteOperation**(Document) L8

### erpnext.manufacturing.doctype.downtime_entry.downtime_entry
- **class DowntimeEntry**(Document) L11
  - `validate(self)` L39
  - `validate_overlap(self)` L47

### erpnext.manufacturing.doctype.job_card.job_card
- **class OverlapError**(frappe.ValidationError) L35
- **class OperationMismatchError**(frappe.ValidationError) L39
- **class OperationSequenceError**(frappe.ValidationError) L43
- **class JobCardCancelError**(frappe.ValidationError) L47
- **class JobCardOverTransferError**(frappe.ValidationError) L51
- **class JobCard**(Document) L55
  - `onload(self)` L131
  - `has_stock_entry(self)` L137
  - `before_validate(self)` L140
  - `validate(self)` L143
  - `on_update(self)` L157
  - `set_hour_rate(self)` L160
  - `set_corrective_hour_rate(self)` — Keep a manual rate until the workstation changes, starting from the amended or source card L176
  - `validate_job_card_qty(self)` L187
  - `set_sub_operations(self)` L223
  - `validate_time_logs(self)` L236
  - `validate_overlap_in_time_log(self, d)` L261
  - `validate_employee_time_overlap(self, d)` L279
  - `get_employee_clash_in_card(self, d)` L297
  - `get_employee_clash_in_other_cards(self, d)` L307
  - `get_overlap_for(self, args, open_job_cards=None, include_running=False)` L327
  - `has_overlap(self, production_capacity, time_logs)` L355
  - `get_time_logs(self, args, doctype, open_job_cards=None, include_running=False)` L391
  - `get_open_job_cards(self, employee, workstation=None)` L451
  - `get_free_workstation(self, overlapping_time_logs)` L474
  - `schedule_time_logs(self, row)` L482
  - `place_row_start(self, row)` L494
  - `align_start_to_working_time(self, row)` L509
  - `move_start_into_working_slot(working_hours, row, start_date)` L527
  - `validate_overlap_for_workstation(self, args, row)` L535
  - `schedule_without_working_hours(self, row)` L557
  - `adjust_start_date_for_holiday(self, workstation_doc, row)` L562
  - `consume_working_hour_slot(self, row, workstation_end_time)` L574
  - `add_time_log(self, args)` L589
  - `add_start_time_log(self, args)` L635
  - `set_employees(self, employees)` L638
  - `reset_timer_value(self, args)` L642
  - `update_sub_operation_status(self)` L657
  - `update_time_logs(self, row)` L698
  - `reset_required_items(self)` — Fill the items of a new card sent without them, as the form does, and rescale the items' L709
  - `get_required_items(self)` [W] L723
  - `set_required_items(self)` L726
  - `get_other_job_cards_qty(self)` — For Quantity and Required Qty per item of the other job cards of this operation. L743
  - `set_required_item(self, doc, d, other_job_cards_qty, unmatched_rows)` L765
  - `get_required_qty(self, d, operation_qty, other_job_cards_qty)` — This job card's share of the work order item: the rounded qty up to the operation's L798
  - `before_save(self)` L806
  - `on_submit(self)` L810
  - `on_cancel(self)` L817
  - `validate_transfer_qty(self)` L823
  - `has_short_transferred_material(self)` — A material moved below both the card's share and its rows' editable Required Qty. L835
  - `get_items_short_of_share(self)` — Materials of the card's operation moved below the card's share of the Work Order. L845
  - `validate_job_card(self)` L876
  - `set_expected_and_actual_time(self)` L915
  - `set_process_loss(self)` L949
  - `update_work_order(self)` L959
  - `update_corrective_in_work_order(self, wo)` L988
  - `validate_produced_quantity(self, for_quantity, process_loss_qty, wo)` L1005
  - `update_work_order_data(self, for_quantity, process_loss_qty, time_in_mins, wo)` L1020
  - `get_current_operation_data(self)` L1051
  - `set_transferred_qty_in_job_card_item(self, ste_doc)` L1067
  - `throw_components_already_returned(self)` L1131
  - `set_transferred_qty(self, update_status=False)` — Set total FG Qty in Job Card for which RM was transferred. L1139
  - `set_requested_qty(self)` L1195
  - `set_status(self, update_status=False)` L1217
  - `set_wip_warehouse(self)` L1263
  - `validate_operation_id(self)` L1267
  - `validate_sequence_id(self)` L1284
  - `validate_later_operations(self)` L1332
  - `get_operation_input_qty(self)` — Qty of the previous operation used by submitted job cards of this operation and this card' L1360
  - `validate_input_from_previous_operations(self)` — Completed qty and process loss together can't exceed what the previous operation completed L1365
  - `validate_work_order(self)` L1408
  - `is_work_order_closed(self)` L1412
  - `update_status_in_workstation(self, status)` L1421
- `get_sorted_working_hours(workstation_doc)` L1428
- `make_time_log(args)` [W] L1436
- `get_operation_details(work_order, operation)` [W] L1447
- `get_operations(doctype, txt, searchfield, start, page_len, filters)` [W] L1459
- `make_material_request(source_name, target_doc=None)` [W] L1481
- `make_stock_entry(source_name: str, target_doc: Document | str | None=None)` [W] L1512
- `merge_time_logs_per_job_card(time_logs)` L1573
- `get_workstation_minutes(time_logs)` L1585
- `time_diff_in_minutes(string_ed_date, string_st_date)` L1613
- `get_job_details(start: str, end: str, filters: str | None=None)` [W] L1618
- `make_stock_return_entry(job_card: str)` [W] L1667
- `make_corrective_job_card(source_name, operation=None, for_operation=None, target_doc=None)` [W] L1692

### erpnext.manufacturing.doctype.job_card.job_card_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.job_card_item.job_card_item
- **class JobCardItem**(Document) L8

### erpnext.manufacturing.doctype.job_card_operation.job_card_operation
- **class JobCardOperation**(Document) L9

### erpnext.manufacturing.doctype.job_card_scheduled_time.job_card_scheduled_time
- **class JobCardScheduledTime**(Document) L8

### erpnext.manufacturing.doctype.job_card_scrap_item.job_card_scrap_item
- **class JobCardScrapItem**(Document) L7

### erpnext.manufacturing.doctype.job_card_time_log.job_card_time_log
- **class JobCardTimeLog**(Document) L8

### erpnext.manufacturing.doctype.manufacturing_settings.manufacturing_settings
- **class ManufacturingSettings**(Document) L13
  - `before_save(self)` L45
  - `reset_values(self)` L51
- `get_mins_between_operations()` L56
- `get_capacity_planning_days()` L62
- `is_material_consumption_enabled()` [W] L70

### erpnext.manufacturing.doctype.material_request_plan_item.material_request_plan_item
- **class MaterialRequestPlanItem**(Document) L8

### erpnext.manufacturing.doctype.operation.operation
- **class Operation**(Document) L10
  - `validate(self)` L31
  - `duplicate_sub_operation(self)` L38
  - `set_total_time(self)` L53

### erpnext.manufacturing.doctype.operation.operation_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.plant_floor.plant_floor
- **class PlantFloor**(Document) L11
  - `validate(self)` L25
  - `validate_warehouse(self)` L28
  - `make_stock_entry(self, kwargs)` [W] L46
  - `get_item_details(self, kwargs)` L71
- `get_stock_summary(warehouse, start=0, item_code=None, item_group=None)` [W] L90
- `get_stock_details(warehouse, start=0, item_code=None, item_group=None)` L118

### erpnext.manufacturing.doctype.production_plan.production_plan
- **class ProductionPlan**(Document) L40
  - `validate(self)` L115
  - `validate_warehouse_belongs_to_company(self)` L126
  - `validate_material_request_type(self)` L137
  - `validate_sales_orders(self, sales_order=None)` [W] L143
  - `set_pending_qty_in_row_without_reference(self)` — Set Pending Qty in independent rows (not from SO or MR). L171
  - `calculate_total_planned_qty(self)` L180
  - `validate_data(self)` L185
  - `validate_boms(self)` — Each BOM must produce the item of its row. L199
  - `get_open_sales_orders(self)` [W] — Pull sales orders  which are pending to deliver based on criteria selected L220
  - `add_so_in_table(self, open_so)` — Add sales orders in the table L227
  - `get_pending_material_requests(self)` [W] — Pull Material Requests that are pending based on criteria selected L243
  - `add_mr_in_table(self, pending_mr)` — Add Material Requests in the table L289
  - `combine_so_items(self)` [W] L300
  - `get_items(self)` [W] L327
  - `get_so_mr_list(self, field, table)` — Returns a list of Sales Orders or Material Requests from the respective tables L335
  - `get_bom_item_condition(self)` — Check if Item or if its Template has a BOM. L340
  - `get_so_items(self)` L352
  - `get_mr_items(self)` L457
  - `add_items(self, items)` L508
  - `add_pp_ref(self, refs)` L578
  - `calculate_total_produced_qty(self)` L591
  - `update_produced_pending_qty(self, produced_qty, production_plan_item)` L598
  - `update_status_and_bin_qty(self)` L608
  - `has_unordered_items(self)` L616
  - `on_submit(self)` L619
  - `on_cancel(self)` L623
  - `update_sales_order(self)` L629
  - `get_so_wise_planned_qty(sales_orders)` L645
  - `update_bin_qty(self)` L666
  - `update_raw_material_bin_qty(self, item_codes: set[str] | None=None)` L675
  - `delete_draft_work_order(self)` L682
  - `set_status(self, close: bool | None=None, update_bin: bool=False)` [W] L689
  - `update_ordered_status(self)` L722
  - `update_requested_status(self)` L729
  - `get_production_items(self)` L735
  - `make_work_order(self)` [W] L785
  - `validate_plan_is_open(self)` L805
  - `make_work_order_for_finished_goods(self, wo_list, default_warehouses)` L815
  - `make_work_order_for_subassembly_items(self, wo_list, subcontracted_po, default_warehouses)` L827
  - `prepare_data_for_sub_assembly_items(self, row, wo_data)` L855
  - `make_subcontracted_purchase_order(self, subcontracted_po, purchase_orders)` L882
  - `show_list_created_message(self, doctype, doc_list=None)` L921
  - `create_work_order(self, item)` L930
  - `make_material_request(self)` [W] — Create Material Requests grouped by Sales Order and Material Request Type L955
  - `load_saved_plan_for_material_request(self)` L1032
  - `get_sub_assembly_items(self, manufacturing_type=None)` [W] — Fetch sub assembly items and optionally combine them. L1043
  - `set_sub_assembly_items_based_on_level(self, row, bom_data, manufacturing_type=None)` — Modify bom_data, set additional details. L1097
  - `set_default_supplier_for_subcontracting_order(self)` L1119
  - `combine_subassembly_items(self, sub_assembly_items_store)` — Aggregate if same: Item, Warehouse, Inhouse/Outhouse Manu.g, BOM No. L1145
  - `all_items_completed(self)` L1176
- `get_mr_item_planned_qty_query(mr_item)` L1195
- `reset_shared_temporary_names(po_items)` — A row that shares an earlier row's temporary name (a copy) gets a fresh one, so sub-assemb L1217
- `round_up_whole_uom(quantity, uom)` L1227
- `get_mr_purchase_uom(row)` L1252
- `get_planned_qty_of_references(sales_orders)` L1262
- `get_plans_with_references(sales_orders)` L1293
- `get_planned_qty_by_order_row(plans)` L1306
- `download_raw_materials(doc, warehouses=None)` [W] L1318
- `get_exploded_items(item_details, company, bom_no, include_non_stock_items, planned_qty=1, doc=None)` L1409
- `get_uom_conversion_factor(item_code, uom)` L1458
- `get_subitems(doc, data, item_details, bom_no, company, include_non_stock_items, include_subcontracted_items, parent_qty, planned_qty=1)` L1471
- `get_material_request_items(doc, row, sales_order, company, ignore_existing_ordered_qty, include_safety_stock, warehouse, bin_dict, consumed_qty, is_transfer=False)` L1578
- `get_sales_orders(self)` L1756
- `get_item_or_template_bom_query(bom, so_item)` — Active BOMs of the Sales Order item or of its template. L1826
- `get_bin_details(row, company, for_warehouse=None, all_warehouse=False)` [W] L1842
- `get_pooled_bin_details(row: str | dict, company: str, for_warehouse: str)` [W] L1891
- `aggregate_bin_details(bin_list)` L1895
- `get_so_details(sales_order)` [W] L1911
- `get_warehouse_list(warehouses)` L1924
- `get_items_for_material_requests(doc, warehouses=None, get_parent_warehouse_data=None)` [W] L1967
- `get_materials_from_other_locations(item, warehouses, new_mr_items, company, consider_minimum_order_qty=False)` L2197
- `get_item_data(item_code)` [W] L2271
- `get_sub_assembly_items(sub_assembly_items, bin_details, bom_no, bom_data, to_produce_qty, company, warehouse=None, indent=0, skip_available_sub_assembly_item=False)` L2281
- `set_default_warehouses(row, default_warehouses)` L2348
- `get_reserved_qty_for_production_plan(item_code, warehouse)` L2354
- `get_non_completed_production_plans()` L2444
- `get_raw_materials_of_sub_assembly_items(existing_sub_assembly_items, item_details, company, bom_no, include_non_stock_items, sub_assembly_items, planned_qty=1)` L2462
- `sales_order_query(doctype=None, txt=None, searchfield=None, start=None, page_len=None, filters=None)` [W] L2542
- `get_reserved_qty_for_sub_assembly(item_code, warehouse)` L2588

### erpnext.manufacturing.doctype.production_plan.production_plan_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.production_plan_item.production_plan_item
- **class ProductionPlanItem**(Document) L8

### erpnext.manufacturing.doctype.production_plan_item_reference.production_plan_item_reference
- **class ProductionPlanItemReference**(Document) L9

### erpnext.manufacturing.doctype.production_plan_material_request.production_plan_material_request
- **class ProductionPlanMaterialRequest**(Document) L8

### erpnext.manufacturing.doctype.production_plan_material_request_warehouse.production_plan_material_request_warehouse
- **class ProductionPlanMaterialRequestWarehouse**(Document) L9

### erpnext.manufacturing.doctype.production_plan_sales_order.production_plan_sales_order
- **class ProductionPlanSalesOrder**(Document) L8

### erpnext.manufacturing.doctype.production_plan_sub_assembly_item.production_plan_sub_assembly_item
- **class ProductionPlanSubAssemblyItem**(Document) L9

### erpnext.manufacturing.doctype.routing.routing
- **class Routing**(Document) L11
  - `validate(self)` L27
  - `on_update(self)` L31
  - `calculate_operating_cost(self)` L34
  - `set_workstation_hour_rates(self)` L42
  - `get_rows_without_workstation_rate(self)` L60
  - `set_routing_id(self)` L74

### erpnext.manufacturing.doctype.routing.routing_dashboard
- `get_data()` L1

### erpnext.manufacturing.doctype.sub_operation.sub_operation
- **class SubOperation**(Document) L9

### erpnext.manufacturing.doctype.work_order.work_order
- **class OverProductionError**(frappe.ValidationError) L46
- **class CapacityError**(frappe.ValidationError) L50
- **class StockOverProductionError**(frappe.ValidationError) L54
- **class OperationTooLongError**(frappe.ValidationError) L58
- **class ItemHasVariantError**(frappe.ValidationError) L62
- **class SerialNoQtyError**(frappe.ValidationError) L66
- **class WorkOrder**(Document) L81
  - `onload(self)` L157
  - `validate(self)` L168
  - `validate_dates(self)` L201
  - `validate_operations_sequence(self)` L206
  - `set_warehouses(self)` L230
  - `reset_use_multi_level_bom(self)` L235
  - `sync_operations_with_bom(self, previous)` L239
  - `scale_saved_operation_time(self, previous)` L251
  - `get_fixed_time_flags(self)` L265
  - `validate_workstation_type(self)` L277
  - `validate_sales_order(self)` L289
  - `check_sales_order_on_hold_or_close(self)` L376
  - `set_default_warehouse(self)` L381
  - `get_default_fg_warehouse(self)` L391
  - `get_production_item_warehouse(self)` L397
  - `check_wip_warehouse_skip(self)` L405
  - `validate_warehouse_belongs_to_company(self)` L409
  - `calculate_operating_cost(self)` L418
  - `set_operation_cost(self, d, job_card_costs)` L435
  - `has_stale_hour_rate(self, row)` — Workstation changed but the hour rate did not, e.g. through the API. L447
  - `get_job_card_operating_costs(self)` L455
  - `validate_work_order_against_so(self)` L488
  - `update_status(self, status=None)` — Update status of work order if unknown L534
  - `get_status(self, status=None)` — Return the status based on stock entries against this work order L547
  - `has_transferred_material(self)` — True if any raw material was transferred against this work order via a pick list L579
  - `has_consumed_material(self)` — True if a submitted Material Consumption entry exists, e.g. on a skip-transfer order. L599
  - `update_work_order_qty(self)` — Update **Manufactured Qty** and **Material Transferred for Qty** in Work Order L612
  - `validate_produced_qty_covers_disassembly(self, produced_qty, precision)` L657
  - `update_disassembled_qty(self, qty, is_cancel=False)` L667
  - `get_transferred_or_manufactured_qty(self, purpose)` L680
  - `set_process_loss_qty(self)` L705
  - `update_production_plan_status(self)` L717
  - `before_submit(self)` L738
  - `validate_warehouse(self)` L741
  - `on_submit(self)` L754
  - `on_cancel(self)` L765
  - `on_close_or_cancel(self)` L771
  - `create_serial_no_batch_no(self)` L779
  - `reuse_batches_of_amended_order(self)` L800
  - `reuse_serial_nos_of_amended_order(self)` L822
  - `get_batch_capacity(self)` L844
  - `create_batch_for_finished_good(self, total_qty=None)` L864
  - `make_serial_nos(self, args, qty=None)` L894
  - `create_job_card(self)` L953
  - `set_batch_operation_time(row, card_times)` — Batch cards can be scheduled out of order, so the operation spans all of them. L978
  - `prepare_data_for_job_card(self, row, idx, plan_days, enable_capacity_planning)` L989
  - `set_operation_start_end_time(self, row, idx)` — Set start and end time for given operation. If first operation, set start as L1015
  - `throw_missing_item_setting(self, fieldname)` L1043
  - `validate_cancel(self)` L1059
  - `update_planned_qty(self)` L1076
  - `set_produced_qty_for_sub_assembly_item(self)` L1098
  - `update_ordered_qty(self)` L1120
  - `update_work_order_qty_in_sales_orders(self)` L1161
  - `update_work_order_qty_in_so(self)` L1175
  - `get_work_order_qty_against_sales_order(self)` L1203
  - `update_work_order_qty_in_combined_so(self)` L1221
  - `get_ordered_qty_of_plan_item(self)` L1253
  - `update_completed_qty_in_material_request(self)` L1267
  - `set_work_order_operations(self)` — Fetch operations from BOM and set in 'Work Order' L1273
  - `calculate_time(self)` L1326
  - `get_holidays(self, workstation)` L1333
  - `update_operation_status(self, operation_id=None)` L1355
  - `set_actual_dates(self)` L1376
  - `set_lead_time(self)` L1407
  - `validate_production_item(self)` L1411
  - `validate_qty(self)` L1418
  - `validate_transfer_against(self)` L1470
  - `validate_operations(self)` L1482
  - `update_required_items(self)` — update bin reserved_qty_for_production L1490
  - `update_reserved_qty_for_production(self, items=None)` — update reserved_qty_for_production in bins L1506
  - `get_items_and_operations_from_bom(self)` [W] L1514
  - `set_available_qty(self)` L1523
  - `set_required_items(self, reset_only_qty=False)` — set required_items for production to keep track of reserved qty L1538
  - `set_details_for_edited_items(self)` — Fetch item details and rate afresh for rows whose item was added or changed by hand. L1586
  - `set_required_item_amounts(self)` L1601
  - `update_transferred_qty_for_required_items(self)` L1605
  - `recompute_material_transferred_for_manufacturing(self, transferred_items)` — Set material_transferred_for_manufacturing based on actual item-level transfers, not fg_co L1648
  - `update_returned_qty(self)` L1696
  - `update_consumed_qty_for_required_items(self)` — Update consumed qty from submitted stock entries L1726
  - `make_bom(self)` [W] L1756
  - `get_consumed_items_for_bom(self)` L1775
  - `get_bom_operation_rows(self, bom_qty)` L1794
  - `get_source_bom_operations(self)` L1810
  - `get_bom_operation_row(self, operation, bom_qty, source=None)` L1834
- `get_bom_operations(doctype, txt, searchfield, start, page_len, filters)` [W] L1862
- `get_item_details(item, project=None, skip_bom_info=False, throw=True)` [W] L1878
- `make_work_order(bom_no: str, item: str, qty: float=0, company: str | None=None, project: str | None=None, variant_items: str | list | None=None, use_multi_level_bom: bool | None=None)` [W] L1941
- `add_variant_item(variant_items, wo_doc, bom_no, table_name='items')` L1982
- `get_raw_material_rate(args, wo_doc, bom_doc)` — Rate in company currency, costed the way the BOM costs its raw materials. L2038
- `set_item_details(row, previous_row)` L2055
- `is_edited_item(row, previous_rows, bom_items)` L2067
- `get_template_rm_item(wo_doc, item_code)` L2073
- `check_if_scrap_warehouse_mandatory(bom_no)` [W] L2080
- `set_work_order_ops(name: str)` [W] L2092
- `validate_status_change(work_order, status, allowed_statuses)` L2098
- `qty_against_sales_order(wo, open_qty)` L2106
- `make_stock_entry(work_order_id: str, purpose: str, qty: float | None=None, target_warehouse: str | None=None, source_stock_entry: str | None=None)` [W] L2111
- `get_disassembly_available_qty(stock_entry_name: str, current_se_name: str | None=None)` [W] L2168
- `get_default_warehouse()` [W] L2196
- `stop_unstop(work_order: str, status: str)` [W] — Called from client side on Stop/Unstop event L2207
- `query_sales_order(doctype, txt, searchfield, start, page_len, filters)` [W] L2231
- `make_job_card(work_order, operations)` [W] L2248
- `close_work_order(work_order: str, status: str)` [W] L2264
- `get_upstream_process_loss(work_order, operation=None)` — Loss before an operation, or before finished goods when no operation is supplied. L2293
- `get_operation_target_qty(work_order, operation)` — Operation qty less the process loss booked before it. L2322
- `split_qty_based_on_batch_size(wo_doc, row, qty)` L2330
- `get_serial_nos_for_job_card(row, wo_doc)` L2346
- `get_serial_nos_for_work_order(work_order, production_item)` L2363
- `validate_operation_data(row)` L2378
- `create_job_card(work_order, row, enable_capacity_planning=False, auto_create=False)` L2396
- `get_work_order_operation_data(work_order, operation, workstation)` L2437
- `create_pick_list(source_name, target_doc=None, for_qty=None)` [W] L2444
- `get_reserved_qty_for_production(item_code: str, warehouse: str, non_completed_production_plans: list | None=None, check_production_plan: bool=False)` — Get total reserved quantity for any item in specified warehouse L2489
- `make_stock_return_entry(work_order)` [W] L2540
- `get_hour_rate(workstation)` L2563

### erpnext.manufacturing.doctype.work_order.work_order_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.work_order_item.work_order_item
- **class WorkOrderItem**(Document) L9
- `on_doctype_update()` L43

### erpnext.manufacturing.doctype.work_order_operation.work_order_operation
- **class WorkOrderOperation**(Document) L8

### erpnext.manufacturing.doctype.workstation.workstation
- **class WorkstationHolidayError**(frappe.ValidationError) L27
- **class NotInWorkingHoursError**(frappe.ValidationError) L31
- **class OverlapError**(frappe.ValidationError) L35
- **class Workstation**(Document) L39
  - `before_insert(self)` L68
  - `before_save(self)` L72
  - `set_total_working_hours(self)` L77
  - `validate_working_hours(self, row)` L87
  - `set_hour_rate(self)` L91
  - `set_data_based_on_workstation_type(self)` [W] L100
  - `on_update(self)` L127
  - `validate_overlap_for_operation_timings(self)` — Check if there is no overlap in setting Workstation Operating Hours L131
  - `update_bom_operation(self)` L157
  - `validate_workstation_holiday(self, schedule_date, skip_holiday_list_check=False)` L172
  - `start_job(self, job_card: str, from_time: DateTimeLikeObject, employee: str)` [W] L186
  - `complete_job(self, job_card: str, qty: float, to_time: DateTimeLikeObject)` [W] L194
  - `get_open_job_card(self, job_card, ptype)` L208
- `get_job_cards(workstation)` [W] L226
- `get_status_color(status)` L278
- `get_raw_materials(job_cards)` L291
- `get_time_logs(job_cards)` L315
- `get_default_holiday_list()` [W] L339
- `check_if_within_operating_hours(workstation, operation, from_datetime, to_datetime)` L345
- `is_within_operating_hours(workstation, operation, from_datetime, to_datetime)` L354
- `check_workstation_for_holiday(workstation, from_datetime, to_datetime)` L377
- `get_workstations(**kwargs)` [W] L400

### erpnext.manufacturing.doctype.workstation.workstation_dashboard
- `get_data()` L4

### erpnext.manufacturing.doctype.workstation_type.workstation_type
- **class WorkstationType**(Document) L11
  - `before_save(self)` L29
  - `set_hour_rate(self)` L32
  - `on_update(self)` L40
  - `update_workstation_costs(self)` L43
  - `get_workstations_with_costs(self, costs)` L59
- `get_cost_map(doc)` L67
- `get_workstations(workstation_type)` L71

### erpnext.manufacturing.doctype.workstation_working_hour.workstation_working_hour
- **class WorkstationWorkingHour**(Document) L8

### erpnext.manufacturing.notification.material_request_receipt_notification.material_request_receipt_notification
- `get_context(context)` L1

### erpnext.manufacturing.report.bom_explorer.bom_explorer
- `execute(filters=None)` L9
- `get_data(filters, data)` L16
- `get_exploded_items(bom, data, indent=0, qty=1)` L20
- `get_columns()` L61

### erpnext.manufacturing.report.bom_operations_time.bom_operations_time
- `execute(filters=None)` L10
- `get_data(filters)` L16
- `get_filtered_data(filters)` L47
- `get_bom_count(bom_data)` L81
- `get_args()` L105
- `get_columns(filters)` L109

### erpnext.manufacturing.report.bom_stock_calculated.bom_stock_calculated
- `execute(filters=None)` L12
- `get_report_data(last_purchase_rate, required_qty, row, manufacture_details)` L29
- `get_columns()` L45
- `get_bom_data(filters)` L105
- `get_manufacturer_records()` L152

### erpnext.manufacturing.report.bom_stock_report.bom_stock_report
- `execute(filters=None)` L10
- `get_columns()` L20
- `get_bom_stock(filters)` L33

### erpnext.manufacturing.report.bom_variance_report.bom_variance_report
- `execute(filters=None)` L10
- `get_columns(filters)` L17
- `get_data(filters)` L67
- `get_planned_loss_percentage(boms)` L92
- `get_produced_work_orders(fields, filters, **kwargs)` L103
- `get_materials_by_work_order(work_orders)` L112
- `get_work_orders(doctype, txt, searchfield, start, page_len, filters)` [W] L130

### erpnext.manufacturing.report.cost_of_poor_quality_report.cost_of_poor_quality_report
- `execute(filters=None)` L10
- `get_data(report_filters)` L15
- `append_filters(query, report_filters, operations, job_card)` — Append optional filters to query builder. L53
- `get_columns(filters)` L86

### erpnext.manufacturing.report.downtime_analysis.downtime_analysis
- `execute(filters=None)` L12
- `get_data(filters)` L20
- `get_chart_data(data, columns)` L53
- `get_columns(filters)` L75

### erpnext.manufacturing.report.exponential_smoothing_forecasting.exponential_smoothing_forecasting
- `execute(filters=None)` L15
- **class ExponentialSmoothingForecast**() L21
  - `forecast_future_data(self)` L22
- **class ForecastingReport**(ExponentialSmoothingForecast) L44
  - `execute_report(self)` L54
  - `prepare_periodical_data(self)` L66
  - `get_data_for_forecast(self)` L103
  - `prepare_final_data(self)` L137
  - `add_total(self)` L146
  - `get_columns(self)` L166
  - `get_chart_data(self)` L209
  - `get_summary_data(self)` L243

### erpnext.manufacturing.report.job_card_summary.job_card_summary
- `execute(filters=None)` L13
- `get_data(filters)` L23
- `get_chart_data(job_card_details, filters)` L82
- `prepare_chart_data(job_card_details, filters)` L100
- `get_columns(filters)` L124

### erpnext.manufacturing.report.process_loss_report.process_loss_report
- `execute(filters: Filters)` L18
- `get_data(filters: Filters)` L27
- `get_columns()` L68
- `update_data_with_total_pl_value(data: Data)` L124

### erpnext.manufacturing.report.production_analytics.production_analytics
- `execute(filters=None)` L19
- `get_columns(period_columns)` L28
- `get_work_orders(filters)` L35
- `get_data(filters, period_columns)` L49
- `get_period_for_date(date, ranges)` L88
- `build_ranges(filters)` L95
- `get_chart_data(periodic_data, period_columns)` L103

### erpnext.manufacturing.report.production_plan_summary.production_plan_summary
- `execute(filters=None)` L10
- `get_data(filters)` L18
- `get_production_plan_item_details(filters, data, order_details)` L29
- `get_production_plan_sub_assembly_item_details(filters, row, production_plan_doc, data, order_details)` L85
- `get_summary_pending_qty(row, work_orders, order_details)` L121
- `get_pending_qty(qty, produced_qty, process_loss_qty)` L130
- `get_work_order_details(filters, order_details)` L136
- `get_purchase_order_details(filters, order_details)` L153
- `get_column(filters)` L162

### erpnext.manufacturing.report.production_planning_report.production_planning_report
- `execute(filters=None)` L14
- **class ProductionPlanReport**() L18
  - `execute_report(self)` L25
  - `get_open_orders(self)` L36
  - `set_pending_qty(self)` L128
  - `get_raw_materials(self)` — Retrieve raw materials and source warehouses for production orders. L137
  - `get_item_details(self)` L224
  - `get_bin_details(self)` L238
  - `get_purchase_details(self)` L257
  - `prepare_data(self)` L289
  - `update_raw_materials(self, data, key)` L313
  - `pick_materials_from_warehouses(self, args, order_data, warehouses)` L343
  - `get_args(self)` L378
  - `get_columns(self)` L390

### erpnext.manufacturing.report.quality_inspection_summary.quality_inspection_summary
- `execute(filters=None)` L11
- `get_data(filters)` L20
- `get_chart_data(periodic_data, columns)` L47
- `get_columns(filters)` L70

### erpnext.manufacturing.report.work_order_consumed_materials.work_order_consumed_materials
- `execute(filters=None)` L12
- `get_data(report_filters)` L22
- `get_allowed_companies()` L56
- `get_fields()` L61
- `get_filter_condition(report_filters)` L78
- `get_columns()` L94

### erpnext.manufacturing.report.work_order_stock_report.work_order_stock_report
- `execute(filters=None)` L13
- `get_item_list(wo_list, filters)` L20
- `get_actual_qty(item_code, warehouse)` L88
- `get_work_orders()` L103
- `get_columns()` L114

### erpnext.manufacturing.report.work_order_summary.work_order_summary
- `execute(filters=None)` L14
- `get_data(filters)` L28
- `get_chart_data(data, filters)` L82
- `get_chart_based_on_status(data)` L91
- `get_chart_based_on_age(data)` L113
- `get_chart_based_on_qty(data, filters)` L147
- `prepare_chart_data(data, filters)` L169
- `get_pending_qty(work_order)` L196
- `get_columns(filters)` L203
