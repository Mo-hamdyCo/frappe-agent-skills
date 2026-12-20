# DocTypes: Core
(`*` = mandatory, `→` = Link/Table target)

## Access Log
autoname=hash
export_from:Data, user:Link→User, timestamp:Datetime, reference_document:Data, file_type:Data, report_name:Data, page:HTML Editor, method:Data, show_report:Button, show_document:Button, filters:Code, columns:HTML Editor

## Activity Log
title_field=subject
subject:Small Text*, content:Text Editor, communication_date:Datetime, operation:Select(|Login|Logout|Impersonate), status:Select(|Success|Failed|Linked|Closed), reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, reference_owner:Read Only, timeline_doctype:Link→DocType, timeline_name:Dynamic Link→timeline_doctype, link_doctype:Link→DocType, link_name:Dynamic Link→link_doctype, user:Link→User, full_name:Data, ip_address:Data

## Amended Document Naming Settings [istable]
action:Select(Amend Counter|Default Naming)*, document_type:Link→DocType*

## Audit Trail [issingle]
doctype_name:Link→DocType*, document:Dynamic Link→doctype_name*

## Block Module [istable]
module:Data*

## Comment
title_field=comment_type
comment_type:Select(Comment|Like|Info|Label|Workflow|Created|Submitted|Cancelled|Updated|Deleted|Ass)*, comment_email:Data, subject:Text, comment_by:Data, published:Check, seen:Check, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, reference_owner:Data, content:HTML Editor, ip_address:Data

## Communication
title_field=subject
subject:Small Text*, communication_medium:Select(|Email|Chat|Phone|SMS|Event|Meeting|Visit|Other), sender:Data, recipients:Code, cc:Code, bcc:Code, phone_no:Data, delivery_status:Select(|Sent|Bounced|Opened|Marked As Spam|Rejected|Delayed|Soft-Bounced|Clicked|Recipi), content:Text Editor, text_content:Code, communication_type:Select(Communication|Comment|Chat|Notification|Feedback|Automated Message)*, comment_type:Select(|Comment|Like|Info|Label|Workflow|Created|Submitted|Cancelled|Updated|Deleted|As), status:Select(Open|Replied|Closed|Linked)*, sent_or_received:Select(Sent|Received)*, communication_date:Datetime, read_receipt:Check, sender_full_name:Data, read_by_recipient:Check, read_by_recipient_on:Datetime, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, reference_owner:Read Only, email_account:Link→Email Account, in_reply_to:Link→Communication, user:Link→User, unread_notification_sent:Check, seen:Check, _user_tags:Data, message_id:Small Text, uid:Int, email_status:Select(Open|Spam|Trash), has_attachment:Check, rating:Int, feedback_request:Data, email_template:Link→Email Template, timeline_links:Table→Communication Link, imap_folder:Data, send_after:Datetime

## Communication Link [istable]
link_doctype:Link→DocType*, link_name:Dynamic Link→link_doctype*, link_title:Read Only, communication_date:Datetime

## Custom DocPerm
autoname=hash title_field=parent
role:Link→Role*, if_owner:Check, permlevel:Int, read:Check, write:Check, create:Check, delete:Check, submit:Check, cancel:Check, amend:Check, report:Check, export:Check, import:Check, share:Check, print:Check, email:Check, parent:Data, select:Check

## Custom Role
autoname=hash
page:Link→Page, report:Link→Report, roles:Table→Has Role, ref_doctype:Data

## Data Export [issingle]
reference_doctype:Link→DocType*, file_type:Select(Excel|CSV)*, export_without_main_header:Check

## Data Import
autoname=format:{reference_doctype} Import on {creation}
reference_doctype:Link→DocType*, import_type:Select(|Insert New Records|Update Existing Records)*, import_file:Attach, template_options:Code, status:Select(Pending|Success|Partial Success|Error|Timed Out), template_warnings:Code, submit_after_import:Check, download_template:Button, mute_emails:Check, show_failed_logs:Check, google_sheets_url:Data, refresh_google_sheet:Button, payload_count:Int

## Data Import Log
data_import:Link→Data Import, docname:Data, exception:Text, row_indexes:Code, success:Check, log_index:Int, messages:Code

## DefaultValue [istable]
autoname=hash
defkey:Data*, defvalue:Text

## Deleted Document
title_field=deleted_name
deleted_name:Data, deleted_doctype:Data, restored:Check, new_name:Read Only, data:Code

## DocField [istable]
autoname=hash
label:Data, fieldtype:Select(Autocomplete|Attach|Attach Image|Attachment Gallery|Barcode|Button|Check|Code|Co)*, fieldname:Data, reqd:Check, precision:Select(|0|1|2|3|4|5|6|7|8|9), length:Int, search_index:Check, in_list_view:Check, in_standard_filter:Check, in_global_search:Check, in_preview:Check, allow_in_quick_entry:Check, bold:Check, translatable:Check, collapsible:Check, collapsible_depends_on:Code, options:Small Text, default:Small Text, fetch_from:Small Text, fetch_if_empty:Check, depends_on:Code, hidden:Check, read_only:Check, unique:Check, set_only_once:Check, allow_bulk_edit:Check, permlevel:Int, ignore_user_permissions:Check, allow_on_submit:Check, report_hide:Check, remember_last_selected_value:Check, ignore_xss_filter:Check, in_filter:Check, no_copy:Check, print_hide:Check, print_hide_if_no_value:Check, print_width:Data, width:Data, columns:Int, description:Small Text, oldfieldname:Data, oldfieldtype:Data, mandatory_depends_on:Code, read_only_depends_on:Code, hide_days:Check, hide_seconds:Check, hide_border:Check, non_negative:Check, max_height:Data, show_dashboard:Check, is_virtual:Check, documentation_url:Data, sort_options:Check, link_filters:JSON, show_on_timeline:Check, placeholder:Data, make_attachment_public:Check

## DocPerm [istable]
autoname=hash
role:Link→Role*, if_owner:Check, permlevel:Int, read:Check, write:Check, create:Check, delete:Check, submit:Check, cancel:Check, amend:Check, report:Check, export:Check, import:Check, share:Check, print:Check, email:Check, select:Check

## DocShare
autoname=hash
user:Link→User, share_doctype:Link→DocType*, share_name:Dynamic Link→share_doctype*, read:Check, write:Check, share:Check, everyone:Check, notify_by_email:Check, submit:Check

## DocType
autoname=Prompt
module:Link→Module Def*, is_submittable:Check, istable:Check, issingle:Check, editable_grid:Check, quick_entry:Check, track_changes:Check, track_seen:Check, track_views:Check, custom:Check, beta:Check, fields:Table→DocField, autoname:Data, description:Small Text, image_field:Data, timeline_field:Data, max_attachments:Int, hide_toolbar:Check, allow_copy:Check, allow_rename:Check, allow_import:Check, allow_events_in_timeline:Check, allow_auto_repeat:Check, title_field:Data, search_fields:Data, default_print_format:Data, sort_field:Data, sort_order:Select(ASC|DESC), document_type:Select(|Document|Setup|System|Other), icon:Data, color:Data, show_preview_popup:Check, show_name_in_global_search:Check, permissions:Table→DocPerm, restrict_to_domain:Link→Domain, read_only:Check, in_create:Check, has_web_view:Check, allow_guest_to_view:Check, route:Data, is_published_field:Data, engine:Select(InnoDB|MyISAM), is_tree:Check, nsm_parent_field:Data, documentation:Data, actions:Table→DocType Action, links:Table→DocType Link, subject_field:Data, sender_field:Data, email_append_to:Check, index_web_pages_for_search:Check, is_virtual:Check, default_email_template:Link→Email Template, website_search_field:Data, naming_rule:Select(|Set by user|Autoincrement|By fieldname|By "Naming Series" field|Expression|Expr), migration_hash:Data, states:Table→DocType State, show_title_field_in_link:Check, translated_doctype:Check, make_attachments_public:Check, queue_in_background:Check, default_view:Select, force_re_route_to_default_view:Check, is_calendar_and_gantt:Check, sender_name_field:Data, grid_page_length:Int, row_format:Select(Dynamic|Compressed), protect_attached_files:Check, rows_threshold_for_grid_search:Int, recipient_account_field:Data

## DocType Action [istable]
label:Data*, group:Data, action_type:Select(Server Action|Route)*, action:Small Text*, hidden:Check, custom:Check

## DocType Link [istable]
link_doctype:Link→DocType*, link_fieldname:Data*, group:Data, hidden:Check, custom:Check, parent_doctype:Link→DocType, is_child_table:Check, table_fieldname:Data

## DocType State [istable]
title:Data*, color:Select(Blue|Cyan|Gray|Green|Light Blue|Orange|Pink|Purple|Red|Yellow)*, custom:Check

## Doctype To Sync [istable]
doc_type:Link→DocType

## Document Naming Rule
title_field=document_type
document_type:Link→DocType*, disabled:Check, prefix:Data*, counter:Int, prefix_digits:Int*, conditions:Table→Document Naming Rule Condition, priority:Int

## Document Naming Rule Condition [istable]
field:Select*, condition:Select(=|!=|>|<|>=|<=)*, value:Data*

## Document Naming Settings [issingle]
user_must_always_select:Check, update:Button, prefix:Autocomplete, current_value:Int, update_series_start:Button, naming_series_options:Text, try_naming_series:Data, transaction_type:Autocomplete, series_preview:Text, default_amend_naming:Select(Amend Counter|Default Naming)*, amend_naming_override:Table→Amended Document Naming Settings, update_amendment_naming:Button

## Document Share Key
autoname=hash
reference_doctype:Link→DocType, reference_docname:Dynamic Link→reference_doctype, key:Data, expires_on:Date

## Domain
autoname=field:domain title_field=domain
domain:Data*

## Domain Settings [issingle]
active_domains:Table→Has Domain

## DuckDB Sync [is_submittable]
title_field=doc_type
db_tables:Table→DuckDB Sync Item, doc_type:Link→DocType*, amended_from:Link→DuckDB Sync, filename:Data

## DuckDB Sync Item [istable]
table:Data, synced:Check

## Dynamic Link [istable]
link_doctype:Link→DocType*, link_name:Dynamic Link→link_doctype*, link_title:Read Only

## Error Log
title_field=method
seen:Check, method:Data, error:Code, reference_doctype:Link→DocType, reference_name:Data, trace_id:Data

## File
title_field=file_name
file_name:Data, is_private:Check, is_home_folder:Check, is_attachments_folder:Check, file_size:Int, file_url:Code, thumbnail_url:Small Text, folder:Link→File, is_folder:Check, attached_to_doctype:Link→DocType, attached_to_name:Data, attached_to_field:Data, old_parent:Data, content_hash:Data, uploaded_to_dropbox:Check, uploaded_to_google_drive:Check, file_type:Data

## Has Domain [istable]
domain:Link→Domain

## Has Role [istable]
autoname=hash
role:Link→Role

## Installed Application [istable]
git_branch:Data, app_name:Data*, app_version:Data, has_setup_wizard:Check, is_setup_complete:Check

## Installed Applications [issingle]
installed_applications:Table→Installed Application

## Language
autoname=field:language_code title_field=language_name
language_code:Data*, language_name:Data*, flag:Data, based_on:Link→Language, enabled:Check

## Log Setting User [istable]
autoname=field:user
user:Link→User*

## Log Settings [issingle]
logs_to_clear:Table→Logs To Clear

## Logs To Clear [istable]
autoname=hash
ref_doctype:Link→DocType*, days:Int*

## Module Def
autoname=field:module_name
module_name:Data*, app_name:Select*, restrict_to_domain:Link→Domain, custom:Check, package:Link→Package

## Module Profile
autoname=field:module_profile_name
module_profile_name:Data*, block_modules:Table→Block Module

## Navbar Item [istable]
item_label:Data, item_type:Select(Route|Action|Separator), hidden:Check, is_standard:Check, route:Data, action:Data, condition:Code

## Navbar Settings [issingle]
app_logo:Attach Image, settings_dropdown:Table→Navbar Item, help_dropdown:Table→Navbar Item, announcement_widget:Text Editor

## Package
autoname=Prompt
readme:Markdown Editor, package_name:Data*, license_type:Select(|MIT License|GNU General Public License|GNU Affero General Public License), license:Markdown Editor

## Package Import
autoname=format:Package Import at {creation}
attach_package:Attach, activate:Check, log:Code, force:Check

## Package Release
package:Link→Package*, major:Int, minor:Int, patch:Int, path:Small Text, release_notes:Markdown Editor, publish:Check

## Page
autoname=field:page_name
system_page:Check, page_name:Data*, title:Data, icon:Data, module:Link→Module Def*, restrict_to_domain:Link→Domain, standard:Select(Yes|No)*, roles:Table→Has Role

## Patch Log
autoname=hash title_field=patch
patch:Code, skipped:Check, traceback:Code

## Permission Inspector [issingle, is_virtual]
ref_doctype:Link→DocType*, docname:Dynamic Link→ref_doctype, user:Link→User*, output:Code, permission_type:Select(read|write|create|delete|submit|cancel|select|amend|print|email|report|import|ex)

## Prepared Report
autoname=hash title_field=report_name
report_name:Data*, status:Select(Error|Queued|Completed|Started), report_end_time:Datetime, error_message:Code, filters:Small Text, job_id:Data, queued_by:Data, queued_at:Datetime, peak_memory_usage:Int

## Recorder [is_virtual]
title_field=path
path:Data, cmd:Data, duration:Float, time:Datetime, number_of_queries:Int, time_in_queries:Float, request_headers:Code, form_dict:Code, method:Select(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS), sql_queries:Table→Recorder Query, event_type:Data, profile:Code, suggested_indexes:Table→Recorder Suggested Index

## Recorder Query [istable, is_virtual]
query:Data, normalized_query:Data, duration:Float, exact_copies:Int, normalized_copies:Int, stack:Text, explain_result:Text, index:Int

## Recorder Suggested Index [istable, is_virtual]
table:Data, column:Data

## Report
autoname=field:report_name
report_name:Data*, ref_doctype:Link→DocType*, reference_report:Data, is_standard:Select(No|Yes)*, module:Link→Module Def, add_total_row:Check, report_type:Select(Report Builder|Query Report|Script Report|Custom Report)*, disabled:Check, letter_head:Link→Letter Head, query:Code, javascript:Code, json:Code, roles:Table→Has Role, prepared_report:Check, report_script:Code, filters:Table→Report Filter, columns:Table→Report Column, timeout:Int, add_translate_data:Check, disable_prepared_report_automation:Check, doctype_to_sync:Table→Doctype To Sync, snapshot_report:Check

## Report Column [istable]
fieldname:Data*, label:Data*, fieldtype:Select(Check|Currency|Data|Date|Datetime|Duration|Dynamic Link|Float|Fold|Int|Link|Sele)*, options:Data, width:Int

## Report Filter [istable]
fieldname:Data*, label:Data*, fieldtype:Select(Check|Currency|Data|Date|Datetime|Dynamic Link|Float|Fold|Int|Link|Select|Time)*, mandatory:Check, options:Small Text, wildcard_filter:Check, default:Small Text

## Role
autoname=field:role_name
role_name:Data*, disabled:Check, desk_access:Check, two_factor_auth:Check, restrict_to_domain:Link→Domain, home_page:Data, is_custom:Check

## Role Permission for Page and Report [issingle]
set_role_for:Select(|Page|Report)*, page:Link→Page, report:Link→Report, roles:Table→Has Role, enable_prepared_report:Check

## Role Profile
autoname=role_profile title_field=role_profile
role_profile:Data*, roles:Table→Has Role

## RQ Job [is_virtual]
autoname=field:job_id title_field=job_name
queue:Select(default|short|long), status:Select(queued|started|finished|failed|deferred|scheduled|canceled), job_id:Data, exc_info:Code, job_name:Data, arguments:Code, timeout:Duration, time_taken:Duration, started_at:Datetime, ended_at:Datetime

## RQ Worker [is_virtual]
title_field=pid
worker_name:Data, status:Data, current_job_id:Link→RQ Job, pid:Data, last_heartbeat:Datetime, birth_date:Datetime, successful_job_count:Int, failed_job_count:Int, total_working_time:Duration, queue:Data, queue_type:Select(default|long|short), utilization_percent:Percent

## Scheduled Job Log
title_field=scheduled_job_type
status:Select(Scheduled|Complete|Failed)*, details:Code, scheduled_job_type:Link→Scheduled Job Type*, debug_log:Code

## Scheduled Job Type
title_field=method
method:Data*, stopped:Check, create_log:Check, last_execution:Datetime, cron_format:Data, frequency:Select(All|Hourly|Hourly Long|Hourly Maintenance|Daily|Daily Long|Daily Maintenance|Wee)*, server_script:Link→Server Script, next_execution:Datetime, scheduler_event:Link→Scheduler Event

## Scheduler Event
scheduled_against:Link→DocType*, method:Data

## Security Settings [issingle]
public_expires:Datetime, public_contacts:Table→Security Settings Contact, public_languages:Table MultiSelect→Security Settings Language, public_policy:Data, security_txt:Small Text

## Security Settings Contact [istable]
type:Select(Website|Email|Phone)*, contact:Data*

## Security Settings Language [istable]
language:Link→Language*

## Server Script
autoname=Prompt
script_type:Select(DocType Event|Scheduler Event|Permission Query|API)*, script:Code*, reference_doctype:Link→DocType, doctype_event:Select(Before Insert|Before Validate|Before Save|After Insert|After Save|Before Rename|), api_method:Data, allow_guest:Check, disabled:Check, event_frequency:Select(All|Hourly|Daily|Weekly|Monthly|Yearly|Hourly Long|Daily Long|Weekly Long|Monthl), module:Link→Module Def, enable_rate_limit:Check, rate_limit_count:Int, rate_limit_seconds:Int, cron_format:Data

## Session Default [istable]
ref_doctype:Link→DocType

## Session Default Settings [issingle]
session_defaults:Table→Session Default

## SMS Parameter [istable]
parameter:Data*, value:Data*, header:Check

## SMS Settings [issingle]
sms_gateway_url:Small Text*, message_parameter:Data*, receiver_parameter:Data*, parameters:Table→SMS Parameter, use_post:Check, allowed_roles:Table→Has Role

## Submission Queue
autoname=hash
job_id:Link→RQ Job, ref_doctype:Link→DocType, ref_docname:Dynamic Link→ref_doctype, status:Select(Queued|Finished|Failed), enqueued_by:Data, ended_at:Datetime, created_at:Datetime, exception:Long Text

## Success Action
autoname=field:ref_doctype
ref_doctype:Link→DocType*, first_success_message:Data*, message:Data*, next_actions:Data, action_timeout:Int

## System Settings [issingle]
country:Link→Country, language:Link→Language*, time_zone:Select*, setup_complete:Check, date_format:Select(yyyy-mm-dd|dd-mm-yyyy|dd/mm/yyyy|dd.mm.yyyy|mm/dd/yyyy|mm-dd-yyyy)*, time_format:Select(HH:mm:ss|HH:mm)*, number_format:Select(#,###.##|#.###,##|# ###.##|# ###,##|#'###.##|#, ###.##|#,##,###.##|#,###.###|#.#)*, float_precision:Select(|2|3|4|5|6|7|8|9), currency_precision:Select(|0|1|2|3|4|5|6|7|8|9), backup_limit:Int, enable_scheduler:Check, apply_strict_user_permissions:Check, session_expiry:Data, deny_multiple_sessions:Check, allow_login_using_mobile_number:Check, allow_login_using_user_name:Check, allow_error_traceback:Check, force_user_to_reset_password:Int, enable_password_policy:Check, minimum_password_score:Select(2|3|4), allow_consecutive_login_attempts:Int, allow_login_after_fail:Int, enable_two_factor_auth:Check, bypass_2fa_for_retricted_ip_users:Check, bypass_restrict_ip_check_if_2fa_enabled:Check, two_factor_method:Select(OTP App|SMS|Email), lifespan_qrcode_image:Int, otp_issuer_name:Data, otp_sms_template:Small Text, email_footer_address:Small Text, disable_standard_email_footer:Check, hide_footer_in_auto_email_reports:Check, allow_guests_to_upload_files:Check, dormant_days:Int, password_reset_limit:Int, logout_on_password_reset:Check, enable_onboarding:Check, attach_view_link:Check, app_name:Data, strip_exif_metadata_from_uploaded_images:Check, encrypt_backup:Check, disable_system_update_notification:Check, first_day_of_the_week:Select(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday), document_share_key_expiry:Int, max_auto_email_report_per_user:Int, disable_change_log_notification:Check, reset_password_link_expiry_duration:Duration, email_retry_limit:Int, disable_user_pass_login:Check, login_with_email_link:Check, login_with_email_link_expiry:Int, rounding_method:Select(Banker's Rounding (legacy)|Banker's Rounding|Commercial Rounding), disable_document_sharing:Check, enable_telemetry:Check, welcome_email_template:Link→Email Template, reset_password_template:Link→Email Template, force_web_capture_mode_for_uploads:Check, max_file_size:Int, allowed_file_extensions:Small Text, link_field_results_limit:Int, store_attached_pdf_document:Check, rate_limit_email_link_login:Int, default_app:Select, use_number_format_from_currency:Check, currency:Link→Currency, max_report_rows:Int, show_absolute_datetime_in_timeline:Check, log_api_requests:Check, delete_background_exported_reports_after:Int, max_signups_allowed_per_hour:Int, allowed_doctypes_for_guest_uploads:Small Text, frequency:Select(Daily|Weekly), sync_timeout:Int, enable_snapshot_reports:Check, sync_in_batch:Check, max_zip_extract_size:Int

## Transaction Log
row_index:Data, reference_doctype:Data, document_name:Data, timestamp:Datetime, checksum_version:Data, previous_hash:Small Text, transaction_hash:Small Text, chaining_hash:Small Text, data:Long Text, amended_from:Link→Transaction Log

## Translation
autoname=hash title_field=source_text
language:Link→Language*, context:Data, contributed:Check, contribution_status:Select(|Pending|Verified|Rejected), contribution_docname:Data, source_text:Code*, translated_text:Code*

## User
title_field=full_name
enabled:Check, email:Data*, first_name:Data*, middle_name:Data, last_name:Data, full_name:Data, send_welcome_email:Check, unsubscribed:Check, username:Data, language:Link→Language, time_zone:Autocomplete, user_image:Attach Image, role_profile_name:Link→Role Profile, roles:Table→Has Role, gender:Link→Gender, phone:Data, mobile_no:Data, birth_date:Date, location:Data, banner_image:Attach Image, interest:Small Text, bio:Small Text, mute_sounds:Check, new_password:Password, logout_all_sessions:Check, reset_password_key:Data, last_password_reset_date:Date, redirect_url:Small Text, document_follow_notify:Check, document_follow_frequency:Select(Hourly|Daily|Weekly), thread_notify:Check, send_me_a_copy:Check, allowed_in_mentions:Check, email_signature:Small Text, user_emails:Table→User Email, block_modules:Table→Block Module, home_settings:Code, defaults:Table→DefaultValue, simultaneous_sessions:Int, user_type:Link→User Type, login_after:Int, login_before:Int, restrict_ip:Small Text, bypass_restrict_ip_check_if_2fa_enabled:Check, last_login:Read Only, last_ip:Read Only, last_active:Datetime, last_known_versions:Text, social_logins:Table→User Social Login, api_key:Data, generate_keys:Button, api_secret:Password, desk_theme:Select(Light|Dark|Automatic), module_profile:Link→Module Profile, last_reset_password_key_generated_on:Datetime, follow_created_documents:Check, follow_commented_documents:Check, follow_liked_documents:Check, follow_shared_documents:Check, follow_assigned_documents:Check, onboarding_status:Small Text, default_workspace:Link→Workspace, default_app:Select, search_bar:Check, notifications:Check, list_sidebar:Check, bulk_actions:Check, view_switcher:Check, form_sidebar:Check, timeline:Check, dashboard:Check, form_navigation_buttons:Check

## User Document Type [istable]
document_type:Link→DocType*, read:Check, write:Check, create:Check, is_custom:Check, submit:Check, cancel:Check, amend:Check, delete:Check, email:Check, share:Check, print:Check

## User Email [istable]
email_account:Link→Email Account*, email_id:Data, awaiting_password:Check, enable_outgoing:Check, used_oauth:Check

## User Group
autoname=Prompt
user_group_members:Table MultiSelect→User Group Member*

## User Group Member [istable]
user:Link→User*

## User Invitation
email:Data*, invited_by:Link→User, status:Select(Pending|Accepted|Expired|Cancelled), email_sent_at:Datetime, accepted_at:Datetime, user:Link→User, app_name:Select*, redirect_to_path:Data*, key:Data, roles:Table MultiSelect→User Role*

## User Permission
title_field=user
user:Link→User*, allow:Link→DocType*, for_value:Dynamic Link→allow*, is_default:Check, apply_to_all_doctypes:Check, applicable_for:Link→DocType, hide_descendants:Check

## User Role [istable]
role:Link→Role*

## User Select Document Type [istable]
document_type:Link→DocType*

## User Social Login [istable]
provider:Data, username:Data, userid:Data

## User Type
autoname=Prompt
is_standard:Check, user_doctypes:Table→User Document Type, role:Link→Role, select_doctypes:Table→User Select Document Type, apply_user_permission_on:Link→DocType, user_id_field:Select, user_type_modules:Table→User Type Module, custom_select_doctypes:Table→User Select Document Type

## User Type Module [istable]
module:Link→Module Def*

## Version
autoname=hash title_field=docname
ref_doctype:Link→DocType*, docname:Data*, data:Code

## View Log
viewed_by:Data, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype
