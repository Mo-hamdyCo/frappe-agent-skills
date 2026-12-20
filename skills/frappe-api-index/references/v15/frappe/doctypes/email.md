# DocTypes: Email
(`*` = mandatory, `→` = Link/Table target)

## Auto Email Report
report:Link→Report*, user:Link→User*, enabled:Check, report_type:Read Only, send_if_data:Check, data_modified_till:Int, no_of_rows:Int, filters:Text, filter_meta:Text, from_date_field:Select, to_date_field:Select, dynamic_date_period:Select(|Daily|Weekly|Monthly|Quarterly|Half Yearly|Yearly), email_to:Small Text*, day_of_week:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), frequency:Select(Daily|Weekdays|Weekly|Monthly)*, format:Select(HTML|XLSX|CSV)*, description:Text Editor, reference_report:Data, sender:Link→Email Account, use_first_day_of_period:Check

## Document Follow
ref_doctype:Link→DocType*, ref_docname:Dynamic Link→ref_doctype*, user:Link→User*

## Email Account
autoname=field:email_account_name
email_id:Data*, login_id_is_different:Check, login_id:Data, password:Password, awaiting_password:Check, ascii_encode_password:Check, email_account_name:Data, domain:Link→Email Domain, service:Select(|GMail|Sendgrid|SparkPost|Yahoo Mail|Outlook.com|Yandex.Mail), enable_incoming:Check, use_imap:Check, email_server:Data, use_ssl:Check, attachment_limit:Int, append_to:Link→DocType, default_incoming:Check, email_sync_option:Select(ALL|UNSEEN), initial_sync_count:Select(100|250|500), notify_if_unreplied:Check, unreplied_for_mins:Int, send_notification_to:Small Text, enable_outgoing:Check, smtp_server:Data, use_tls:Check, smtp_port:Data, default_outgoing:Check, always_use_account_email_id_as_sender:Check, always_use_account_name_as_sender_name:Check, send_unsubscribe_message:Check, track_email_status:Check, no_smtp_authentication:Check, add_signature:Check, signature:Text Editor, enable_auto_reply:Check, auto_reply_message:Text Editor, footer:Text Editor, uidvalidity:Data, uidnext:Int, no_failed:Int, enable_automatic_linking:Check, incoming_port:Data, append_emails_to_sent_folder:Check, use_ssl_for_outgoing:Check, create_contact:Check, brand_logo:Attach Image, imap_folder:Table→IMAP Folder, authorize_api_access:Button, auth_method:Select(Basic|OAuth), use_starttls:Check, connected_app:Link→Connected App, connected_user:Link→User, backend_app_flow:Check, sent_folder_name:Data, always_bcc:Data

## Email Domain
autoname=field:domain_name
domain_name:Data*, email_server:Data*, use_imap:Check, use_ssl:Check, use_starttls:Check, attachment_limit:Int, smtp_server:Data*, use_tls:Check, smtp_port:Data, incoming_port:Data, append_emails_to_sent_folder:Check, use_ssl_for_outgoing:Check, sent_folder_name:Data

## Email Flag Queue
is_completed:Check, communication:Data, action:Select(Read|Unread), email_account:Data, uid:Data

## Email Group
autoname=field:title
title:Data*, total_subscribers:Int, confirmation_email_template:Link→Email Template, welcome_email_template:Link→Email Template, welcome_url:Data, add_query_parameters:Check

## Email Group Member
autoname=hash title_field=email
email_group:Link→Email Group*, email:Data*, unsubscribed:Check

## Email Queue
autoname=hash
sender:Data, recipients:Table→Email Queue Recipient, show_as_cc:Small Text, message:Code, status:Select(Not Sent|Sending|Sent|Partially Sent|Error), error:Code, message_id:Small Text, reference_doctype:Link→DocType, reference_name:Data, communication:Link→Communication, send_after:Datetime, priority:Int, add_unsubscribe_link:Check, unsubscribe_param:Data, unsubscribe_method:Data, email_read_tracker_url:Small Text, expose_recipients:Data, attachments:Code, retry:Int, email_account:Link→Email Account, redact_message_after_send:Check

## Email Queue Recipient [istable]
recipient:Data, status:Select(|Not Sent|Sent), error:Code

## Email Rule
autoname=field:email_id
email_id:Data, is_spam:Check

## Email Template
autoname=Prompt
subject:Data*, response:Text Editor, use_html:Check, response_html:Code

## Email Unsubscribe
email:Data*, reference_doctype:Link→DocType, reference_name:Dynamic Link→reference_doctype, global_unsubscribe:Check

## IMAP Folder [istable]
folder_name:Data*, append_to:Link→DocType, uidvalidity:Data, uidnext:Data

## Newsletter
title_field=subject
email_group:Table→Newsletter Email Group*, send_from:Data, email_sent:Check, subject:Small Text*, message:Text Editor, send_unsubscribe_link:Check, published:Check, route:Data, scheduled_to_send:Int, schedule_send:Datetime, content_type:Select(Rich Text|Markdown|HTML), message_md:Markdown Editor, message_html:HTML Editor, schedule_sending:Check, send_webview_link:Check, sender_name:Data, sender_email:Data*, attachments:Table→Newsletter Attachment, email_sent_at:Datetime, total_recipients:Int, total_views:Int, campaign:Link→Marketing Campaign

## Newsletter Attachment [istable]
attachment:Attach*

## Newsletter Email Group [istable]
email_group:Link→Email Group*, total_subscribers:Read Only

## Notification
autoname=Prompt title_field=subject
enabled:Check, channel:Select(Email|Slack|System Notification|SMS)*, slack_webhook_url:Link→Slack Webhook URL, subject:Data, document_type:Link→DocType*, is_standard:Check, module:Link→Module Def, event:Select(|New|Save|Submit|Cancel|Days After|Days Before|Value Change|Method|Custom)*, method:Data, date_changed:Select, days_in_advance:Int, value_changed:Select, sender:Link→Email Account, sender_email:Data, condition:Code, set_property_after_alert:Select, property_value:Data, recipients:Table→Notification Recipient, message:Code, view_properties:Button, attach_print:Check, print_format:Link→Print Format, send_system_notification:Check, notification_type:Link→Notification Type, notification_title:Data, notification_message:Small Text, send_to_all_assignees:Check, message_type:Select(Markdown|HTML|Plain Text), attach_files:Select(|From Field|All), from_attach_field:Select

## Notification Recipient [istable]
cc:Code, bcc:Code, condition:Data, receiver_by_document_field:Select, receiver_by_role:Link→Role

## Unhandled Email
email_account:Link→Email Account, uid:Data, reason:Long Text, message_id:Code, raw:Code
