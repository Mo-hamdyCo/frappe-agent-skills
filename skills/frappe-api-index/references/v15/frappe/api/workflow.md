# API: workflow

### frappe.workflow.doctype.workflow.workflow
- **class Workflow**(Document) L10
  - `validate(self)` L34
  - `on_update(self)` L38
  - `on_trash(self)` L42
  - `create_custom_field_for_workflow_state(self)` L45
  - `update_default_workflow_status(self)` L70
  - `validate_docstatus(self)` L87
  - `set_active(self)` L114
- `get_workflow_state_count(doctype: str, workflow_state_field: str, states: str | list[str])` [W] L125

### frappe.workflow.doctype.workflow_action.workflow_action
- **class WorkflowAction**(Document) L27
- `on_doctype_update()` L51
- `get_permission_query_conditions(user)` L58
- `has_permission(doc, user)` L84
- `process_workflow_actions(doc, state)` L92
- `apply_action(action: str, doctype: str, docname: str | int, current_state: str, user: str | None=None, last_modified: str | datetime | None=None)` [W guest] L131
- `confirm_action(doctype: str, docname: str | int, user: str, action: str)` [W] L158
- `return_success_page(doc)` L168
- `return_action_confirmation_page(doc, action, action_link, alert_doc_change=False)` L178
- `return_link_expired_page(doc, doc_workflow_state)` L200
- `update_completed_workflow_actions(doc, user=None, workflow=None, workflow_state=None)` L212
- `get_allowed_roles(user, workflow, workflow_state)` L227
- `get_workflow_action_by_role(doc, allowed_roles)` L241
- `update_completed_workflow_actions_using_role(user=None, workflow_action=None)` L260
- `clear_old_workflow_actions_using_user(doc, user=None)` L278
- `update_completed_workflow_actions_using_user(doc, user=None)` L293
- `get_next_possible_transitions(workflow_name, state, doc=None)` L313
- `get_users_next_action_data(transitions, doc)` L334
- `create_workflow_actions_for_roles(roles, doc)` L370
- `send_workflow_action_email(doc, transitions)` L389
- `deduplicate_actions(action_list)` L409
- `get_workflow_action_url(action, doc, user)` L418
- `get_confirm_workflow_action_url(doc, action, user)` L433
- `is_workflow_action_already_created(doc)` L448
- `clear_workflow_actions(doctype, name)` L462
- `get_doc_workflow_state(doc)` L474
- `get_common_email_args(doc)` L480
- `get_email_template_from_workflow(doc)` — Return next_action_email_template for workflow state (if available) based on doc current w L517
- `get_state_optional_field_value(workflow_name, state)` L535

### frappe.workflow.doctype.workflow_action_master.workflow_action_master
- **class WorkflowActionMaster**(Document) L7

### frappe.workflow.doctype.workflow_action_permitted_role.workflow_action_permitted_role
- **class WorkflowActionPermittedRole**(Document) L8

### frappe.workflow.doctype.workflow_document_state.workflow_document_state
- **class WorkflowDocumentState**(Document) L8

### frappe.workflow.doctype.workflow_state.workflow_state
- **class WorkflowState**(Document) L8

### frappe.workflow.doctype.workflow_transition.workflow_transition
- **class WorkflowTransition**(Document) L8
