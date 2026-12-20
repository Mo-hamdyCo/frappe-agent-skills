# API: email

### frappe.email
- `sendmail_to_system_managers(subject, content)` L9
- `get_contact_list(txt: str, page_length: int=20, extra_filters: str | None=None)` [W] — Return email ids for a multiselect field. L14
- `get_system_managers()` L48
- `relink(name: str, reference_doctype: str | None=None, reference_name: str | int | None=None)` [W] L58
- `get_communication_doctype(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: str | list | dict)` [W] L76
- `sendmail(recipients=None, sender='', subject='No Subject', message='No Message', as_markdown=False, delayed=True, reference_doctype=None, reference_name=None, unsubscribe_method=None, unsubscribe_params=None, unsubscribe_message=None, add_unsubscribe_link=1, attachments=None, content=None, doctype=None, name=None, reply_to=None, queue_separately=False, cc=None, bcc=None, message_id=None, in_reply_to=None, send_after=None, expose_recipients=None, send_priority=1, communication=None, retry=1, now=None, read_receipt=None, is_notification=False, inline_images=None, template=None, args=None, header=None, print_letterhead=False, with_container=False, email_read_tracker_url=None, x_priority: Literal[1, 3, 5]=3, email_headers=None, redact_message_after_send=False, auto_submitted=None)` — Send email using user's default **Email Account** or global default **Email Account**. L90

### frappe.email.doctype.auto_email_report.auto_email_report
- **class AutoEmailReport**(Document) L35
  - `autoname(self)` L68
  - `validate(self)` L73
  - `sender_email(self)` L80
  - `validate_emails(self)` — Cleanup list of emails L83
  - `validate_report_count(self)` L96
  - `validate_report_format(self)` — check if user has select correct report format L110
  - `validate_mandatory_fields(self)` L120
  - `get_report_content(self)` — Returns file in for the report in given format L138
  - `get_html_table(self, columns=None, data=None)` L192
  - `get_file_name(self)` L210
  - `prepare_dynamic_filters(self)` L213
  - `set_date_filters(self, from_date, to_date)` L247
  - `send(self)` L251
  - `dynamic_date_filters_set(self)` L279
- `download(name: str)` [W] — Download report locally L284
- `send_now(name: str)` [W] — Send Auto Email report now L300
- `send_daily()` — Check reports to be sent daily L307
- `process_auto_email_report(report)` — Process and send the Auto Email Report based on frequency L322
- `send_monthly()` — Check reports to be sent monthly L342
- `make_links(columns, data)` L348
- `update_field_types(columns)` L372
- `get_half_year_start(as_str=False)` — Returns the first day of the current half-year based on the current date. L383

### frappe.email.doctype.document_follow.document_follow
- `get_permission_query_conditions(user)` L8
- `has_permission(doc, ptype='read', user=None)` L18
- **class DocumentFollow**(Document) L27

### frappe.email.doctype.email_account.email_account
- **class SentEmailInInbox**(Exception) L26
- `cache_email_account(cache_name)` L30
- **class EmailAccount**(Document) L55
  - `autoname(self)` — Set name as `email_account_name` or make title from Email Address. L121
  - `validate(self)` — Validate Email Address and check POP3/IMAP and SMTP connections is enabled. L130
  - `validate_smtp_conn(self)` L188
  - `before_save(self)` L196
  - `on_update(self)` — Check there is only one default of each type. L225
  - `there_must_be_only_one_default(self)` — If current Email Account is default, un-default all other accounts. L237
  - `get_domain_values(self, domain: str)` [W] L252
  - `get_incoming_server(self, in_receive=False, email_sync_rule='UNSEEN')` — Returns logged in POP3/IMAP connection object. L256
  - `check_email_server_connection(self, email_server, in_receive)` L293
  - `default_sender(self)` L351
  - `is_exists_in_db(self)` — Some of the Email Accounts we create from configs and those doesn't exists in DB. L354
  - `from_record(cls, record)` L361
  - `find(cls, name)` L367
  - `find_one_by_filters(cls, **kwargs)` L371
  - `find_from_config(cls)` L376
  - `create_dummy(cls)` L384
  - `find_outgoing(cls, match_by_email=None, match_by_doctype=None, _raise_error=False)` — Find the outgoing Email account to use. L389
  - `find_default_outgoing(cls)` — Find default outgoing account. L418
  - `find_incoming(cls, match_by_email=None, match_by_doctype=None)` — Find the incoming Email account to use. L425
  - `find_default_incoming(cls)` L442
  - `get_account_details_from_site_config(cls)` L446
  - `sendmail_config(self)` L485
  - `get_smtp_server(self)` — Get SMTPServer (wrapper around actual smtplib object) for this account. L505
  - `remove_unpicklable_values(self, state)` L518
  - `handle_incoming_connect_error(self, description)` L522
  - `set_failed_attempts_count(self, value)` L549
  - `get_failed_attempts_count(self)` L552
  - `receive(self)` — Called by scheduler to receive emails from this EMail account using POP3/IMAP. L555
  - `get_inbound_mails(self)` — retrive and return inbound mails. L590
  - `handle_bad_emails(self, uid, raw, reason)` — Save the email in Unhandled Email doctype. L634
  - `send_auto_reply(self, communication, email)` — Send auto reply if set. L670
  - `get_unreplied_notification_emails(self)` — Return list of emails listed L697
  - `on_trash(self)` — Clear communications where email account is linked L702
  - `after_rename(self, old, new, merge=False)` L711
  - `build_email_sync_rule(self)` L714
  - `check_automatic_linking_email_account(self)` L725
  - `append_email_to_sent_folder(self, message)` L736
  - `get_oauth_token(self)` L751
- `get_append_to(doctype: str | None=None, txt: str | None=None, searchfield: str | None=None, start: int | None=None, page_len: int | None=None, filters: list | dict | str | None=None)` [W] L763
- `notify_unreplied()` — Sends email notifications if there are unreplied Communications L791
- `pull(now=False)` — Will be called via scheduler, pull emails from all enabled Email accounts. L847
- `pull_emails(email_account: str)` [W] — Pull emails from given email account. L894
- `pull_from_email_account(email_account)` — Runs within a worker process L907
- `get_max_email_uid(email_account)` — get maximum uid of emails L913
- `setup_user_email_inbox(email_account, awaiting_password, email_id, enable_outgoing, used_oauth)` — setup email inbox for user L930
- `remove_user_email_inbox(email_account)` — remove user email inbox settings if email account is deleted L985
- `set_email_password(email_account: str, password: str)` [W] L1005

### frappe.email.doctype.email_domain.email_domain
- `get_error_message(event)` L30
- `handle_error(event)` L37
- **class EmailDomain**(Document) L55
  - `validate(self)` — Validate POP3/IMAP and SMTP connections. L79
  - `on_update(self)` — update all email accounts using this domain L88
  - `validate_incoming_server_conn(self)` L103
  - `validate_outgoing_server_conn(self)` L116

### frappe.email.doctype.email_flag_queue.email_flag_queue
- **class EmailFlagQueue**(Document) L7

### frappe.email.doctype.email_group.email_group
- **class EmailGroup**(Document) L12
  - `onload(self)` L29
  - `import_from(self, doctype)` — Extract Email Addresses from given doctype and add them to the current list L37
  - `update_total_subscribers(self)` L75
  - `get_total_subscribers(self)` L80
  - `preview_welcome_url(self, email: str | None=None)` [W] — Get Welcome URL for the email group. L88
  - `get_welcome_url(self, email: str | None=None)` — Get Welcome URL for the email group. L92
  - `on_trash(self)` L103
- `import_from(name: str | int, doctype: str)` [W] L109
- `add_subscribers(name: str | int, email_list: str | list[str] | tuple[str, ...])` [W] L116
- `send_welcome_email(welcome_email, email, email_group)` — Send welcome email for the subscribers of a given email group. L147
- `add_query_params(url: str, params: dict)` L157

### frappe.email.doctype.email_group_member.email_group_member
- **class EmailGroupMember**(Document) L8
  - `after_delete(self)` L22
  - `after_insert(self)` L26
- `after_doctype_insert()` L31

### frappe.email.doctype.email_queue.email_queue
- **class EmailQueue**(Document) L49
  - `onload(self)` L83
  - `set_recipients(self, recipients)` L86
  - `on_trash(self)` L91
  - `prevent_email_queue_delete(self)` L94
  - `get_duplicate(self, recipients)` L98
  - `new(cls, doc_data, ignore_permissions=False)` L106
  - `find(cls, name)` L119
  - `find_one_by_filters(cls, **kwargs)` L123
  - `update_db(self, commit=False, **kwargs)` L127
  - `update_status(self, status, commit=False, **kwargs)` L132
  - `redact_message(self)` — Drop the message body, keeping the headers. L138
  - `cc(self)` L151
  - `to(self)` L155
  - `attachments_list(self)` L159
  - `get_email_account(self, raise_error=False)` L162
  - `is_to_be_sent(self)` L170
  - `can_send_now(self)` L173
  - `send(self, smtp_server_instance: SMTPServer=None, force_send: bool=False)` — Send emails to recipients. L183
  - `clear_old_logs(days=30)` — Remove low priority older than 31 days in Outbox or configured in Log Settings. L216
  - `retry_sending(self)` [W] L239
- `send_mail(email_queue_name, smtp_server_instance: SMTPServer=None)` — This is equivalent to EmailQueue.send. L247
- **class SendMailContext**() L256
  - `fetch_smtp_server(self)` L269
  - `notify_failed_email(self)` L307
  - `update_recipient_status_to_sent(self, recipient)` L321
  - `get_message_object(self, message)` L325
  - `message_placeholder(self, placeholder_key)` L329
  - `build_message(self, recipient_email)` — Build message specific to the recipient. L340
  - `get_tracker_url(self, recipient_email: str)` L361
  - `get_tracker_str(self, recipient_email)` L381
  - `get_tracker_text(self, recipient_email: str)` L389
  - `get_unsubscribe_str(self, recipient_email: str)` L392
  - `get_receivers_str(self)` L406
  - `get_recipient_str(self, recipient_email)` L415
  - `include_attachments(self, message, recipient_email=None)` L418
  - `is_only_reply_to_address(self, message_obj, recipient_email)` L441
  - `attachments(self)` L448
- `bulk_retry(queues)` [W] L500
- `send_now(name: str | int, force_send: bool=False)` [W] L521
- `toggle_sending(enable: bool | int | str)` [W] L529
- `on_doctype_update()` — Add index in `tabCommunication` for `(reference_doctype, reference_name)` L545
- `get_email_retry_limit()` L552
- **class QueueBuilder**() L556
  - `unsubscribe_method(self)` L668
  - `recipients(self)` L676
  - `cc(self)` L680
  - `bcc(self)` L684
  - `send_after(self)` L688
  - `sender(self)` L694
  - `email_text_content(self, html_content: str | None=None)` L700
  - `email_html_content(self)` L716
  - `should_include_unsubscribe_link(self)` L727
  - `unsubscribe_message(self)` L734
  - `get_outgoing_email_account(self)` L738
  - `get_unsubscribed_user_emails(self)` L747
  - `final_recipients(self)` L777
  - `final_cc(self)` L781
  - `final_bcc(self)` L785
  - `get_attachments(self)` L789
  - `prepare_email_content(self)` L803
  - `set_thread_headers(self, mail)` — Set In-Reply-To to the replied Communication, and References to it plus the received mail  L837
  - `process(self, send_now=False)` — Build and return the email queues those are created. L856
  - `send_emails(self, queue_data, final_recipients)` — Send emails to recipients separately. L893
  - `as_dict(self, include_recipients=True)` L926

### frappe.email.doctype.email_queue_recipient.email_queue_recipient
- **class EmailQueueRecipient**(Document) L8
  - `is_mail_to_be_sent(self)` L26
  - `is_mail_sent(self)` L29
  - `update_db(self, commit=False, **kwargs)` L32
- `on_doctype_update()` — Index required for log clearing, modified is not indexed on child table by default L38

### frappe.email.doctype.email_rule.email_rule
- **class EmailRule**(Document) L7

### frappe.email.doctype.email_template.email_template
- **class EmailTemplate**(Document) L12
  - `response_(self)` L29
  - `validate(self)` L32
  - `get_formatted_subject(self, doc)` L36
  - `get_formatted_response(self, doc)` L39
  - `get_formatted_email(self, doc)` L42
- `get_email_template(template_name: str, doc: str | dict[str, Any])` [W] — Returns the processed HTML of a email template with the given doc L53

### frappe.email.doctype.email_unsubscribe.email_unsubscribe
- **class EmailUnsubscribe**(Document) L9
  - `validate(self)` L24
  - `on_update(self)` L55

### frappe.email.doctype.imap_folder.imap_folder
- **class IMAPFolder**(Document) L8

### frappe.email.doctype.newsletter.exceptions
- **class NewsletterAlreadySentError**(ValidationError) L7
- **class NoRecipientFoundError**(ValidationError) L11
- **class NewsletterNotSavedError**(ValidationError) L15

### frappe.email.doctype.newsletter.newsletter
- **class Newsletter**(WebsiteGenerator) L17
  - `validate(self)` L54
  - `newsletter_recipients(self)` L61
  - `get_sending_status(self)` [W] L67
  - `send_test_email(self, email)` [W] L91
  - `find_broken_links(self)` [W] L97
  - `send_emails(self)` [W] — queue sending emails to recipients L117
  - `validate_send(self)` — Validate if Newsletter can be sent. L123
  - `validate_newsletter_status(self)` L128
  - `validate_newsletter_recipients(self)` L135
  - `validate_sender_address(self)` — Validate self.send_from is a valid email address or not. L139
  - `validate_publishing(self)` L147
  - `validate_scheduling_date(self)` L151
  - `get_linked_email_queue(self)` — Get list of email queue linked to this newsletter. L161
  - `get_queued_recipients(self)` — Recipients who have already been queued for receiving the newsletter. L172
  - `get_pending_recipients(self)` — Get list of pending recipients of the newsletter. These L182
  - `queue_all(self)` — Queue Newsletter to all the recipients generated from the `Email Group` table L190
  - `get_newsletter_attachments(self)` — Get list of attachments on current Newsletter L203
  - `send_newsletter(self, emails: list[str], test_email: bool=False)` — Trigger email generation for `emails` and add it in Email Queue. L207
  - `get_message(self, medium=None)` L238
  - `add_source(self, html: str, medium='None')` — Add source to the site links in the newsletter content. L249
  - `get_recipients(self)` — Get recipients from Email Group L268
  - `get_email_groups(self)` L290
  - `get_attachments(self)` L298
- `confirmed_unsubscribe(email, group)` — unsubscribe the email(user) from the mailing list(email_group) L310
- `subscribe(email, email_group=None)` [W guest] — API endpoint to subscribe an email to a particular email group. Triggers a confirmation em L321
- `confirm_subscription(email, email_group=None)` [W guest] — API endpoint to confirm email subscription. L366
- `get_list_context(context=None)` L401
- `send_scheduled_email()` — Send scheduled newsletter to the recipients. L413
- `newsletter_email_read(recipient_email: str | None=None, reference_doctype: str | None=None, reference_name: str | None=None)` [W guest] L447
- `get_default_email_group()` L477

### frappe.email.doctype.newsletter_attachment.newsletter_attachment
- **class NewsletterAttachment**(Document) L8

### frappe.email.doctype.newsletter_email_group.newsletter_email_group
- **class NewsletterEmailGroup**(Document) L7

### frappe.email.doctype.notification.notification
- **class Notification**(Document) L25
  - `onload(self)` — load message L77
  - `autoname(self)` L82
  - `validate(self)` L87
  - `on_update(self)` L112
  - `validate_standard(self)` L133
  - `validate_condition(self)` L139
  - `validate_forbidden_document_types(self)` L147
  - `get_documents_for_today(self)` — get list of documents that will be triggered today L158
  - `send(self, doc)` — Build recipients and send Notification L189
  - `send_notification_by_channel(self, doc, context)` — Send notification based on the specified channel. L227
  - `create_system_notification(self, doc, context)` L246
  - `send_an_email(self, doc, context)` L296
  - `send_a_slack_msg(self, doc, context)` L356
  - `send_sms(self, doc, context)` L364
  - `get_list_of_recipients(self, doc, context)` L370
  - `get_receiver_list(self, doc, context)` — return receiver list based on the doc field and role specified L408
  - `get_attachment(self, doc)` — Check Attachment Settings and return attachments accordingly L431
  - `get_print(self, doc)` — check print settings and return dict with print info L451
  - `get_template(self, md_as_html=False)` L479
  - `load_standard_properties(self, context)` — load templates and run get_context L500
  - `on_trash(self)` L511
- `get_documents_for_today(notification: str)` [W] L516
- `trigger_daily_alerts()` L522
- `trigger_notifications(doc, method=None)` L526
- `evaluate_alert(doc: Document, alert, event)` L543
- `get_comments_for_context(doc)` — `{{ comments }}` for notification templates, in the shape the `_comments` cache had. L588
- `truncate(content)` — Preview length the `_comments` cache used to hand templates. L613
- `get_condition_context(doc)` L619
- `get_context(doc)` L623
- `get_assignees(doc)` L632
- `get_emails_from_template(template, context)` L643
- `get_reference_doctype(doc)` L651
- `get_reference_name(doc)` L655

### frappe.email.doctype.notification_recipient.notification_recipient
- **class NotificationRecipient**(Document) L7

### frappe.email.doctype.unhandled_email.unhandled_email
- **class UnhandledEmail**(Document) L8
  - `clear_old_logs(days=30)` L25

### frappe.email.email_body
- `get_email(recipients, sender='', msg='', subject='[No Subject]', text_content=None, footer=None, print_html=None, formatted=None, attachments=None, content=None, reply_to=None, cc=None, bcc=None, email_account=None, expose_recipients=None, inline_images=None, header=None, x_priority: Literal[1, 3, 5]=3)` — Prepare an email with the following format: L38
- **class EMail**() L113
  - `set_html(self, message, text_content=None, footer=None, print_html=None, formatted=None, inline_images=None, header=None)` — Attach message in the html portion of multipart/alternative L159
  - `set_text(self, message)` — Attach message in the text portion of multipart/alternative L192
  - `set_part_html(self, message, inline_images)` L201
  - `set_html_as_text(self, html)` — Set plain text from HTML L240
  - `set_message(self, message, mime_type='text/html', as_attachment=0, filename='attachment.html')` — Append the message with MIME content to the root node (as attachment) L244
  - `attach_file(self, n)` — attach a file from the `FileData` table L256
  - `add_attachment(self, fname, fcontent, content_type=None, parent=None, content_id=None, inline=False)` — add attachment L265
  - `add_pdf_attachment(self, name, html, options=None)` L273
  - `validate(self)` — validate the Email Addresses L276
  - `replace_sender(self)` L304
  - `replace_sender_name(self)` L312
  - `set_message_id(self, message_id, is_notification=False)` L317
  - `set_in_reply_to(self, in_reply_to)` — Used to send the Message-Id of a received email back as In-Reply-To L329
  - `add_headers(self, headers)` — Add custom headers to the email L333
  - `make(self)` — build into msg_root L343
  - `set_header(self, key, value)` L372
  - `as_string(self)` — validate, build message and convert to string L381
- `get_formatted_html(subject, message, footer=None, print_html=None, email_account=None, header=None, unsubscribe_link: frappe._dict | None=None, sender=None, with_container=False)` L388
- `get_email_html(template: str, args: str, subject: str, header: str | list | None=None, with_container: str | int | bool=False)` [W] L424
- `inline_style_in_html(html)` — Convert email.css and html to inline-styled html L442
- `add_attachment(fname, fcontent, content_type=None, parent=None, content_id=None, inline=False)` — Add attachment to parent which must an email object L461
- `get_utf8_charset()` — Return a UTF-8 charset with quoted-printable bodies, independent of the global `email.char L521
- `get_message_id()` — Returns Message ID created from doctype and name L528
- `get_signature(email_account)` L533
- `get_footer(email_account, footer=None)` — append a footer (signature) L540
- `replace_filename_with_cid(message, provided_images=None)` — Replaces <img embed="assets/frappe/images/filename.jpg" ...> with L562
- `get_filecontent_from_path(path)` L617
- `get_header(header=None)` — Build header from template L651
- `get_display_name(name: str)` — Return the decoded name, or an empty string if it has an email address or a nested encoded L677
- `format_sender(names: tuple[str, ...], email_id: str)` — Return an unencoded address with the first valid name that fits `Email Queue.sender`. L683
- `sanitize_email_header(header: str)` — Removes all line boundaries in the headers. L693
- `get_brand_logo(email_account)` L706

### frappe.email.inbox
- `get_email_accounts(user=None)` L7
- `create_email_flag_queue(names: str, action: str)` [W] — create email flag queue to mark email either as read or unread L41
- `mark_as_closed_open(communication: str, status: str)` [W] — Set status to open or close L102
- `move_email(communication: str, email_account: str)` [W] — Move email to another email account. L108
- `mark_as_trash(communication: str)` [W] — Set email status to trash. L114
- `mark_as_spam(communication: str, sender: str)` [W] — Set email status to spam. L120
- `link_communication_to_document(doc, reference_doctype, reference_name, ignore_communication_links)` L130

### frappe.email.oauth
- **class Oauth**() L9
  - `connect(self)` L37

### frappe.email.queue
- `get_emails_sent_this_month(email_account=None)` — Get count of emails sent from a specific email account. L20
- `get_emails_sent_today(email_account=None)` — Get count of emails sent from a specific email account. L40
- `get_unsubscribe_message(unsubscribe_message: str, expose_recipients: str)` L69
- `get_unsubcribed_url(reference_doctype, reference_name, email, unsubscribe_method, unsubscribe_params)` L87
- `unsubscribe(doctype: str, name: str, email: str | None=None, token: str | None=None)` [W guest] L105
- `return_unsubscribed_page(email, doctype, name)` L132
- `flush()` — flush email queue, every time: called from scheduler. L140
- `get_queue()` L175
- `retry_sending_emails()` L194

### frappe.email.receive
- **class EmailSizeExceededError**(frappe.ValidationError) L54
- **class LoginLimitExceeded**(frappe.ValidationError) L58
- **class SentEmailInInboxError**(Exception) L62
- **class EmailServer**() L66
  - `connect(self)` — Connect to **Email Account**. L77
  - `connect_imap(self)` — Connect to IMAP L81
  - `connect_pop(self)` L118
  - `select_imap_folder(self, folder)` L163
  - `logout(self)` L167
  - `get_messages(self, folder='INBOX')` — Returns new email messages. L178
  - `get_new_mails(self, folder)` — Return list of new mails L202
  - `check_imap_uidvalidity(self, folder)` L219
  - `parse_imap_response(self, cmd, response)` L262
  - `retrieve_message(self, uid, msg_num, folder)` L271
  - `get_email_seen_status(self, uid, flag_string)` — parse the email FLAGS response L315
  - `has_login_limit_exceeded(self, e)` L330
  - `is_temporary_system_problem(self, e)` L342
  - `make_error_msg(self, uid, msg_num)` L352
  - `update_flag(self, folder, uid_list=None)` — set all uids mails the flag as seen L375
- **class Email**() L395
  - `in_reply_to(self)` L433
  - `parse(self)` — Walk and process multi-part email. L437
  - `set_subject(self)` — Parse and decode `Subject` header. L442
  - `set_from(self)` L466
  - `decode_email(email)` L493
  - `set_content_and_type(self)` L520
  - `process_part(self, part)` — Parse email `part` and set it to `text_content`, `html_content` or `attachments`. L530
  - `show_attached_email_headers_in_content(self, part)` L550
  - `get_charset(self, part)` — Detect charset. L570
  - `get_payload(self, part)` L578
  - `get_attachment(self, part)` L590
  - `save_attachments_in_doc(self, doc)` — Save email attachments in given document. L621
  - `get_thread_id(self)` — Extract thread ID from `[]` L660
  - `is_reply(self)` L665
- **class InboundMail**(Email) L669
  - `get_content(self)` L686
  - `process(self)` — Create communication record from email. L690
  - `replace_inline_images(self, attachments)` L747
  - `is_notification(self)` L755
  - `is_auto_submitted(self)` — Return True for automatic mails, such as out-of-office replies and bounces (RFC 3834). L759
  - `is_exist_in_system(self)` — Check if this email already exists in the system(as communication document). L770
  - `get_copy_communication_name(message_id: str)` — Return the Communication name in the Message-ID of a copy that this site sent of a receive L788
  - `is_sender_same_as_receiver(self)` L797
  - `is_reply_to_system_sent_mail(self)` — Is it a reply to already sent mail. L800
  - `parent_email_queue(self)` — Get parent record from `Email Queue`. L804
  - `parent_communication(self)` — Find a related communication so that we can prepare a mail thread. L821
  - `reference_document(self)` — Reference document is a document to which mail relate to. L856
  - `get_reference_name_from_subject(self)` — Ex: "Re: Your email (#OPP-2020-2334343)" L888
  - `match_record_by_subject_and_sender(self, doctype)` — Find a record in the given doctype that matches with email subject and sender. L894
  - `get_doc(doctype, docname, ignore_error=False)` L965
  - `get_relative_dt(days)` — Get relative to current datetime. Only relative days are supported. L974
  - `get_users_linked_to_account(email_account)` — Get list of users who linked to Email account. L979
  - `clean_subject(subject)` — Remove Prefixes like 'fw', FWD', 're' etc from subject. L985
  - `get_email_fields(doctype)` — Returns Email related fields of a doctype. L992
  - `get_document(self, doctype, name)` — Is same as frappe.get_doc but suppresses the DoesNotExist error. L1005
  - `as_dict(self)` L1012

### frappe.email.smtp
- **class InvalidEmailCredentials**(frappe.ValidationError) L13
- **class SMTPServer**() L17
  - `port(self)` L50
  - `server(self)` L55
  - `secure_session(self, conn)` — Secure the connection incase of TLS. L58
  - `session(self)` — Get SMTP session. L66
  - `is_session_active(self)` L120
  - `quit(self)` L127
  - `throw_invalid_credentials_exception(cls, email_account=None)` L133

### frappe.email.utils
- `get_port(doc)` L10
