# DocTypes: Integrations
(`*` = mandatory, `→` = Link/Table target)

## Connected App
title_field=provider_name
provider_name:Data*, openid_configuration:Data, client_id:Data, redirect_uri:Data, client_secret:Password, scopes:Table→OAuth Scope, authorization_uri:Small Text, token_uri:Data, revocation_uri:Data, userinfo_uri:Data, introspection_uri:Data, query_parameters:Table→Query Parameters

## Dropbox Settings [issingle]
enabled:Check, send_notifications_to:Data*, send_email_for_successful_backup:Check, backup_frequency:Select(|Daily|Weekly)*, limit_no_of_backups:Check, no_of_backups:Int, file_backup:Check, app_access_key:Data, app_secret_key:Password, allow_dropbox_access:Button, dropbox_refresh_token:Password, dropbox_access_token:Password

## Google Calendar
autoname=field:calendar_name
enable:Check, user:Link→User*, calendar_name:Data*, refresh_token:Password, authorization_code:Password, next_sync_token:Password, google_calendar_id:Data, authorize_google_calendar_access:Button, pull_from_google_calendar:Check, sync_as_public:Check, push_to_google_calendar:Check

## Google Contacts
autoname=format:GC-{email_id}
enable:Check, authorization_code:Password, refresh_token:Password, last_sync_on:Datetime, email_id:Data*, authorize_google_contacts_access:Button, next_sync_token:Password, pull_from_google_contacts:Check, push_to_google_contacts:Check

## Google Drive [issingle]
enable:Check, backup_folder_name:Data*, authorize_google_drive_access:Button, backup_folder_id:Data, frequency:Select(|Daily|Weekly)*, refresh_token:Data, authorization_code:Data, last_backup_on:Datetime, send_email_for_successful_backup:Check, file_backup:Check, email:Data*

## Google Settings [issingle]
enable:Check, client_id:Data, client_secret:Password, api_key:Data, app_id:Data, google_drive_picker_enabled:Check

## Integration Request
title_field=integration_request_service
integration_request_service:Data, status:Select(|Queued|Authorized|Completed|Cancelled|Failed), data:Code, output:Code, error:Code, reference_doctype:Link→DocType, reference_docname:Dynamic Link→reference_doctype, is_remote_request:Check, request_description:Data, request_id:Data, url:Small Text, request_headers:Code

## LDAP Group Mapping [istable]
ldap_group:Data*, erpnext_role:Link→Role*

## LDAP Settings [issingle]
enabled:Check, ldap_server_url:Data*, base_dn:Data*, password:Password*, default_role:Link→Role, ldap_search_string:Data*, ldap_email_field:Data*, ldap_username_field:Data*, ldap_first_name_field:Data*, ldap_middle_name_field:Data, ldap_last_name_field:Data, ldap_phone_field:Data, ldap_mobile_field:Data, ssl_tls_mode:Select(Off|StartTLS), require_trusted_certificate:Select(No|Yes)*, local_private_key_file:Data, local_server_certificate_file:Data, local_ca_certs_file:Data, ldap_group_field:Data, ldap_groups:Table→LDAP Group Mapping, ldap_group_member_attribute:Data, ldap_directory_server:Select(|Active Directory|OpenLDAP|Custom)*, ldap_group_objectclass:Data, ldap_custom_group_search:Data, ldap_search_path_user:Data*, ldap_search_path_group:Data*, default_user_type:Link→User Type*, do_not_create_new_user:Check

## OAuth Authorization Code
autoname=field:authorization_code
client:Link→OAuth Client, user:Link→User, scopes:Text, authorization_code:Data, expiration_time:Datetime, redirect_uri_bound_to_authorization_code:Data, validity:Select(Valid|Invalid), nonce:Data, code_challenge:Data, code_challenge_method:Select(|s256|plain)

## OAuth Bearer Token
autoname=field:access_token
client:Link→OAuth Client, user:Link→User, scopes:Text, access_token:Data, refresh_token:Data, expiration_time:Datetime, expires_in:Int, status:Select(Active|Revoked)

## OAuth Client
title_field=app_name
client_id:Data, app_name:Data*, user:Link→User, client_secret:Data, skip_authorization:Check, scopes:Text*, redirect_uris:Text, default_redirect_uri:Data*, grant_type:Select(Authorization Code|Implicit), response_type:Select(Code|Token), allowed_roles:Table MultiSelect→OAuth Client Role

## OAuth Client Role [istable]
role:Link→Role

## OAuth Provider Settings [issingle]
skip_authorization:Select(Force|Auto)

## OAuth Scope [istable]
scope:Data

## Push Notification Settings [issingle]
enable_push_notification_relay:Check, api_key:Data, api_secret:Password

## Query Parameters [istable]
key:Data*, value:Data*

## S3 Backup Settings [issingle]
enabled:Check, notify_email:Data*, send_email_for_successful_backup:Check, frequency:Select(Daily|Weekly|Monthly|None)*, access_key_id:Data*, secret_access_key:Password*, endpoint_url:Data, bucket:Data*, backup_files:Check, backup_path:Data

## Slack Webhook URL
autoname=field:webhook_name
webhook_name:Data*, webhook_url:Data*, show_document_link:Check

## Social Login Key
title_field=provider_name
enable_social_login:Check, social_login_provider:Select(Custom|Facebook|Frappe|GitHub|Google|Office 365|Salesforce|fairlogin|Keycloak), client_id:Data, provider_name:Data*, client_secret:Password, icon:Data, base_url:Data, authorize_url:Data, access_token_url:Data, redirect_url:Data, api_endpoint:Data, custom_base_url:Check, api_endpoint_args:Code, auth_url_data:Code, user_id_property:Data, sign_ups:Select(|Allow|Deny)

## Token Cache
autoname=format:{connected_app}-{user}
user:Link→User, connected_app:Link→Connected App, access_token:Password, refresh_token:Password, expires_in:Int, state:Data, scopes:Table→OAuth Scope, success_uri:Data, token_type:Data, provider_name:Data

## Webhook
autoname=prompt
webhook_doctype:Link→DocType*, webhook_docevent:Select(after_insert|on_update|on_submit|on_cancel|on_trash|on_update_after_submit|on_ch), condition:Small Text, request_url:Small Text*, webhook_headers:Table→Webhook Header, webhook_data:Table→Webhook Data, request_structure:Select(|Form URL-Encoded|JSON), webhook_json:Code, enable_security:Check, webhook_secret:Password, enabled:Check, request_method:Select(POST|PUT|DELETE)*, preview_document:Dynamic Link→webhook_doctype, preview_request_body:Code, meets_condition:Data, is_dynamic_url:Check, timeout:Int, background_jobs_queue:Autocomplete

## Webhook Data [istable]
fieldname:Select*, key:Data*

## Webhook Header [istable]
key:Small Text, value:Small Text

## Webhook Request Log
autoname=hash
url:Text, headers:Code, response:Code, data:Code, user:Link→User, reference_document:Data, error:Text, webhook:Link→Webhook
