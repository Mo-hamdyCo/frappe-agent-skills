# DocTypes: Communication
(`*` = mandatory, `→` = Link/Table target)

## Communication Medium
autoname=Prompt
communication_medium_type:Select(Voice|Email|Chat)*, catch_all:Link→Employee Group, provider:Link→Supplier, disabled:Check, timeslots:Table→Communication Medium Timeslot, communication_channel:Select

## Communication Medium Timeslot [istable]
day_of_week:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)*, from_time:Time*, to_time:Time*, employee_group:Link→Employee Group*
