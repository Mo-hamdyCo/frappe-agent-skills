# API: quality_management

### erpnext.quality_management.doctype.non_conformance.non_conformance
- **class NonConformance**(Document) L9

### erpnext.quality_management.doctype.quality_action.quality_action
- **class QualityAction**(Document) L8
  - `validate(self)` L31

### erpnext.quality_management.doctype.quality_action_resolution.quality_action_resolution
- **class QualityActionResolution**(Document) L9

### erpnext.quality_management.doctype.quality_feedback.quality_feedback
- **class QualityFeedback**(Document) L10
  - `set_parameters(self)` [W] L30
  - `validate(self)` L38
  - `validate_parameters(self)` L48
  - `get_parameters_to_validate(self)` L62

### erpnext.quality_management.doctype.quality_feedback_parameter.quality_feedback_parameter
- **class QualityFeedbackParameter**(Document) L9

### erpnext.quality_management.doctype.quality_feedback_template.quality_feedback_template
- **class QualityFeedbackTemplate**(Document) L9
  - `validate(self)` L26

### erpnext.quality_management.doctype.quality_feedback_template_parameter.quality_feedback_template_parameter
- **class QualityFeedbackTemplateParameter**(Document) L9

### erpnext.quality_management.doctype.quality_goal.quality_goal
- **class QualityGoal**(Document) L8
  - `validate(self)` L60

### erpnext.quality_management.doctype.quality_goal_objective.quality_goal_objective
- **class QualityGoalObjective**(Document) L9

### erpnext.quality_management.doctype.quality_meeting.quality_meeting
- **class QualityMeeting**(Document) L8

### erpnext.quality_management.doctype.quality_meeting_agenda.quality_meeting_agenda
- **class QualityMeetingAgenda**(Document) L9

### erpnext.quality_management.doctype.quality_meeting_minutes.quality_meeting_minutes
- **class QualityMeetingMinutes**(Document) L9

### erpnext.quality_management.doctype.quality_procedure.quality_procedure
- **class QualityProcedure**(NestedSet) L10
  - `before_save(self)` L36
  - `on_update(self)` L39
  - `on_trash(self)` L46
  - `check_for_incorrect_child(self)` L55
  - `set_parent(self)` — Set `Parent Procedure` in `Child Procedures` L71
  - `remove_parent_from_old_child(self)` — Remove `Parent Procedure` from `Old Child Procedures` L81
  - `set_parent_of_child(self, procedure, parent)` L101
  - `add_child_to_parent(self)` — Add `Child Procedure` to `Parent Procedure` L107
  - `remove_child_from_old_parent(self)` — Remove `Child Procedure` from `Old Parent Procedure` L116
- `get_children(doctype, parent=None, parent_quality_procedure=None, is_root=False)` [W] L130
- `add_node()` [W] L156

### erpnext.quality_management.doctype.quality_procedure_process.quality_procedure_process
- **class QualityProcedureProcess**(Document) L9

### erpnext.quality_management.doctype.quality_review.quality_review
- **class QualityReview**(Document) L11
  - `validate(self)` L32
  - `set_objectives(self)` L40
  - `validate_objectives(self)` L44
  - `get_reviews_to_validate(self)` L58
  - `set_status(self)` L65
- `review()` L75
- `is_review_date(goal_date, today)` L94
- `create_review(goal)` L98
- `get_quarter(month)` L108

### erpnext.quality_management.doctype.quality_review_objective.quality_review_objective
- **class QualityReviewObjective**(Document) L9

### erpnext.quality_management.report.review.review
- `execute(filters=None)` L5
- `get_columns()` L9
- `get_data()` L31
