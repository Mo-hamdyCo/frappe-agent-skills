# DocTypes: Social
(`*` = mandatory, `→` = Link/Table target)

## Energy Point Log
title_field=user
user:Link→User*, type:Select(Auto|Appreciation|Criticism|Review|Revert), rule:Link→Energy Point Rule, reference_doctype:Link→DocType, reference_name:Data, points:Int, reason:Text, reverted:Check, revert_of:Link→Energy Point Log, seen:Check

## Energy Point Rule
autoname=field:rule_name
enabled:Check*, rule_name:Data*, reference_doctype:Link→DocType*, condition:Code, points:Int*, user_field:Select, multiplier_field:Select, max_points:Int, for_doc_event:Select(New|Submit|Cancel|Value Change|Custom), for_assigned_users:Check, field_to_check:Select, apply_only_once:Check

## Energy Point Settings [issingle]
enabled:Check, review_levels:Table→Review Level, point_allocation_periodicity:Select(Daily|Weekly|Monthly), last_point_allocation_date:Date

## Review Level [istable]
level_name:Data*, role:Link→Role*, review_points:Int*
