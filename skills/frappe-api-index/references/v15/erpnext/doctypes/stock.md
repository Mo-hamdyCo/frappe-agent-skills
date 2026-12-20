# DocTypes: Stock
(`*` = mandatory, `→` = Link/Table target)

## Batch
autoname=field:batch_id title_field=batch_id
disabled:Check, batch_id:Data*, item:Link→Item*, image:Attach Image, parent_batch:Link→Batch, manufacturing_date:Date, expiry_date:Date, supplier:Link→Supplier, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, description:Small Text, item_name:Data, batch_qty:Float, stock_uom:Link→UOM, qty_to_produce:Float, produced_qty:Float, use_batchwise_valuation:Check, allow_negative_stock_for_batch:Check

## Bin
autoname=hash
warehouse:Link→Warehouse*, item_code:Link→Item*, reserved_qty:Float, actual_qty:Float, ordered_qty:Float, indented_qty:Float, planned_qty:Float, projected_qty:Float, reserved_qty_for_production:Float, reserved_qty_for_sub_contract:Float, stock_uom:Link→UOM, valuation_rate:Float, stock_value:Float, reserved_qty_for_production_plan:Float, reserved_stock:Float

## Closing Stock Balance [is_submittable]
autoname=naming_series:
naming_series:Select(CBAL-.#####), company:Link→Company, status:Select(Draft|Queued|In Progress|Completed|Failed|Canceled), from_date:Date, to_date:Date, item_code:Link→Item, item_group:Link→Item Group, warehouse:Link→Warehouse, warehouse_type:Link→Warehouse Type, amended_from:Link→Closing Stock Balance, include_uom:Link→UOM

## Customs Tariff Number
autoname=field:tariff_number
tariff_number:Data*, description:Data

## Delivery Note [is_submittable]
autoname=naming_series: title_field=title
title:Data, naming_series:Select(MAT-DN-.YYYY.-|MAT-DN-RET-.YYYY.-)*, customer:Link→Customer*, customer_name:Data, amended_from:Link→Delivery Note, company:Link→Company*, posting_date:Date*, posting_time:Time*, set_posting_time:Check, is_return:Check, issue_credit_note:Check, return_against:Link→Delivery Note, po_no:Small Text, po_date:Date, shipping_address_name:Link→Address, shipping_address:Small Text, contact_person:Link→Contact, contact_display:Small Text, contact_mobile:Small Text, contact_email:Data, customer_address:Link→Address, tax_id:Data, address_display:Small Text, company_address:Link→Address, company_address_display:Small Text, currency:Link→Currency*, conversion_rate:Float*, selling_price_list:Link→Price List*, price_list_currency:Link→Currency*, plc_conversion_rate:Float*, ignore_pricing_rule:Check, set_warehouse:Link→Warehouse, scan_barcode:Data, items:Table→Delivery Note Item*, pricing_rules:Table→Pricing Rule Detail, packed_items:Table→Packed Item, total_qty:Float, base_total:Currency, base_net_total:Currency, total:Currency, net_total:Currency, total_net_weight:Float, tax_category:Link→Tax Category, shipping_rule:Link→Shipping Rule, taxes_and_charges:Link→Sales Taxes and Charges Template, taxes:Table→Sales Taxes and Charges, other_charges_calculation:Text Editor, base_total_taxes_and_charges:Currency, total_taxes_and_charges:Currency, apply_discount_on:Select(|Grand Total|Net Total), base_discount_amount:Currency, additional_discount_percentage:Float, discount_amount:Currency, base_grand_total:Currency, base_rounding_adjustment:Currency, base_rounded_total:Currency, base_in_words:Data, grand_total:Currency, rounding_adjustment:Currency, rounded_total:Currency, in_words:Data, tc_name:Link→Terms and Conditions, terms:Text Editor, transporter:Link→Supplier, driver:Link→Driver, lr_no:Data, vehicle_no:Data, transporter_name:Data, driver_name:Data, lr_date:Date, project:Link→Project, campaign:Link→Campaign, source:Link→Lead Source, per_billed:Percent, customer_group:Link→Customer Group, territory:Link→Territory, letter_head:Link→Letter Head, select_print_heading:Link→Print Heading, language:Data, print_without_amount:Check, group_same_items:Check, status:Select(|Draft|To Bill|Partially Billed|Completed|Return|Return Issued|Cancelled|Closed)*, per_installed:Percent, installation_status:Select, excise_page:Data, instructions:Text, auto_repeat:Link→Auto Repeat, sales_partner:Link→Sales Partner, commission_rate:Float, total_commission:Currency, sales_team:Table→Sales Team, is_internal_customer:Check, inter_company_reference:Link→Purchase Receipt, per_returned:Percent, set_target_warehouse:Link→Warehouse, represents_company:Link→Company, disable_rounded_total:Check, dispatch_address_name:Link→Address, dispatch_address:Small Text, amount_eligible_for_commission:Currency, cost_center:Link→Cost Center, incoterm:Link→Incoterm, named_place:Data, company_contact_person:Link→Contact, last_scanned_warehouse:Data

## Delivery Note Item [istable]
autoname=hash
barcode:Data, item_code:Link→Item*, item_name:Data*, customer_item_code:Data, description:Text Editor, image:Attach, image_view:Image, qty:Float*, stock_uom:Link→UOM*, uom:Link→UOM*, conversion_factor:Float*, stock_qty:Float, price_list_rate:Currency, base_price_list_rate:Currency, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_with_margin:Currency, discount_percentage:Float, discount_amount:Currency, base_rate_with_margin:Currency, rate:Currency, amount:Currency, base_rate:Currency, base_amount:Currency, pricing_rules:Small Text, is_free_item:Check, net_rate:Currency, net_amount:Currency, base_net_rate:Currency, base_net_amount:Currency, weight_per_unit:Float, total_weight:Float, weight_uom:Link→UOM, warehouse:Link→Warehouse, target_warehouse:Link→Warehouse, quality_inspection:Link→Quality Inspection, actual_qty:Float, actual_batch_qty:Float, item_group:Link→Item Group, brand:Link→Brand, item_tax_rate:Small Text, expense_account:Link→Account, item_tax_template:Link→Item Tax Template, cost_center:Link→Cost Center, allow_zero_valuation_rate:Check, against_sales_order:Link→Sales Order, against_sales_invoice:Link→Sales Invoice, so_detail:Data, si_detail:Data, installed_qty:Float, billed_amt:Currency, page_break:Check, project:Link→Project, dn_detail:Data, returned_qty:Float, incoming_rate:Currency, stock_uom_rate:Currency, grant_commission:Check, pick_list_item:Data, purchase_order:Link→Purchase Order, purchase_order_item:Data, has_item_scanned:Check, material_request:Link→Material Request, material_request_item:Data, received_qty:Float, packed_qty:Float, serial_and_batch_bundle:Link→Serial and Batch Bundle, pick_serial_and_batch:Button, serial_no:Text, batch_no:Link→Batch, use_serial_batch_fields:Check, distributed_discount_amount:Currency, mapped_additional_discount_amount:Currency, company_total_stock:Float, against_pick_list:Link→Pick List

## Delivery Settings [issingle]
dispatch_template:Link→Email Template, dispatch_attachment:Link→Print Format, send_with_attachment:Check, stop_delay:Int

## Delivery Stop [istable]
customer:Link→Customer, address:Link→Address*, locked:Check, customer_address:Small Text, visited:Check, delivery_note:Link→Delivery Note, grand_total:Currency, contact:Link→Contact, email_sent_to:Data, customer_contact:Small Text, distance:Float, estimated_arrival:Datetime, lat:Float, uom:Link→UOM, lng:Float, details:Text Editor

## Delivery Trip [is_submittable]
autoname=naming_series: title_field=driver_name
naming_series:Select(MAT-DT-.YYYY.-), company:Link→Company*, email_notification_sent:Check, driver:Link→Driver, driver_name:Data, total_distance:Float, uom:Link→UOM, vehicle:Link→Vehicle*, departure_time:Datetime*, delivery_stops:Table→Delivery Stop*, calculate_arrival_time:Button, optimize_route:Button, status:Select(Draft|Scheduled|In Transit|Completed|Cancelled), amended_from:Link→Delivery Trip, driver_address:Link→Address, driver_email:Data, employee:Link→Employee

## Inventory Dimension
autoname=field:dimension_name
reference_document:Link→DocType*, dimension_name:Data*, document_type:Link→DocType, istable:Check, condition:Code, apply_to_all_doctypes:Check, target_fieldname:Data, source_fieldname:Data, type_of_transaction:Select(|Inward|Outward|Both), fetch_from_parent:Select, mandatory_depends_on:Small Text, reqd:Check, validate_negative_stock:Check

## Item
autoname=field:item_code title_field=item_name
naming_series:Select(STO-ITEM-.YYYY.-), item_code:Data*, variant_of:Link→Item, item_name:Data, item_group:Link→Item Group*, stock_uom:Link→UOM*, disabled:Check, allow_alternative_item:Check, is_stock_item:Check, include_item_in_manufacturing:Check, opening_stock:Float, valuation_rate:Currency, standard_rate:Currency, is_fixed_asset:Check, asset_category:Link→Asset Category, asset_naming_series:Select, image:Attach Image, brand:Link→Brand, description:Text Editor, barcodes:Table→Item Barcode, shelf_life_in_days:Int, end_of_life:Date, default_material_request_type:Select(Purchase|Material Transfer|Material Issue|Manufacture|Customer Provided), valuation_method:Select(|FIFO|Moving Average|LIFO), warranty_period:Data, weight_per_unit:Float, weight_uom:Link→UOM, reorder_levels:Table→Item Reorder, uoms:Table→UOM Conversion Detail, has_batch_no:Check, create_new_batch:Check, batch_number_series:Data, has_expiry_date:Check, retain_sample:Check, sample_quantity:Int, has_serial_no:Check, serial_no_series:Data, has_variants:Check, variant_based_on:Select(Item Attribute|Manufacturer), attributes:Table→Item Variant Attribute, item_defaults:Table→Item Default, is_purchase_item:Check, purchase_uom:Link→UOM, min_order_qty:Float, safety_stock:Float, lead_time_days:Int, last_purchase_rate:Float, is_customer_provided_item:Check, customer:Link→Customer, delivered_by_supplier:Check, supplier_items:Table→Item Supplier, country_of_origin:Link→Country, customs_tariff_number:Link→Customs Tariff Number, sales_uom:Link→UOM, is_sales_item:Check, max_discount:Float, enable_deferred_revenue:Check, no_of_months:Int, enable_deferred_expense:Check, no_of_months_exp:Int, customer_items:Table→Item Customer Detail, taxes:Table→Item Tax, inspection_required_before_purchase:Check, inspection_required_before_delivery:Check, quality_inspection_template:Link→Quality Inspection Template, default_bom:Link→BOM, is_sub_contracted_item:Check, customer_code:Small Text, total_projected_qty:Float, over_delivery_receipt_allowance:Float, over_billing_allowance:Float, auto_create_assets:Check, default_item_manufacturer:Link→Manufacturer, default_manufacturer_part_no:Data, grant_commission:Check, is_grouped_asset:Check, allow_negative_stock:Check

## Item Alternative
title_field=item_code
item_code:Link→Item*, alternative_item_code:Link→Item*, two_way:Check, item_name:Read Only, alternative_item_name:Read Only

## Item Attribute
autoname=field:attribute_name
attribute_name:Data*, numeric_values:Check, from_range:Float, increment:Float, to_range:Float, item_attribute_values:Table→Item Attribute Value, disabled:Check

## Item Attribute Value [istable]
attribute_value:Data*, abbr:Data*

## Item Barcode [istable]
autoname=hash
barcode:Data*, barcode_type:Select(|EAN|UPC-A|CODE-39|EAN-12|EAN-8|GS1|GTIN|ISBN|ISBN-10|ISBN-13|ISSN|JAN|PZN|UPC), uom:Link→UOM

## Item Customer Detail [istable]
autoname=hash
customer_name:Link→Customer, customer_group:Link→Customer Group, ref_code:Data*

## Item Default [istable]
company:Link→Company*, default_warehouse:Link→Warehouse, default_price_list:Link→Price List, buying_cost_center:Link→Cost Center, default_supplier:Link→Supplier, expense_account:Link→Account, selling_cost_center:Link→Cost Center, income_account:Link→Account, default_discount_account:Link→Account, default_provisional_account:Link→Account, deferred_expense_account:Link→Account, deferred_revenue_account:Link→Account

## Item Manufacturer
title_field=item_code
manufacturer:Link→Manufacturer*, manufacturer_part_no:Data*, item_code:Link→Item*, item_name:Data, description:Small Text, is_default:Check

## Item Price
autoname=hash title_field=item_name
item_code:Link→Item*, uom:Link→UOM*, packing_unit:Int, item_name:Data, brand:Link→Brand, item_description:Text Editor, price_list:Link→Price List*, customer:Link→Customer, supplier:Link→Supplier, buying:Check, selling:Check, currency:Link→Currency, price_list_rate:Currency*, valid_from:Date, lead_time_days:Int, valid_upto:Date, note:Text, reference:Data, batch_no:Link→Batch

## Item Quality Inspection Parameter [istable]
autoname=hash
specification:Link→Quality Inspection Parameter*, value:Data, acceptance_formula:Code, formula_based_criteria:Check, min_value:Float, max_value:Float, numeric:Check, parameter_group:Link→Quality Inspection Parameter Group

## Item Reorder [istable]
autoname=hash
warehouse_group:Link→Warehouse, warehouse:Link→Warehouse*, warehouse_reorder_level:Float, warehouse_reorder_qty:Float, material_request_type:Select(Purchase|Transfer|Material Issue|Manufacture)*

## Item Supplier [istable]
supplier:Link→Supplier*, supplier_part_no:Data

## Item Tax [istable]
item_tax_template:Link→Item Tax Template*, tax_category:Link→Tax Category, valid_from:Date, maximum_net_rate:Float, minimum_net_rate:Float

## Item Variant [istable]
item_attribute:Link→Item Attribute*, item_attribute_value:Data*

## Item Variant Attribute [istable]
variant_of:Link→Item, attribute:Link→Item Attribute*, attribute_value:Data, numeric_values:Check, from_range:Float, increment:Float, to_range:Float, disabled:Check

## Item Variant Settings [issingle]
do_not_update_variants:Check, allow_rename_attribute_value:Check, fields:Table→Variant Field

## Item Website Specification [istable]
label:Data, description:Text Editor

## Landed Cost Item [istable]
item_code:Link→Item*, description:Text Editor*, receipt_document_type:Select(Purchase Invoice|Purchase Receipt), receipt_document:Dynamic Link→receipt_document_type, qty:Float, rate:Currency, amount:Currency*, applicable_charges:Currency, purchase_receipt_item:Data, cost_center:Link→Cost Center, is_fixed_asset:Check

## Landed Cost Purchase Receipt [istable]
receipt_document_type:Select(|Purchase Invoice|Purchase Receipt)*, receipt_document:Dynamic Link→receipt_document_type*, supplier:Link→Supplier, posting_date:Date, grand_total:Currency

## Landed Cost Taxes and Charges [istable]
description:Small Text*, amount:Currency*, expense_account:Link→Account, account_currency:Link→Currency, exchange_rate:Float, base_amount:Currency, has_corrective_cost:Check, has_operating_cost:Check, operation_id:Data, qty:Float, subcontracting_order_cost:Data

## Landed Cost Voucher [is_submittable]
autoname=naming_series:
naming_series:Select(MAT-LCV-.YYYY.-)*, company:Link→Company*, purchase_receipts:Table→Landed Cost Purchase Receipt*, get_items_from_purchase_receipts:Button, items:Table→Landed Cost Item*, taxes:Table→Landed Cost Taxes and Charges*, total_taxes_and_charges:Currency*, distribute_charges_based_on:Select(Qty|Amount|Distribute Manually)*, amended_from:Link→Landed Cost Voucher, posting_date:Date*

## Manufacturer
autoname=field:short_name title_field=short_name
short_name:Data*, full_name:Data, website:Data, country:Link→Country, logo:Attach Image, notes:Small Text

## Material Request [is_submittable]
autoname=naming_series: title_field=title
naming_series:Select(MAT-MR-.YYYY.-)*, title:Data, material_request_type:Select(Purchase|Material Transfer|Material Issue|Manufacture|Customer Provided)*, customer:Link→Customer, schedule_date:Date, company:Link→Company*, amended_from:Link→Material Request, scan_barcode:Data, items:Table→Material Request Item*, transaction_date:Date*, status:Select(|Draft|Submitted|Stopped|Cancelled|Pending|Partially Ordered|Partially Received|), per_ordered:Percent, per_received:Percent, letter_head:Link→Letter Head, select_print_heading:Link→Print Heading, tc_name:Link→Terms and Conditions, terms:Text Editor, job_card:Link→Job Card, set_warehouse:Link→Warehouse, set_from_warehouse:Link→Warehouse, transfer_status:Select(|Not Started|In Transit|Completed), work_order:Link→Work Order, buying_price_list:Link→Price List, last_scanned_warehouse:Data

## Material Request Item [istable]
autoname=hash
item_code:Link→Item*, item_name:Data, description:Text Editor, image:Attach Image, qty:Float*, uom:Link→UOM*, conversion_factor:Float*, stock_uom:Link→UOM*, warehouse:Link→Warehouse, schedule_date:Date*, rate:Currency, amount:Currency, stock_qty:Float, item_group:Link→Item Group, brand:Link→Brand, lead_time_date:Date, sales_order:Link→Sales Order, sales_order_item:Data, project:Link→Project, production_plan:Link→Production Plan, material_request_plan_item:Data, min_order_qty:Float, projected_qty:Float, actual_qty:Float, ordered_qty:Float, expense_account:Link→Account, cost_center:Link→Cost Center, page_break:Check, received_qty:Float, manufacturer:Link→Manufacturer, manufacturer_part_no:Data, from_warehouse:Link→Warehouse, bom_no:Link→BOM, job_card_item:Data, wip_composite_asset:Link→Asset, price_list_rate:Currency

## Packed Item [istable]
parent_item:Link→Item, item_code:Link→Item, item_name:Data, description:Text Editor, warehouse:Link→Warehouse, target_warehouse:Link→Warehouse, qty:Float, serial_no:Text, batch_no:Link→Batch, actual_qty:Float, projected_qty:Float, uom:Link→UOM, page_break:Check, prevdoc_doctype:Data, parent_detail_docname:Data, actual_batch_qty:Float, incoming_rate:Currency, conversion_factor:Float, rate:Currency, ordered_qty:Float, picked_qty:Float, packed_qty:Float, received_qty:Float, serial_and_batch_bundle:Link→Serial and Batch Bundle, pick_serial_and_batch:Button, use_serial_batch_fields:Check, delivered_by_supplier:Check

## Packing Slip [is_submittable]
autoname=MAT-PAC-.YYYY.-.#####
delivery_note:Link→Delivery Note*, naming_series:Select(MAT-PAC-.YYYY.-)*, from_case_no:Int*, to_case_no:Int, items:Table→Packing Slip Item*, net_weight_pkg:Float, net_weight_uom:Link→UOM, gross_weight_pkg:Float, gross_weight_uom:Link→UOM, letter_head:Link→Letter Head, amended_from:Link→Packing Slip

## Packing Slip Item [istable]
autoname=hash
item_code:Link→Item*, item_name:Data, batch_no:Link→Batch, description:Text Editor, qty:Float*, net_weight:Float, stock_uom:Link→UOM, weight_uom:Link→UOM, page_break:Check, dn_detail:Data, pi_detail:Data

## Pick List [is_submittable]
autoname=naming_series:
company:Link→Company*, parent_warehouse:Link→Warehouse, customer:Link→Customer, work_order:Link→Work Order, locations:Table→Pick List Item, for_qty:Float, amended_from:Link→Pick List, purpose:Select(Material Transfer for Manufacture|Material Transfer|Delivery), material_request:Link→Material Request, get_item_locations:Button, naming_series:Select(STO-PICK-.YYYY.-)*, group_same_items:Check, scan_barcode:Data, scan_mode:Check, prompt_qty:Check, customer_name:Data, status:Select(Draft|Open|Partly Delivered|Partially Transferred|Completed|Cancelled)*, consider_rejected_warehouses:Check, pick_manually:Check, ignore_pricing_rule:Check, delivery_status:Select(Not Delivered|Fully Delivered|Partly Delivered), per_delivered:Percent

## Pick List Item [istable]
qty:Float*, picked_qty:Float, warehouse:Link→Warehouse, item_name:Data, description:Text, serial_no:Small Text, batch_no:Link→Batch, stock_uom:Link→UOM, uom:Link→UOM, conversion_factor:Float, stock_qty:Float, item_code:Link→Item*, sales_order:Link→Sales Order, sales_order_item:Data, material_request:Link→Material Request, material_request_item:Data, item_group:Data, product_bundle_item:Data, serial_and_batch_bundle:Link→Serial and Batch Bundle, pick_serial_and_batch:Button, stock_reserved_qty:Float, use_serial_batch_fields:Check, delivered_qty:Float, transferred_qty:Float, actual_qty:Float, company_total_stock:Float

## Price List
autoname=field:price_list_name
enabled:Check, price_list_name:Data*, currency:Link→Currency*, buying:Check, selling:Check, price_not_uom_dependent:Check, countries:Table→Price List Country

## Price List Country [istable]
country:Link→Country*

## Purchase Receipt [is_submittable]
autoname=naming_series: title_field=title
title:Data, naming_series:Select(MAT-PRE-.YYYY.-|MAT-PR-RET-.YYYY.-)*, supplier:Link→Supplier*, supplier_name:Data, supplier_delivery_note:Data, posting_date:Date*, posting_time:Time*, set_posting_time:Check, company:Link→Company*, is_return:Check, return_against:Link→Purchase Receipt, supplier_address:Link→Address, contact_person:Link→Contact, address_display:Small Text, contact_display:Small Text, contact_mobile:Small Text, contact_email:Small Text, shipping_address:Link→Address, shipping_address_display:Small Text, currency:Link→Currency*, conversion_rate:Float*, use_transaction_date_exchange_rate:Check, buying_price_list:Link→Price List, price_list_currency:Link→Currency, plc_conversion_rate:Float, ignore_pricing_rule:Check, set_warehouse:Link→Warehouse, rejected_warehouse:Link→Warehouse, is_subcontracted:Check, supplier_warehouse:Link→Warehouse, items:Table→Purchase Receipt Item*, pricing_rules:Table→Pricing Rule Detail, get_current_stock:Button, supplied_items:Table→Purchase Receipt Item Supplied, total_qty:Float, base_total:Currency, base_net_total:Currency*, total:Currency, net_total:Currency, total_net_weight:Float, tax_category:Link→Tax Category, shipping_rule:Link→Shipping Rule, taxes_and_charges:Link→Purchase Taxes and Charges Template, taxes:Table→Purchase Taxes and Charges, other_charges_calculation:Text Editor, base_taxes_and_charges_added:Currency, base_taxes_and_charges_deducted:Currency, base_total_taxes_and_charges:Currency, taxes_and_charges_added:Currency, taxes_and_charges_deducted:Currency, total_taxes_and_charges:Currency, apply_discount_on:Select(|Grand Total|Net Total), base_discount_amount:Currency, additional_discount_percentage:Float, discount_amount:Currency, base_grand_total:Currency, base_rounding_adjustment:Currency, base_in_words:Data, base_rounded_total:Currency, grand_total:Currency, rounding_adjustment:Currency, rounded_total:Currency, in_words:Data, disable_rounded_total:Check, tc_name:Link→Terms and Conditions, terms:Text Editor, status:Select(|Draft|Partly Billed|To Bill|Completed|Return|Return Issued|Cancelled|Closed)*, amended_from:Link→Purchase Receipt, range:Data, project:Link→Project, per_billed:Percent, auto_repeat:Link→Auto Repeat, letter_head:Link→Letter Head, select_print_heading:Link→Print Heading, language:Data, group_same_items:Check, instructions:Small Text, remarks:Small Text, transporter_name:Data, lr_no:Data, lr_date:Date, is_internal_supplier:Check, inter_company_reference:Link→Delivery Note, scan_barcode:Data, billing_address:Link→Address, billing_address_display:Small Text, apply_putaway_rule:Check, per_returned:Percent, set_from_warehouse:Link→Warehouse, represents_company:Link→Company, cost_center:Link→Cost Center, is_old_subcontracting_flow:Check, incoterm:Link→Incoterm, named_place:Data, subcontracting_receipt:Link→Subcontracting Receipt, tax_withholding_net_total:Currency, base_tax_withholding_net_total:Currency, dispatch_address:Link→Address, dispatch_address_display:Text Editor, last_scanned_warehouse:Data

## Purchase Receipt Item [istable]
autoname=hash
barcode:Data, item_code:Link→Item*, supplier_part_no:Data, item_name:Data*, description:Text Editor, image:Attach, image_view:Image, received_qty:Float*, qty:Float, rejected_qty:Float, uom:Link→UOM*, stock_uom:Link→UOM*, conversion_factor:Float*, retain_sample:Check, sample_quantity:Int, price_list_rate:Currency, discount_percentage:Percent, discount_amount:Currency, base_price_list_rate:Currency, rate:Currency, amount:Currency, base_rate:Currency*, base_amount:Currency, pricing_rules:Small Text, is_free_item:Check, net_rate:Currency, net_amount:Currency, base_net_rate:Currency, base_net_amount:Currency, weight_per_unit:Float, total_weight:Float, weight_uom:Link→UOM, warehouse:Link→Warehouse, rejected_warehouse:Link→Warehouse, quality_inspection:Link→Quality Inspection, is_fixed_asset:Check, purchase_order:Link→Purchase Order, schedule_date:Date, stock_qty:Float, item_tax_template:Link→Item Tax Template, project:Link→Project, cost_center:Link→Cost Center, purchase_order_item:Data, allow_zero_valuation_rate:Check, bom:Link→BOM, include_exploded_items:Check, billed_amt:Currency, landed_cost_voucher_amount:Currency, brand:Link→Brand, item_group:Link→Item Group, rm_supp_cost:Currency, item_tax_amount:Currency, valuation_rate:Currency, item_tax_rate:Code, page_break:Check, material_request:Link→Material Request, material_request_item:Data, expense_account:Link→Account, manufacturer:Link→Manufacturer, manufacturer_part_no:Data, asset_location:Link→Location, asset_category:Link→Asset Category, from_warehouse:Link→Warehouse, purchase_receipt_item:Data, putaway_rule:Link→Putaway Rule, returned_qty:Float, received_stock_qty:Float, stock_uom_rate:Currency, delivery_note_item:Data, delivery_note_packed_item:Data, margin_type:Select(|Percentage|Amount), margin_rate_or_amount:Float, rate_with_margin:Currency, base_rate_with_margin:Currency, purchase_invoice:Link→Purchase Invoice, purchase_invoice_item:Data, product_bundle:Link→Product Bundle, provisional_expense_account:Link→Account, has_item_scanned:Check, serial_and_batch_bundle:Link→Serial and Batch Bundle, serial_no:Text, rejected_serial_no:Text, batch_no:Link→Batch, rejected_serial_and_batch_bundle:Link→Serial and Batch Bundle, add_serial_batch_for_rejected_qty:Button, add_serial_batch_bundle:Button, wip_composite_asset:Link→Asset, sales_order:Link→Sales Order, sales_order_item:Data, subcontracting_receipt_item:Data, use_serial_batch_fields:Check, apply_tds:Check, return_qty_from_rejected_warehouse:Check, sales_incoming_rate:Currency, distributed_discount_amount:Currency, mapped_additional_discount_amount:Currency, amount_difference_with_purchase_invoice:Currency

## Putaway Rule
autoname=PUT-.#### title_field=item_code
item_code:Link→Item*, item_name:Data, warehouse:Link→Warehouse*, capacity:Float*, stock_uom:Link→UOM, priority:Int, company:Link→Company*, disable:Check, uom:Link→UOM, stock_capacity:Float, conversion_factor:Float

## Quality Inspection [is_submittable]
autoname=naming_series:
naming_series:Select(MAT-QA-.YYYY.-)*, report_date:Date*, inspection_type:Select(|Incoming|Outgoing|In Process)*, reference_type:Select(|Purchase Receipt|Purchase Invoice|Subcontracting Receipt|Delivery Note|Sales In)*, reference_name:Dynamic Link→reference_type*, item_code:Link→Item*, item_serial_no:Link→Serial No, batch_no:Link→Batch, sample_size:Float*, item_name:Data, description:Small Text, inspected_by:Link→User*, verified_by:Data, bom_no:Link→BOM, remarks:Text, amended_from:Link→Quality Inspection, quality_inspection_template:Link→Quality Inspection Template, readings:Table→Quality Inspection Reading, status:Select(|Accepted|Rejected)*, manual_inspection:Check, child_row_reference:Data, company:Link→Company, letter_head:Link→Letter Head

## Quality Inspection Parameter
autoname=field:parameter
parameter:Data*, description:Text Editor, parameter_group:Link→Quality Inspection Parameter Group

## Quality Inspection Parameter Group
autoname=field:group_name
group_name:Data*

## Quality Inspection Reading [istable]
autoname=hash
specification:Link→Quality Inspection Parameter*, value:Data, reading_1:Data, reading_2:Data, reading_3:Data, reading_4:Data, reading_5:Data, reading_6:Data, reading_7:Data, reading_8:Data, reading_9:Data, reading_10:Data, status:Select(|Accepted|Rejected), acceptance_formula:Code, formula_based_criteria:Check, min_value:Float, max_value:Float, reading_value:Data, manual_inspection:Check, numeric:Check, parameter_group:Link→Quality Inspection Parameter Group

## Quality Inspection Template
autoname=field:quality_inspection_template_name
quality_inspection_template_name:Data*, item_quality_inspection_parameter:Table→Item Quality Inspection Parameter*

## Quick Stock Balance [issingle]
warehouse:Link→Warehouse*, item:Link→Item*, item_barcode:Data, item_name:Data, item_description:Small Text, qty:Float, value:Currency, image:Image, date:Date*

## Repost Item Valuation [is_submittable]
autoname=hash
item_code:Link→Item, warehouse:Link→Warehouse, posting_date:Date*, posting_time:Time, status:Select(Queued|In Progress|Completed|Skipped|Failed), amended_from:Link→Repost Item Valuation, error_log:Long Text, company:Link→Company, voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, based_on:Select(Transaction|Item and Warehouse)*, allow_negative_stock:Check, via_landed_cost_voucher:Check, allow_zero_rate:Check, items_to_be_repost:Code, current_index:Int, gl_reposting_index:Int, total_reposting_count:Int, recreate_stock_ledgers:Check, total_vouchers:Int, vouchers_posted:Int, reposting_data_file:Attach, recalculate_valuation_rate:Check, skip_unchanged_entries:Check, created_by_scheduler:Check

## Serial and Batch Bundle [is_submittable]
autoname=hash title_field=item_code
company:Link→Company*, item_group:Link→Item Group, has_serial_no:Check, item_code:Link→Item*, item_name:Data, has_batch_no:Check, voucher_type:Link→DocType*, voucher_no:Dynamic Link→voucher_type, is_cancelled:Check, amended_from:Link→Serial and Batch Bundle, avg_rate:Float, total_amount:Float, total_qty:Float, warehouse:Link→Warehouse, type_of_transaction:Select(|Inward|Outward|Maintenance|Asset Repair)*, is_rejected:Check, voucher_detail_no:Data, entries:Table→Serial and Batch Entry*, returned_against:Data, naming_series:Select(|SABB-.########), posting_datetime:Datetime

## Serial and Batch Entry [istable]
serial_no:Link→Serial No, batch_no:Link→Batch, qty:Float, warehouse:Link→Warehouse, incoming_rate:Float, outgoing_rate:Float, stock_value_difference:Float, is_outward:Check, stock_queue:Small Text, delivered_qty:Float, posting_datetime:Datetime, voucher_type:Data, voucher_no:Data, voucher_detail_no:Data, type_of_transaction:Data, is_cancelled:Check, item_code:Link→Item

## Serial No
autoname=field:serial_no
serial_no:Data*, item_code:Link→Item*, item_name:Data, description:Text, item_group:Link→Item Group, brand:Link→Brand, asset:Link→Asset, asset_status:Select(|Issue|Receipt|Transfer), location:Link→Location, employee:Link→Employee, maintenance_status:Select(|Under Warranty|Out of Warranty|Under AMC|Out of AMC), warranty_period:Int, warranty_expiry_date:Date, amc_expiry_date:Date, company:Link→Company*, work_order:Link→Work Order, warehouse:Link→Warehouse, batch_no:Link→Batch, purchase_rate:Float, status:Select(|Active|Inactive|Consumed|Delivered|Expired), purchase_document_no:Data, customer:Link→Customer

## Shipment [is_submittable]
autoname=SHIPMENT-.#####
pickup_from_type:Select(Company|Customer|Supplier), pickup_company:Link→Company, pickup_customer:Link→Customer, pickup_supplier:Link→Supplier, pickup:Data, pickup_address_name:Link→Address*, pickup_address:Small Text, pickup_contact_name:Link→Contact, pickup_contact_email:Data, pickup_contact:Small Text, delivery_to_type:Select(Company|Customer|Supplier), delivery_company:Link→Company, delivery_customer:Link→Customer, delivery_supplier:Link→Supplier, delivery_to:Data, delivery_address_name:Link→Address*, delivery_address:Small Text, delivery_contact_name:Link→Contact, delivery_contact_email:Data, delivery_contact:Small Text, shipment_parcel:Table→Shipment Parcel, parcel_template:Link→Shipment Parcel Template, add_template:Button, pallets:Select(No|Yes), value_of_goods:Currency*, pickup_date:Date*, pickup_from:Time*, pickup_to:Time*, shipment_type:Select(Goods|Documents), pickup_type:Select(Pickup|Self delivery), description_of_content:Small Text*, service_provider:Data, shipment_id:Data, shipment_amount:Currency, status:Select(Draft|Submitted|Booked|Cancelled|Completed), tracking_url:Small Text, carrier:Data, carrier_service:Data, awb_number:Data, tracking_status:Select(|In Progress|Delivered|Returned|Lost), tracking_status_info:Data, amended_from:Link→Shipment, incoterm:Link→Incoterm, shipment_delivery_note:Table→Shipment Delivery Note, pickup_contact_person:Link→User, total_weight:Float

## Shipment Delivery Note [istable]
delivery_note:Link→Delivery Note*, grand_total:Currency

## Shipment Parcel [istable]
length:Float, width:Float, height:Float, weight:Float*, count:Int*

## Shipment Parcel Template
autoname=field:parcel_template_name
length:Float*, width:Float*, height:Float*, weight:Float*, parcel_template_name:Data*

## Stock Entry [is_submittable]
autoname=naming_series: title_field=stock_entry_type
naming_series:Select(MAT-STE-.YYYY.-)*, stock_entry_type:Link→Stock Entry Type*, outgoing_stock_entry:Link→Stock Entry, source_stock_entry:Link→Stock Entry, purpose:Select(Material Issue|Material Receipt|Material Transfer|Material Transfer for Manufact), company:Link→Company*, work_order:Link→Work Order, purchase_order:Link→Purchase Order, subcontracting_order:Link→Subcontracting Order, delivery_note_no:Link→Delivery Note, sales_invoice_no:Link→Sales Invoice, purchase_receipt_no:Link→Purchase Receipt, posting_date:Date, posting_time:Time, set_posting_time:Check, inspection_required:Check, from_bom:Check, bom_no:Link→BOM, fg_completed_qty:Float, use_multi_level_bom:Check, get_items:Button, from_warehouse:Link→Warehouse, source_warehouse_address:Link→Address, source_address_display:Small Text, to_warehouse:Link→Warehouse, target_warehouse_address:Link→Address, target_address_display:Small Text, scan_barcode:Data, items:Table→Stock Entry Detail*, get_stock_and_rate:Button, total_incoming_value:Currency, total_outgoing_value:Currency, value_difference:Currency, additional_costs:Table→Landed Cost Taxes and Charges, total_additional_costs:Currency, supplier:Link→Supplier, supplier_name:Data, supplier_address:Link→Address, address_display:Small Text, select_print_heading:Link→Print Heading, letter_head:Link→Letter Head, is_opening:Select(No|Yes), project:Link→Project, remarks:Text, per_transferred:Percent, total_amount:Currency, job_card:Link→Job Card, amended_from:Link→Stock Entry, credit_note:Link→Journal Entry, pick_list:Link→Pick List, add_to_transit:Check, apply_putaway_rule:Check, is_return:Check, process_loss_qty:Float, process_loss_percentage:Percent, asset_repair:Link→Asset Repair, last_scanned_warehouse:Data, cost_center:Link→Cost Center

## Stock Entry Detail [istable]
autoname=hash
barcode:Data, s_warehouse:Link→Warehouse, t_warehouse:Link→Warehouse, item_code:Link→Item*, item_name:Data, description:Text Editor, image:Attach, image_view:Image, qty:Float*, basic_rate:Currency, basic_amount:Currency, additional_cost:Currency, amount:Currency, valuation_rate:Currency, uom:Link→UOM*, conversion_factor:Float*, stock_uom:Link→UOM*, transfer_qty:Float, retain_sample:Check, sample_quantity:Int, serial_no:Text, batch_no:Link→Batch, quality_inspection:Link→Quality Inspection, expense_account:Link→Account, cost_center:Link→Cost Center, allow_zero_valuation_rate:Check, actual_qty:Float, bom_no:Link→BOM, allow_alternative_item:Check, material_request:Link→Material Request, material_request_item:Link→Material Request Item, pick_list_item:Link→Pick List Item, original_item:Link→Item, subcontracted_item:Link→Item, against_stock_entry:Link→Stock Entry, ste_detail:Data, transferred_qty:Float, item_group:Data, reference_purchase_receipt:Link→Purchase Receipt, project:Link→Project, po_detail:Data, sco_rm_detail:Data, set_basic_rate_manually:Check, putaway_rule:Link→Putaway Rule, is_scrap_item:Check, is_finished_item:Check, job_card_item:Data, has_item_scanned:Check, add_serial_batch_bundle:Button, serial_and_batch_bundle:Link→Serial and Batch Bundle, use_serial_batch_fields:Check

## Stock Entry Type
autoname=Prompt
purpose:Select(|Material Issue|Material Receipt|Material Transfer|Material Transfer for Manufac)*, add_to_transit:Check, is_standard:Check

## Stock Ledger Entry
autoname=hash
item_code:Link→Item, serial_no:Long Text, batch_no:Data, warehouse:Link→Warehouse, posting_date:Date, posting_time:Time, voucher_type:Link→DocType, voucher_no:Dynamic Link→voucher_type, voucher_detail_no:Data, actual_qty:Float, incoming_rate:Currency, outgoing_rate:Currency, stock_uom:Link→UOM, qty_after_transaction:Float, valuation_rate:Currency, stock_value:Currency, stock_value_difference:Currency, stock_queue:Long Text, project:Link→Project, company:Link→Company, fiscal_year:Data, is_cancelled:Check, dependant_sle_voucher_detail_no:Data, recalculate_rate:Check, serial_and_batch_bundle:Link→Serial and Batch Bundle, has_batch_no:Check, has_serial_no:Check, is_adjustment_entry:Check, auto_created_serial_and_batch_bundle:Check, posting_datetime:Datetime

## Stock Reconciliation [is_submittable]
autoname=naming_series:
naming_series:Select(MAT-RECO-.YYYY.-)*, company:Link→Company*, purpose:Select(|Opening Stock|Stock Reconciliation)*, posting_date:Date*, posting_time:Time*, set_posting_time:Check, items:Table→Stock Reconciliation Item*, expense_account:Link→Account, cost_center:Link→Cost Center, difference_amount:Currency, amended_from:Link→Stock Reconciliation, scan_barcode:Data, scan_mode:Check, set_warehouse:Link→Warehouse, last_scanned_warehouse:Data

## Stock Reconciliation Item [istable]
barcode:Data, item_code:Link→Item*, item_name:Data, warehouse:Link→Warehouse*, qty:Float, stock_uom:Link→UOM, valuation_rate:Currency, amount:Currency, serial_no:Long Text, current_qty:Float, current_serial_no:Long Text, current_valuation_rate:Currency, current_amount:Currency, quantity_difference:Read Only, amount_difference:Currency, batch_no:Link→Batch, allow_zero_valuation_rate:Check, has_item_scanned:Data, serial_and_batch_bundle:Link→Serial and Batch Bundle, current_serial_and_batch_bundle:Link→Serial and Batch Bundle, add_serial_batch_bundle:Button, item_group:Link→Item Group, use_serial_batch_fields:Check, reconcile_all_serial_batch:Check

## Stock Reposting Settings [issingle]
start_time:Time, end_time:Time, limits_dont_apply_on:Select(|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), limit_reposting_timeslot:Check, item_based_reposting:Check, notify_reposting_error_to_role:Link→Role, do_not_fetch_incoming_rate_from_serial_no:Check, repost_incorrect_valuation_entries:Check

## Stock Reservation Entry [is_submittable]
autoname=MAT-SRE-.YYYY.-.#####
item_code:Link→Item, warehouse:Link→Warehouse, voucher_type:Select(|Sales Order), voucher_no:Dynamic Link→voucher_type, voucher_detail_no:Data, stock_uom:Link→UOM, project:Link→Project, company:Link→Company, reserved_qty:Float, status:Select(Draft|Partially Reserved|Reserved|Partially Delivered|Delivered|Cancelled), delivered_qty:Float, amended_from:Link→Stock Reservation Entry, available_qty:Float, voucher_qty:Float, has_serial_no:Check, has_batch_no:Check, sb_entries:Table→Serial and Batch Entry, reservation_based_on:Select(Qty|Serial and Batch), from_voucher_type:Select(|Pick List|Purchase Receipt), from_voucher_detail_no:Data, from_voucher_no:Dynamic Link→from_voucher_type

## Stock Settings [issingle]
item_naming_by:Select(Item Code|Naming Series), item_group:Link→Item Group, stock_uom:Link→UOM, default_warehouse:Link→Warehouse, sample_retention_warehouse:Link→Warehouse, valuation_method:Select(FIFO|Moving Average|LIFO), over_delivery_receipt_allowance:Float, action_if_quality_inspection_is_not_submitted:Select(Stop|Warn), show_barcode_field:Check, clean_description_html:Check, auto_insert_price_list_rate_if_missing:Check, allow_negative_stock:Check, auto_indent:Check, reorder_email_notify:Check, stock_frozen_upto:Date, stock_frozen_upto_days:Int, stock_auth_role:Link→Role, use_naming_series:Check, naming_series_prefix:Data, role_allowed_to_create_edit_back_dated_transactions:Link→Role, disable_serial_no_and_batch_selector:Check, role_allowed_to_over_deliver_receive:Link→Role, action_if_quality_inspection_is_rejected:Select(Stop|Warn), mr_qty_allowance:Float, update_existing_price_list_rate:Check, enable_stock_reservation:Check, allow_partial_reservation:Check, pick_serial_and_batch_based_on:Select(FIFO|LIFO|Expiry), auto_create_serial_and_batch_bundle_for_outward:Check, auto_reserve_serial_and_batch:Check, allow_to_edit_stock_uom_qty_for_sales:Check, allow_to_edit_stock_uom_qty_for_purchase:Check, auto_reserve_stock_for_sales_order_on_purchase:Check, use_serial_batch_fields:Check, do_not_update_serial_batch_on_creation_of_auto_bundle:Check, allow_internal_transfer_at_arms_length_price:Check, do_not_use_batchwise_valuation:Check, over_picking_allowance:Percent, allow_existing_serial_no:Check, set_serial_and_batch_bundle_naming_based_on_naming_series:Check, allow_uom_with_conversion_rate_defined_in_item:Check, allow_to_make_quality_inspection_after_purchase_or_delivery:Check, update_price_list_based_on:Select(Rate|Price List Rate), validate_material_transfer_warehouses:Check, allow_negative_stock_for_batch:Check

## UOM Category
autoname=field:category_name
category_name:Data*

## UOM Conversion Detail [istable]
autoname=hash
uom:Link→UOM*, conversion_factor:Float

## Variant Field [istable]
field_name:Autocomplete*

## Warehouse [is_tree]
warehouse_name:Data*, is_group:Check, company:Link→Company*, disabled:Check, account:Link→Account, email_id:Data, phone_no:Data, mobile_no:Data, address_line_1:Data, address_line_2:Data, city:Data, state:Data, pin:Data, parent_warehouse:Link→Warehouse, lft:Int, rgt:Int, old_parent:Link→Warehouse, warehouse_type:Link→Warehouse Type, default_in_transit_warehouse:Link→Warehouse, is_rejected_warehouse:Check

## Warehouse Type
autoname=Prompt
description:Small Text
