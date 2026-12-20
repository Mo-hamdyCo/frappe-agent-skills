# API: automation

### frappe.automation.doctype.assignment_rule.assignment_rule
- **class AssignmentRule**(Document) L15
  - `validate(self)` L44
  - `clear_cache(self)` L48
  - `validate_document_types(self)` L53
  - `validate_assignment_days(self)` L59
  - `apply_unassign(self, doc, assignments)` L68
  - `apply_assign(self, doc)` L74
  - `do_assignment(self, doc)` L78
  - `clear_assignment(self, doc)` — Clear assignments L104
  - `close_assignments(self, doc)` — Close assignments L109
  - `get_user(self, doc)` — Get the next user for assignment L116
  - `get_user_round_robin(self)` — Get next user based on round robin L129
  - `get_user_load_balancing(self)` — Assign to the user with least number of open assignments L149
  - `get_user_based_on_field(self, doc)` L171
  - `get_weighted_user(self)` — Assign to the user based on weights assigned to users L176
  - `safe_eval(self, fieldname, doc)` L203
  - `get_assignment_days(self)` L214
  - `is_rule_not_applicable_today(self)` L217
- `get_assignments(doc)` L223
- `bulk_apply(doctype: str, docnames: str | list[str])` [W] L235
- `reopen_closed_assignment(doc)` L253
- `apply(doc=None, method=None, doctype=None, name=None)` L272
- `update_due_date(doc, state=None)` — Run on_update on every Document (via hooks.py) L372
- `get_assignment_rules()` L425
- `get_repeated(values: Iterable)` L429

### frappe.automation.doctype.assignment_rule_day.assignment_rule_day
- **class AssignmentRuleDay**(Document) L8

### frappe.automation.doctype.assignment_rule_user.assignment_rule_user
- **class AssignmentRuleUser**(Document) L8

### frappe.automation.doctype.auto_repeat.auto_repeat
- **class AutoRepeat**(Document) L43
  - `validate(self)` L73
  - `before_insert(self)` L88
  - `on_update(self)` L94
  - `on_trash(self)` L97
  - `set_dates(self)` L101
  - `unlink_if_applicable(self)` L109
  - `validate_reference_doctype(self)` L113
  - `validate_reference_permission(self)` L123
  - `validate_submit_on_creation(self)` L133
  - `validate_dates(self)` L141
  - `validate_email_id(self)` L159
  - `validate_auto_repeat_days(self)` L171
  - `update_auto_repeat_id(self)` L183
  - `update_status(self)` L193
  - `is_completed(self)` L201
  - `get_auto_repeat_schedule(self)` [W] L205
  - `create_documents(self)` L233
  - `make_new_document(self)` L254
  - `update_doc(self, new_doc, reference_doc)` L271
  - `set_auto_repeat_period(self, new_doc, reference_doc=None)` — Set the invoice period of the new document, counted from the period of the reference docum L303
  - `get_next_schedule_date(self, schedule_date, for_full_schedule=False)` — Returns the next schedule date for auto repeat after a recurring document has been created L321
  - `get_days(self, schedule_date)` L357
  - `get_offset_for_weekly_frequency(self, schedule_date)` L366
  - `get_auto_repeat_days(self)` L385
  - `send_notification(self, new_doc)` — Notify concerned people about recurring document generation L388
  - `fetch_linked_contacts(self)` [W] L446
  - `disable_auto_repeat(self)` L460
  - `notify_error_to_user(self, error_log)` L463
- `get_next_date(dt, mcount, day=None)` L483
- `get_auto_repeat_period(anchor, frequency, n)` — Return period n as `[anchor + n * frequency, anchor + (n + 1) * frequency - 1 day]`. L489
- `get_next_weekday(current_schedule_day, weekdays)` L502
- `make_auto_repeat_entry()` L515
- `create_repeated_entries(data)` L525
- `get_auto_repeat_entries(date=None)` L543
- `make_auto_repeat(doctype: str, docname: str | int, frequency: str='Daily', start_date: str | datetime | None=None, end_date: str | datetime | None=None)` [W] L559
- `get_auto_repeat_doctypes(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: str | dict | list)` [W] L582
- `update_reference(docname: str, reference: str)` [W] L609
- `generate_message_preview(name: str)` [W] L618

### frappe.automation.doctype.auto_repeat_day.auto_repeat_day
- **class AutoRepeatDay**(Document) L8

### frappe.automation.doctype.milestone.milestone
- **class Milestone**(Document) L8
- `on_doctype_update()` L26

### frappe.automation.doctype.milestone_tracker.milestone_tracker
- **class MilestoneTracker**(Document) L10
  - `on_update(self)` L24
  - `on_trash(self)` L27
  - `apply(self, doc)` L30
- `evaluate_milestone(doc, event)` L47
- `get_milestone_trackers(doctype)` L61

### frappe.automation.doctype.reminder.reminder
- **class Reminder**(Document) L11
  - `clear_old_logs(days=30)` L29
  - `validate(self)` L36
  - `send_reminder(self)` L41
- `create_new_reminder(remind_at: str, description: str, reminder_doctype: str | None=None, reminder_docname: str | None=None)` [W] L60
- `send_reminders()` L76
