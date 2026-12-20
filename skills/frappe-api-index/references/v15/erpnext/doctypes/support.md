# DocTypes: Support
(`*` = mandatory, `→` = Link/Table target)

## Issue
autoname=naming_series: title_field=subject
naming_series:Select(ISS-.YYYY.-), subject:Data*, customer:Link→Customer, raised_by:Data, status:Select(Open|Replied|On Hold|Resolved|Closed), priority:Link→Issue Priority, issue_type:Link→Issue Type, description:Text Editor, service_level_agreement:Link→Service Level Agreement, response_by:Datetime, first_responded_on:Datetime, lead:Link→Lead, contact:Link→Contact, email_account:Link→Email Account, customer_name:Data, project:Link→Project, company:Link→Company, resolution_details:Text Editor, opening_date:Date, opening_time:Time, content_type:Data, attachment:Attach, via_customer_portal:Check, service_level_agreement_creation:Datetime, reset_service_level_agreement:Button, issue_split_from:Link→Issue, avg_response_time:Duration, resolution_time:Duration, user_resolution_time:Duration, on_hold_since:Datetime, total_hold_time:Duration, agreement_status:Select(First Response Due|Resolution Due|Fulfilled|Failed), first_response_time:Duration, sla_resolution_by:Datetime, sla_resolution_date:Datetime

## Issue Priority
autoname=Prompt
description:Small Text

## Issue Type
autoname=Prompt
description:Small Text

## Pause SLA On Status [istable]
status:Select*

## Service Day [istable]
workday:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)*, start_time:Time*, end_time:Time*

## Service Level Agreement
autoname=format:SLA-{document_type}-{service_level}
service_level:Data*, holiday_list:Link→Holiday List*, start_date:Date, end_date:Date, support_and_resolution:Table→Service Day*, priorities:Table→Service Level Priority*, entity:Dynamic Link→entity_type, entity_type:Select(|Customer|Customer Group|Territory), default_service_level_agreement:Check, default_priority:Link→Issue Priority, pause_sla_on:Table→Pause SLA On Status, document_type:Link→DocType*, enabled:Check, sla_fulfilled_on:Table→SLA Fulfilled On Status*, apply_sla_for_resolution:Check, condition:Code

## Service Level Priority [istable]
priority:Link→Issue Priority*, resolution_time:Duration, default_priority:Check, response_time:Duration*

## SLA Fulfilled On Status [istable]
status:Select*

## Support Search Source [istable]
source_name:Data, source_type:Select(API|Link)*, base_url:Data, query_route:Data, search_term_param_name:Data, response_result_key_path:Data, post_route:Data, post_route_key_list:Data, post_title_key:Data, post_description_key:Data, source_doctype:Link→DocType, result_title_field:Data, result_preview_field:Data, result_route_field:Data

## Support Settings [issingle]
close_issue_after_days:Int, get_started_sections:Code, show_latest_forum_posts:Check, forum_url:Data, get_latest_query:Data, response_key_list:Data, post_title_key:Data, post_description_key:Data, post_route_key:Data, post_route_string:Data, search_apis:Table→Support Search Source, track_service_level_agreement:Check, allow_resetting_service_level_agreement:Check, greeting_title:Data, greeting_subtitle:Data

## Warranty Claim
autoname=naming_series: title_field=customer_name
naming_series:Select(SER-WRN-.YYYY.-)*, status:Select(|Open|Closed|Work In Progress|Cancelled)*, complaint_date:Date*, serial_no:Link→Serial No, customer:Link→Customer*, complaint:Text Editor*, item_code:Link→Item, item_name:Data, description:Small Text, warranty_amc_status:Select(|Under Warranty|Out of Warranty|Under AMC|Out of AMC), warranty_expiry_date:Date, amc_expiry_date:Date, resolution_date:Datetime, resolved_by:Link→User, resolution_details:Text, customer_name:Data, contact_person:Link→Contact, contact_display:Small Text, contact_mobile:Data, contact_email:Data, territory:Link→Territory, customer_group:Link→Customer Group, customer_address:Link→Address, address_display:Small Text, service_address:Small Text, company:Link→Company*, complaint_raised_by:Data, from_company:Data, amended_from:Link→Warranty Claim
