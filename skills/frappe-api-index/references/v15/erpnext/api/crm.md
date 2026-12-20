# API: crm

### erpnext.crm.doctype.appointment.appointment
- **class Appointment**(Document) L25
  - `check_if_latest(self)` L49
  - `validate(self)` L55
  - `validate_schedule(self)` L66
  - `validate_status_update(self)` L74
  - `validate_backdated_booking(self)` L91
  - `validate_advanced_booking(self)` L95
  - `validate_holiday(self)` L105
  - `validate_slot_timing(self)` L114
  - `validate_on_slot_grid(self, offsets: list[timedelta], duration: timedelta)` — Portal bookings must start on a slot the portal offers, not between two. L138
  - `validate_available_time_slot(self)` L143
  - `before_insert(self)` L160
  - `after_insert(self)` L168
  - `on_update(self)` L177
  - `on_trash(self)` L193
  - `send_confirmation_email(self)` L203
  - `send_appointment_confirmed_email(self)` L211
  - `send_email_to_customer(self, template, subject, args, **kwargs)` L220
  - `link_auto_assign_and_create_calendar_event(self)` L229
  - `reassign_if_agent_busy(self)` — On reschedule, move the appointment to a free agent if its agent is busy at the new time. L242
  - `sync_calendar_event(self)` L259
  - `update_event_and_assignments_status(self)` — Close or reopen the calendar event and assignments along with the appointment. L267
  - `link_customer_lead(self)` L286
  - `find_party_by_email(self, doctype)` L294
  - `create_lead_and_link(self)` L298
  - `get_assigned_agents(self)` — Users the appointment is assigned to, read from the database. L324
  - `auto_assign(self)` L330
  - `get_free_agent(self, busy_agents: set[str])` — Whoever handles the party's latest opportunity, else the least loaded agent, if not busy. L337
  - `get_assignee_from_latest_opportunity(self)` L346
  - `assign_agent(self, agent)` L366
  - `create_calendar_event(self)` L375
  - `get_event_participants(self)` L394
  - `generate_verification_key(self)` L407
- `get_booking_settings()` L414
- `lock_booking_capacity()` — Read the number of agents with a row lock, held until commit. L418
- `is_appointment_scheduling_enabled()` L431
- `get_verification_link_expiry()` — Verification link expiry window in minutes. L435
- `count_overlapping_appointments(scheduled_time, appointment_duration, exclude_appointment=None, for_update=False)` — Count Open appointments whose duration window overlaps `scheduled_time`. L440
- `handle_expired_unverified_appointments()` — Close or delete Unverified appointments whose verification link has expired. L465
- `get_busy_agents(scheduled_time, exclude_appointment: str | None=None)` — Agents already assigned to a non-Closed appointment overlapping `scheduled_time`. L504
- `get_booked_slot_times(from_time, to_time)` — scheduled_times of Open appointments within (from_time, to_time), for slot availability. L524

### erpnext.crm.doctype.appointment_booking_settings.appointment_booking_settings
- **class AppointmentBookingSettings**(Document) L13
  - `validate(self)` L43
  - `validate_appointment_scheduling(self)` L48
  - `validate_availability_of_slots(self)` L56
  - `validate_from_and_to_time(self, from_time, to_time, record)` L69
  - `duration_is_divisible(self, from_time, to_time)` L76
  - `validate_holiday_list(self)` L81
  - `validate_advance_booking_days(self)` L93
  - `validate_portal_booking(self)` L97
  - `validate_link_expiry_duration(self)` L108

### erpnext.crm.doctype.appointment_booking_slots.appointment_booking_slots
- **class AppointmentBookingSlots**(Document) L9

### erpnext.crm.doctype.availability_of_slots.availability_of_slots
- **class AvailabilityOfSlots**(Document) L9

### erpnext.crm.doctype.campaign.campaign
- **class Campaign**(Document) L9
  - `autoname(self)` L28

### erpnext.crm.doctype.campaign_email_schedule.campaign_email_schedule
- **class CampaignEmailSchedule**(Document) L9

### erpnext.crm.doctype.competitor.competitor
- **class Competitor**(Document) L8

### erpnext.crm.doctype.competitor_detail.competitor_detail
- **class CompetitorDetail**(Document) L8

### erpnext.crm.doctype.contract.contract
- **class Contract**(Document) L15
  - `validate(self)` L53
  - `set_missing_values(self)` L59
  - `set_template_details(self)` — Apply the template as the form does. The form fills the terms, so filled terms mean it is  L68
  - `before_submit(self)` L86
  - `before_update_after_submit(self)` L89
  - `validate_fulfilment_terms_unchanged(self)` — Rows can be ticked after submit, not added or removed. L94
  - `validate_dates(self)` L105
  - `update_contract_status(self)` L109
  - `update_fulfilment_status(self)` L115
  - `get_fulfilment_progress(self)` L137
- **class ContractPartyAccess**() L141
  - `has_access(self, party_type: str | None, party_name: str | None)` L153
  - `get_criterion(self)` L163
  - `get_party_criterion(self, contract, party_type: str)` L175
  - `get_party_types(self)` — Roles not mapped in ROLE_PARTY_TYPES, like System Manager, give access to all party types. L182
  - `get_allowed_parties(self, party_type: str)` L191
- `get_status(start_date, end_date)` — Get a Contract's status based on the start, current and end dates L199
- `update_status_for_contracts()` — Run the daily hook to update the statuses for all signed L222
- `set_lapsed_fulfilment_status()` — Mark submitted contracts whose fulfilment deadline passed unfulfilled as Lapsed. L242
- `has_permission(doc: Contract, ptype: str | None=None, user: str | None=None)` L257
- `get_permission_query_conditions(user: str | None=None, doctype: str | None=None)` L261

### erpnext.crm.doctype.contract_fulfilment_checklist.contract_fulfilment_checklist
- **class ContractFulfilmentChecklist**(Document) L8

### erpnext.crm.doctype.contract_template.contract_template
- **class ContractTemplate**(Document) L12
  - `validate(self)` L31
- `get_contract_template(template_name, doc)` [W] L37

### erpnext.crm.doctype.contract_template_fulfilment_terms.contract_template_fulfilment_terms
- **class ContractTemplateFulfilmentTerms**(Document) L8

### erpnext.crm.doctype.crm_note.crm_note
- **class CRMNote**(Document) L8

### erpnext.crm.doctype.crm_settings.crm_settings
- **class CRMSettings**(Document) L12
  - `validate(self)` L35
  - `validate_enable_opportunity_creation_from_contact_us(self)` L40
  - `validate_allowed_users(self)` L50
  - `before_save(self)` L61
  - `on_update(self)` L64
  - `clear_allowed_users(self)` L67
  - `custom_fields_for_frappe_crm_data_sync(self)` L71
  - `get_frappe_crm_custom_fields()` L78

### erpnext.crm.doctype.email_campaign.email_campaign
- **class EmailCampaign**(Document) L13
  - `validate(self)` L31
  - `validate_recipient_email(self)` L37
  - `set_date(self)` L46
  - `get_end_date(self)` — Return start date + the longest send after days in the Campaign's current schedule. L56
  - `refresh_end_date(self)` L63
  - `validate_lead(self)` L68
  - `validate_contact(self)` L76
  - `validate_not_unsubscribed(self, recipient: dict | None)` L86
  - `validate_email_campaign_already_exists(self)` L94
  - `update_status(self)` L111
- `send_email_to_leads_or_contacts()` L131
- `send_mail(entry, email_campaign)` L175
- `unsubscribe_recipient(unsubscribe, method)` L258
- `set_email_campaign_status()` L278

### erpnext.crm.doctype.frappe_crm_allowed_user.frappe_crm_allowed_user
- **class FrappeCRMAllowedUser**(Document) L8

### erpnext.crm.doctype.lead.lead
- **class Lead**(SellingController, CRMNote) L19
  - `onload(self)` L84
  - `validate(self)` L90
  - `before_insert(self)` L98
  - `after_insert(self)` L116
  - `on_update(self)` L119
  - `on_trash(self)` L122
  - `delete_contact_and_address(self)` — Unlink the lead's contacts and addresses, deleting those that belong to it alone. L127
  - `unlink_or_delete(self, doc: Document)` L140
  - `set_full_name(self)` L149
  - `set_lead_name(self)` L155
  - `set_title(self)` L165
  - `check_email_id_is_unique(self)` L168
  - `validate_email_id(self)` L187
  - `link_to_contact(self)` L195
  - `update_prospect(self)` L203
  - `remove_link_from_prospect(self)` L218
  - `get_linked_prospects(self)` L227
  - `has_customer(self)` L234
  - `has_opportunity(self)` L237
  - `has_quotation(self)` L240
  - `has_lost_quotation(self)` L245
  - `create_prospect_and_contact(self, data: dict)` [W] L249
  - `create_contact(self)` L259
  - `create_prospect(self, company_name)` L290
- `make_customer(source_name, target_doc=None)` [W] L325
- `make_opportunity(source_name, target_doc=None)` [W] L365
- `make_quotation(source_name, target_doc=None)` [W] L396
- `get_lead_details(lead, posting_date=None, company=None, doctype=None)` [W] L447
- `make_lead_from_communication(communication: str, ignore_communication_links: bool=False)` [W] — raise a issue from email L487
- `get_leads_with_phone_number(number: str | None)` — Return all leads with a phone, WhatsApp or mobile number matching the given number. L522
- `get_lead_with_phone_number(number: str | None)` — Return the latest lead matching the given number, kept for callers of the old helper. L540
- `add_lead_to_prospect(lead: str, prospect: str)` [W] L547

### erpnext.crm.doctype.lead.lead_dashboard
- `get_data()` L1

### erpnext.crm.doctype.lead_source.lead_source
- **class LeadSource**(Document) L9

### erpnext.crm.doctype.lost_reason_detail.lost_reason_detail
- **class LostReasonDetail**(Document) L8

### erpnext.crm.doctype.market_segment.market_segment
- **class MarketSegment**(Document) L8

### erpnext.crm.doctype.opportunity.opportunity
- **class Opportunity**(TransactionBase, CRMNote) L30
  - `onload(self)` L98
  - `add_party_address_and_contact(self)` — Show the party's contacts and addresses first, followed by the ones linked to this Opportu L103
  - `after_insert(self)` L113
  - `validate(self)` L123
  - `on_update(self)` L143
  - `after_delete(self)` L148
  - `update_lead_status(self)` L151
  - `validate_party_specific_items(self)` L155
  - `validate_qty(self)` L181
  - `validate_status(self)` — Refuse a status set by hand only where it contradicts the linked quotations. L190
  - `validate_status_against_quotations(self, quotation_status: str | None)` L201
  - `get_quotation_status(self)` L213
  - `set_lost_on(self)` L219
  - `get_lost_on(self)` L223
  - `set_status(self, update: bool=False, status: str | None=None, update_modified: bool=True)` — Also keep Lost On in step when the status is changed from a linked Quotation. L226
  - `map_fields(self)` L233
  - `set_opportunity_type(self)` L242
  - `set_exchange_rate(self)` L246
  - `calculate_totals(self)` L257
  - `update_prospect(self)` L269
  - `make_new_lead_if_required(self)` — Set lead against new opportunity L303
  - `declare_enquiry_lost(self, lost_reasons_list, competitors, detailed_reason=None)` [W] L352
  - `has_active_quotation(self)` L375
  - `has_ordered_quotation(self)` L381
  - `get_linked_quotations(self, condition: Criterion)` — Quotations made from this Opportunity, linked in the header or in the items. L387
  - `has_lost_quotation(self)` L404
  - `validate_party(self)` L419
  - `validate_cust_name(self)` L423
  - `validate_item_details(self)` L439
- `get_item_details(item_code)` [W] L457
- `make_quotation(source_name, target_doc=None)` [W] L475
- `make_request_for_quotation(source_name, target_doc=None)` [W] L528
- `make_customer(source_name, target_doc=None)` [W] L550
- `make_supplier_quotation(source_name, target_doc=None)` [W] L574
- `set_multiple_status(names: str | list[str], status: str)` [W] L589
- `auto_close_opportunity()` — auto close the `Replied` Opportunities after 7 days L597
- `make_opportunity_from_communication(communication: str, company: str, ignore_communication_links: bool=False)` [W] L615

### erpnext.crm.doctype.opportunity.opportunity_dashboard
- `get_data()` L1

### erpnext.crm.doctype.opportunity_item.opportunity_item
- **class OpportunityItem**(Document) L8

### erpnext.crm.doctype.opportunity_lost_reason.opportunity_lost_reason
- **class OpportunityLostReason**(Document) L8

### erpnext.crm.doctype.opportunity_lost_reason_detail.opportunity_lost_reason_detail
- **class OpportunityLostReasonDetail**(Document) L9

### erpnext.crm.doctype.opportunity_type.opportunity_type
- **class OpportunityType**(Document) L8

### erpnext.crm.doctype.prospect.prospect
- **class Prospect**(CRMNote) L15
  - `onload(self)` L44
  - `validate(self)` L47
  - `validate_leads(self)` L50
  - `throw_lead_in_other_prospect(self, lead: str, other: str)` L62
  - `on_update(self)` L68
  - `on_trash(self)` L71
  - `after_insert(self)` L74
  - `link_with_lead_contact_and_address(self)` L91
- `make_customer(source_name, target_doc=None)` [W] L112
- `make_opportunity(source_name, target_doc=None)` [W] L136
- `get_opportunities(prospect)` [W] L160

### erpnext.crm.doctype.prospect_lead.prospect_lead
- **class ProspectLead**(Document) L8

### erpnext.crm.doctype.prospect_opportunity.prospect_opportunity
- **class ProspectOpportunity**(Document) L8

### erpnext.crm.doctype.sales_stage.sales_stage
- **class SalesStage**(Document) L8

### erpnext.crm.doctype.utils
- `get_last_issue_from_customer(customer_name)` L8
- `get_scheduled_employees_for_popup(communication_medium)` L20
- `strip_number(number: str | None)` — Return only the digits of the number, without leading zeros. L64
- `get_phone_number_key(number: str | None)` — Return the last digits used to compare phone numbers, or None if the number is too short t L74
- `get_phone_number_like_pattern(key: str)` — Return a broad LIKE pattern for stored numbers containing the key's last digits, in any fo L82
- `get_contacts_with_phone_number(number: str | None)` — Return all contacts with a phone number matching the given number. L87

### erpnext.crm.frappe_crm_api
- `create_prospect_against_crm_deal()` [W] L9
- `create_contacts(contacts, organization=None, link_doctype=None, link_docname=None)` L43
- `create_address(doctype, docname, address)` L71
- `check_link_permission(link_doctype, link_docname)` L107
- `link_doc(doc, link_doctype, link_docname)` L113
- `contact_exists(email, mobile_no)` L123
- `create_customer(customer_data=None)` [W] L149
- `validate_frappe_crm_sync()` L178
- `is_crm_installed()` L200
- `remove_allowed_users_on_crm_install()` L204
- `disable_frappe_crm_data_synchronization_on_crm_uninstall()` L218

### erpnext.crm.report.campaign_efficiency.campaign_efficiency
- `execute(filters=None)` L13
- `get_columns(based_on)` L22
- `get_lead_data(filters, based_on)` L36
- `get_converted_customers(leads)` L71
- `get_lead_quotation_count(leads, customers)` L75
- `get_lead_opp_count(leads, customers)` L79
- `get_quotation_ordered_count(leads, customers)` L83
- `count_by_party(doctype, party_type_field, leads, customers, filters=None)` — Count documents made for the leads, or for the customers they were converted to. L93
- `get_order_amount(leads, customers)` L103

### erpnext.crm.report.first_response_time_for_opportunity.first_response_time_for_opportunity
- `execute(filters=None)` L11

### erpnext.crm.report.lead_conversion_time.lead_conversion_time
- `execute(filters=None)` L13
- `get_columns()` L56
- `get_communication_details(filters)` L81
- `get_first_contact_date(email: str)` L140
- `is_recipient(email: str, recipients: str)` L154

### erpnext.crm.report.lead_details.lead_details
- `execute(filters=None)` L13
- `get_columns()` L20
- `get_data(filters)` L79

### erpnext.crm.report.lead_owner_efficiency.lead_owner_efficiency
- `execute(filters=None)` L11
- `get_columns()` L20

### erpnext.crm.report.lost_opportunity.lost_opportunity
- `execute(filters=None)` L12
- `get_columns()` L18
- `get_data(filters)` L71
- `get_conditions(filters)` L99
- `get_join(filters)` L118

### erpnext.crm.report.opportunity_summary_by_sales_stage.opportunity_summary_by_sales_stage
- `execute(filters=None)` L18
- **class OpportunitySummaryBySalesStage**() L23
  - `run(self)` L27
  - `validate_filters(self)` L34
  - `get_columns(self)` L38
  - `set_sales_stage_columns(self)` L64
  - `get_sales_stage_label(self, sales_stage: str)` L90
  - `get_data(self)` L93
  - `get_data_query(self, based_on, data_based_on)` L111
  - `set_missing_sales_stage(self)` L159
  - `get_rows(self)` L163
  - `get_formatted_data(self)` L182
  - `set_formatted_data_based_on_sales_stage(self, based_on, sales_stage, count)` L221
  - `get_conditions(self)` L225
  - `get_chart_data(self)` L247
  - `convert_to_base_currency(self)` L262
  - `get_conversion_rate(self, row: dict, company_currency: str)` L267

### erpnext.crm.report.prospects_engaged_but_not_converted.prospects_engaged_but_not_converted
- `execute(filters=None)` L11
- `set_defaut_value_for_filters(filters)` L20
- `get_columns()` L27
- `get_data(filters)` L68
- `get_references(lead_names: list)` — Map each lead to the names, per DocType, of itself and the documents linked to it that the L85
- `get_received_communications(references: dict, limit: int)` L95
- `get_readable(doctype: str, filters: dict, fields: list)` L117
- `get_lead_filters(filters)` L123
- `get_creation_date_based_on_lead_age(filters)` L132

### erpnext.crm.report.sales_pipeline_analytics.sales_pipeline_analytics
- `execute(filters=None)` L18
- **class SalesPipelineAnalytics**() L23
  - `validate_filters(self)` L27
  - `run(self)` L37
  - `get_columns(self)` L45
  - `set_range_columns(self)` L51
  - `set_pipeline_based_on_column(self)` L57
  - `get_fields(self)` L66
  - `get_data(self)` L93
  - `get_conditions(self)` L142
  - `get_chart_data(self)` L164
  - `get_periodic_data(self)` L178
  - `set_formatted_data(self, period, value, count_or_amount, assigned_to)` L203
  - `check_for_assigned_to(self, period, value, count_or_amount, assigned_to, info)` L226
  - `get_periods(self)` L234
  - `get_period_start(self, day: date, months_per_period: int)` L245
  - `get_period(self, period_start: date)` L248
  - `set_row_periods(self)` L256
  - `append_to_dataset(self, datasets)` L261
  - `append_data(self, pipeline_by, period_by)` L272
  - `convert_to_base_currency(self)` L283
  - `get_conversion_rate(self, row: dict, company_currency: str)` L288

### erpnext.crm.utils
- `disable_opportunity_creation_on_contact_us_disabled(doc, method)` L11
- `update_lead_phone_numbers(contact, method)` — Copy the contact's phone and mobile number to its Lead, including ones cleared on edit. L16
- `get_lead_phone_numbers(contact)` — The primary phone and mobile number, or the first number for both when none is marked prim L30
- `had_phone_numbers(contact)` L39
- `copy_comments(doctype, docname, doc)` L44
- `link_communications(doctype, docname, doc)` L58
- `get_linked_communication_list(doctype, docname)` L66
- `link_communications_with_prospect(communication, method)` L79
- `update_modified_timestamp(communication, method)` L97
- `get_linked_prospect(reference_doctype, reference_name)` L111
- `link_events_with_prospect(event, method)` L128
- `link_open_tasks(ref_doctype, ref_docname, doc)` L138
- `link_open_events(ref_doctype, ref_docname, doc)` L148
- `get_open_activities(ref_doctype, ref_docname)` [W] L157
- `get_open_todos(ref_doctype, ref_docname)` L168
- `get_open_events(ref_doctype, ref_docname)` L182
- `open_leads_opportunities_based_on_todays_event()` L210
- **class CRMNote**(Document) L236
  - `add_note(self, note)` [W] L238
  - `edit_note(self, note: str, row_id: str)` [W] L244
  - `delete_note(self, row_id)` [W] L252
