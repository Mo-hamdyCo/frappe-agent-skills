# DocTypes: Maintenance
(`*` = mandatory, `→` = Link/Table target)

## Maintenance Schedule [is_submittable]
autoname=naming_series:
naming_series:Select(MAT-MSH-.YYYY.-)*, customer:Link→Customer, status:Select(|Draft|Submitted|Cancelled)*, transaction_date:Date*, items:Table→Maintenance Schedule Item*, generate_schedule:Button, schedules:Table→Maintenance Schedule Detail, customer_name:Data, contact_person:Link→Contact, contact_mobile:Data, contact_email:Data, contact_display:Small Text, customer_address:Link→Address, address_display:Small Text, territory:Link→Territory, customer_group:Link→Customer Group, company:Link→Company*, amended_from:Link→Maintenance Schedule

## Maintenance Schedule Detail [istable]
autoname=hash
item_code:Link→Item, item_name:Data, scheduled_date:Date*, actual_date:Date, sales_person:Link→Sales Person, serial_no:Small Text, completion_status:Select(Pending|Partially Completed|Fully Completed), item_reference:Link→Maintenance Schedule Item

## Maintenance Schedule Item [istable]
autoname=hash
item_code:Link→Item*, item_name:Data, description:Text Editor, start_date:Date*, end_date:Date*, periodicity:Select(|Weekly|Monthly|Quarterly|Half Yearly|Yearly|Random), no_of_visits:Int*, sales_person:Link→Sales Person, serial_no:Small Text, sales_order:Link→Sales Order, serial_and_batch_bundle:Link→Serial and Batch Bundle

## Maintenance Visit [is_submittable]
autoname=naming_series: title_field=customer_name
naming_series:Select(MAT-MVS-.YYYY.-)*, customer:Link→Customer*, customer_name:Data, address_display:Small Text, contact_display:Small Text, contact_mobile:Data, contact_email:Data, mntc_date:Date*, mntc_time:Time, completion_status:Select(|Partially Completed|Fully Completed)*, maintenance_type:Select(|Scheduled|Unscheduled|Breakdown)*, purposes:Table→Maintenance Visit Purpose, customer_feedback:Small Text, status:Select(|Draft|Cancelled|Submitted)*, amended_from:Link→Maintenance Visit, company:Link→Company*, customer_address:Link→Address, contact_person:Link→Contact, territory:Link→Territory, customer_group:Link→Customer Group, maintenance_schedule:Link→Maintenance Schedule, maintenance_schedule_detail:Link→Maintenance Schedule Detail

## Maintenance Visit Purpose [istable]
autoname=hash
item_code:Link→Item, item_name:Data, serial_no:Link→Serial No, description:Text Editor, service_person:Link→Sales Person*, work_done:Small Text*, prevdoc_doctype:Link→DocType, prevdoc_docname:Dynamic Link→prevdoc_doctype, maintenance_schedule_detail:Data
