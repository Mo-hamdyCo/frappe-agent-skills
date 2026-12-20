# API: projects

### erpnext.projects.doctype.activity_cost.activity_cost
- **class DuplicationError**(frappe.ValidationError) L10
- **class ActivityCost**(Document) L14
  - `validate(self)` L32
  - `set_title(self)` L36
  - `check_unique(self)` L42

### erpnext.projects.doctype.activity_type.activity_type
- **class ActivityType**(Document) L8

### erpnext.projects.doctype.dependent_task.dependent_task
- **class DependentTask**(Document) L8

### erpnext.projects.doctype.project.project
- **class Project**(Document) L41
  - `onload(self)` L97
  - `before_print(self, settings=None)` L110
  - `validate(self)` L113
  - `copy_from_template(self)` — Copy tasks from template L122
  - `create_task_from_template(self, task_details)` L149
  - `calculate_start_date(self, task_details)` L171
  - `calculate_end_date(self, task_details)` L176
  - `update_if_holiday(self, date)` L180
  - `dependency_mapping(self, template_tasks, project_tasks)` L188
  - `reschedule_tasks_moved_by_holidays(self, template_tasks, project_tasks)` — A holiday can push a task past the start of a task that depends on it. L195
  - `set_consumed_material_cost(self)` L207
  - `get_stock_value_consumed(self)` L212
  - `get_stock_entry_additional_costs(self)` L229
  - `check_depends_on_value(self, template_task, project_task, project_tasks)` L245
  - `check_for_parent_tasks(self, template_task, project_task, project_tasks)` L262
  - `extend_group_to_cover(self, group, end_date, project_tasks)` — A holiday can push a child task past the end of its group, so the group ends later too. L272
  - `is_row_updated(self, row, existing_task_data, fields)` L285
  - `update_project(self)` — Called externally by Task L295
  - `after_insert(self)` L301
  - `on_trash(self)` L309
  - `update_percent_complete(self)` L312
  - `validate_completed_status(self)` — Refuse a status set to Completed by hand while the tasks are not all done. L355
  - `get_task_progress(self)` — Average task progress, weighted for Task Weight, and whether a task that counts is unfinis L369
  - `update_costing(self)` L392
  - `calculate_gross_margin(self)` L420
  - `db_set_cost(self, cost_field: str)` L433
  - `update_purchase_costing(self)` L444
  - `get_non_stock_purchase_cost(self)` L447
  - `get_capitalised_landed_cost(self)` L471
  - `update_sales_amount(self)` — Net amount of submitted Sales Order items for the project, split by item as billing is. L483
  - `update_billed_amount(self)` L502
  - `get_billed_amount_from_parent(self)` L505
  - `get_billed_amount_from_child(self)` L518
  - `after_rename(self, old_name, new_name, merge=False)` L529
  - `send_welcome_email(self)` L533
  - `control_access_for_project_users(self)` L555
- `round_percent_complete(percent: float, unfinished: bool)` — Round % Complete to 2 decimals, keeping unfinished work below 100 so the project stays Ope L584
- `get_timeline_data(doctype: str, name: str)` — Return timeline for attendance L592
- `get_project_list(doctype, txt, filters, limit_start, limit_page_length=20, order_by='modified')` L608
- `get_list_context(context=None)` L655
- `get_users_for_project(doctype, txt, searchfield, start, page_len, filters)` [W] L675
- `get_cost_center_name(project)` [W] L702
- `hourly_reminder()` L707
- `is_now_between(from_time, to_time)` — Whether the current time is in the window, which may cross midnight. L716
- `project_status_update_reminder()` L724
- `daily_reminder()` L730
- `twice_daily_reminder()` L739
- `weekly_reminder()` L747
- `get_due_project_updates(project: str, *times)` — Send times already passed today that have no Project Update yet. L760
- `create_duplicate_project(prev_doc: str | dict, project_name: str)` [W] — Create duplicate project based on the old project L768
- `copy_tasks(source_project: str, target_project: str)` — Copy the tasks of a project, pointing parent tasks and dependencies at the copies. L796
- `get_projects_for_collect_progress(frequency, fields)` L822
- `send_project_update_email_to_users(project)` L832
- `collect_project_status()` L863
- `get_uncollected_replies(project_update)` L873
- `get_project_update_replies(project_update)` L885
- `send_project_status_email_to_users()` L920
- `update_project_sales_billing()` L942
- `create_kanban_board_if_not_exists(project: str)` [W] L955
- `get_project_kanban_board(project: str)` L969
- `set_project_status(project: str, status: str)` [W] — set status for project and all related tasks L979
- `get_tasks_in_dependency_order(project: str, status: str)` — Project tasks not in `status`, each after the tasks it depends on. L999
- `get_holiday_list(company=None)` L1014
- `get_users_email(doc)` L1026
- `update_purchase_cost(projects: set[str])` L1030
- `update_consumed_material_cost(projects: set[str])` L1037
- `update_consumed_material_cost_for_vouchers(vouchers: list[tuple[str, str]])` L1044
- `update_costing_and_billing(project: str | None=None)` [W] L1064

### erpnext.projects.doctype.project.project_dashboard
- `get_data()` L4

### erpnext.projects.doctype.project_template.project_template
- **class ProjectTemplate**(Document) L11
  - `validate(self)` L28
  - `validate_template_tasks(self)` L32
  - `validate_dependencies(self)` L58
  - `check_dependent_task_presence(self, task)` L72

### erpnext.projects.doctype.project_template.project_template_dashboard
- `get_data()` L1

### erpnext.projects.doctype.project_template_task.project_template_task
- **class ProjectTemplateTask**(Document) L9

### erpnext.projects.doctype.project_type.project_type
- **class ProjectType**(Document) L10
  - `on_trash(self)` L23

### erpnext.projects.doctype.project_update.project_update
- **class ProjectUpdate**(Document) L9
- `daily_reminder()` [W] L33
- `email_sending(project_name, frequency, date_start, date_end, progress, number_of_drafts, update)` L56

### erpnext.projects.doctype.project_user.project_user
- **class ProjectUser**(Document) L8

### erpnext.projects.doctype.projects_settings.projects_settings
- **class ProjectsSettings**(Document) L8

### erpnext.projects.doctype.task.task
- **class CircularReferenceError**(frappe.ValidationError) L18
- **class ParentIsGroupError**(frappe.ValidationError) L22
- **class Task**(NestedSet) L26
  - `get_customer_details(self)` L79
  - `validate(self)` L85
  - `validate_dates(self)` L102
  - `set_default_weight(self)` L109
  - `validate_parent_expected_end_date(self)` L114
  - `validate_children_expected_end_date(self)` L131
  - `validate_parent_project_dates(self)` L152
  - `report_date_conflict(self, message: str, *fieldnames: str)` — Refuse a date conflict this save causes; warn when a reschedule causes it. L188
  - `validate_status(self)` L203
  - `validate_progress(self)` L219
  - `clear_completion_on_reopen(self)` L226
  - `validate_dependencies_for_template_task(self)` L236
  - `validate_parent_template_task(self)` L241
  - `validate_depends_on_tasks(self)` L250
  - `validate_completed_on(self)` L260
  - `validate_parent_is_group(self)` L264
  - `validate_group_has_no_children(self)` L274
  - `validate_parent_project(self)` — Keep a task in its parent task's project. L285
  - `validate_project_access(self)` — Saving this task recalculates its project, and the project it leaves, with no permission c L303
  - `check_project_access(self, *projects, allow_project_users=False)` L321
  - `validate_children_project(self)` L326
  - `validate_parent_not_completed(self)` L341
  - `update_depends_on(self)` L355
  - `update_nsm_model(self)` L362
  - `on_update(self)` L365
  - `unassign_todo(self)` L375
  - `update_time_and_costing(self)` L381
  - `update_project(self)` L397
  - `update_previous_project(self)` L401
  - `check_recursion(self)` L406
  - `reschedule_dependent_tasks(self)` L427
  - `get_schedule_end_date(self)` — The later of the expected and actual end, as a task that overruns still blocks its depende L468
  - `get_previous_end_date_if_moved_earlier(self, end_date)` L472
  - `get_other_predecessor_end_dates(self, dependents: list[str])` — Latest end of the tasks each dependent waits for, other than this one. L478
  - `move_to_start_after(self, end_date)` — Start on the day after `end_date`, keeping this task's duration. L497
  - `has_webform_permission(self, project=None)` L505
  - `validate_web_form_project_permission(self)` L512
  - `populate_depends_on(self)` L529
  - `remove_from_previous_parent_depends_on(self)` L538
  - `remove_from_parent_depends_on(self, parent_task: str | None)` L543
  - `on_trash(self)` L553
  - `after_delete(self)` L562
  - `update_status(self)` L565
- `check_if_child_exists(name)` [W] L575
- `get_project(doctype, txt, searchfield, start, page_len, filters)` [W] L584
- `set_multiple_status(names: str | list, status: str)` [W] L599
- `set_tasks_as_overdue()` L607
- `make_timesheet(source_name, target_doc=None, ignore_permissions=False)` [W] L621
- `get_children(doctype, parent, task=None, project=None, is_root=False)` [W] L647
- `add_node()` [W] L673
- `add_multiple_tasks(data: str | list, parent: str, project: str | None=None)` [W] L687
- `get_latest_date(*dates)` L704
- `on_doctype_update()` L708

### erpnext.projects.doctype.task.task_dashboard
- `get_data()` L4

### erpnext.projects.doctype.task_depends_on.task_depends_on
- **class TaskDependsOn**(Document) L8

### erpnext.projects.doctype.task_type.task_type
- **class TaskType**(Document) L9

### erpnext.projects.doctype.timesheet.timesheet
- **class OverlapError**(frappe.ValidationError) L29
- **class OverWorkLoggedError**(frappe.ValidationError) L33
- **class Timesheet**(Document) L37
  - `validate(self)` L80
  - `set_exchange_rate(self)` — A company currency Timesheet always has rate 1. A foreign one without a rate gets L94
  - `is_currency_changed(self)` — Currency changed but the exchange rate did not, e.g. through the API. L108
  - `validate_exchange_rate(self)` L115
  - `get_company_currency(self)` L124
  - `calculate_hours(self)` L129
  - `calculate_total_amounts(self)` L134
  - `calculate_percentage_billed(self)` L157
  - `update_billing_hours(self, args)` L164
  - `is_hours_changed(self, time_log)` — Hours changed but the billing hours did not, e.g. through the API. L177
  - `get_saved_time_log(self, time_log)` L185
  - `set_status(self)` L190
  - `set_user(self)` L202
  - `set_dates(self)` L205
  - `before_cancel(self)` L214
  - `on_cancel(self)` L224
  - `before_submit(self)` L227
  - `on_submit(self)` L230
  - `validate_mandatory_fields(self, require_from_time=False)` L234
  - `update_task_and_project(self)` L247
  - `set_missing_from_time(self)` L265
  - `validate_dates(self)` L274
  - `validate_time_logs(self)` L281
  - `validate_activity_type(self, data)` L289
  - `set_to_time(self, data)` L295
  - `get_time_logs_that_change_totals(self)` — Saved and new versions of the rows whose values used in totals change, and the removed row L303
  - `check_task_and_project_access(self, time_logs)` — update_task_and_project saves the Task and Project of these rows ignoring permissions, L314
  - `validate_overlap(self, data)` L335
  - `set_project(self, data)` L340
  - `validate_project(self, data)` L343
  - `validate_overlap_for(self, fieldname, args, value, ignore_validation=False)` L351
  - `get_overlap_for(self, fieldname, args, value)` L364
  - `check_internal_overlap(self, fieldname, args)` L396
  - `update_cost(self)` L418
  - `clear_unchanged_rates(self, time_log)` — Rates kept from the previous employee are fetched again for the new one. L451
  - `update_time_rates(self, ts_detail)` L461
- `get_hours(time_log: Document)` — Hours from the times if set, as entered hours can carry more decimals. L466
- `get_values_used_in_totals(time_log: Document | None)` — The values of a time log that Task and Project totals use, unrounded so that any change co L473
- `get_projectwise_timesheet_data(project: str | None=None, parent: str | None=None, from_time: str | None=None, to_time: str | None=None, customer: str | None=None)` [W] L498
- `get_timesheet_detail_rate(timelog, currency)` [W] L557
- `get_timesheet(doctype, txt, searchfield, start, page_len, filters)` [W] L594
- `get_timesheet_data(name, project=None)` [W] L628
- `make_sales_invoice(source_name: str, item_code: str | None=None, customer: str | None=None, currency: str | None=None)` [W] L649
- `get_activity_cost(employee=None, activity_type=None, currency=None, transaction_date=None)` [W] L706
- `get_events(start, end, filters=None)` [W] — Returns events for Gantt / Calendar view rendering. L763
- `get_timesheets_list(doctype, txt, filters, limit_start, limit_page_length=20, order_by='modified')` L791
- `get_list_context(context=None)` L841

### erpnext.projects.doctype.timesheet.timesheet_dashboard
- `get_data()` L4

### erpnext.projects.doctype.timesheet_detail.timesheet_detail
- **class TimesheetDetail**(Document) L8

### erpnext.projects.report.billing_summary
- `get_columns()` L10
- `get_data(filters)` L44
- `get_timesheets(filters)` L95
- `get_timesheet_details(filters, timesheet_list)` L117
- `get_billable_and_total_duration(activity, start_time, end_time)` L144

### erpnext.projects.report.daily_timesheet_summary.daily_timesheet_summary
- `execute(filters=None)` L12
- `get_column()` L27
- `get_data(conditions, filters)` L42
- `get_conditions(filters)` L57

### erpnext.projects.report.delayed_tasks_summary.delayed_tasks_summary
- `execute(filters=None)` L12
- `get_data(filters)` L22
- `get_conditions(filters)` L62
- `get_chart_data(data)` L75
- `get_columns()` L107

### erpnext.projects.report.employee_billing_summary.employee_billing_summary
- `execute(filters=None)` L10

### erpnext.projects.report.project_billing_summary.project_billing_summary
- `execute(filters=None)` L10

### erpnext.projects.report.project_summary.project_summary
- `execute(filters=None)` L9
- `set_task_counts(projects)` L34
- `get_columns()` L52
- `get_chart_data(data)` L93
- `get_report_summary(data)` L120

### erpnext.projects.report.project_wise_stock_tracking.project_wise_stock_tracking
- `execute(filters=None)` L9
- `get_columns()` L37
- `get_project_details()` L53
- `get_purchased_items_cost()` L70
- `get_issued_items_cost()` L93
- `get_delivered_items_cost()` L118
- `sum_amount_by_project(rows)` L140

### erpnext.projects.report.timesheet_billing_summary.timesheet_billing_summary
- `execute(filters=None)` L12
- `get_columns(filters, group_fieldname=None)` L30
- `get_data(filters)` L97
- `group_by(data, fieldname)` L131
- `get_group_value(row, fieldname)` L168
- `get_report_summary(data)` L174

### erpnext.projects.utils
- `query_task(doctype, txt, searchfield, start, page_len, filters)` [W] L12

### erpnext.projects.web_form.tasks.tasks
- `get_context(context)` L6
