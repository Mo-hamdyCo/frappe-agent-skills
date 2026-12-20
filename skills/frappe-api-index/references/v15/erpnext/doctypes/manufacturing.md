# DocTypes: Manufacturing
(`*` = mandatory, `→` = Link/Table target)

## Blanket Order [is_submittable]
autoname=naming_series:
naming_series:Select(MFG-BLR-.YYYY.-)*, blanket_order_type:Select(|Selling|Purchasing)*, customer:Link→Customer, customer_name:Data, supplier:Link→Supplier, supplier_name:Data, from_date:Date*, to_date:Date*, company:Link→Company*, items:Table→Blanket Order Item*, amended_from:Link→Blanket Order, tc_name:Link→Terms and Conditions, terms:Text Editor, order_no:Data, order_date:Date

## Blanket Order Item [istable]
item_code:Link→Item*, item_name:Data, qty:Float, rate:Currency*, ordered_qty:Float, terms_and_conditions:Text, party_item_code:Data

## BOM [is_submittable]
item:Link→Item*, item_name:Data, image:Attach Image, uom:Link→UOM, quantity:Float*, is_active:Check, is_default:Check, with_operations:Check, inspection_required:Check, allow_alternative_item:Check, set_rate_of_sub_assembly_item_based_on_bom:Check, quality_inspection_template:Link→Quality Inspection Template, company:Link→Company*, transfer_material_against:Select(|Work Order|Job Card), conversion_rate:Float*, currency:Link→Currency*, rm_cost_as_per:Select(Valuation Rate|Last Purchase Rate|Price List), buying_price_list:Link→Price List, routing:Link→Routing, operations:Table→BOM Operation, items:Table→BOM Item*, scrap_items:Table→BOM Scrap Item, operating_cost:Currency, raw_material_cost:Currency, scrap_material_cost:Currency, base_operating_cost:Currency, base_raw_material_cost:Currency, base_scrap_material_cost:Currency, total_cost:Currency, base_total_cost:Currency, project:Link→Project, amended_from:Link→BOM, description:Small Text, exploded_items:Table→BOM Explosion Item, show_in_website:Check, route:Small Text, website_image:Attach Image, thumbnail:Data, web_long_description:Text Editor, show_items:Check, show_operations:Check, plc_conversion_rate:Float, price_list_currency:Link→Currency, has_variants:Check, process_loss_percentage:Percent, process_loss_qty:Float, fg_based_operating_cost:Check, operating_cost_per_bom_quantity:Currency, bom_creator:Link→BOM Creator, bom_creator_item:Data

## BOM Creator [is_submittable]
autoname=prompt
company:Link→Company*, rm_cost_as_per:Select(Valuation Rate|Last Purchase Rate|Price List)*, buying_price_list:Link→Price List, price_list_currency:Link→Currency, plc_conversion_rate:Float, currency:Link→Currency*, conversion_rate:Float, items:Table→BOM Creator Item, raw_material_cost:Currency, remarks:Text Editor, project:Link→Project, item_code:Link→Item*, qty:Float*, item_name:Data, uom:Link→UOM, item_group:Link→Item Group, amended_from:Link→BOM Creator, default_warehouse:Link→Warehouse, set_rate_based_on_warehouse:Check, status:Select(Draft|Submitted|In Progress|Completed|Failed|Cancelled), error_log:Text

## BOM Creator Item [istable]
item_code:Link→Item*, item_name:Data, item_group:Link→Item Group, fg_item:Link→Item*, source_warehouse:Link→Warehouse, is_expandable:Check, description:Small Text, qty:Float, rate:Currency, uom:Link→UOM, stock_qty:Float, conversion_factor:Float, stock_uom:Link→UOM, amount:Currency, do_not_explode:Check, bom_no:Link→BOM, instruction:Small Text, base_amount:Currency, base_rate:Currency, sourced_by_supplier:Check, fg_reference_id:Data, parent_row_no:Data, bom_created:Check, allow_alternative_item:Check

## BOM Explosion Item [istable]
autoname=hash
item_code:Link→Item, item_name:Data, source_warehouse:Link→Warehouse, operation:Link→Operation, description:Text Editor, image:Attach, image_view:Image, stock_qty:Float, rate:Currency, qty_consumed_per_unit:Float, stock_uom:Link→UOM, amount:Currency, include_item_in_manufacturing:Check, sourced_by_supplier:Check

## BOM Item [istable]
item_code:Link→Item*, item_name:Data, operation:Link→Operation, bom_no:Link→BOM, source_warehouse:Link→Warehouse, description:Text Editor, image:Attach, image_view:Image, qty:Float*, uom:Link→UOM*, stock_qty:Float, stock_uom:Link→UOM, conversion_factor:Float, rate:Currency*, base_rate:Currency, amount:Currency, base_amount:Currency, qty_consumed_per_unit:Float, allow_alternative_item:Check, include_item_in_manufacturing:Check, original_item:Link→Item, has_variants:Check, sourced_by_supplier:Check, do_not_explode:Check, is_stock_item:Check

## BOM Operation [istable]
operation:Link→Operation*, workstation:Link→Workstation, description:Text Editor, hour_rate:Currency, time_in_mins:Float*, fixed_time:Check, operating_cost:Currency, base_hour_rate:Currency, base_operating_cost:Currency, image:Attach, batch_size:Float, sequence_id:Int, cost_per_unit:Float, base_cost_per_unit:Float, set_cost_based_on_bom_qty:Check, workstation_type:Link→Workstation Type

## BOM Scrap Item [istable]
item_code:Link→Item*, item_name:Data, stock_qty:Float*, rate:Currency, amount:Currency, stock_uom:Link→UOM, base_rate:Currency, base_amount:Currency

## BOM Update Batch [istable]
autoname=hash
level:Int, batch_no:Int, boms_updated:Long Text, status:Select(Pending|Completed)

## BOM Update Log [is_submittable]
autoname=BOM-UPDT-LOG-.#####
current_bom:Link→BOM, new_bom:Link→BOM, update_type:Select(Replace BOM|Update Cost), status:Select(Queued|In Progress|Completed|Failed), amended_from:Link→BOM Update Log, error_log:Link→Error Log, processed_boms:Long Text, bom_batches:Table→BOM Update Batch, current_level:Int

## BOM Update Tool [issingle]
current_bom:Link→BOM*, new_bom:Link→BOM*, replace:Button, update_latest_price_in_all_boms:Button

## BOM Website Item [istable]
item_code:Link→Item, item_name:Data, description:Text Editor, qty:Float, website_image:Attach

## BOM Website Operation [istable]
operation:Link→Operation*, workstation:Link→Workstation, time_in_mins:Float*, website_image:Attach, thumbnail:Data

## Downtime Entry
autoname=naming_series: title_field=workstation
workstation:Link→Workstation*, from_time:Datetime*, to_time:Datetime*, operator:Link→Employee*, downtime:Float, stop_reason:Select(|Excessive machine set up time|Unplanned machine maintenance|On-machine press ch)*, remarks:Text, naming_series:Select(DT-)*

## Job Card [is_submittable]
autoname=naming_series: title_field=operation
work_order:Link→Work Order*, bom_no:Link→BOM, workstation:Link→Workstation*, operation:Link→Operation*, posting_date:Date, company:Link→Company*, for_quantity:Float, wip_warehouse:Link→Warehouse*, time_logs:Table→Job Card Time Log, total_completed_qty:Float, total_time_in_mins:Float, items:Table→Job Card Item, operation_id:Data, transferred_qty:Float, requested_qty:Float, project:Link→Project, remarks:Small Text, status:Select(Open|Work In Progress|Partially Transferred|Material Transferred|On Hold|Submitt), job_started:Check, started_time:Datetime, amended_from:Link→Job Card, naming_series:Select(PO-JOB.#####)*, production_item:Link→Item, barcode:Barcode, item_name:Read Only, current_time:Int, operation_row_number:Select, sequence_id:Int, quality_inspection:Link→Quality Inspection, sub_operations:Table→Job Card Operation, hour_rate:Currency, is_corrective_job_card:Check, for_job_card:Link→Job Card, for_operation:Link→Operation, employee:Table MultiSelect→Job Card Time Log, serial_no:Small Text, batch_no:Link→Batch, scrap_items:Table→Job Card Scrap Item, quality_inspection_template:Link→Quality Inspection Template, workstation_type:Link→Workstation Type, expected_start_date:Datetime, expected_end_date:Datetime, serial_and_batch_bundle:Link→Serial and Batch Bundle, process_loss_qty:Float, time_required:Float, scheduled_time_logs:Table→Job Card Scheduled Time, actual_start_date:Datetime, actual_end_date:Datetime

## Job Card Item [istable]
item_code:Link→Item*, source_warehouse:Link→Warehouse, uom:Link→UOM, item_name:Data, description:Text, required_qty:Float, allow_alternative_item:Check, item_group:Link→Item Group, stock_uom:Link→UOM, transferred_qty:Float

## Job Card Operation [istable]
status:Select(Complete|Pause|Pending|Work In Progress), completed_time:Data, sub_operation:Link→Operation, completed_qty:Float

## Job Card Scheduled Time [istable]
from_time:Datetime, to_time:Datetime, time_in_mins:Float

## Job Card Scrap Item [istable]
item_code:Link→Item*, item_name:Data, description:Small Text, stock_qty:Float*, stock_uom:Link→UOM

## Job Card Time Log [istable]
from_time:Datetime, to_time:Datetime, time_in_mins:Float, completed_qty:Float, employee:Link→Employee, operation:Link→Operation

## Manufacturing Settings [issingle]
allow_overtime:Check, allow_production_on_holidays:Check, capacity_planning_for_days:Int, mins_between_operations:Int, overproduction_percentage_for_sales_order:Percent, overproduction_percentage_for_work_order:Percent, backflush_raw_materials_based_on:Select(BOM|Material Transferred for Manufacture), material_consumption:Check, update_bom_costs_automatically:Check, default_wip_warehouse:Link→Warehouse, default_fg_warehouse:Link→Warehouse, disable_capacity_planning:Check, default_scrap_warehouse:Link→Warehouse, make_serial_no_batch_from_work_order:Check, add_corrective_operation_cost_in_finished_good_valuation:Check, job_card_excess_transfer:Check, get_rm_cost_from_consumption_entry:Check, validate_components_quantities_per_bom:Check, set_op_cost_and_scrap_from_sub_assemblies:Check, enforce_time_logs:Check, allow_editing_of_items_and_quantities_in_work_order:Check

## Material Request Plan Item [istable]
item_code:Link→Item*, item_name:Data, warehouse:Link→Warehouse*, material_request_type:Select(|Purchase|Material Transfer|Material Issue|Manufacture|Customer Provided), quantity:Float*, projected_qty:Float, actual_qty:Float, min_order_qty:Float, sales_order:Link→Sales Order, main_item_code:Data, requested_qty:Float, description:Text Editor, uom:Link→UOM, from_warehouse:Link→Warehouse, safety_stock:Float, ordered_qty:Float, reserved_qty_for_production:Float, required_bom_qty:Float, conversion_factor:Float, schedule_date:Date

## Operation
autoname=Prompt
workstation:Link→Workstation, description:Text, sub_operations:Table→Sub Operation, total_operation_time:Float, batch_size:Int, create_job_card_based_on_batch_size:Check, is_corrective_operation:Check, quality_inspection_template:Link→Quality Inspection Template

## Plant Floor
autoname=field:floor_name
floor_name:Data, warehouse:Link→Warehouse, company:Link→Company

## Production Plan [is_submittable]
autoname=naming_series:
naming_series:Select(MFG-PP-.YYYY.-)*, company:Link→Company*, get_items_from:Select(|Sales Order|Material Request), posting_date:Date*, item_code:Link→Item, customer:Link→Customer, warehouse:Link→Warehouse, project:Link→Project, from_date:Date, to_date:Date, get_sales_orders:Button, sales_orders:Table→Production Plan Sales Order, get_material_request:Button, material_requests:Table→Production Plan Material Request, get_items:Button, po_items:Table→Production Plan Item*, include_non_stock_items:Check, include_subcontracted_items:Check, ignore_existing_ordered_qty:Check, download_materials_required:Button, get_items_for_mr:Button, mr_items:Table→Material Request Plan Item, total_planned_qty:Float, total_produced_qty:Float, status:Select(|Draft|Submitted|Not Started|In Process|Completed|Closed|Cancelled|Material Requ), amended_from:Link→Production Plan, for_warehouse:Link→Warehouse, warehouses:Table MultiSelect→Production Plan Material Request Warehouse, sales_order_status:Select(|To Deliver and Bill|To Bill|To Deliver), include_safety_stock:Check, combine_items:Check, prod_plan_references:Table→Production Plan Item Reference, sub_assembly_items:Table→Production Plan Sub Assembly Item, get_sub_assembly_items:Button, from_delivery_date:Date, to_delivery_date:Date, combine_sub_items:Check, transfer_materials:Button, skip_available_sub_assembly_item:Check, sub_assembly_warehouse:Link→Warehouse, consider_minimum_order_qty:Check

## Production Plan Item [istable]
autoname=hash
include_exploded_items:Check, item_code:Link→Item*, bom_no:Link→BOM*, planned_qty:Float*, warehouse:Link→Warehouse, planned_start_date:Datetime*, pending_qty:Float, ordered_qty:Float, produced_qty:Float, description:Text Editor, stock_uom:Link→UOM*, sales_order:Link→Sales Order, sales_order_item:Data, material_request:Link→Material Request, material_request_item:Data, product_bundle_item:Link→Item, item_reference:Data, temporary_name:Data

## Production Plan Item Reference [istable]
sales_order:Link→Sales Order, sales_order_item:Data, qty:Data, item_reference:Data

## Production Plan Material Request [istable]
autoname=hash
material_request:Link→Material Request*, material_request_date:Date

## Production Plan Material Request Warehouse [istable]
warehouse:Link→Warehouse

## Production Plan Sales Order [istable]
autoname=hash
sales_order:Link→Sales Order*, sales_order_date:Date, customer:Link→Customer, grand_total:Currency

## Production Plan Sub Assembly Item [istable]
item_name:Data, qty:Float, purchase_order:Link→Purchase Order, received_qty:Float, bom_no:Link→BOM, production_plan_item:Data, parent_item_code:Link→Item, bom_level:Int, uom:Link→UOM, stock_uom:Link→UOM, description:Small Text, production_item:Link→Item, indent:Int, fg_warehouse:Link→Warehouse, type_of_manufacturing:Select(In House|Subcontract|Material Request), supplier:Link→Supplier, schedule_date:Datetime, actual_qty:Float, projected_qty:Float, wo_produced_qty:Float, ordered_qty:Float, sales_order:Link→Sales Order, sales_order_item:Data

## Routing
autoname=field:routing_name
routing_name:Data, disabled:Check, operations:Table→BOM Operation

## Sub Operation [istable]
operation:Link→Operation*, time_in_mins:Float, description:Small Text

## Work Order [is_submittable]
autoname=naming_series: title_field=production_item
naming_series:Select(MFG-WO-.YYYY.-)*, status:Select(|Draft|Submitted|Not Started|In Process|Completed|Stopped|Closed|Cancelled)*, production_item:Link→Item*, item_name:Data, image:Attach Image, bom_no:Link→BOM*, allow_alternative_item:Check, use_multi_level_bom:Check, skip_transfer:Check, company:Link→Company*, qty:Float*, material_transferred_for_manufacturing:Float, produced_qty:Float, sales_order:Link→Sales Order, project:Link→Project, from_wip_warehouse:Check, wip_warehouse:Link→Warehouse, fg_warehouse:Link→Warehouse*, scrap_warehouse:Link→Warehouse, required_items:Table→Work Order Item, planned_start_date:Datetime*, actual_start_date:Datetime, planned_end_date:Datetime, actual_end_date:Datetime, expected_delivery_date:Date, transfer_material_against:Select(|Work Order|Job Card), operations:Table→Work Order Operation, planned_operating_cost:Currency, actual_operating_cost:Currency, additional_operating_cost:Currency, total_operating_cost:Currency, description:Small Text, stock_uom:Link→UOM, material_request:Link→Material Request, material_request_item:Data, sales_order_item:Data, production_plan:Link→Production Plan, production_plan_item:Data, product_bundle_item:Link→Item, amended_from:Link→Work Order, update_consumed_material_cost_in_project:Check, source_warehouse:Link→Warehouse, lead_time:Float, has_serial_no:Check, has_batch_no:Check, batch_size:Float, corrective_operation_cost:Currency, production_plan_sub_assembly_item:Data, process_loss_qty:Float, disassembled_qty:Float

## Work Order Item [istable]
operation:Link→Operation, item_code:Link→Item, source_warehouse:Link→Warehouse, item_name:Data, description:Text, required_qty:Float, transferred_qty:Float, allow_alternative_item:Check, include_item_in_manufacturing:Check, consumed_qty:Float, available_qty_at_source_warehouse:Float, available_qty_at_wip_warehouse:Float, rate:Currency, amount:Currency, returned_qty:Float, stock_uom:Link→UOM

## Work Order Operation [istable]
operation:Link→Operation*, bom:Link→BOM, description:Text Editor, completed_qty:Float, status:Select(Pending|Work in Progress|Completed), workstation:Link→Workstation, planned_start_time:Datetime, planned_end_time:Datetime, time_in_mins:Float*, hour_rate:Float, planned_operating_cost:Currency, actual_start_time:Datetime, actual_end_time:Datetime, actual_operation_time:Float, actual_operating_cost:Currency, batch_size:Float, sequence_id:Int, workstation_type:Link→Workstation Type, process_loss_qty:Float

## Workstation
autoname=field:workstation_name
workstation_name:Data*, description:Text, hour_rate_electricity:Currency, hour_rate_consumable:Currency, hour_rate_rent:Currency, hour_rate_labour:Currency, hour_rate:Currency, working_hours:Table→Workstation Working Hour, holiday_list:Link→Holiday List, production_capacity:Int*, workstation_type:Link→Workstation Type, plant_floor:Link→Plant Floor, status:Select(Production|Off|Idle|Problem|Maintenance|Setup), on_status_image:Attach Image, off_status_image:Attach Image, warehouse:Link→Warehouse, total_working_hours:Float

## Workstation Type
autoname=field:workstation_type
workstation_type:Data*, hour_rate_electricity:Currency, hour_rate_consumable:Currency, hour_rate_rent:Currency, hour_rate_labour:Currency, hour_rate:Currency, description:Small Text

## Workstation Working Hour [istable]
start_time:Time*, end_time:Time*, enabled:Check, hours:Float
