# API: desk

### frappe.desk.calendar
- `update_event(args: str, field_map: str)` [W] — Updates Event (called via calendar) based on passed `field_map` L13
- `get_event_conditions(doctype, filters=None)` — Returns SQL conditions with user permissions and filters for event queries L23
- `get_events(doctype: str, start: str | date, end: str | date, field_map: str, filters: str | None=None, fields: str | list[str] | None=None)` [W] L34

### frappe.desk.desk_page
- `get(name)` — Return the :term:`doclist` of the `Page` specified by `name` L7
- `getpage(name: str)` [W guest] — Load the page from `frappe.form` and send it via `frappe.response` L25

### frappe.desk.desktop
- `handle_not_exist(fn)` L19
- **class Workspace**() L31
  - `is_permitted(self)` — Returns true if Has Role is not set or the user is allowed. L78
  - `get_cached(self, cache_key, fallback_fn)` L95
  - `get_can_read_items(self)` L106
  - `get_allowed_modules(self)` L112
  - `get_onboarding_doc(self, onboarding)` L118
  - `is_item_allowed(self, name, item_type)` L143
  - `build_workspace(self)` L168
  - `is_custom_block_permitted(self, custom_block_name)` L216
  - `get_links(self)` L234
  - `get_charts(self)` L273
  - `get_shortcuts(self)` L287
  - `get_quick_lists(self)` L315
  - `get_onboardings(self)` L331
  - `get_onboarding_steps(self, onboarding_doc)` L348
  - `get_number_cards(self)` L362
  - `get_custom_blocks(self)` L377
- `get_desktop_page(page: str)` [W] — Applies permissions, customizations and returns the configruration for a page L398
- `get_workspace_sidebar_items()` [W] — Get list of sidebar items for desk L431
- `get_table_with_counts()` L496
- `get_custom_reports_and_doctypes(module)` L504
- `get_custom_doctype_list(module)` L511
- `get_custom_report_list(module)` — Returns list on new style reports for modules. L530
- `save_new_widget(doc, page, blocks, new_widgets)` L556
- `clean_up(original_page, blocks)` L596
- `new_widget(config, doctype, parentfield)` L619
- `prepare_widget(config, doctype, parentfield)` — Create widget child table entries with parent details L641
- `update_onboarding_step(name: str | int, field: str, value: int | str)` [W] — Update status of onboaridng step L677

### frappe.desk.doctype.bulk_update.bulk_update
- **class BulkUpdate**(Document) L15
  - `bulk_update(self)` [W] L33
- `submit_cancel_or_update_docs(doctype: str, docnames: str | list[str], action: str='submit', data: str | dict[str, Any] | None=None, task_id: str | None=None)` [W] L54
- `show_progress(docnames, message, i, description)` L126

### frappe.desk.doctype.calendar_view.calendar_view
- **class CalendarView**(Document) L7

### frappe.desk.doctype.changelog_feed.changelog_feed
- **class ChangelogFeed**(Document) L13
- `fetch_changelog_feed()` — Fetches changelog feed items from source using `get_changelog_feed` hook and stores in the L31
- `get_changelog_feed_items()` — Returns a list of latest 10 changelog feed items L66
- `get_feed(since)` — 'What's New' feed implementation for Frappe L89

### frappe.desk.doctype.console_log.console_log
- **class ConsoleLog**(Document) L8
  - `after_delete(self)` L22

### frappe.desk.doctype.custom_html_block.custom_html_block
- **class CustomHTMLBlock**(Document) L10
  - `validate(self)` L27
  - `validate_private(self)` L30
- `get_custom_blocks_for_user(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict | str | list | None=None)` [W] L36

### frappe.desk.doctype.dashboard.dashboard
- **class Dashboard**(Document) L14
  - `on_update(self)` L34
  - `validate(self)` L46
  - `validate_custom_options(self)` L62
- `get_permission_query_conditions(user)` L70
- `get_permitted_charts(dashboard_name: str)` [W] L88
- `get_permitted_cards(dashboard_name: str)` [W] L104
- `get_non_standard_charts_in_dashboard(dashboard)` L109
- `get_non_standard_cards_in_dashboard(dashboard)` L114
- `get_non_standard_warning_message(non_standard_docs_map)` L119

### frappe.desk.doctype.dashboard_chart.dashboard_chart
- `get_permission_query_conditions(user)` L26
- `has_permission(doc, ptype, user)` L70
- `get(chart_name: str | None=None, chart: str | dict[str, Any] | None=None, no_cache: bool | int | None=None, filters: str | list | dict[str, Any] | None=None, from_date: str | datetime | None=None, to_date: str | datetime | None=None, timespan: str | None=None, time_interval: str | None=None, heatmap_year: str | int | None=None, refresh: bool | int | None=None)` [W] L92
- `create_dashboard_chart(args: str | dict[str, Any])` [W] L143
- `create_report_chart(args: str | dict[str, Any])` [W] L160
- `add_chart_to_dashboard(args: str | dict[str, Any])` [W] L169
- `get_chart_config(chart, filters, timespan, timegrain, from_date, to_date)` L187
- `get_heatmap_chart_config(chart, filters, heatmap_year)` L226
- `get_group_by_chart_config(chart, filters)` L264
- `get_aggregate_function(chart_type)` L291
- `get_result(data, timegrain, from_date, to_date, chart_type)` L299
- `get_charts_for_user(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: str | list | dict[str, Any])` [W] L320
- **class DashboardChart**(Document) L329
  - `on_update(self)` L374
  - `validate(self)` L379
  - `check_required_field(self)` L388
  - `check_document_type(self)` L408
  - `validate_custom_options(self)` L412
- `get_parent_doctypes(child_type: str)` [W] — Get all parent doctypes that have the child doctype. L421

### frappe.desk.doctype.dashboard_chart_field.dashboard_chart_field
- **class DashboardChartField**(Document) L8

### frappe.desk.doctype.dashboard_chart_link.dashboard_chart_link
- **class DashboardChartLink**(Document) L8

### frappe.desk.doctype.dashboard_chart_source.dashboard_chart_source
- `get_config(name)` [W] L13
- **class DashboardChartSource**(Document) L23
  - `on_update(self)` L37

### frappe.desk.doctype.dashboard_settings.dashboard_settings
- **class DashboardSettings**(Document) L13
- `create_dashboard_settings(user: str)` [W] L29
- `get_permission_query_conditions(user)` L38
- `has_permission(doc, ptype='read', user=None)` L45
- `save_chart_config(reset: int | str | bool, config: str | dict[str, Any], chart_name: str)` [W] L52

### frappe.desk.doctype.desktop_icon.desktop_icon
- **class DesktopIcon**(Document) L13
  - `validate(self)` L42
  - `on_trash(self)` L46
- `after_doctype_insert()` L50
- `get_desktop_icons(user=None)` — Return desktop icons for user L54
- `add_user_icon(_doctype, _report=None, label=None, link=None, type='link', standard=0)` [W] — Add a new user desktop icon to the desktop L154
- `set_order(new_order, user=None)` [W] — set new order by duplicating user icons (if user is set) or set global order L233
- `set_desktop_icons(visible_list, ignore_duplicate=True)` — Resets all lists and makes only the given one standard, L255
- `set_hidden_list(hidden_list, user=None)` — Sets property `hidden`=1 in **Desktop Icon** for given user. L290
- `set_hidden(module_name, user=None, hidden=1)` — Set module hidden property for given user. If user is not specified, L311
- `get_all_icons()` L330
- `clear_desktop_icons_cache(user=None)` L336
- `get_user_copy(module_name, user=None)` — Return user copy (Desktop Icon) of the given module_name. If user copy does not exist, cre L341
- `make_user_copy(module_name, user)` — Insert and return the user copy of a standard Desktop Icon L360
- `sync_desktop_icons()` — Sync desktop icons from all apps L394
- `sync_from_app(app)` — Sync desktop icons from app. To be called during install L400
- `update_icons(hidden_list, user=None)` [W] — update modules L440
- `get_context(context)` L449
- `get_module_icons(user=None)` [W] L462
- `get_user_icons(user)` — Get user icons for module setup page L478
- `hide(name, user=None)` [W] L562

### frappe.desk.doctype.event.event
- **class Event**(Document) L47
  - `validate(self)` L96
  - `before_save(self)` L118
  - `on_update(self)` L121
  - `on_trash(self)` L124
  - `sync_communication(self)` L135
  - `create_communication(self, participant: 'EventParticipants')` L159
  - `update_communication(self, participant: 'EventParticipants', communication: 'Communication')` L164
  - `add_participant(self, doctype, docname)` — Add a single participant to event participants L180
  - `add_participants(self, participants)` — Add participant entry L195
  - `set_participants_email(self)` L204
  - `remove_event_from_user_settings(self)` L220
- `update_attending_status(event_name: str, attendee: str, status: str)` [W] L239
- `delete_communication(event: str | dict[str, Any], reference_doctype: str, reference_docname: str | int)` [W] L262
- `get_permission_query_conditions(user)` L283
- `has_permission(doc, ptype=None, user=None)` L294
- `send_event_digest()` L307
- `get_events(start: str | date, end: str | date, user: str | None=None, for_reminder: bool=False, filters: str | list | dict[str, Any] | None=None)` [W] L339
- `delete_events(ref_type, ref_name, delete_event=False)` L506
- `set_status_of_events()` L528

### frappe.desk.doctype.event_notifications.event_notifications
- **class EventNotifications**(Document) L8

### frappe.desk.doctype.event_participants.event_participants
- **class EventParticipants**(Document) L6

### frappe.desk.doctype.form_tour.form_tour
- **class FormTour**(Document) L12
  - `before_save(self)` L44
  - `on_update(self)` L67
  - `on_trash(self)` L73
- `reset_tour(tour_name: str)` [W] L78
- `update_user_status(value: str, step: str)` [W] L92
- `get_onboarding_ui_tours()` L108

### frappe.desk.doctype.form_tour_step.form_tour_step
- **class FormTourStep**(Document) L8

### frappe.desk.doctype.global_search_doctype.global_search_doctype
- **class GlobalSearchDocType**(Document) L8

### frappe.desk.doctype.global_search_settings.global_search_settings
- **class GlobalSearchSettings**(Document) L9
  - `validate(self)` L22
- `get_doctypes_for_global_search()` L46
- `reset_global_search_settings_doctypes()` [W] L55
- `update_global_search_doctypes()` L60
- `show_message(progress, msg)` L99

### frappe.desk.doctype.kanban_board.kanban_board
- **class KanbanBoard**(Document) L11
  - `validate(self)` L31
  - `on_change(self)` L34
  - `before_insert(self)` L38
  - `validate_column_name(self)` L42
- `get_permission_query_conditions(user)` L48
- `has_permission(doc, ptype, user)` L58
- `get_kanban_boards(doctype: str)` [W] — Get Kanban Boards for doctype to show in List View L69
- `add_column(board_name: str, column_title: str)` [W] — Adds new column to Kanban Board L79
- `archive_restore_column(board_name: str, column_title: str, status: str)` [W] — Set column's status to status L93
- `update_order(board_name: str, order: str)` [W] — Save the order of cards in columns L106
- `update_order_for_single_card(board_name: str, docname: str, from_colname: str, to_colname: str, old_index: str | int, new_index: str | int)` [W] — Save the order of cards in columns L138
- `get_kanban_column_order_and_index(board, colname)` L180
- `add_card(board_name: str, docname: str, colname: str)` [W] L190
- `quick_kanban_board(doctype: str, board_name: str, field_name: str, project: str | None=None)` [W] — Create new KanbanBoard quickly with default options L207
- `get_order_for_column(board, colname)` L241
- `update_column_order(board_name: str, order: str)` [W] — Set the order of columns in Kanban Board L250
- `set_indicator(board_name: str, column_name: str, indicator: str)` [W] — Set the indicator color of column L283
- `save_settings(board_name: str, settings: str)` [W] L297

### frappe.desk.doctype.kanban_board_column.kanban_board_column
- **class KanbanBoardColumn**(Document) L7

### frappe.desk.doctype.list_filter.list_filter
- **class ListFilter**(Document) L7

### frappe.desk.doctype.list_view_settings.list_view_settings
- **class ListViewSettings**(Document) L10
- `save_listview_settings(doctype: str, listview_settings: str | dict[str, Any], removed_listview_fields: str | list[str])` [W] L32
- `set_listview_fields(doctype, listview_fields, removed_listview_fields)` L53
- `set_in_list_view_property(doctype, field, value)` L65
- `get_default_listview_fields(doctype: str)` [W] L92

### frappe.desk.doctype.module_onboarding.module_onboarding
- **class ModuleOnboarding**(Document) L10
  - `on_update(self)` L31
  - `get_steps(self)` L38
  - `get_allowed_roles(self)` L41
  - `check_completion(self)` L48
  - `mark_as_completed(self)` L61
  - `reset_progress(self)` [W] L66
  - `before_export(self, doc)` L76
  - `reset_onboarding(self)` L79

### frappe.desk.doctype.note.note
- **class Note**(Document) L10
  - `validate(self)` L29
  - `before_print(self, settings=None)` L41
  - `mark_seen_by(self, user: str)` L45
- `mark_as_seen(note: str)` [W] L54
- `get_permission_query_conditions(user)` L70
- `has_permission(doc, user)` L77
- `get_unseen_notes()` L81
- `reset_notes()` [W] L91

### frappe.desk.doctype.note_seen_by.note_seen_by
- **class NoteSeenBy**(Document) L7

### frappe.desk.doctype.notification_log.notification_log
- **class NotificationLog**(Document) L13
  - `before_insert(self)` L40
  - `after_insert(self)` L60
  - `clear_old_logs(days=180)` L70
- `get_skip_email_types()` — Notification Types whose log should not additionally send its own email. L93
- `get_self_notify_types()` — Notification Types delivered even when the recipient is also the actor. L98
- `get_permission_query_conditions(for_user)` L103
- `has_permission(doc, ptype='read', user=None)` L113
- `get_title(doctype, docname, title_field=None)` L119
- `get_title_html(title)` L127
- `enqueue_create_notification(users: list[str] | str, doc: dict, dedupe_on: list[str] | None=None)` — Send notification to users. L131
- `make_notification_logs(doc, users)` L164
- `send_notification_email(doc: NotificationLog)` L199
- `get_email_header(doc, language: str | None=None)` L234
- `get_notification_logs(limit=20)` [W] L250
- `mark_all_as_read()` [W] L266
- `mark_as_read(docname: str)` [W] L277
- `trigger_indicator_hide()` [W] L292
- `set_notifications_as_unseen(user)` L296

### frappe.desk.doctype.notification_settings.notification_settings
- **class NotificationSettings**(Document) L8
  - `on_update(self)` L37
- `is_notifications_enabled(user)` L43
- `is_email_notifications_enabled(user)` L50
- `is_email_enabled_for_feature(user, fieldname)` — Per-feature email toggle (e.g. event reminders, thread emails on assigned docs). L57
- `is_email_notifications_enabled_for_type(user, notification_type)` — Whether `user` should be emailed for a given registered Notification Type. L72
- `create_notification_settings(user)` L103
- `get_default_email_notification_types()` — Notification Types a new user gets emails for by default (opt-out model). L112
- `get_emailable_notification_types()` [W] — All enabled Notification Types, used to render the email-types checkbox grid. L128
- `toggle_notifications(user: str, enable: bool=False, ignore_permissions=False)` L134
- `get_subscribed_documents()` [W] L147
- `get_permission_query_conditions(user)` L163
- `has_permission(doc, ptype='read', user=None)` L177
- `set_seen_value(value: int, user: str)` [W] L193

### frappe.desk.doctype.notification_subscribed_document.notification_subscribed_document
- **class NotificationSubscribedDocument**(Document) L8

### frappe.desk.doctype.notification_type.notification_type
- **class NotificationType**(Document) L23
  - `on_trash(self)` L36
- `install_notification_types()` — Idempotently create the framework's built-in Notification Types. L47
- `get_notification_types()` [W] — Return the enabled notification types (categorical only — no presentation). L66
- `enable_email_for_all_users(notification_type: str)` [W] — Opt-in mass action: seed this type into every user's email preferences. L80
- `seed_type_into_settings(notification_type: str)` — Append `notification_type` to every Notification Settings that doesn't have it yet. L112

### frappe.desk.doctype.notification_type_preference.notification_type_preference
- **class NotificationTypePreference**(Document) L8

### frappe.desk.doctype.number_card.number_card
- **class NumberCard**(Document) L20
  - `autoname(self)` L53
  - `validate(self)` L60
  - `on_update(self)` L79
- `get_permission_query_conditions(user=None)` L84
- `has_permission(doc, ptype, user)` L106
- `get_result(doc: str | dict[str, Any] | Document, filters: str | list | dict[str, Any], to_date: str | datetime | date | None=None)` [W] L127
- `get_percentage_difference(doc: str | dict[str, Any], filters: str | list | dict[str, Any], result: float | int | str)` [W] L170
- `calculate_previous_result(doc, filters)` L191
- `create_number_card(args: str | dict[str, Any])` [W] L208
- `get_cards_for_user(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: str | list | dict[str, Any])` [W] L219
- `create_report_number_card(args: str | dict[str, Any])` [W] L253
- `add_card_to_dashboard(args: str | dict[str, Any])` [W] L262

### frappe.desk.doctype.number_card_link.number_card_link
- **class NumberCardLink**(Document) L8

### frappe.desk.doctype.onboarding_permission.onboarding_permission
- **class OnboardingPermission**(Document) L8

### frappe.desk.doctype.onboarding_step.onboarding_step
- **class OnboardingStep**(Document) L11
  - `before_export(self, doc)` L47
- `get_onboarding_steps(ob_steps: str)` [W] L53

### frappe.desk.doctype.onboarding_step_map.onboarding_step_map
- **class OnboardingStepMap**(Document) L8

### frappe.desk.doctype.route_history.route_history
- **class RouteHistory**(Document) L12
  - `clear_old_logs(days=30)` L26
- `deferred_insert(routes: str | list[dict[str, Any]])` [W] L39
- `frequently_visited_links()` [W] L53

### frappe.desk.doctype.system_console.system_console
- **class SystemConsole**(Document) L12
  - `run(self)` L28
- `execute_code(doc: str)` [W] L53
- `show_processlist()` [W] L60

### frappe.desk.doctype.system_health_report.system_health_report
- `no_wait(func)` — Disable tenacity waiting on some function L43
- `health_check(step: str)` L55
- **class SystemHealthReport**(Document) L77
  - `db_insert(self, *args, **kwargs)` L137
  - `load_from_db(self)` L140
  - `fetch_background_jobs(self)` L160
  - `fetch_scheduler(self)` L194
  - `fetch_email_stats(self)` L242
  - `fetch_errors(self)` L255
  - `fetch_database_details(self)` L274
  - `fetch_cache_details(self)` L291
  - `fetch_storage_details(self)` L296
  - `fetch_user_stats(self)` L305
  - `db_update(self)` L329
  - `delete(self)` L332
  - `get_list(filters=None, page_length=20, **kwargs)` L336
  - `get_count(filters=None, **kwargs)` L340
  - `get_stats(**kwargs)` L344
- `get_job_status(job_id: str | None=None)` [W] L350
- `get_directory_size(*path)` L359

### frappe.desk.doctype.system_health_report_errors.system_health_report_errors
- **class SystemHealthReportErrors**(Document) L8
  - `db_insert(self, *args, **kwargs)` L24
  - `load_from_db(self)` L27
  - `db_update(self)` L30
  - `delete(self)` L33
  - `get_list(filters=None, page_length=20, **kwargs)` L37
  - `get_count(filters=None, **kwargs)` L41
  - `get_stats(**kwargs)` L45

### frappe.desk.doctype.system_health_report_failing_jobs.system_health_report_failing_jobs
- **class SystemHealthReportFailingJobs**(Document) L8
  - `db_insert(self, *args, **kwargs)` L24
  - `load_from_db(self)` L27
  - `db_update(self)` L30
  - `delete(self)` L33
  - `get_list(filters=None, page_length=20, **kwargs)` L37
  - `get_count(filters=None, **kwargs)` L41
  - `get_stats(**kwargs)` L45

### frappe.desk.doctype.system_health_report_queue.system_health_report_queue
- **class SystemHealthReportQueue**(Document) L8
  - `db_insert(self, *args, **kwargs)` L24
  - `load_from_db(self)` L27
  - `db_update(self)` L30
  - `delete(self)` L33
  - `get_list(filters=None, page_length=20, **kwargs)` L37
  - `get_count(filters=None, **kwargs)` L41
  - `get_stats(**kwargs)` L45

### frappe.desk.doctype.system_health_report_tables.system_health_report_tables
- **class SystemHealthReportTables**(Document) L8
  - `db_insert(self, *args, **kwargs)` L24
  - `load_from_db(self)` L27
  - `db_update(self)` L30
  - `delete(self)` L33
  - `get_list(filters=None, page_length=20, **kwargs)` L37
  - `get_count(filters=None, **kwargs)` L41
  - `get_stats(**kwargs)` L45

### frappe.desk.doctype.system_health_report_workers.system_health_report_workers
- **class SystemHealthReportWorkers**(Document) L8
  - `db_insert(self, *args, **kwargs)` L26
  - `load_from_db(self)` L29
  - `db_update(self)` L32
  - `delete(self)` L35
  - `get_list(filters=None, page_length=20, **kwargs)` L39
  - `get_count(filters=None, **kwargs)` L43
  - `get_stats(**kwargs)` L47

### frappe.desk.doctype.tag.tag
- **class Tag**(Document) L10
- `check_user_tags(dt)` — if the user does not have a tags column, then it creates one L24
- `add_tag(tag: str, dt: str, dn: str, color: str | None=None)` [W] — adds a new tag to a record, and creates the Tag master L35
- `add_tags(tags: str | list[str], dt: str, docs: str | list[str], color: str | None=None)` [W] — adds a new tag to a record, and creates the Tag master L43
- `remove_tag(tag: str, dt: str, dn: str)` [W] — removes tag from the record L53
- `get_tagged_docs(doctype: str, tag: str)` [W] L59
- `get_tags(doctype: str, txt: str)` [W] L66
- **class DocTags**() L73
  - `get_tag_fields(self)` — returns tag_fields property L79
  - `get_tags(self, dn)` — returns tag for a particular item L83
  - `add(self, dn, tag)` — add a new user tag L87
  - `remove(self, dn, tag)` — remove a user tag L96
  - `remove_all(self, dn)` — remove all user tags (call before delete) L101
  - `update(self, dn, tl)` — updates the _user_tag column in the table L105
  - `setup(self)` — adds the _user_tags column if not exists L128
- `delete_tags_for_document(doc)` — Delete the Tag Link entry of a document that has L135
- `update_tags(doc, tags)` — Adds tags for documents L147
- `get_documents_for_tag(tag: str)` [W] — Search for given text in Tag Link L179
- `get_tags_list_for_awesomebar()` [W] L202

### frappe.desk.doctype.tag_link.tag_link
- **class TagLink**(Document) L8
- `on_doctype_update()` L26

### frappe.desk.doctype.todo.todo
- **class ToDo**(Document) L14
  - `validate(self)` L39
  - `on_update(self)` L67
  - `on_trash(self)` L73
  - `add_assign_comment(self, text, comment_type)` L77
  - `delete_communication_links(self)` L83
  - `update_in_reference(self)` L87
  - `get_owners(cls, filters=None)` — Returns list of owners after applying filters on todo's. L137
- `on_doctype_update()` L144
- `get_permission_query_conditions(user)` L148
- `has_permission(doc, ptype='read', user=None)` L163
- `new_todo(description: str)` [W] L175

### frappe.desk.doctype.workspace.workspace
- **class Workspace**(Document) L17
  - `validate(self)` L67
  - `validate_private_page_is_yours(self, before)` — Only the user in `for_user` or a Workspace Manager may write a private page. L97
  - `before_rename(self, old_name, new_name, merge=False)` L119
  - `clear_cache(self)` L127
  - `on_update(self)` L134
  - `before_export(self, doc)` L147
  - `on_trash(self)` L151
  - `after_delete(self)` L155
  - `get_module_wise_workspaces()` L163
  - `get_link_groups(self)` L180
  - `build_links_table_from_card(self, config)` L213
- `disable_saving_as_public()` L259
- `get_link_type(key)` L270
- `get_report_type(report)` L281
- `new_page(new_page: str)` [W] L287
- `save_page(title: str, public: str | int, new_widgets: str, blocks: str)` [W] L322
- `update_page(name: str, title: str, icon: str, indicator_color: str, parent: str, public: str | int)` [W] L344
- `hide_unhide_page(page_name: str, is_hidden: bool)` L391
- `hide_page(page_name: str)` [W] L408
- `unhide_page(page_name: str)` [W] L413
- `duplicate_page(page_name, new_page)` [W] L418
- `delete_page(page)` [W] L451
- `sort_pages(sb_public_items, sb_private_items)` [W] L477
- `sort_page(workspace_pages, pages)` L496
- `last_sequence_id(doc)` L510
- `get_page_list(fields, filters)` L524
- `is_workspace_manager()` L528
- `has_permission(doc, ptype='read', user=None, debug=False)` — Keep a private page to its owner and Workspace Managers. L532
- `get_permission_query_conditions(user=None)` — Keep other users' private pages out of list queries, which `has_permission` does not reach L546

### frappe.desk.doctype.workspace_chart.workspace_chart
- **class WorkspaceChart**(Document) L8

### frappe.desk.doctype.workspace_custom_block.workspace_custom_block
- **class WorkspaceCustomBlock**(Document) L8

### frappe.desk.doctype.workspace_link.workspace_link
- **class WorkspaceLink**(Document) L8

### frappe.desk.doctype.workspace_number_card.workspace_number_card
- **class WorkspaceNumberCard**(Document) L8

### frappe.desk.doctype.workspace_quick_list.workspace_quick_list
- **class WorkspaceQuickList**(Document) L8

### frappe.desk.doctype.workspace_shortcut.workspace_shortcut
- **class WorkspaceShortcut**(Document) L8

### frappe.desk.form.activity
- `get_activity_timeline(doctype: str, name: str | int, visible_types: list[str | dict[str, list[str]]] | str | None=None)` [W] — `visible_types` limits sources server-side so pagination math stays correct. L27
- `parse_visible_types(visible_types)` — ["email", {"version": ["status"]}] → (type set, version-field allowlist). L67
- `get_more_email_activities(doctype: str, name: str | int, start: int)` [W] L102
- `get_more_milestone_activities(doctype: str, name: str | int, start: int)` [W] L112
- `get_creation_activity(doc: 'Document', user_info: dict)` L127
- `get_creation_msg(owner: str, fullname: str)` L146
- `get_edit_activity(doc: 'Document', user_info: dict)` — The last edit, which is the only sign of one on a doctype that tracks no changes. L153
- `get_edit_msg(modified_by: str, fullname: str)` L175
- `get_email_activities(doc: 'Document', user_info: dict, start: int=0)` L181
- `build_email_activities(communications, user_info: dict)` L191
- `parse_email_attachments(attachments)` L221
- `get_comment_and_log_activities(doc: 'Document', user_info: dict)` L241
- `get_comment_attachments(comment_names: list[str])` — Files attached to the given comments, batched, shaped like email attachments. L314
- `get_author_info(owner: str, user_info: dict)` L331
- `activity_text(html: str | None)` L340
- `assignee_from_assignment(text: str, comment_type: str)` — The assignee named in an assignment-log comment, or None. L344
- `match_format_template(template: str, text: str)` — Match `text` against a translated `str.format` template. L371
- `attachment_log_activity(c, author: dict)` L394
- `add_activity_record(c, author: dict, subtype: str, text: str, assignee: str | None=None)` L415
- `get_view_activities(doc: 'Document', user_info: dict)` L429
- `get_milestone_activities(doc: 'Document', user_info: dict, start: int=0)` L452
- `get_version_activities(doc: 'Document', user_info: dict, allowed_fields: list[str] | None=None)` L508
- `format_version_change(df, fieldname: str, old, new)` L564
- `format_phrase_change(text: str, fieldname: str | None=None)` — A finished phrase; child-table rows carry the table's fieldname, submit/cancel carry none. L593
- `get_child_table_changes(data: dict, doctype: str, meta, permitted: set | None, child_cache: dict)` — Child-table entries of a version — row adds/removes as per-table counts, plus L598
- `readable_permlevels(meta, parenttype: str | None=None)` — Permlevels the session user can read (desk's field_display_status model); L657
- `is_field_visible(meta, permlevels: set | None, fieldname: str)` — The docfield, or None if it's not readable or is hidden from the timeline. L672
- `display_value(value)` — Full HTML-stripped value; the frontend handles clipping. L682
- `truncate_value(value)` L689

### frappe.desk.form.assign_to
- **class DuplicateToDoError**(frappe.ValidationError) L22
- `get(args=None)` — get assigned to L26
- `add(args: dict[str, Any] | None=None)` [W] — add in someone's to do list L44
- `is_endpoint_call(method: str)` — True when `method` is the API endpoint being served, not a Python call from other code. L62
- `add_multiple(args: dict[str, Any] | None=None)` [W] L164
- `close_all_assignments(doctype, name, ignore_permissions=False)` L175
- `remove(doctype: str, name: str | int, assign_to: str)` [W] L198
- `remove_multiple(doctype: str, names: str)` [W] L207
- `close(doctype: str, name: str, assign_to: str)` [W] L221
- `set_status(doctype, name, todo=None, assign_to=None, status='Cancelled', ignore_permissions=False)` — remove from todo L228
- `reassign_assigned_to(doctype, name, removed_user)` — Move `assigned_to` from `removed_user` to the oldest open assignee, or clear it. L260
- `clear(doctype, name, ignore_permissions=False)` — Clears assignments, return False if not assigned. L281
- `notify_assignment(assigned_by, allocated_to, doc_type, doc_name, action='CLOSE', description=None)` — Notify assignee that there is a change in assignment L306
- `format_message_for_assign_to(users)` L348

### frappe.desk.form.document_follow
- `update_follow(doctype: str, doc_name: str | int, following: bool)` [W] L13
- `follow_document(doctype, doc_name, user)` [W] — param: L21
- `unfollow_document(doctype, doc_name, user)` [W] L70
- `get_message(doc_name, doctype, frequency, user)` L86
- `send_email_alert(receiver, docinfo, timeline)` L93
- `send_document_follow_mails(frequency)` — param: L106
- `get_user_list(frequency)` L129
- `get_message_for_user(frequency, user)` L144
- `get_document_followed_by_user(user)` L177
- `get_version(doctype, doc_name, frequency, user)` L189
- `get_comments(doctype, doc_name, frequency, user)` L217
- `is_document_followed(doctype, doc_name, user)` L252
- `get_row_changed(row_changed, time, doctype, doc_name, v, user)` L258
- `get_added_row(added, time, doctype, doc_name, v, user)` L289
- `get_field_changed(changed, time, doctype, doc_name, v, user)` L304
- `send_hourly_updates()` L336
- `send_daily_updates()` L340
- `send_weekly_updates()` L344

### frappe.desk.form.linked_with
- `get_submitted_linked_docs(doctype: str, name: str, ignore_doctypes_on_cancel_all: str | list[str] | None=None)` [W] — Get all the nested submitted documents those are present in referencing tables (dependent  L17
- **class SubmittableDocumentTree**() L58
  - `get_all_children(self, ignore_doctypes_on_cancel_all)` — Get all nodes of a tree except the root node (all the nested submitted L78
  - `get_next_level_children(self, parent_dt, parent_names)` — Get immediate children of a Node(parent_dt, parent_names) L108
  - `get_doctype_references(self, doctype)` — Get references for a given document. L133
  - `get_document_sources(self)` — Returns list of doctypes from where we access submittable documents. L143
  - `get_link_sources(self)` — limit doctype links to these doctypes. L147
  - `get_submittable_doctypes(self)` — Returns list of submittable doctypes. L151
- `get_child_tables_of_doctypes(doctypes: list[str] | None=None)` — Returns child tables by doctype. L160
- `get_references_across_doctypes(to_doctypes: list[str] | None=None, limit_link_doctypes: list[str] | None=None)` — Find doctype wise foreign key references. L194
- `get_references_across_doctypes_by_link_field(to_doctypes: list[str] | None=None, limit_link_doctypes: list[str] | None=None)` — Find doctype wise foreign key references based on link fields. L231
- `get_references_across_doctypes_by_dynamic_link_field(to_doctypes: list[str] | None=None, limit_link_doctypes: list[str] | None=None)` — Find doctype wise foreign key references based on dynamic link fields. L271
- `get_referencing_documents(reference_doctype: str, reference_names: list[str], link_info: dict, get_parent_if_child_table_doc: bool=True, parent_filters: list[list] | None=None, child_filters=None, allowed_parents=None)` — Get linked documents based on link_info. L321
- `cancel_all_linked_docs(docs: str, ignore_doctypes_on_cancel_all: str | list[str] | None=None)` [W] — Cancel all linked doctype, optionally ignore doctypes specified in a list. L365
- `validate_linked_doc(docinfo, ignore_doctypes_on_cancel_all=None)` — Validate a document to be submitted and non-exempted from auto-cancel. L386
- `get_exempted_doctypes()` — Get list of doctypes exempted from being auto-cancelled L417
- `get_linked_docs(doctype: str, name: str, linkinfo: dict | None=None)` L422
- `get(doctype: str, docname: str)` [W] L533
- `get_linked_doctypes(doctype: str, without_ignore_user_permissions_enabled: int | bool=False)` [W] — add list of doctypes this doctype is 'linked' with. L540
- `get_linked_fields(doctype, without_ignore_user_permissions_enabled=False)` L598
- `get_custom_fields_of_existing_doctypes(filters, fields)` L652
- `get_dynamic_linked_fields(doctype, without_ignore_user_permissions_enabled=False)` L664

### frappe.desk.form.load
- `getdoc(doctype: str, name: str | int)` [W] — Loads a doclist for a given document. This method is called directly from the client. L23
- `getdoctype(doctype: str, with_parent: int | bool=False, cached_timestamp: str | None=None)` [W] — load doctype L67
- `get_meta_bundle(doctype)` L89
- `get_docinfo(doc: 'Document | dict | str | None'=None, doctype: str | None=None, name: str | int | None=None)` [W] L100
- `add_comments(doc, docinfo)` L150
- `get_milestones(doctype, name, start=0, limit=20)` L187
- `get_attachments(dt, dn)` L200
- `get_filtered_attachments(dt: str, dn: str | int, filters: str)` [W] L218
- `get_versions(doc: 'Document')` L252
- `get_communications(doctype: str, name: str | int, start: str | int=0, limit: str | int=20)` [W] L265
- `get_comments(doctype: str, name: str, comment_type: str | list[str]='Comment')` L275
- `get_point_logs(doctype, docname)` L306
- `get_communication_data(doctype, name, start=0, limit=20, after=None, fields=None, group_by=None, as_dict=True)` — Returns list of communications for a given document L329
- `get_assignments(dt, dn)` L403
- `run_onload(doc)` L416
- `get_view_logs(doc: 'Document')` — get and return the latest view logs if available L421
- `get_tags(doctype: str, name: str)` L437
- `get_document_email(doctype, name)` L448
- `get_automatic_email_link()` L457
- `get_additional_timeline_content(doctype, docname)` L463
- `set_link_titles(doc)` L475
- `get_title_values_for_link_and_dynamic_link_fields(doc, link_fields=None)` L483
- `get_title_values_for_table_and_multiselect_fields(doc, table_fields=None)` L508
- `send_link_titles(link_titles)` — Append link titles dict in `frappe.local.response`. L525
- `update_user_info(docinfo, doc=None)` L533
- `get_user_info_for_viewers(users: str | list[str])` [W] L557

### frappe.desk.form.meta
- `get_meta(doctype, cached=True)` L35
- **class FormMeta**(Meta) L50
  - `load_assets(self)` L55
  - `as_dict(self, no_nulls=False)` L73
  - `add_code(self)` L87
  - `add_html_templates(self, path)` L129
  - `add_code_via_hook(self, hook, fieldname)` L140
  - `add_custom_script(self)` — embed all require files L144
  - `add_search_fields(self)` — add search fields found in the doctypes indicated by link fields' options L184
  - `add_linked_document_type(self)` L215
  - `load_print_formats(self)` L223
  - `load_workflows(self)` L234
  - `load_templates(self)` L246
  - `load_dashboard(self)` L257
  - `load_kanban_meta(self)` L260
  - `load_kanban_column_fields(self)` L263
- `get_code_files_via_hooks(hook, name)` L277
- `get_js(path)` L295

### frappe.desk.form.save
- `savedocs(doc: str, action: str)` [W] — save / submit / update doclist L17
- `cancel(doctype: str | None=None, name: str | int | None=None, workflow_state_fieldname: str | None=None, workflow_state: str | None=None)` [W] — cancel a doclist L55
- `send_updated_docs(doc)` L79
- `set_local_name(doc)` L91

### frappe.desk.form.utils
- `remove_attach()` [W] — remove attachment L20
- `add_comment(reference_doctype: str, reference_name: str, content: str, comment_email: str, comment_by: str)` [W] — Allow logged user with permission to read document to add a comment L27
- `update_comment(name: str | int, content: str)` [W] — allow only owner to update comment L54
- `update_comment_publicity(name: str, publish: bool)` [W] L73
- `get_next(doctype: str, value: str, prev: str | int, filters: dict | str | None=None, sort_order: str='desc', sort_field: str='modified')` [W] L83
- `get_pdf_link(doctype, docname, print_format='Standard', no_letterhead=0)` L152

### frappe.desk.gantt
- `update_task(args: str, field_map: str)` [W] — Updates Doc (called via gantt) based on passed `field_map` L10

### frappe.desk.leaderboard
- `get_leaderboards()` L5
- `get_energy_point_leaderboard(date_range, company=None, field=None, limit=None)` [W] L17

### frappe.desk.like
- `toggle_like(doctype: str, name: str, add: str | bool=False)` [W] — Adds / removes the current user in the `__liked_by` property of the given document. L16
- `remove_like(doctype, name)` — Remove previous Like L70
- `add_comment(doctype, name)` L91

### frappe.desk.link_preview
- `get_preview_data(doctype: str, docname: str | int)` [W] L6

### frappe.desk.listview
- `get_list_settings(doctype: str)` [W] L15
- `set_list_settings(doctype: str, values: str | dict[str, Any])` [W] L23
- `get_group_by_count(doctype: str, current_filters: str, field: str)` [W] L35

### frappe.desk.notifications
- `get_notifications()` [W] L24
- `get_notifications_for_doctypes(config, notification_count)` — Notifications for DocTypes L53
- `get_notifications_for_targets(config, notification_percent)` — Notifications for doc targets L91
- `clear_notifications(user=None)` L141
- `clear_notification_config(user)` L160
- `delete_notification_count_for(doctype)` L164
- `clear_doctype_notifications(doc, method=None, *args, **kwargs)` L168
- `get_notification_info()` [W] L183
- `get_notification_config()` L208
- `get_filters_for(doctype)` — get open filters for doctype L237
- `get_open_count(doctype: str, name: str | int, items: str | list[str] | None=None)` [W] — Get count for internal and external links for given transactions L246
- `get_internal_links(doc, link, link_doctype)` L316
- `get_external_links(doctype, name, links)` L340
- `get_doc_count(doctype, filters)` L358
- `get_dynamic_link_filters(doctype, links, fieldname)` — - Updating filters based on dynamic_links specified in the dashboard data. L370
- `notify_mentions(ref_doctype, ref_name, content, source_doctype=None, source_name=None)` — Notify users mentioned in `content`. L389
- `extract_mentions(txt)` — Find all instances of @mentions in the html. L431

### frappe.desk.page.backups.backups
- `get_time(path: Path)` L11
- `get_encrytion_status(path: Path)` L17
- `get_size(path: Path)` L21
- `get_context(context)` L31
- `cleanup_old_backups(backups: dict[str, list[Path]], limit: int)` L52
- `delete_downloadable_backups()` L65
- `schedule_files_backup(user_email: str)` [W] L83
- `backup_files_and_notify_user(user_email=None)` L102
- `get_downloadable_links(backup_files)` L118

### frappe.desk.page.leaderboard.leaderboard
- `get_leaderboard_config()` [W] L7

### frappe.desk.page.setup_wizard.install_fixtures
- `install()` L18
- `update_genders()` L26
- `update_salutations()` L41
- `add_unsubscribe()` L58

### frappe.desk.page.setup_wizard.setup_wizard
- `get_setup_stages(args)` L19
- `setup_complete(args: str | dict[str, Any])` [W] — Calls hooks for `setup_wizard_complete`, sets home page as `desktop` L52
- `initialize_system_settings_and_user(system_settings_data: str | dict[str, Any], user_data: str | dict[str, Any])` [W] L72
- `process_setup_stages(stages, user_input, is_background_task=False)` L96
- `set_missing_values(task)` L148
- `enable_setup_wizard_complete(app_name)` L161
- `update_global_settings(args)` L165
- `run_post_setup_complete(args)` L176
- `run_setup_success(args)` L185
- `login_as_first_user(args)` L193
- `get_stages_hooks(args)` L198
- `update_app_details_in_stages(_stages, app_name)` L215
- `get_setup_complete_hooks(args)` L226
- `handle_setup_exception(args)` L244
- `update_system_settings(args)` L253
- `create_or_update_user(args)` L288
- `set_timezone(args)` L329
- `parse_args(args)` L335
- `sanitize_input(args)` L351
- `add_all_roles_to(name)` L364
- `disable_future_access()` L381
- `load_messages(language: str)` [W] — Load translation messages for given language from all `setup_wizard_requires` L390
- `load_languages()` [W] L403
- `load_country()` [W] L419
- `load_user_details()` [W] L426
- `prettify_args(args)` L433
- `email_setup_wizard_exception(traceback, args)` L446
- `log_setup_wizard_exception(traceback, args)` L491
- `get_language_code(lang)` L497
- `enable_twofactor_all_roles()` L501
- `make_records(records, debug=False)` L507
- `show_document_insert_error()` L548

### frappe.desk.page.user_profile.user_profile
- `get_energy_points_heatmap_data(user: str, date: str | None)` [W] L10
- `get_energy_points_percentage_chart_data(user: str, field: str)` [W] L32
- `get_user_rank(user: str)` [W] L52
- `update_profile_info(profile_info)` [W] L79
- `get_energy_points_list(start: int, limit: int, user: str)` [W] L94

### frappe.desk.query_report
- `get_report_doc(report_name)` L32
- `get_print_format_data(print_format: str)` [W] L70
- `get_report_result(report, filters)` L95
- `generate_report_result(report, filters=None, user=None, custom_columns=None, is_tree=False, parent_field=None)` L112
- `normalize_result(result, columns)` L185
- `get_script(report_name: str)` [W] L202
- `get_reference_report(report)` L238
- `run(report_name, filters=None, user=None, ignore_prepared_report=False, custom_columns=None, is_tree=False, parent_field=None, are_default_filters=True)` [W] L247
- `add_custom_column_data(custom_columns, result)` L329
- `get_prepared_report_result(report, filters, dn='', user=None)` L374
- `export_query()` [W] — export from query reports L412
- `run_export_query_job(user_email: str, form_params, csv_params)` L448
- `valid_report_name(report_name, suffix)` L519
- `format_fields(data: frappe._dict, file_format_type: str | None=None)` L525
- `build_xlsx_data(data, visible_idx, include_indentation, include_filters=False, ignore_visible_idx=False, include_hidden_columns=False)` L561
- `add_total_row(result, columns, meta=None, is_tree=False, parent_field=None)` L642
- `get_data_for_custom_field(doctype: str, field: str, names: str | list[str] | None=None)` [W] L713
- `get_data_for_custom_report(columns, result)` L732
- `save_report(reference_report: str, report_name: str, columns: str, filters: str)` [W] L760
- `get_filtered_data(ref_doctype, columns, data, user)` L798
- `has_match(row, linked_doctypes, doctype_match_filters, ref_doctype, if_owner, columns_dict, user)` — Returns True if after evaluating permissions for each linked doctype L834
- `has_unrestricted_read_access(doctype, user)` L911
- `get_linked_doctypes(columns, data)` L936
- `get_columns_dict(columns)` — Returns a dict with column docfield values as dict L973
- `get_column_as_dict(col)` L987
- `get_user_match_filters(doctypes, user)` L1013
- `validate_filters_permissions(report_name, filters=None, user=None)` L1024
- `translate_report_data(data, total_row)` L1047

### frappe.desk.report.todo.todo
- `execute(filters=None)` L9

### frappe.desk.reportview
- `get()` [W] L32
- `get_list()` [W] L45
- `get_count()` [W] L60
- `execute(doctype, *args, **kwargs)` L80
- `get_form_params()` — parse GET request parameters. L84
- `validate_args(data)` L92
- `validate_fields(data)` L107
- `validate_filters(data, filters)` L140
- `setup_group_by(data)` — Add columns for aggregated values e.g. count(name) L170
- `raise_invalid_field(fieldname)` L188
- `is_standard(fieldname)` L225
- `extract_fieldnames(field)` L232
- `get_meta_and_docfield(fieldname, data)` L248
- `update_wildcard_field_param(data)` L255
- `clean_params(data)` L266
- `parse_json(data)` L272
- `get_parenttype_and_fieldname(field, data)` L289
- `compress(data, args=None)` — separate keys and values L308
- `save_report(name: str | int, doctype: str, report_settings: str)` [W] — Save reports of type Report Builder from Report View L336
- `delete_report(name: str | int)` [W] — Delete reports of type Report Builder from Report View L377
- `export_query()` [W] — export from report builder L400
- `run_report_view_export_job(user_email, form_params, csv_params)` L432
- `append_totals_row(data)` L515
- `get_field_info(fields, doctype)` — Get column names, labels, field types, and translatable properties based on column names. L535
- `handle_duration_fieldtype_values(doctype, data, fields)` L586
- `parse_field(field: str)` — Parse a field into parenttype and fieldname. L606
- `delete_items()` [W] — delete selected items L621
- `delete_bulk(doctype, items)` — Delete documents one by one. Returns names that could not be deleted. L635
- `get_sidebar_stats(stats: str | list[str], doctype: str, filters: str | list | dict[str, Any] | None=None)` [W] L675
- `get_stats(stats: str, doctype: str, filters: str | None=None)` [W] — get tag info L693
- `get_filter_dashboard_data(stats: str, doctype: str, filters: str | None=None)` [W] — get tags info L751
- `scrub_user_tags(tagcount)` — rebuild tag list for tags L802
- `get_match_cond(doctype, as_condition=True)` L821
- `build_match_conditions(doctype, user=None, as_condition=True)` L829
- `get_filters_cond(doctype, filters, conditions, ignore_permissions=None, with_match_conditions=False)` L836

### frappe.desk.search
- `sanitize_searchfield(searchfield: str)` L21
- **class LinkSearchResults**(TypedDict) L29
- `search_link(doctype: str, txt: str, query: str | None=None, filters: str | dict | list | None=None, page_length: int=10, searchfield: str | None=None, reference_doctype: str | None=None, ignore_user_permissions: bool=False, link_fieldname: str | None=None)` [W] L37
- `search_widget(doctype: str, txt: str, query: str | None=None, searchfield: str | None=None, start: int=0, page_length: int=10, filters: str | None | dict | list=None, filter_fields: str | None=None, as_dict: bool=False, reference_doctype: str | None=None, ignore_user_permissions: bool=False, link_fieldname: str | None=None)` [W] L64
- `validate_ignore_user_permissions(form_doctype: str, link_fieldname: str, link_doctype: str)` — Return whether the search may ignore user permissions; throw if the field does not allow i L273
- `get_std_fields_list(meta, key)` L383
- `build_for_autosuggest(res: list[tuple], doctype: str)` L401
- `scrub_custom_query(query, key, txt)` L426
- `relevance_sorter(key, query, as_dict)` L434
- `filter_translated(values, txt: str, as_dict: bool)` — Return only those results where txt matches any translated field value. L439
- `get_names_for_mentions(search_term: str, page_length: int=10)` [W] L455
- `get_users_for_mentions()` L478
- `get_user_groups()` L491
- `awesomebar_search(txt: str)` [W] — Collect extra Awesome Bar results from the `awesomebar_search` hook. L496
- `get_link_title(doctype: str, docname: str | int)` [W] L563

### frappe.desk.treeview
- `get_all_nodes(doctype: str, label: str, parent: str, tree_method: str | None, **filters)` [W] — Recursively gets all data from tree nodes L9
- `get_children(doctype: str, parent: str='', **filters)` [W] L41
- `add_node()` [W] L64
- `make_tree_args(**kwarg)` L71

### frappe.desk.utils
- `validate_route_conflict(doctype, name)` — Raises exception if name clashes with routes from other documents for /app routing L9
- `slug(name)` L32
- `pop_csv_params(form_dict)` — Pop csv params from form_dict and return them as a dict. L36
- `get_csv_bytes(data: list[list], csv_params: dict)` — Convert data to csv bytes. L48
- `provide_binary_file(filename: str, extension: str, content: bytes)` — Provide a binary file to the client. L64
- `send_report_email(user_email: str, report_name: str, file_extension: str, content: bytes, attached_to_name: str)` L73
- `delete_old_exported_report_files()` L106
- `create_exported_report_folder_if_not_exists()` L127
