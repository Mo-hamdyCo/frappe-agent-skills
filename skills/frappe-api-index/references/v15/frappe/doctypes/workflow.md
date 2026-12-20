# DocTypes: Workflow
(`*` = mandatory, `→` = Link/Table target)

## Workflow
autoname=field:workflow_name
workflow_name:Data*, document_type:Link→DocType*, is_active:Check, override_status:Check, send_email_alert:Check, states:Table→Workflow Document State, transitions:Table→Workflow Transition, workflow_state_field:Data*, workflow_data:JSON

## Workflow Action
title_field=reference_name
status:Select(Open|Completed), reference_name:Dynamic Link→reference_doctype, reference_doctype:Link→DocType, user:Link→User, workflow_state:Data, completed_by:Link→User, completed_by_role:Link→Role, permitted_roles:Table MultiSelect→Workflow Action Permitted Role

## Workflow Action Master
autoname=field:workflow_action_name
workflow_action_name:Data*

## Workflow Action Permitted Role [istable]
autoname=hash
role:Link→Role

## Workflow Document State [istable]
state:Link→Workflow State*, doc_status:Select(0|1|2), update_field:Select, update_value:Data, allow_edit:Link→Role*, message:Text, next_action_email_template:Link→Email Template, is_optional_state:Check, workflow_builder_id:Data, avoid_status_override:Check, send_email:Check

## Workflow State
autoname=field:workflow_state_name
workflow_state_name:Data*, icon:Select(|glass|music|search|envelope|heart|star|star-empty|user|film|th-large|th|th-list), style:Select(|Primary|Info|Success|Warning|Danger|Inverse)

## Workflow Transition [istable]
state:Link→Workflow State*, action:Link→Workflow Action Master*, next_state:Link→Workflow State*, allowed:Link→Role*, allow_self_approval:Check, condition:Code, workflow_builder_id:Data, send_email_to_creator:Check
