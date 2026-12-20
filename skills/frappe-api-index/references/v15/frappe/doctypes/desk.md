# DocTypes: Desk
(`*` = mandatory, `→` = Link/Table target)

## Bulk Update [issingle]
document_type:Link→DocType*, field:Select*, update_value:Small Text*, condition:Small Text, limit:Int

## Calendar View
autoname=Prompt
reference_doctype:Link→DocType*, subject_field:Select*, start_date_field:Select*, end_date_field:Select*, all_day:Check

## Changelog Feed
title:Data*, app_name:Data, link:Long Text*, posting_timestamp:Datetime*

## Console Log
autoname=format:Log on {timestamp}
script:Code, type:Data, committed:Check

## Custom HTML Block
autoname=prompt
html:Code, script:Code, style:Code, roles:Table→Has Role, private:Check

## Dashboard
autoname=field:dashboard_name title_field=dashboard_name
dashboard_name:Data*, is_default:Check, charts:Table→Dashboard Chart Link*, chart_options:Code, cards:Table→Number Card Link, is_standard:Check, module:Link→Module Def

## Dashboard Chart
autoname=field:chart_name
chart_name:Data*, chart_type:Select(Count|Sum|Average|Group By|Custom|Report), source:Link→Dashboard Chart Source, document_type:Link→DocType, based_on:Select, value_based_on:Select, timespan:Select(Last Year|Last Quarter|Last Month|Last Week|Select Date Range), time_interval:Select(Yearly|Quarterly|Monthly|Weekly|Daily), timeseries:Check, filters_json:Code*, type:Select(Line|Bar|Percentage|Pie|Donut|Heatmap), color:Color, last_synced_on:Datetime, group_by_based_on:Select, group_by_type:Select(Count|Sum|Average), aggregate_function_based_on:Select, number_of_groups:Int, from_date:Date, to_date:Date, x_field:Select, report_name:Link→Report, y_axis:Table→Dashboard Chart Field, custom_options:Code, is_public:Check, heatmap_year:Select, is_standard:Check, module:Link→Module Def, dynamic_filters_json:Code, use_report_chart:Check, parent_document_type:Link→DocType, roles:Table→Has Role, currency:Link→Currency, show_values_over_chart:Check

## Dashboard Chart Field [istable]
y_field:Select, color:Color

## Dashboard Chart Link [istable]
chart:Link→Dashboard Chart, width:Select(Half|Full)

## Dashboard Chart Source
autoname=field:source_name
source_name:Data*, module:Link→Module Def*, timeseries:Check

## Dashboard Settings
autoname=Prompt
user:Link→User, chart_config:Code

## Desktop Icon
title_field=module_name
module_name:Data, label:Data, standard:Check, custom:Check, app:Data, description:Small Text, category:Data, hidden:Check, blocked:Check, force_show:Check, type:Select(module|list|link|page|query-report), _doctype:Link→DocType, _report:Link→Report, link:Small Text, color:Data, icon:Data, reverse:Check, idx:Int

## Event
autoname=EV.##### title_field=subject
subject:Small Text*, event_category:Select(Event|Meeting|Call|Sent/Received Email|Other), event_type:Select(Private|Public)*, send_reminder:Check, repeat_this_event:Check, starts_on:Datetime*, ends_on:Datetime, all_day:Check, repeat_on:Select(|Daily|Weekly|Monthly|Yearly), repeat_till:Date, monday:Check, tuesday:Check, wednesday:Check, thursday:Check, friday:Check, saturday:Check, sunday:Check, color:Color, description:Text Editor, event_participants:Table→Event Participants, status:Select(Open|Completed|Closed|Cancelled), google_calendar_id:Data, google_calendar_event_id:Data, sync_with_google_calendar:Check, google_calendar:Link→Google Calendar, pulled_from_google_calendar:Check, sender:Data, add_video_conferencing:Check, google_meet_link:Small Text, links:Table→Dynamic Link, reference_doctype:Link→DocType, reference_docname:Dynamic Link→reference_doctype, notifications:Table→Event Notifications, location:Data, attending:Select(|Yes|No|Maybe)

## Event Notifications [istable]
type:Select(Notification|Email), before:Int, interval:Select, time:Time

## Event Participants [istable]
reference_doctype:Link→DocType*, reference_docname:Dynamic Link→reference_doctype*, email:Data, attending:Select(|Yes|No|Maybe)

## Form Tour
autoname=field:title
reference_doctype:Link→DocType, steps:Table→Form Tour Step*, title:Data*, save_on_complete:Check, is_standard:Check, module:Link→Module Def, first_document:Check, include_name_field:Check, ui_tour:Check, page_route:Small Text, dashboard_name:Link→Dashboard, view_name:Select(Workspaces|List|Form|Tree|Page), workspace_name:Link→Workspace, page_name:Link→Page, list_name:Select(List|Report|Dashboard|Kanban|Gantt|Calendar|File|Image|Inbox|Map), report_name:Link→Report, track_steps:Check, new_document_form:Check

## Form Tour Step [istable]
title:Data*, description:HTML Editor*, fieldname:Select, label:Data, position:Select(Left|Left Center|Left Bottom|Top|Top Center|Top Right|Right|Right Center|Right B), next_step_condition:Code, has_next_condition:Check, fieldtype:Data, is_table_field:Check, child_doctype:Data, parent_fieldname:Select, ui_tour:Check, element_selector:Data, parent_element_selector:Data, next_form_tour:Link→Form Tour, hide_buttons:Check, next_on_click:Check, popover_element:Check, offset_x:Int, offset_y:Int, modal_trigger:Check, ondemand_description:HTML Editor

## Global Search DocType [istable]
document_type:Link→DocType

## Global Search Settings [issingle]
allowed_in_global_search:Table→Global Search DocType

## Kanban Board
autoname=field:kanban_board_name
kanban_board_name:Data*, reference_doctype:Link→DocType*, field_name:Select*, columns:Table→Kanban Board Column, filters:Code, private:Check, fields:Code, show_labels:Check

## Kanban Board Column [istable]
column_name:Data, status:Select(Active|Archived), indicator:Select(Blue|Cyan|Gray|Green|Light Blue|Orange|Pink|Purple|Red|Red|Yellow), order:Code

## List Filter
filter_name:Data, reference_doctype:Link→DocType, for_user:Link→User, filters:Long Text

## List View Settings
autoname=Prompt
disable_count:Check, disable_sidebar_stats:Check, disable_auto_refresh:Check, total_fields:Select(|4|5|6|7|8|9|10), fields:Code, disable_comment_count:Check, allow_edit:Check, disable_automatic_recency_filters:Check

## Module Onboarding
autoname=Prompt
title:Data*, subtitle:Data*, module:Link→Module Def*, success_message:Data*, documentation_url:Data*, is_complete:Check, steps:Table→Onboarding Step Map*, allow_roles:Table MultiSelect→Onboarding Permission*

## Note
autoname=hash title_field=title
title:Data*, public:Check, notify_on_login:Check, notify_on_every_login:Check, expire_notification_on:Date, content:Text Editor, seen_by:Table→Note Seen By

## Note Seen By [istable]
user:Link→User

## Notification Log
title_field=title
type:Link→Notification Type, title:Small Text, description:Text Editor, document_type:Link→DocType, document_name:Data, source_doctype:Link→DocType, source_name:Dynamic Link→source_doctype, app:Select, link:Small Text, open_reference_document:Button, for_user:Link→User, from_user:Link→User, read:Check, attached_file:Code, subject:Text, email_content:Text Editor, email_header:Data

## Notification Settings
autoname=Prompt
enabled:Check, subscribed_documents:Table MultiSelect→Notification Subscribed Document, enable_email_notifications:Check, email_notification_types:Table MultiSelect→Notification Type Preference, enable_email_mention:Check, enable_email_assignment:Check, enable_email_energy_point:Check, enable_email_share:Check, seen:Check, energy_points_system_notifications:Check, enable_email_event_reminders:Check, enable_email_threads_on_assigned_document:Check

## Notification Subscribed Document [istable]
document:Link→DocType*

## Notification Type
autoname=field:type_name
type_name:Data*, enabled:Check

## Notification Type Preference [istable]
notification_type:Link→Notification Type*

## Number Card
title_field=label
document_type:Link→DocType, function:Select(Count|Sum|Average|Minimum|Maximum), aggregate_function_based_on:Select, filters_json:Code, label:Data*, color:Color, is_public:Check, show_percentage_stats:Check, stats_time_interval:Select(Daily|Weekly|Monthly|Yearly), is_standard:Check, module:Link→Module Def, dynamic_filters_json:Code, type:Select(Document Type|Report|Custom), report_name:Link→Report, report_field:Select, method:Data, filters_config:Code, report_function:Select(Sum|Average|Minimum|Maximum), parent_document_type:Link→DocType, currency:Link→Currency, background_color:Color, show_full_number:Check

## Number Card Link [istable]
card:Link→Number Card

## Onboarding Permission [istable]
role:Link→Role*

## Onboarding Step
autoname=prompt
is_complete:Check, title:Data*, action:Select(Create Entry|Update Settings|Show Form Tour|View Report|Go to Page|Watch Video)*, reference_document:Link→DocType, reference_report:Link→Report, video_url:Data, report_type:Data, is_skipped:Check, field:Select, value_to_validate:Data, report_description:Data, report_reference_doctype:Data, is_single:Check, path:Data, callback_title:Data, callback_message:Small Text, validate_action:Check, show_full_form:Check, description:Markdown Editor, intro_video_url:Data, action_label:Data, show_form_tour:Check, form_tour:Link→Form Tour

## Onboarding Step Map [istable]
step:Link→Onboarding Step*

## Route History
title_field=route
route:Data, user:Link→User

## System Console [issingle]
console:Code, output:Code, commit:Check, show_processlist:Check, type:Select(Python|SQL)

## System Health Report [issingle, is_virtual]
background_workers:Table→System Health Report Workers, total_background_workers:Int, scheduler_status:Data, queue_status:Table→System Health Report Queue, socketio_ping_check:Select(Fail|Pass), socketio_transport_mode:Select(Polling|Websocket), failed_emails:Int, total_outgoing_emails:Int, pending_emails:Int, unhandled_emails:Int, handled_emails:Int, total_errors:Int, top_errors:Table→System Health Report Errors, database:Data, db_storage_usage:Float, top_db_tables:Table→System Health Report Tables, database_version:Data, bufferpool_size:Data, binary_logging:Data, cache_keys:Int, cache_memory_usage:Data, backups_size:Float, private_files_size:Float, public_files_size:Float, onsite_backups:Int, total_users:Int, new_users:Int, failed_logins:Int, active_sessions:Int, last_10_active_users:Code, background_jobs_check:Data, test_job_id:Data, failing_scheduled_jobs:Table→System Health Report Failing Jobs, oldest_unscheduled_job:Link→Scheduled Job Type

## System Health Report Errors [istable, is_virtual]
title:Data, occurrences:Int

## System Health Report Failing Jobs [istable, is_virtual]
scheduled_job_type:Link→Scheduled Job Type, failure_rate:Percent

## System Health Report Queue [istable, is_virtual]
queue:Data, pending_jobs:Int

## System Health Report Tables [istable, is_virtual]
table:Data, size:Float

## System Health Report Workers [istable, is_virtual]
queues:Data, count:Int, utilization:Percent, failed_jobs:Int

## Tag
autoname=Prompt
description:Small Text

## Tag Link
title:Data, tag:Link→Tag, document_type:Link→DocType, document_name:Dynamic Link→document_type

## ToDo
autoname=hash title_field=description
status:Select(Open|Closed|Cancelled), priority:Select(High|Medium|Low), color:Color, date:Date, description:Text Editor*, reference_type:Link→DocType, reference_name:Dynamic Link→reference_type, role:Link→Role, assigned_by:Link→User, assigned_by_full_name:Read Only, sender:Data, assignment_rule:Link→Assignment Rule, allocated_to:Link→User

## Workspace
autoname=field:label
label:Data*, charts:Table→Workspace Chart, shortcuts:Table→Workspace Shortcut, restrict_to_domain:Link→Domain, module:Link→Module Def, for_user:Data, hide_custom:Check, icon:Icon, links:Table→Workspace Link, public:Check, title:Data*, parent_page:Data, content:Long Text, sequence_id:Float, roles:Table→Has Role, quick_lists:Table→Workspace Quick List, is_hidden:Check, number_cards:Table→Workspace Number Card, custom_blocks:Table→Workspace Custom Block, indicator_color:Select(green|cyan|blue|orange|yellow|gray|grey|red|pink|darkgrey|purple|light-blue)

## Workspace Chart [istable]
chart_name:Link→Dashboard Chart*, label:Data

## Workspace Custom Block [istable]
custom_block_name:Link→Custom HTML Block, label:Data

## Workspace Link [istable]
type:Select(Link|Card Break)*, label:Data*, icon:Data, hidden:Check, link_type:Select(DocType|Page|Report), link_to:Dynamic Link→link_type, dependencies:Data, only_for:Link→Country, onboard:Check, is_query_report:Check, link_count:Int, description:HTML Editor, report_ref_doctype:Link→DocType

## Workspace Number Card [istable]
number_card_name:Link→Number Card*, label:Data

## Workspace Quick List [istable]
document_type:Link→DocType*, label:Data*, quick_list_filter:Code

## Workspace Shortcut [istable]
type:Select(DocType|Report|Page|Dashboard|URL)*, link_to:Dynamic Link→type, doc_view:Select(|List|Report Builder|Dashboard|Tree|New|Calendar|Kanban), label:Data*, icon:Data, restrict_to_domain:Link→Domain, stats_filter:Code, color:Color, format:Data, url:Data, kanban_board:Link→Kanban Board, report_ref_doctype:Link→DocType
