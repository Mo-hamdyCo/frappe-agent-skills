# DocTypes: CRM
(`*` = mandatory, `→` = Link/Table target)

## Appointment
autoname=format:APMT-{customer_name}-{####}
customer_name:Data*, customer_phone_number:Data, customer_skype:Data, customer_details:Long Text, scheduled_time:Datetime*, status:Select(Open|Unverified|Closed)*, calendar_event:Link→Event, customer_email:Data*, appointment_with:Link→DocType, party:Dynamic Link→appointment_with, created_through_portal:Check, email_verified:Check, verification_token:Data

## Appointment Booking Settings [issingle]
availability_of_slots:Table→Appointment Booking Slots, number_of_agents:Int, holiday_list:Link→Holiday List, appointment_duration:Int*, email_reminders:Check, advance_booking_days:Int, agent_list:Table MultiSelect→Assignment Rule User, enable_scheduling:Check, success_redirect_url:Data, verification_link_expiry_duration:Int, enable_appointment_portal:Check, action_for_expired_unverified_appointments:Select(Mark as Closed|Delete Permanently)

## Appointment Booking Slots [istable]
day_of_week:Select(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)*, from_time:Time*, to_time:Time*

## Availability Of Slots [istable]
day_of_week:Select(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)*, from_time:Time*, to_time:Time*

## Campaign
autoname=naming_series:
campaign_name:Data*, naming_series:Select(SAL-CAM-.YYYY.-), campaign_schedules:Table→Campaign Email Schedule, description:Text

## Campaign Email Schedule [istable]
send_after_days:Int*, email_template:Link→Email Template*

## Competitor
autoname=field:competitor_name
competitor_name:Data*, website:Data

## Competitor Detail [istable]
competitor:Link→Competitor*

## Contract [is_submittable]
autoname=CON-.YYYY.-.##### title_field=party_name
party_type:Select(Customer|Supplier|Employee)*, is_signed:Check, party_name:Dynamic Link→party_type*, party_user:Link→User, status:Select(Unsigned|Active|Inactive), fulfilment_status:Select(N/A|Unfulfilled|Partially Fulfilled|Fulfilled|Lapsed), start_date:Date, end_date:Date, signee:Data, signed_on:Datetime, ip_address:Data, contract_template:Link→Contract Template, contract_terms:Text Editor*, requires_fulfilment:Check, fulfilment_deadline:Date, fulfilment_terms:Table→Contract Fulfilment Checklist, document_type:Select(|Quotation|Project|Sales Order|Purchase Order|Sales Invoice|Purchase Invoice), document_name:Dynamic Link→document_type, amended_from:Link→Contract, signee_company:Signature, signed_by_company:Link→User, party_full_name:Data

## Contract Fulfilment Checklist [istable, is_submittable]
fulfilled:Check, requirement:Data, notes:Text, amended_from:Link→Contract Fulfilment Checklist

## Contract Template
autoname=field:title
title:Data, contract_terms:Text Editor, requires_fulfilment:Check, fulfilment_terms:Table→Contract Template Fulfilment Terms

## Contract Template Fulfilment Terms [istable]
requirement:Data

## CRM Note [istable]
autoname=autoincrement
note:Text Editor, added_by:Link→User, added_on:Datetime

## CRM Settings [issingle]
campaign_naming_by:Select(Campaign Name|Naming Series), default_valid_till:Data, allow_lead_duplication_based_on_emails:Check, auto_creation_of_contact:Check, close_opportunity_after_days:Int, carry_forward_communication_and_comments:Check, update_timestamp_on_new_communication:Check, enable_opportunity_creation_from_contact_us:Check, allowed_users:Table MultiSelect→Frappe CRM Allowed User, enable_frappe_crm_data_synchronization:Check

## Email Campaign
autoname=format:MAIL-CAMP-{YYYY}-{#####}
campaign_name:Link→Campaign*, status:Select(|Scheduled|In Progress|Completed|Unsubscribed), start_date:Date*, end_date:Date, email_campaign_for:Select(|Lead|Contact|Email Group)*, recipient:Dynamic Link→email_campaign_for*, sender:Link→User

## Frappe CRM Allowed User [istable]
user:Link→User*

## Lead
autoname=naming_series: title_field=title
naming_series:Select(CRM-LEAD-.YYYY.-), lead_name:Data, company_name:Data, email_id:Data, lead_owner:Link→User, status:Select(Lead|Open|Replied|Opportunity|Quotation|Lost Quotation|Interested|Converted|Do N)*, salutation:Link→Salutation, gender:Link→Gender, source:Link→Lead Source, customer:Link→Customer, campaign_name:Link→Campaign, image:Attach Image, phone:Data, mobile_no:Data, fax:Data, type:Select(|Client|Channel Partner|Consultant), market_segment:Link→Market Segment, industry:Link→Industry Type, request_type:Select(|Product Enquiry|Request for Information|Suggestions|Other), company:Link→Company, website:Data, territory:Link→Territory, unsubscribed:Check, blog_subscriber:Check, title:Data, language:Link→Language, first_name:Data, middle_name:Data, last_name:Data, no_of_employees:Select(1-10|11-50|51-200|201-500|501-1000|1000+), whatsapp_no:Data, phone_ext:Data, qualified_by:Link→User, qualified_on:Date, qualification_status:Select(Unqualified|In Process|Qualified), job_title:Data, annual_revenue:Currency, notes:Table→CRM Note, disabled:Check, city:Data, state:Data, country:Link→Country

## Lead Source
autoname=field:source_name
source_name:Data*, details:Text Editor

## Lost Reason Detail [istable]
lost_reason:Link→Opportunity Lost Reason

## Market Segment
autoname=field:market_segment
market_segment:Data

## Opportunity
autoname=naming_series: title_field=title
naming_series:Select(CRM-OPP-.YYYY.-)*, opportunity_from:Link→DocType*, party_name:Dynamic Link→opportunity_from*, customer_name:Data, title:Data, opportunity_type:Link→Opportunity Type, status:Select(Open|Quotation|Converted|Lost|Replied|Closed)*, order_lost_reason:Small Text, lost_on:Date, expected_closing:Date, currency:Link→Currency, opportunity_amount:Currency, sales_stage:Link→Sales Stage, probability:Percent, items:Table→Opportunity Item, customer_address:Link→Address, address_display:Small Text, territory:Link→Territory, customer_group:Link→Customer Group, contact_person:Link→Contact, contact_display:Small Text, contact_email:Data, contact_mobile:Data, source:Link→Lead Source, campaign:Link→Campaign, company:Link→Company*, transaction_date:Date*, amended_from:Link→Opportunity, lost_reasons:Table MultiSelect→Opportunity Lost Reason Detail, first_response_time:Duration, language:Link→Language, base_opportunity_amount:Currency, base_total:Currency, total:Currency, conversion_rate:Float, competitors:Table MultiSelect→Competitor Detail, no_of_employees:Select(1-10|11-50|51-200|201-500|501-1000|1000+), annual_revenue:Currency, industry:Link→Industry Type, market_segment:Link→Market Segment, opportunity_owner:Link→User, website:Data, whatsapp:Data, phone:Data, phone_ext:Data, job_title:Data, notes:Table→CRM Note, city:Data, state:Data, country:Link→Country

## Opportunity Item [istable]
item_code:Link→Item, qty:Float, item_group:Link→Item Group, brand:Link→Brand, uom:Link→UOM, item_name:Data, description:Text Editor, image:Attach, image_view:Image, rate:Currency*, base_amount:Currency*, amount:Currency*, base_rate:Currency*

## Opportunity Lost Reason
autoname=field:lost_reason
lost_reason:Data

## Opportunity Lost Reason Detail [istable]
lost_reason:Link→Opportunity Lost Reason

## Opportunity Type
autoname=Prompt
description:Small Text

## Prospect
autoname=field:company_name title_field=company_name
company_name:Data, industry:Link→Industry Type, market_segment:Link→Market Segment, customer_group:Link→Customer Group, territory:Link→Territory, no_of_employees:Select(1-10|11-50|51-200|201-500|501-1000|1000+), annual_revenue:Currency, fax:Data, website:Data, prospect_owner:Link→User, company:Link→Company*, opportunities:Table→Prospect Opportunity, leads:Table→Prospect Lead, notes:Table→CRM Note

## Prospect Lead [istable]
lead:Link→Lead*, lead_name:Data, status:Data, email:Data, mobile_no:Data, lead_owner:Data

## Prospect Opportunity [istable]
autoname=autoincrement
opportunity:Link→Opportunity, amount:Currency, stage:Data, probability:Percent, expected_closing:Date, currency:Link→Currency, deal_owner:Data, contact_person:Link→Contact

## Sales Stage
autoname=field:stage_name
stage_name:Data
