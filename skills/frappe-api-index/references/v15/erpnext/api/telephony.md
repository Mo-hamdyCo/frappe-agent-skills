# API: telephony

### erpnext.telephony.doctype.call_log.call_log
- **class CallLog**(Document) L24
  - `validate(self)` L53
  - `before_insert(self)` — Add links to all contacts and leads (third party person) with the caller's number. L58
  - `after_insert(self)` L72
  - `on_update(self)` L75
  - `notify_call_agents(self, doc_before_save: 'CallLog', event: str)` L94
  - `is_incoming_call(self)` L99
  - `add_link(self, link_type, link_name)` L102
  - `trigger_call_popup(self)` L105
  - `get_agent_emails(self)` L131
  - `update_received_by(self)` L137
- `add_call_summary_and_call_type(call_log: str, summary: str, call_type: str | None=None)` [W] L144
- `get_employees_with_number(number)` L156
- `link_existing_conversations(doc, state)` — Called from hooks on creation of Contact or Lead to link all the existing conversations. L181
- `get_unlinked_call_logs_with_number(doc, number: str)` — Return call logs from or to the number that are not yet linked to the document. L204
- `get_linked_call_logs(doctype, docname)` L234

### erpnext.telephony.doctype.incoming_call_handling_schedule.incoming_call_handling_schedule
- **class IncomingCallHandlingSchedule**(Document) L9

### erpnext.telephony.doctype.incoming_call_settings.incoming_call_settings
- **class IncomingCallSettings**(Document) L13
  - `validate(self)` — List of validations L33
  - `validate_call_schedule_timeslot(self, schedule: list)` — Make sure that to time slot is ahead of from time slot. L41
  - `validate_call_schedule_overlaps(self, schedule: list)` — Check if any time slots are overlapped in a day schedule. L57
  - `check_timeslots_overlap(ts1: tuple[int, int], ts2: tuple[int, int])` L76
  - `time_to_seconds(time: str | timedelta)` — Convert a time string or the timedelta loaded from the database into a timedelta L82

### erpnext.telephony.doctype.telephony_call_type.telephony_call_type
- **class TelephonyCallType**(Document) L8

### erpnext.telephony.doctype.voice_call_settings.voice_call_settings
- **class VoiceCallSettings**(Document) L11
  - `before_insert(self)` L27
  - `set_user_for_restricted_creator(self)` — Users who may not pick the user create their own settings. L30
- `has_permission(doc: VoiceCallSettings, ptype: str | None=None, user: str | None=None)` — Allow non-admin users to access only their own Voice Call Settings. L39
- `get_permission_query_conditions(user: str | None=None)` — Restrict list views and queries to the user's own record for non-admin users. L47
- `is_admin(user: str)` L56
