# API: integrations

### frappe.integrations.doctype.connected_app.connected_app
- **class ConnectedApp**(Document) L23
  - `get_openid_configuration(self)` [W] L52
  - `validate(self)` L58
  - `get_oauth2_session(self, user=None, init=False)` — Return an auto-refreshing OAuth2 session which is an extension of a requests.Session() L65
  - `initiate_web_application_flow(self, user: str | None=None, success_uri: str | None=None)` [W] — Return an authorization URL for the user. Save state in Token Cache. L92
  - `get_user_token(self, user=None, success_uri=None)` — Return an existing user token or initiate a Web Application Flow. L116
  - `get_token_cache(self, user)` L129
  - `get_scopes(self)` L138
  - `get_query_params(self)` L141
  - `get_active_token(self, user=None)` L144
  - `get_backend_app_token(self, include_client_id=None)` — Get an Access Token for the Cloud-Registered Service Principal L163
- `callback(code: str | None=None, state: str | None=None)` [W guest] — Handle client's code. L192
- `has_token(connected_app: str, connected_user: str | None=None)` [W] L231

### frappe.integrations.doctype.dropbox_settings.dropbox_settings
- **class DropboxSettings**(Document) L26
  - `onload(self)` L48
  - `validate(self)` L52
- `take_backup()` [W] — Enqueue longjob for taking backup to dropbox L58
- `take_backups_daily()` L70
- `take_backups_weekly()` L74
- `take_backups_if(freq)` L78
- `take_backup_to_dropbox(retry_count=0, upload_db_backup=True)` L83
- `backup_to_dropbox(upload_db_backup=True)` L117
- `upload_from_folder(path, is_private, dropbox_folder, dropbox_client, did_not_upload, error_log)` L150
- `upload_file_to_dropbox(filename, folder, dropbox_client)` — upload files with chunk of 15 mb to reduce session append calls L196
- `create_folder_if_not_exists(folder, dropbox_client)` L237
- `update_file_dropbox_status(file_name)` L248
- `is_fresh_upload()` L252
- `get_uploaded_files_meta(dropbox_folder, dropbox_client)` L257
- `get_dropbox_client(dropbox_settings)` L267
- `get_dropbox_settings(redirect_uri=False)` L284
- `delete_older_backups(dropbox_client, folder_path, to_keep)` L312
- `get_dropbox_authorize_url()` [W] L325
- `dropbox_auth_finish()` [W] L342
- `set_dropbox_token(access_token, refresh_token=None)` L371

### frappe.integrations.doctype.google_calendar.google_calendar
- **class RecurrenceParameters**(TypedDict) L40
- **class GoogleCalendar**(Document) L86
  - `validate(self)` L107
  - `get_access_token(self)` L117
- `authorize_access(g_calendar: str, reauthorize: bool=False)` [W] — If no Authorization code get it from Google and then request for Refresh Token. L146
- `get_authentication_url(client_id=None, redirect_uri=None, state=None)` L190
- `google_callback(code: str | None=None, state: str | None=None)` [W] — Authorization code is sent to callback as per the API configuration L202
- `sync(g_calendar: str | None=None)` [W] L224
- `get_google_calendar_object(g_calendar)` — Return an object of Google Calendar along with Google Calendar doc. L237
- `check_google_calendar(account: GoogleCalendar, google_calendar)` — Checks if Google Calendar is present with the specified name. L259
- `sync_events_from_google_calendar(g_calendar, method=None)` — Syncs Events from Google Calendar in Framework Calendar. L291
- `insert_event_to_calendar(account, event, recurrence=None)` — Inserts event in Frappe Calendar during Sync L397
- `update_participants_in_event(calendar_event: 'Event', google_event: dict)` L421
- `update_event_in_calendar(account, event, recurrence=None)` — Updates Event in Frappe Calendar if any existing Google Calendar Event is updated L444
- `insert_event_in_google_calendar(doc, method=None)` — Insert Events in Google Calendar if sync_with_google_calendar is checked. L459
- `update_event_in_google_calendar(doc, method=None)` — Updates Events in Google Calendar if any existing event is modified in Frappe Calendar L521
- `delete_event_from_google_calendar(doc, method=None)` — Delete Events from Google Calendar if Frappe Event is deleted. L605
- `parse_google_calendar_date(dt)` L635
- `google_calendar_to_repeat_on(*, start, end, recurrence=None)` — recurrence is in the form ['RRULE:FREQ=WEEKLY;BYDAY=MO,TU,TH'] L641
- `format_date_according_to_google_calendar(all_day, starts_on, ends_on=None)` L709
- `parse_google_calendar_recurrence_rule(repeat_day_week_number, repeat_day_name)` — Returns (repeat_on) exact date for combination eg 4TH viz. 4th thursday of a month L735
- `repeat_on_to_google_calendar_recurrence_rule(doc)` — Returns event (repeat_on) in Google Calendar format ie RRULE:FREQ=WEEKLY;BYDAY=MO,TU,TH L764
- `get_week_number(dt: date)` — Return the week number of the month for the specified date. L782
- `get_recurrence_parameters(recurrence: str)` L795
- `get_conference_data(doc)` L814
- `get_attendees(doc)` — Returns a list of dicts with attendee emails, if available in event_participants table L821

### frappe.integrations.doctype.google_contacts.google_contacts
- **class GoogleContacts**(Document) L15
  - `validate(self)` L34
  - `get_access_token(self)` L38
- `authorize_access(g_contact: str, reauthorize: int | bool=False, code: str | None=None)` [W] — If no Authorization code get it from Google and then request for Refresh Token. L52
- `get_google_contacts_object(g_contact)` — Returns an object of Google Calendar along with Google Calendar doc. L77
- `sync(g_contact: str | None=None)` [W] L93
- `sync_contacts_from_google_contacts(g_contact)` — Syncs Contacts from Google Contacts. L105
- `insert_contacts_to_google_contacts(doc, method=None)` — Syncs Contacts from Google Contacts. L201
- `update_contacts_to_google_contacts(doc, method=None)` — Syncs Contacts from Google Contacts. L240
- `get_indexed_value(d, index, key)` L302

### frappe.integrations.doctype.google_drive.google_drive
- **class GoogleDrive**(Document) L25
  - `validate(self)` L46
  - `get_access_token(self)` L51
- `authorize_access(reauthorize: bool=False, code: str | None=None)` [W] — If no Authorization code get it from Google and then request for Refresh Token. L65
- `get_google_drive_object()` — Returns an object of Google Drive. L91
- `check_for_folder_in_google_drive()` — Checks if folder exists in Google Drive else create it. L106
- `take_backup()` [W] — Enqueue longjob for taking backup to Google Drive L150
- `upload_system_backup_to_google_drive()` — Upload system backup to Google Drive L162
- `set_last_backup_on()` L214
- `daily_backup()` L218
- `weekly_backup()` L224
- `get_absolute_path(filename)` L230
- `set_progress(progress, message)` L235

### frappe.integrations.doctype.google_settings.google_settings
- **class GoogleSettings**(Document) L8
- `get_file_picker_settings()` [W] — Return all the data FileUploader needs to start the Google Drive Picker. L29

### frappe.integrations.doctype.integration_request.integration_request
- **class IntegrationRequest**(Document) L11
  - `autoname(self)` L34
  - `clear_old_logs(days=30)` L38
  - `update_status(self, params, status)` L45
  - `handle_success(self, response)` — update the output field with the response along with the relevant status L54
  - `handle_failure(self, response)` — update the error field with the response along with the relevant status L61

### frappe.integrations.doctype.ldap_group_mapping.ldap_group_mapping
- **class LDAPGroupMapping**(Document) L8

### frappe.integrations.doctype.ldap_settings.ldap_settings
- **class LDAPSettings**(Document) L28
  - `validate(self)` L68
  - `connect_to_ldap(self, base_dn, password, read_only=True)` L135
  - `get_ldap_client_settings()` L170
  - `update_user_fields(cls, user: 'User', user_data: dict)` L180
  - `sync_roles(self, user: 'User', additional_groups: list | None=None)` L187
  - `create_or_update_user(self, user_data: dict, groups: list | None=None)` L207
  - `get_ldap_attributes(self)` L242
  - `fetch_ldap_groups(self, user: Entry, conn: ldap3.Connection)` L262
  - `authenticate(self, username: str, password: str)` L308
  - `reset_password(self, user: str, password: str, logout_sessions: int=0)` L340
  - `convert_ldap_entry_to_dict(self, user_entry: Entry)` L368
- `login()` [W guest] L407
- `reset_password(user: str, password: str, logout: int)` [W] L428

### frappe.integrations.doctype.oauth_authorization_code.oauth_authorization_code
- **class OAuthAuthorizationCode**(Document) L8

### frappe.integrations.doctype.oauth_bearer_token.oauth_bearer_token
- **class OAuthBearerToken**(Document) L8
  - `validate(self)` L27

### frappe.integrations.doctype.oauth_client.oauth_client
- **class OAuthClient**(Document) L10
  - `validate(self)` L33
  - `validate_grant_and_response(self)` L40
  - `add_default_role(self)` L50
  - `user_has_allowed_role(self)` — Returns true if session user is allowed to use this client. L54

### frappe.integrations.doctype.oauth_client_role.oauth_client_role
- **class OAuthClientRole**(Document) L8

### frappe.integrations.doctype.oauth_provider_settings.oauth_provider_settings
- **class OAuthProviderSettings**(Document) L9
- `get_oauth_settings()` — Returns oauth settings L23

### frappe.integrations.doctype.oauth_scope.oauth_scope
- **class OAuthScope**(Document) L8

### frappe.integrations.doctype.push_notification_settings.push_notification_settings
- **class PushNotificationSettings**(Document) L9
  - `validate(self)` L23
  - `validate_relay_server_setup(self)` L26

### frappe.integrations.doctype.query_parameters.query_parameters
- **class QueryParameters**(Document) L8

### frappe.integrations.doctype.s3_backup_settings.s3_backup_settings
- **class S3BackupSettings**(Document) L23
  - `validate(self)` L45
- `take_backup()` [W] — Enqueue longjob for taking backup to s3 L80
- `take_backups_daily()` L92
- `take_backups_weekly()` L96
- `take_backups_monthly()` L100
- `take_backups_if(freq)` L104
- `take_backups_s3(retry_count=0)` L110
- `notify()` L130
- `backup_to_s3()` L135
- `upload_file_to_s3(filename, folder, conn, bucket)` L195

### frappe.integrations.doctype.slack_webhook_url.slack_webhook_url
- **class SlackWebhookURL**(Document) L22
- `send_slack_message(webhook_url, message, reference_doctype, reference_name)` L38

### frappe.integrations.doctype.social_login_key.social_login_key
- **class BaseUrlNotSetError**(frappe.ValidationError) L11
- **class AuthorizeUrlNotSetError**(frappe.ValidationError) L15
- **class AccessTokenUrlNotSetError**(frappe.ValidationError) L19
- **class RedirectUrlNotSetError**(frappe.ValidationError) L23
- **class ClientIDNotSetError**(frappe.ValidationError) L27
- **class ClientSecretNotSetError**(frappe.ValidationError) L31
- **class SocialLoginKey**(Document) L35
  - `autoname(self)` L72
  - `validate(self)` L75
  - `set_icon(self)` L103
  - `get_social_login_provider(self, provider: str, initialize: int | bool=False)` [W] L119
- `provider_allows_signup(provider: str)` L251

### frappe.integrations.doctype.social_login_keys.social_login_keys
- **class SocialLoginKeys**(Document) L5

### frappe.integrations.doctype.token_cache.token_cache
- **class TokenCache**(Document) L14
  - `get_auth_header(self)` L36
  - `update_data(self, data)` — Store data returned by authorization flow. L41
  - `get_expires_in(self)` L75
  - `is_expired(self)` L83
  - `get_json(self)` L86

### frappe.integrations.doctype.webhook
- `get_all_webhooks()` L7
- `run_webhooks(doc, method)` — Run webhooks for this method L23
- `flush_webhook_execution_queue()` — Enqueue all pending webhook executions. L70

### frappe.integrations.doctype.webhook.webhook
- **class Webhook**(Document) L23
  - `validate(self)` L62
  - `on_update(self)` L71
  - `validate_docevent(self)` L74
  - `validate_condition(self)` L84
  - `validate_request_url(self)` L92
  - `validate_request_body(self)` L100
  - `validate_repeating_fields(self)` — Error when Same Field is entered multiple times in webhook_data L108
  - `validate_secret(self)` L114
  - `generate_preview(self)` [W] L122
  - `meets_condition(self)` L128
  - `preview_request_body(self)` L143
- `get_condition_context(doc)` L154
- `get_context(doc)` L158
- `enqueue_webhook(doc, webhook)` L162
- `log_request(webhook: str, docname: str, url: str, headers: dict, data: dict, res: requests.Response | None=None)` L203
- `get_webhook_headers(doc, webhook, data=None)` L228
- `get_webhook_data(doc, webhook)` L251
- `get_all_queues()` [W] — Fetches all workers and returns a list of available queue names. L265

### frappe.integrations.doctype.webhook_data.webhook_data
- **class WebhookData**(Document) L8

### frappe.integrations.doctype.webhook_header.webhook_header
- **class WebhookHeader**(Document) L8

### frappe.integrations.doctype.webhook_request_log.webhook_request_log
- **class WebhookRequestLog**(Document) L8
  - `clear_old_logs(days=30)` L28

### frappe.integrations.frappe_providers
- `migrate_to()` L7

### frappe.integrations.frappe_providers.frappecloud
- `get_remote_script(remote_site)` L8
- `frappecloud_migrator()` L24

### frappe.integrations.frappe_providers.frappecloud_billing
- `get_base_url()` L9
- `get_site_login_url()` L16
- `get_site_name()` L20
- `get_headers()` L27
- `current_site_info()` [W] L44
- `api(method: str, data: str | dict[str, Any] | None=None)` [W] L79
- `is_fc_site()` [W] L95
- `send_verification_code()` [W] L102
- `verify_verification_code(verification_code: str, route: str)` [W] L116

### frappe.integrations.google_oauth
- **class GoogleAuthenticationError**(Exception) L28
- `create_google_oauth_state(state: dict)` — Store this authorization attempt's state server-side and return a single-use token for it. L35
- `consume_google_oauth_state(token: str)` — Look up and invalidate the state stored for this authorization attempt. L45
- **class GoogleOAuth**() L58
  - `validate_google_settings(self)` L73
  - `authorize(self, oauth_code: str)` — Returns a dict with access and refresh token. L82
  - `refresh_access_token(self, refresh_token: str)` — Refreshes google access token using refresh token L105
  - `get_authentication_url(self, state: dict[str, str])` — Returns google authentication url. L125
  - `get_google_service_object(self, access_token: str, refresh_token: str)` — Returns google service object L144
- `handle_response(response: dict[str, str | int], error_title: str, error_message: str, raise_err: bool=False)` L166
- `is_valid_access_token(access_token: str)` L183
- `callback(state: str, code: str | None=None, error: str | None=None)` [W] — Common callback for google integrations. L193

### frappe.integrations.oauth2
- `get_oauth_server()` L20
- `sanitize_kwargs(param_kwargs)` — Remove 'data' and 'cmd' keys, if present. L28
- `encode_params(params)` — Encode a dict of params into a query string. L37
- `approve(*args, **kwargs)` [W] L49
- `authorize(**kwargs)` [W guest] L76
- `get_token(*args, **kwargs)` [W guest] L150
- `revoke_token(*args, **kwargs)` [W guest] L171
- `openid_profile(*args, **kwargs)` [W guest] L190
- `openid_configuration()` [W guest] L207
- `introspect_token(token: str, token_type_hint: str | None=None)` [W guest] L232

### frappe.integrations.oauth2_logins
- `login_via_google(code: str, state: str)` [W guest] L12
- `login_via_github(code: str, state: str)` [W guest] L17
- `login_via_facebook(code: str, state: str)` [W guest] L22
- `login_via_frappe(code: str, state: str)` [W guest] L27
- `login_via_office365(code: str, state: str)` [W guest] L32
- `login_via_salesforce(code: str, state: str)` [W guest] L37
- `login_via_fairlogin(code: str, state: str)` [W guest] L42
- `login_via_keycloak(code: str, state: str)` [W guest] L47
- `custom(code: str, state: str)` [W guest] — Callback for processing code and state for user added providers L52
- `decoder_compat(b)` L66

### frappe.integrations.offsite_backup_utils
- `send_email(success, service_name, doctype, email_field, error_status=None)` L11
- `get_recipients(doctype, email_field)` L41
- `get_latest_backup_file(with_files=False)` L45
- `get_file_size(file_path, unit='MB')` L65
- `get_chunk_site(file_size)` — this function will return chunk size in megabytes based on file size L77
- `validate_file_size()` L95
- `generate_files_backup()` L104

### frappe.integrations.utils
- `make_request(method, url, auth=None, headers=None, data=None, json=None, params=None)` L12
- `make_get_request(url, **kwargs)` L38
- `make_post_request(url, **kwargs)` L42
- `make_put_request(url, **kwargs)` L46
- `make_patch_request(url, **kwargs)` L50
- `make_delete_request(url, **kwargs)` L54
- `create_request_log(data, integration_type=None, service_name=None, name=None, error=None, request_headers=None, output=None, **kwargs)` — DEPRECATED: The parameter integration_type will be removed in the next major release. L58
- `get_json(obj)` L109
- `json_handler(obj)` L113
