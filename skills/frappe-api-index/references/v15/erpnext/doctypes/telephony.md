# DocTypes: Telephony
(`*` = mandatory, `→` = Link/Table target)

## Call Log
autoname=field:id title_field=from
id:Data, from:Data, to:Data, status:Select(Ringing|In Progress|Completed|Failed|Busy|No Answer|Queued|Canceled), duration:Duration, recording_url:Data, medium:Data, type:Select(Incoming|Outgoing), links:Table→Dynamic Link, summary:Small Text, start_time:Datetime, end_time:Datetime, customer:Link→Customer, employee_user_id:Link→User, type_of_call:Link→Telephony Call Type, call_received_by:Link→Employee

## Incoming Call Handling Schedule [istable]
day_of_week:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)*, from_time:Time*, to_time:Time*, agent_group:Link→Employee Group*

## Incoming Call Settings
autoname=Prompt
call_routing:Select(Sequential|Simultaneous), greeting_message:Data, agent_busy_message:Data, agent_unavailable_message:Data, call_handling_schedule:Table→Incoming Call Handling Schedule*

## Telephony Call Type [is_submittable]
autoname=field:call_type
call_type:Data*, amended_from:Link→Telephony Call Type

## Voice Call Settings
autoname=field:user
user:Link→User*, greeting_message:Data, agent_busy_message:Data, agent_unavailable_message:Data, call_receiving_device:Select(Computer|Phone)
