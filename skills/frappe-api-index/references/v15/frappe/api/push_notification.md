# API: push_notification

### frappe.push_notification
- **class PushNotification**() L12
  - `add_token(self, user_id: str, token: str)` — Add a token for a user. L19
  - `remove_token(self, user_id: str, token: str)` — Remove a token for a user. L32
  - `add_topic(self, topic_name: str)` — Add a notification topic. L45
  - `remove_topic(self, topic_name: str)` — Remove a notification topic. L55
  - `subscribe_topic(self, user_id: str, topic_name: str)` — Subscribe a user to a topic. L65
  - `unsubscribe_topic(self, user_id: str, topic_name: str)` — Unsubscribe a user from a topic. L78
  - `send_notification_to_user(self, user_id: str, title: str, body: str, link: str | None=None, icon: str | None=None, data: dict | None=None, truncate_body: bool=True, strip_html: bool=True)` — Send notification to a user. L91
  - `send_notification_to_topic(self, topic_name: str, title: str, body: str, link: str | None=None, icon: str | None=None, data: dict | None=None, truncate_body: bool=True, strip_html: bool=True)` — Send notification to a notification topic. L136
  - `is_enabled(self)` — Check whether the push notification relay is enabled or not. L181
- `auth_webhook(secret: str)` [W guest] L271
- `subscribe(fcm_token: str, project_name: str)` [W] L284
- `unsubscribe(fcm_token: str, project_name: str)` [W] L290
