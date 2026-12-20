# API: social

### frappe.social.doctype.energy_point_log.energy_point_log
- **class EnergyPointLog**(Document) L21
  - `validate(self)` L42
  - `map_milestone_reference(self)` L47
  - `after_insert(self)` L54
  - `on_trash(self)` L78
  - `revert(self, reason, ignore_permissions=False)` [W] L85
- `get_notification_message(doc)` L112
- `get_alert_dict(doc)` L147
- `create_energy_points_log(ref_doctype, ref_name, doc, apply_only_once=False)` L190
- `check_if_log_exists(ref_doctype, ref_name, rule, user=None)` — 'Checks if Energy Point Log already exists L207
- `create_review_points_log(user, points, reason=None, doctype=None, docname=None)` L219
- `add_review_points(user, points)` [W] L234
- `get_energy_points(user)` [W] L240
- `get_user_energy_and_review_points(user=None, from_date=None, as_dict=True)` [W] L246
- `review(doc, points, to_user, reason, review_type='Appreciation')` [W] L289
- `get_reviews(doctype, docname)` [W] L321
- `send_weekly_summary()` L333
- `send_monthly_summary()` L337
- `send_summary(timespan)` L341
- `get_footer_message(timespan)` L387

### frappe.social.doctype.energy_point_rule.energy_point_rule
- **class EnergyPointRule**(Document) L16
  - `on_update(self)` L39
  - `on_trash(self)` L42
  - `apply(self, doc)` L45
  - `rule_condition_satisfied(self, doc)` L83
  - `eval_condition(self, doc)` L108
- `process_energy_points(doc, state)` L112
- `revert_points_for_cancelled_doc(doc)` L138
- `get_energy_point_doctypes()` L148
- `is_eligible_user(user)` — Checks if user is eligible to get energy points L155

### frappe.social.doctype.energy_point_settings.energy_point_settings
- **class EnergyPointSettings**(Document) L10
  - `on_update(self)` L26
- `is_energy_point_enabled()` L31
- `allocate_review_points()` L35
- `can_allocate_today(last_date, periodicity)` L57
- `get_users_with_role(role)` L68

### frappe.social.doctype.review_level.review_level
- **class ReviewLevel**(Document) L8
