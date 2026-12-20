# DocTypes: Projects
(`*` = mandatory, `→` = Link/Table target)

## Activity Cost
autoname=PROJ-ACC-.##### title_field=title
activity_type:Link→Activity Type*, employee:Link→Employee, employee_name:Data, department:Link→Department, billing_rate:Currency, costing_rate:Currency, title:Data

## Activity Type
autoname=field:activity_type
activity_type:Data*, costing_rate:Currency, billing_rate:Currency, disabled:Check

## Dependent Task [istable]
task:Link→Task

## Project
autoname=naming_series: title_field=project_name
project_name:Data*, status:Select(Open|On hold|Completed|Cancelled), project_type:Link→Project Type, is_active:Select(Yes|No), percent_complete_method:Select(Manual|Task Completion|Task Progress|Task Weight), percent_complete:Percent, project_template:Link→Project Template, expected_start_date:Date, expected_end_date:Date, priority:Select(Medium|Low|High), department:Link→Department, customer:Link→Customer, sales_order:Link→Sales Order, users:Table→Project User, copied_from:Data, notes:Text Editor, actual_start_date:Date, actual_time:Float, actual_end_date:Date, estimated_costing:Currency, total_costing_amount:Currency, total_purchase_cost:Currency, company:Link→Company*, total_sales_amount:Currency, total_billable_amount:Currency, total_billed_amount:Currency, total_consumed_material_cost:Currency, cost_center:Link→Cost Center, gross_margin:Currency, per_gross_margin:Percent, collect_progress:Check, holiday_list:Link→Holiday List, frequency:Select(Hourly|Twice Daily|Daily|Weekly), from_time:Time, to_time:Time, first_email:Time, second_email:Time, daily_time_to_send:Time, day_to_send:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), weekly_time_to_send:Time, message:Text, naming_series:Select(PROJ-.####)*, subject:Data

## Project Template
autoname=Prompt
project_type:Link→Project Type, tasks:Table→Project Template Task*

## Project Template Task [istable]
task:Link→Task*, subject:Read Only

## Project Type
autoname=field:project_type
project_type:Data*, description:Text

## Project Update [is_submittable]
autoname=naming_series:
naming_series:Data, project:Link→Project*, sent:Check, date:Date, time:Time, users:Table→Project User, amended_from:Link→Project Update

## Project User [istable]
user:Link→User*, email:Read Only, image:Read Only, full_name:Read Only, welcome_email_sent:Check, view_attachments:Check, hide_timesheets:Check, project_status:Text

## Projects Settings [issingle]
ignore_user_time_overlap:Check, ignore_employee_time_overlap:Check, fetch_timesheet_in_sales_invoice:Check

## Task [is_tree]
autoname=TASK-.YYYY.-.##### title_field=subject
subject:Data*, project:Link→Project, issue:Link→Issue, type:Link→Task Type, is_group:Check, status:Select(Open|Working|Pending Review|Overdue|Template|Completed|Cancelled), priority:Select(Low|Medium|High|Urgent), color:Color, parent_task:Link→Task, exp_start_date:Date, expected_time:Float, task_weight:Float, exp_end_date:Date, progress:Percent, is_milestone:Check, description:Text Editor, depends_on:Table→Task Depends On, depends_on_tasks:Code, act_start_date:Date, actual_time:Float, act_end_date:Date, total_costing_amount:Currency, total_billing_amount:Currency, review_date:Date, closing_date:Date, department:Link→Department, company:Link→Company, lft:Int, rgt:Int, old_parent:Data, completed_by:Link→User, is_template:Check, start:Int, duration:Int, completed_on:Date, template_task:Data

## Task Depends On [istable]
task:Link→Task, subject:Text, project:Text

## Task Type
autoname=Prompt
weight:Float, description:Small Text

## Timesheet [is_submittable]
autoname=naming_series: title_field=employee_name
title:Data, naming_series:Select(TS-.YYYY.-)*, company:Link→Company, sales_invoice:Link→Sales Invoice, status:Select(Draft|Submitted|Partially Billed|Billed|Payslip|Completed|Cancelled), employee:Link→Employee, employee_name:Data, department:Link→Department, user:Link→User, start_date:Date, end_date:Date, time_logs:Table→Timesheet Detail*, total_hours:Float, total_billable_hours:Float, total_billed_hours:Float, total_costing_amount:Currency, total_billable_amount:Currency, total_billed_amount:Currency, per_billed:Percent, note:Text Editor, amended_from:Link→Timesheet, parent_project:Link→Project, customer:Link→Customer, currency:Link→Currency, base_total_costing_amount:Currency, base_total_billable_amount:Currency, base_total_billed_amount:Currency, exchange_rate:Float

## Timesheet Detail [istable]
activity_type:Link→Activity Type, from_time:Datetime, expected_hours:Float, hours:Float, to_time:Datetime, completed:Check, project:Link→Project, task:Link→Task, billing_hours:Float, billing_rate:Currency, billing_amount:Currency, costing_rate:Currency, costing_amount:Currency, sales_invoice:Link→Sales Invoice, is_billable:Check, project_name:Data, description:Small Text, base_billing_rate:Currency, base_billing_amount:Currency, base_costing_rate:Currency, base_costing_amount:Currency
