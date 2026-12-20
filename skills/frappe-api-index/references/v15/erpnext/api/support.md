# API: support

### erpnext.support.doctype.issue.issue
- **class Issue**(Document) L20
  - `validate(self)` L65
  - `on_update(self)` L80
  - `restore_staff_only_fields(self)` — Customer and status are set by the support team, not by portal or web form users. L86
  - `set_lead_contact(self, email_id)` L92
  - `create_communication(self)` L112
  - `get_timeline_communications(self, after=None)` — Return the Communications on this Issue's timeline, split by how they are attached. L132
  - `split_issue(self, subject: str, communication_id: str)` [W] L165
- `get_list_context(context=None)` L242
- `get_issue_list(doctype, txt, filters, limit_start, limit_page_length=20, order_by=None)` L253
- `set_multiple_status(names, status)` [W] L277
- `set_status(name, status)` [W] L286
- `auto_close_tickets()` — Auto-close replied support tickets as defined on `close_issue_after_days` in Support Setti L293
- `has_website_permission(doc, ptype, user, verbose=False)` L320
- `update_issue(contact, method)` — Called when Contact is deleted L333
- `make_task(source_name, target_doc=None)` [W] L339
- `make_issue_from_communication(communication: str, ignore_communication_links: bool=False)` [W] — raise a issue from email L344
- `get_time_in_timedelta(time)` — Converts datetime.time(10, 36, 55, 961454) to datetime.timedelta(seconds=38215) L367
- `set_first_response_time(communication, method)` L374
- `is_first_response(issue)` L382
- `calculate_first_response_time(issue, first_responded_on)` L391
- `get_time_in_seconds(date)` L457
- `get_working_hours(date, support_hours)` L461
- `is_work_day(date, support_hours)` L469
- `is_during_working_hours(date, support_hours)` L477
- `get_elapsed_time(start_time, end_time)` L485
- `calculate_initial_frt(issue_creation_date, days_in_between, support_hours)` L489
- `is_before_working_hours(date, support_hours)` L500
- `get_holidays(holiday_list_name)` L508

### erpnext.support.doctype.issue.issue_dashboard
- `get_data()` L4

### erpnext.support.doctype.issue_priority.issue_priority
- **class IssuePriority**(Document) L8

### erpnext.support.doctype.issue_type.issue_type
- **class IssueType**(Document) L8

### erpnext.support.doctype.pause_sla_on_status.pause_sla_on_status
- **class PauseSLAOnStatus**(Document) L9

### erpnext.support.doctype.service_day.service_day
- **class ServiceDay**(Document) L9

### erpnext.support.doctype.service_level_agreement.service_level_agreement
- **class ServiceLevelAgreement**(Document) L33
  - `validate(self)` L69
  - `check_priorities(self)` L77
  - `check_support_and_resolution(self)` L119
  - `validate_doc(self)` L141
  - `validate_selected_doctype(self)` L183
  - `validate_status_field(self)` L204
  - `validate_condition(self)` L213
  - `get_service_level_agreement_priority(self, priority)` L221
  - `before_insert(self)` L232
  - `on_trash(self)` L245
  - `after_insert(self)` L248
  - `on_update(self)` L251
  - `clear_cache(self)` L254
  - `create_docfields(self, meta, service_level_agreement_fields)` L258
  - `create_custom_fields(self, meta, service_level_agreement_fields)` L291
  - `reset_field_properties(self, field, field_dt, sla_field)` L315
- `check_agreement_status()` L331
- `get_active_service_level_agreement_for(doc)` L344
- `is_valid_today(agreement)` L402
- `get_sla_entities(customer: str | None)` L409
- `get_selected_or_first(agreements: list, selected: str | None)` — Keep the SLA already on the document while it still applies, else the best match. L415
- `get_context(doc)` L423
- `get_customer_group(customer)` L431
- `get_customer_territory(customer)` L441
- `get_service_level_agreement_filters(doctype, name, customer=None)` [W] L452
- `get_repeated(values)` L487
- `get_documents_with_active_service_level_agreement()` L499
- `set_documents_with_active_service_level_agreement()` L508
- `apply(doc, method=None)` L522
- `stays_resolved(doc)` — A document that remains resolved keeps the SLA outcome it was resolved with. L545
- `remove_sla_if_applied(doc)` L560
- `process_sla(doc, sla)` L567
- `handle_status_change(doc, apply_sla_for_resolution)` L581
- `get_fulfillment_statuses(service_level_agreement)` L661
- `get_hold_statuses(service_level_agreement)` L670
- `update_response_and_resolution_metrics(doc, apply_sla_for_resolution)` L679
- `get_expected_time_for(parameter, service_level, start_date_time)` L687
- `add_working_seconds(start_date_time, allotted_seconds, service_level)` L692
- `get_working_seconds_between(start_date_time, end_date_time, service_level)` L744
- `get_working_seconds_on(day, working_hours, start_date_time, end_date_time)` L760
- `get_allotted_seconds(parameter, service_level)` L767
- `get_support_days(service_level)` L779
- `set_resolution_time(doc)` L791
- `change_service_level_agreement_and_priority(self)` L822
- `get_response_and_resolution_duration(doc)` L845
- `reset_service_level_agreement(doctype: str, docname: str, reason: str, user: str | None=None)` [W] L853
- `reset_resolution_metrics(doc)` L874
- `on_communication_update(doc, status)` L886
- `set_response_by(doc, start_date_time, priority)` L940
- `set_resolution_by(doc, start_date_time, priority)` L946
- **class SLADeadline**() L952
  - `get(self, moves_on_resume: bool=True)` L963
  - `get_previous_hold_seconds(self)` — Working time by which earlier holds moved the saved deadline. L970
  - `get_resumed_hold_seconds(self)` — Working time of the hold that ends with this save, if it began before the deadline. L983
  - `get_previous_deadline(self)` L995
  - `get_previous_calendar(self)` L999
  - `get_previous_deadline_without_hold(self, previous_calendar: dict)` L1011
- `get_hold_start(doc)` — A resolved document is on hold since its resolution, others since they were paused. L1027
- `get_current_time()` L1033
- `record_assigned_users_on_failure(doc)` L1037
- `get_service_level_agreement_fields(doctype: str)` L1047
- `update_agreement_status_on_custom_status(doc)` L1119
- `update_agreement_status(doc, apply_sla_for_resolution)` L1124
- `has_missed_deadline(doc, done_on_field: str, deadline_field: str)` — Done after the deadline, or not done and the deadline passed before now or before the hold L1145
- `fail_overdue_agreements()` — Hourly: an open document fails its SLA once a deadline passes, but not while it is on hold L1155
- `get_overdue_documents(doctype: str)` L1165
- `fail_agreement_if_overdue(doctype: str, name: str)` — Rechecks the locked document, since a save or reset may have moved it after the query. L1180
- `is_overdue(doc)` L1187
- `is_holiday(date, holidays)` L1195
- `get_time_in_timedelta(time)` — Converts datetime.time(10, 36, 55, 961454) to datetime.timedelta(seconds=38215). L1199
- `now_datetime(user)` L1206
- `convert_utc_to_user_timezone(utc_timestamp, user)` L1211
- `get_tz(user)` L1222
- `get_user_time(user, to_string=False)` [W] L1227
- `get_sla_doctypes()` [W] L1233
- `add_sla_doctypes(bootinfo)` L1243

### erpnext.support.doctype.service_level_priority.service_level_priority
- **class ServiceLevelPriority**(Document) L9

### erpnext.support.doctype.sla_fulfilled_on_status.sla_fulfilled_on_status
- **class SLAFulfilledOnStatus**(Document) L8

### erpnext.support.doctype.support_search_source.support_search_source
- **class SupportSearchSource**(Document) L8

### erpnext.support.doctype.support_settings.support_settings
- **class SupportSettings**(Document) L8

### erpnext.support.doctype.warranty_claim.warranty_claim
- **class WarrantyClaim**(TransactionBase) L12
  - `validate(self)` L52
  - `warn_if_serial_no_not_delivered_to_customer(self)` — Warn only: a serial can change hands without a delivery, so the claim is still allowed. L65
  - `get_serial_no_ownership_warning(self)` L75
  - `on_cancel(self)` L91
  - `on_update(self)` L104
- `make_maintenance_visit(source_name, target_doc=None)` [W] L109

### erpnext.support.report.first_response_time_for_issues.first_response_time_for_issues
- `execute(filters=None)` L13
- `get_epoch_seconds(field: Field)` L44

### erpnext.support.report.issue_analytics.issue_analytics
- `execute(filters=None)` L16
- **class IssueAnalytics**() L22
  - `run(self)` L28
  - `get_columns(self)` L35
  - `get_data(self)` L90
  - `get_period(self, date)` L94
  - `get_period_date_ranges(self)` L115
  - `get_issues(self)` L147
  - `get_common_filters(self)` L162
  - `get_rows(self)` L175
  - `get_periodic_data(self)` L200
  - `get_period_of(self, date)` — Label of the period whose date range holds the date. L221
  - `get_chart_data(self)` L226

### erpnext.support.report.issue_summary.issue_summary
- `execute(filters=None)` L14
- **class IssueSummary**() L20
  - `run(self)` L24
  - `get_columns(self)` L32
  - `get_data(self)` L112
  - `get_issues(self)` L116
  - `get_common_filters(self)` L142
  - `get_rows(self)` L155
  - `get_summary_data(self)` L185
  - `get_metrics_data(self)` L221
  - `set_metrics_by_assignee(self)` — Average each metric over the assignee's issues that have it set, as SQL AVG does. L277
  - `get_chart_data(self)` L296
  - `get_report_summary(self)` L334

### erpnext.support.report.support_hour_distribution.support_hour_distribution
- `execute(filters=None)` L23
- `get_data(filters)` L35
- `get_hours_count(start_time, end_time)` L56
- `get_columns()` L70
- `get_chart_data(timeslot_wise_count)` L88

### erpnext.support.web_form.issues.issues
- `get_context(context)` L1
