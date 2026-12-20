# DocTypes: Setup
(`*` = mandatory, `→` = Link/Table target)

## Authorization Control [issingle]


## Authorization Rule
autoname=HR-ARU-.#####
transaction:Select(|Sales Order|Purchase Order|Quotation|Delivery Note|Sales Invoice|Purchase Invoi)*, based_on:Select(|Grand Total|Average Discount|Customerwise Discount|Itemwise Discount|Item Group)*, customer_or_item:Select(Customer|Item|Item Group), master_name:Dynamic Link→customer_or_item, company:Link→Company, value:Float, system_role:Link→Role, to_emp:Link→Employee, system_user:Link→User, to_designation:Link→Designation, approving_role:Link→Role, approving_user:Link→User

## Branch
autoname=field:branch
branch:Data*

## Brand
autoname=field:brand
brand:Data*, description:Text, brand_defaults:Table→Item Default, image:Attach Image

## Company [is_tree]
autoname=field:company_name
company_name:Data*, abbr:Data*, is_group:Check, default_finance_book:Link→Finance Book, domain:Data, parent_company:Link→Company, company_logo:Attach Image, company_description:Text Editor, sales_monthly_history:Small Text, transactions_annual_history:Code, monthly_sales_target:Currency, total_monthly_sales:Currency, default_currency:Link→Currency*, default_letter_head:Link→Letter Head, default_holiday_list:Link→Holiday List, default_warehouse_for_sales_return:Link→Warehouse, country:Link→Country*, create_chart_of_accounts_based_on:Select(|Standard Template|Existing Company), chart_of_accounts:Select, existing_company:Link→Company, tax_id:Data, date_of_establishment:Date, default_bank_account:Link→Account, default_cash_account:Link→Account, default_receivable_account:Link→Account, round_off_account:Link→Account, round_off_cost_center:Link→Cost Center, write_off_account:Link→Account, exchange_gain_loss_account:Link→Account, unrealized_exchange_gain_loss_account:Link→Account, allow_account_creation_against_child_company:Check, default_payable_account:Link→Account, default_expense_account:Link→Account, default_income_account:Link→Account, default_deferred_revenue_account:Link→Account, default_deferred_expense_account:Link→Account, cost_center:Link→Cost Center, credit_limit:Currency, payment_terms:Link→Payment Terms Template, enable_perpetual_inventory:Check, default_inventory_account:Link→Account, stock_adjustment_account:Link→Account, stock_received_but_not_billed:Link→Account, expenses_included_in_valuation:Link→Account, accumulated_depreciation_account:Link→Account, depreciation_expense_account:Link→Account, series_for_depreciation_entry:Data, expenses_included_in_asset_valuation:Link→Account, disposal_account:Link→Account, depreciation_cost_center:Link→Cost Center, capital_work_in_progress_account:Link→Account, asset_received_but_not_billed:Link→Account, exception_budget_approver_role:Link→Role, date_of_incorporation:Date, date_of_commencement:Date, phone_no:Data, fax:Data, email:Data, website:Data, registration_details:Code, lft:Int, rgt:Int, old_parent:Data, default_selling_terms:Link→Terms and Conditions, default_buying_terms:Link→Terms and Conditions, default_in_transit_warehouse:Link→Warehouse, unrealized_profit_loss_account:Link→Account, default_discount_account:Link→Account, enable_provisional_accounting_for_non_stock_items:Check, default_provisional_account:Link→Account, default_advance_received_account:Link→Account, default_advance_paid_account:Link→Account, book_advance_payments_in_separate_party_account:Check, auto_exchange_rate_revaluation:Check, auto_err_frequency:Select(Daily|Weekly|Monthly), submit_err_jv:Check, reconcile_on_advance_payment_date:Check, default_operating_cost_account:Link→Account, round_off_for_opening:Link→Account, reconciliation_takes_effect_on:Select(Advance Payment Date|Oldest Of Invoice Or Advance|Reconciliation Date), default_sales_contact:Link→Contact

## Currency Exchange
date:Date*, from_currency:Link→Currency*, to_currency:Link→Currency*, exchange_rate:Float*, for_buying:Check, for_selling:Check

## Customer Group [is_tree]
autoname=field:customer_group_name
customer_group_name:Data*, parent_customer_group:Link→Customer Group, is_group:Check, default_price_list:Link→Price List, payment_terms:Link→Payment Terms Template, lft:Int, rgt:Int, old_parent:Link→Customer Group, accounts:Table→Party Account, credit_limits:Table→Customer Credit Limit

## Department [is_tree]
department_name:Data*, parent_department:Link→Department, company:Link→Company*, is_group:Check, disabled:Check, lft:Int, rgt:Int, old_parent:Data

## Designation
autoname=field:designation_name
designation_name:Data*, description:Text

## Driver
autoname=naming_series: title_field=full_name
naming_series:Select(HR-DRI-.YYYY.-), full_name:Data*, status:Select(Active|Suspended|Left)*, transporter:Link→Supplier, employee:Link→Employee, cell_number:Data, license_number:Data, issuing_date:Date, expiry_date:Date, driving_license_category:Table→Driving License Category, address:Link→Address

## Driving License Category [istable]
class:Data, description:Data, issuing_date:Date, expiry_date:Date

## Email Digest
autoname=Prompt
enabled:Check, company:Link→Company*, frequency:Select(Daily|Weekly|Monthly)*, next_send:Data, income:Check, expenses_booked:Check, income_year_to_date:Check, expense_year_to_date:Check, bank_balance:Check, credit_balance:Check, invoiced_amount:Check, payables:Check, sales_orders_to_bill:Check, purchase_orders_to_bill:Check, sales_order:Check, purchase_order:Check, sales_orders_to_deliver:Check, purchase_orders_to_receive:Check, sales_invoice:Check, purchase_invoice:Check, new_quotations:Check, pending_quotations:Check, issue:Check, project:Check, purchase_orders_items_overdue:Check, calendar_events:Check, todo_list:Check, notifications:Check, add_quote:Check, recipients:Table MultiSelect→Email Digest Recipient*

## Email Digest Recipient [istable]
recipient:Link→User*

## Employee [is_tree]
autoname=naming_series: title_field=employee_name
employee:Data, naming_series:Select(HR-EMP-), salutation:Link→Salutation, first_name:Data*, middle_name:Data, last_name:Data, employee_name:Data, image:Attach Image, company:Link→Company*, status:Select(Active|Inactive|Suspended|Left)*, employee_number:Data, gender:Link→Gender*, date_of_birth:Date*, date_of_joining:Date*, emergency_phone_number:Data, person_to_be_contacted:Data, relation:Data, user_id:Link→User, create_user:Button, create_user_permission:Check, scheduled_confirmation_date:Date, final_confirmation_date:Date, contract_end_date:Date, notice_number_of_days:Int, date_of_retirement:Date, department:Link→Department, designation:Link→Designation, reports_to:Link→Employee, branch:Link→Branch, holiday_list:Link→Holiday List, salary_mode:Select(|Bank|Cash|Cheque), bank_name:Data, bank_ac_no:Data, cell_number:Data, prefered_contact_email:Select(|Company Email|Personal Email|User ID), prefered_email:Data, company_email:Data, personal_email:Data, unsubscribed:Check, permanent_accommodation_type:Select(|Rented|Owned), permanent_address:Small Text, current_accommodation_type:Select(|Rented|Owned), current_address:Small Text, bio:Text Editor, passport_number:Data, date_of_issue:Date, valid_upto:Date, place_of_issue:Data, marital_status:Select(|Single|Married|Divorced|Widowed), blood_group:Select(|A+|A-|B+|B-|AB+|AB-|O+|O-), family_background:Small Text, health_details:Small Text, education:Table→Employee Education, external_work_history:Table→Employee External Work History, internal_work_history:Table→Employee Internal Work History, resignation_letter_date:Date, relieving_date:Date, reason_for_leaving:Small Text, leave_encashed:Select(|Yes|No), encashment_date:Date, held_on:Date, new_workplace:Data, feedback:Small Text, lft:Int, rgt:Int, old_parent:Data, attendance_device_id:Data, salary_currency:Link→Currency, ctc:Currency, iban:Data

## Employee Education [istable]
school_univ:Small Text, qualification:Data, level:Select(Graduate|Post Graduate|Under Graduate), year_of_passing:Int, class_per:Data, maj_opt_subj:Text

## Employee External Work History [istable]
company_name:Data, designation:Data, salary:Currency, address:Small Text, contact:Data, total_experience:Data

## Employee Group
autoname=field:employee_group_name
employee_group_name:Data*, employee_list:Table→Employee Group Table

## Employee Group Table [istable]
employee:Link→Employee, employee_name:Data, user_id:Data

## Employee Internal Work History [istable]
branch:Link→Branch, department:Link→Department, designation:Link→Designation, from_date:Date, to_date:Date

## Global Defaults [issingle]
default_company:Link→Company, country:Link→Country, default_distance_unit:Link→UOM, default_currency:Link→Currency*, hide_currency_symbol:Select(|No|Yes), disable_rounded_total:Check, disable_in_words:Check, demo_company:Link→Company

## Holiday [istable]
holiday_date:Date*, description:Text Editor*, weekly_off:Check

## Holiday List
autoname=field:holiday_list_name
holiday_list_name:Data*, from_date:Date*, to_date:Date*, total_holidays:Int, weekly_off:Select(|Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday), get_weekly_off_dates:Button, holidays:Table→Holiday, clear_table:Button, color:Color, country:Autocomplete, subdivision:Autocomplete, get_local_holidays:Button

## Incoterm
autoname=field:code title_field=title
code:Data*, title:Data*, description:Long Text

## Item Group [is_tree]
autoname=field:item_group_name
item_group_name:Data*, parent_item_group:Link→Item Group, is_group:Check, image:Attach Image, item_group_defaults:Table→Item Default, taxes:Table→Item Tax, lft:Int, rgt:Int, old_parent:Link→Item Group

## Party Type
autoname=field:party_type
party_type:Link→DocType*, account_type:Select(Payable|Receivable)*

## Print Heading
autoname=field:print_heading
print_heading:Data*, description:Small Text

## Quotation Lost Reason
autoname=field:order_lost_reason
order_lost_reason:Data*

## Quotation Lost Reason Detail [istable]
lost_reason:Link→Quotation Lost Reason

## Sales Partner
autoname=field:partner_name
partner_name:Data*, partner_type:Link→Sales Partner Type, territory:Link→Territory*, commission_rate:Float*, targets:Table→Target Detail, show_in_website:Check, referral_code:Data, route:Data, logo:Attach, partner_website:Data, introduction:Text, description:Text Editor

## Sales Person [is_tree]
autoname=field:sales_person_name
sales_person_name:Data*, parent_sales_person:Link→Sales Person, commission_rate:Data, is_group:Check*, enabled:Check, employee:Link→Employee, department:Link→Department, lft:Int, rgt:Int, old_parent:Data, targets:Table→Target Detail

## Supplier Group [is_tree]
autoname=field:supplier_group_name
supplier_group_name:Data*, parent_supplier_group:Link→Supplier Group, is_group:Check, payment_terms:Link→Payment Terms Template, accounts:Table→Party Account, lft:Int, rgt:Int, old_parent:Link→Supplier Group

## Target Detail [istable]
item_group:Link→Item Group, fiscal_year:Link→Fiscal Year*, target_qty:Float, target_amount:Float, distribution_id:Link→Monthly Distribution*

## Terms and Conditions
autoname=field:title
title:Data*, disabled:Check, terms:Text Editor, selling:Check, buying:Check, copy_attachments_to_transaction:Check

## Territory [is_tree]
autoname=field:territory_name
territory_name:Data*, parent_territory:Link→Territory, is_group:Check, territory_manager:Link→Sales Person, lft:Int, rgt:Int, old_parent:Link→Territory, targets:Table→Target Detail

## Transaction Deletion Record [is_submittable]
autoname=TDL.####
company:Link→Company*, doctypes:Table→Transaction Deletion Record Details, doctypes_to_be_ignored:Table→Transaction Deletion Record Item, amended_from:Link→Transaction Deletion Record, status:Select(Queued|Running|Failed|Completed|Cancelled), delete_bin_data:Check, delete_leads_and_addresses:Check, clear_notifications:Check, reset_company_default_values:Check, delete_transactions:Check, initialize_doctypes_table:Check, error_log:Long Text, process_in_single_transaction:Check

## Transaction Deletion Record Item [istable]
doctype_name:Link→DocType*

## UOM
autoname=field:uom_name
uom_name:Data*, must_be_whole_number:Check, enabled:Check

## UOM Conversion Factor
autoname=MAT-UOM-CNV-.#####
category:Link→UOM Category*, from_uom:Link→UOM*, to_uom:Link→UOM*, value:Float*

## Vehicle
autoname=field:license_plate
license_plate:Data*, make:Data*, model:Data*, last_odometer:Int*, acquisition_date:Date, location:Data, chassis_no:Data, vehicle_value:Currency, employee:Link→Employee, insurance_company:Data, policy_no:Data, start_date:Date, end_date:Date, fuel_type:Select(Petrol|Diesel|Natural Gas|Electric)*, uom:Link→UOM*, carbon_check_date:Date, color:Data, wheels:Int, doors:Int, amended_from:Link→Vehicle

## Website Item Group [istable]
item_group:Link→Item Group*
