# DocTypes: Automation
(`*` = mandatory, `→` = Link/Table target)

## Assignment Rule
autoname=Prompt
document_type:Link→DocType*, priority:Int, disabled:Check, description:Small Text*, assign_condition:Code*, unassign_condition:Code, rule:Select(Round Robin|Load Balancing|Based on Field|Weighted Distribution)*, users:Table MultiSelect→Assignment Rule User, last_user:Link→User, close_condition:Code, assignment_days:Table→Assignment Rule Day*, due_date_based_on:Select, field:Select, current_index:Int, weighted_users:Table→Assignment Rule User

## Assignment Rule Day [istable]
day:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)

## Assignment Rule User [istable]
user:Link→User*, weight:Int

## Auto Repeat
autoname=format:AUT-AR-{#####} title_field=reference_document
reference_doctype:Link→DocType*, reference_document:Dynamic Link→reference_doctype*, start_date:Date*, end_date:Date, disabled:Check, frequency:Select(|Daily|Weekly|Monthly|Quarterly|Half-yearly|Yearly)*, repeat_on_day:Int, next_schedule_date:Date, notify_by_email:Check, recipients:Small Text, get_contacts:Button, template:Link→Email Template, subject:Data, message:Text, preview_message:Button, print_format:Link→Print Format, status:Select(|Active|Disabled|Completed), repeat_on_last_day:Check, repeat_on_days:Table→Auto Repeat Day, submit_on_creation:Check

## Auto Repeat Day [istable]
day:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)*

## Milestone
title_field=reference_type
reference_type:Link→DocType*, reference_name:Data*, track_field:Data*, value:Data*, milestone_tracker:Link→Milestone Tracker

## Milestone Tracker
autoname=format:{document_type}-{track_field}
document_type:Link→DocType*, track_field:Select*, disabled:Check

## Reminder
autoname=hash title_field=description
user:Link→User*, reminder_doctype:Link→DocType, reminder_docname:Dynamic Link→reminder_doctype, remind_at:Datetime*, description:Small Text*, notified:Check
