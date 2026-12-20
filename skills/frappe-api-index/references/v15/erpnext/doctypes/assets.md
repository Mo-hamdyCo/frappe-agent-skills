# DocTypes: Assets
(`*` = mandatory, `→` = Link/Table target)

## Asset [is_submittable]
autoname=naming_series: title_field=asset_name
naming_series:Select(ACC-ASS-.YYYY.-), asset_name:Data*, item_code:Link→Item*, item_name:Read Only, asset_category:Link→Asset Category, asset_owner:Select(|Company|Supplier|Customer), asset_owner_company:Link→Company, supplier:Link→Supplier, customer:Link→Customer, image:Attach Image, company:Link→Company*, location:Link→Location*, custodian:Link→Employee, cost_center:Link→Cost Center, department:Link→Department, purchase_date:Date*, disposal_date:Date, journal_entry_for_scrap:Link→Journal Entry, gross_purchase_amount:Currency, available_for_use_date:Date, calculate_depreciation:Check, is_existing_asset:Check, opening_accumulated_depreciation:Currency, finance_books:Table→Asset Finance Book, depreciation_method:Select(|Straight Line|Double Declining Balance|Manual), value_after_depreciation:Currency, total_number_of_depreciations:Int, frequency_of_depreciation:Int, next_depreciation_date:Date, policy_number:Data, insurer:Data, insured_value:Data, insurance_start_date:Date, insurance_end_date:Date, comprehensive_insurance:Data, maintenance_required:Check, status:Select(Draft|Submitted|Cancelled|Partially Depreciated|Fully Depreciated|Sold|Scrapped|), booked_fixed_asset:Check, purchase_receipt:Link→Purchase Receipt, purchase_invoice:Link→Purchase Invoice, default_finance_book:Link→Finance Book, amended_from:Link→Asset, split_from:Link→Asset, asset_quantity:Int, depr_entry_posting_status:Select(|Successful|Failed), is_fully_depreciated:Check, is_composite_asset:Check, total_asset_cost:Currency, additional_asset_cost:Currency, value_adjustment_amount:Currency, purchase_amount:Currency, opening_number_of_booked_depreciations:Int, purchase_receipt_item:Data, purchase_invoice_item:Data

## Asset Activity
asset:Link→Asset*, subject:Small Text*, date:Datetime*, user:Link→User*

## Asset Capitalization [is_submittable]
autoname=naming_series: title_field=title
title:Data, target_item_code:Link→Item, target_item_name:Data, target_is_fixed_asset:Check, target_asset:Link→Asset, target_asset_name:Data, company:Link→Company*, posting_date:Date*, posting_time:Time*, set_posting_time:Check, naming_series:Select(ACC-ASC-.YYYY.-)*, amended_from:Link→Asset Capitalization, stock_items:Table→Asset Capitalization Stock Item, target_batch_no:Link→Batch, target_qty:Float, target_has_batch_no:Check, target_has_serial_no:Check, target_serial_no:Small Text, asset_items:Table→Asset Capitalization Asset Item, stock_items_total:Currency, asset_items_total:Currency, finance_book:Link→Finance Book, service_items:Table→Asset Capitalization Service Item, service_items_total:Currency, total_value:Currency, target_incoming_rate:Currency, cost_center:Link→Cost Center, project:Link→Project, target_fixed_asset_account:Link→Account, target_asset_location:Link→Location, capitalization_method:Select(|Create a new composite asset|Choose a WIP composite asset)

## Asset Capitalization Asset Item [istable]
asset:Link→Asset*, asset_name:Data, item_code:Link→Item*, item_name:Data, asset_value:Currency, fixed_asset_account:Link→Account, cost_center:Link→Cost Center, project:Link→Project, finance_book:Link→Finance Book, current_asset_value:Currency

## Asset Capitalization Service Item [istable]
item_code:Link→Item, item_name:Data, expense_account:Link→Account*, qty:Float, uom:Link→UOM, rate:Currency, amount:Currency, cost_center:Link→Cost Center

## Asset Capitalization Stock Item [istable]
warehouse:Link→Warehouse*, batch_no:Link→Batch, stock_qty:Float, stock_uom:Link→UOM*, valuation_rate:Currency, amount:Currency, serial_no:Text, item_code:Link→Item*, item_name:Data, actual_qty:Float, cost_center:Link→Cost Center, serial_and_batch_bundle:Link→Serial and Batch Bundle, use_serial_batch_fields:Check, purchase_receipt_item:Data

## Asset Category
autoname=field:asset_category_name
asset_category_name:Data*, finance_books:Table→Asset Finance Book, accounts:Table→Asset Category Account*, enable_cwip_accounting:Check, non_depreciable_category:Check

## Asset Category Account [istable]
company_name:Link→Company*, fixed_asset_account:Link→Account*, accumulated_depreciation_account:Link→Account, depreciation_expense_account:Link→Account, capital_work_in_progress_account:Link→Account

## Asset Depreciation Schedule [is_submittable]
autoname=naming_series:
asset:Link→Asset*, naming_series:Select(ACC-ADS-.YYYY.-), amended_from:Link→Asset Depreciation Schedule, finance_book:Link→Finance Book, depreciation_method:Select(|Straight Line|Double Declining Balance|Written Down Value|Manual), rate_of_depreciation:Percent, total_number_of_depreciations:Int, depreciation_schedule:Table→Depreciation Schedule, notes:Small Text, status:Select(Draft|Active|Cancelled), frequency_of_depreciation:Int, expected_value_after_useful_life:Currency, finance_book_id:Int, opening_accumulated_depreciation:Currency, gross_purchase_amount:Currency, opening_number_of_booked_depreciations:Int, daily_prorata_based:Check, shift_based:Check, company:Link→Company

## Asset Finance Book [istable]
finance_book:Link→Finance Book, depreciation_method:Select(|Straight Line|Double Declining Balance|Written Down Value|Manual)*, total_number_of_depreciations:Int*, frequency_of_depreciation:Int*, depreciation_start_date:Date, expected_value_after_useful_life:Currency, value_after_depreciation:Currency, value_adjustment_amount:Currency, rate_of_depreciation:Percent, is_rate_of_depreciation_entered:Check, salvage_value_percentage:Percent, daily_prorata_based:Check, shift_based:Check, total_number_of_booked_depreciations:Int

## Asset Maintenance
autoname=field:asset_name
asset_name:Link→Asset*, asset_category:Read Only, item_code:Read Only, item_name:Read Only, company:Link→Company*, maintenance_team:Link→Asset Maintenance Team*, maintenance_manager:Data, maintenance_manager_name:Read Only, asset_maintenance_tasks:Table→Asset Maintenance Task*

## Asset Maintenance Log [is_submittable]
autoname=naming_series:
asset_maintenance:Link→Asset Maintenance, naming_series:Select(ACC-AML-.YYYY.-)*, asset_name:Read Only, item_code:Read Only, item_name:Read Only, task:Link→Asset Maintenance Task, maintenance_type:Read Only, periodicity:Data, assign_to_name:Read Only, due_date:Date, completion_date:Date, maintenance_status:Select(Planned|Completed|Cancelled|Overdue)*, has_certificate:Check, certificate_attachement:Attach, description:Read Only, actions_performed:Text Editor, amended_from:Link→Asset Maintenance Log, task_name:Data, task_assignee_email:Data

## Asset Maintenance Task [istable]
maintenance_task:Data*, maintenance_type:Select(Preventive Maintenance|Calibration), maintenance_status:Select(Planned|Overdue|Cancelled)*, start_date:Date*, periodicity:Select(|Daily|Weekly|Monthly|Quarterly|Half-yearly|Yearly|2 Yearly|3 Yearly)*, end_date:Date, certificate_required:Check, assign_to:Link→User, assign_to_name:Read Only, next_due_date:Date, last_completion_date:Date, description:Text Editor

## Asset Maintenance Team
autoname=field:maintenance_team_name
maintenance_team_name:Data*, maintenance_manager:Link→User, maintenance_manager_name:Read Only, company:Link→Company*, maintenance_team_members:Table→Maintenance Team Member*

## Asset Movement [is_submittable]
autoname=format:ACC-ASM-{YYYY}-{#####}
company:Link→Company*, purpose:Select(|Issue|Receipt|Transfer|Transfer and Issue)*, transaction_date:Datetime*, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, amended_from:Link→Asset Movement, assets:Table→Asset Movement Item*

## Asset Movement Item [istable]
asset:Link→Asset*, asset_name:Data, source_location:Link→Location, target_location:Link→Location, from_employee:Link→Employee, to_employee:Link→Employee, company:Link→Company

## Asset Repair [is_submittable]
autoname=naming_series: title_field=asset_name
naming_series:Select(ACC-ASR-.YYYY.-)*, failure_date:Datetime*, completion_date:Datetime, repair_status:Select(Pending|Completed|Cancelled), description:Long Text, actions_performed:Long Text, downtime:Data, repair_cost:Currency, amended_from:Link→Asset Repair, asset:Link→Asset*, asset_name:Read Only, capitalize_repair_cost:Check, stock_items:Table→Asset Repair Consumed Item, cost_center:Link→Cost Center, project:Link→Project, stock_consumption:Check, total_repair_cost:Currency, increase_in_asset_life:Int, asset_value_updated:Check, purchase_invoice:Link→Purchase Invoice, company:Link→Company

## Asset Repair Consumed Item [istable]
valuation_rate:Currency, consumed_quantity:Data, total_value:Currency, serial_no:Small Text, item_code:Link→Item*, serial_and_batch_bundle:Link→Serial and Batch Bundle, warehouse:Link→Warehouse*, pick_serial_and_batch:Button

## Asset Shift Allocation [is_submittable]
autoname=naming_series:
amended_from:Link→Asset Shift Allocation, asset:Link→Asset*, finance_book:Link→Finance Book, previous_depreciation_schedule:Link→Asset Depreciation Schedule, depreciation_schedule:Table→Depreciation Schedule, naming_series:Select(ACC-ASA-.YYYY.-)*

## Asset Shift Factor
autoname=field:shift_name
shift_name:Data*, shift_factor:Float*, default:Check

## Asset Value Adjustment [is_submittable]
title_field=asset
company:Link→Company, asset:Link→Asset*, asset_category:Read Only, finance_book:Link→Finance Book, journal_entry:Link→Journal Entry, date:Date*, current_asset_value:Currency*, new_asset_value:Currency*, difference_amount:Currency, cost_center:Link→Cost Center, amended_from:Link→Asset Value Adjustment, difference_account:Link→Account*

## Depreciation Schedule [istable]
schedule_date:Date*, depreciation_amount:Currency*, accumulated_depreciation_amount:Currency, journal_entry:Link→Journal Entry, make_depreciation_entry:Button, shift:Link→Asset Shift Factor

## Linked Location [istable]
location:Link→Location*

## Location [is_tree]
autoname=field:location_name
location_name:Data*, parent_location:Link→Location, is_container:Check, is_group:Check, latitude:Float, longitude:Float, area:Float, area_uom:Link→UOM, location:Geolocation, lft:Int, rgt:Int, old_parent:Data

## Maintenance Team Member [istable]
autoname=hash
team_member:Link→User*, full_name:Data, maintenance_role:Link→Role*
