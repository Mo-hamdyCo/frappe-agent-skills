# DocTypes: Quality Management
(`*` = mandatory, `→` = Link/Table target)

## Non Conformance
autoname=format:QA-NC-{#####}
subject:Data*, procedure:Link→Quality Procedure*, status:Select(Open|Resolved|Cancelled)*, details:Text Editor, process_owner:Data, full_name:Data, corrective_action:Text Editor, preventive_action:Text Editor

## Quality Action
autoname=format:QA-ACT-{#####}
goal:Link→Quality Goal, date:Date, procedure:Link→Quality Procedure, status:Select(Open|Completed), corrective_preventive:Select(Corrective|Preventive)*, resolutions:Table→Quality Action Resolution, review:Link→Quality Review, feedback:Link→Quality Feedback

## Quality Action Resolution [istable]
problem:Long Text, resolution:Text Editor, status:Select(Open|Completed), responsible:Link→User, completion_by:Date

## Quality Feedback
autoname=format:QA-FB-{#####}
template:Link→Quality Feedback Template*, parameters:Table→Quality Feedback Parameter, document_type:Select(User|Customer)*, document_name:Dynamic Link→document_type*

## Quality Feedback Parameter [istable]
parameter:Data, rating:Select(|1|2|3|4|5), feedback:Text Editor

## Quality Feedback Template
autoname=field:template
template:Data*, parameters:Table→Quality Feedback Template Parameter*

## Quality Feedback Template Parameter [istable]
parameter:Data*

## Quality Goal
autoname=field:goal
frequency:Select(None|Daily|Weekly|Monthly|Quarterly), procedure:Link→Quality Procedure, date:Select(1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29|30), weekday:Select(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), objectives:Table→Quality Goal Objective, goal:Data*

## Quality Goal Objective [istable]
autoname=format:{####}
objective:Text*, target:Data, uom:Link→UOM

## Quality Meeting
autoname=QA-MEET-.YY.-.MM.-.DD.-.###
status:Select(Open|Closed), minutes:Table→Quality Meeting Minutes, agenda:Table→Quality Meeting Agenda

## Quality Meeting Agenda [istable]
agenda:Text Editor

## Quality Meeting Minutes [istable]
minute:Text Editor, document_type:Select(Quality Review|Quality Action|Quality Feedback)*, document_name:Dynamic Link→document_type

## Quality Procedure [is_tree]
autoname=field:quality_procedure_name
parent_quality_procedure:Link→Quality Procedure, is_group:Check, lft:Int, rgt:Int, old_parent:Data, processes:Table→Quality Procedure Process, quality_procedure_name:Data*, process_owner:Link→User, process_owner_full_name:Data

## Quality Procedure Process [istable]
process_description:Text Editor, procedure:Link→Quality Procedure

## Quality Review
autoname=format:QA-REV-{#####} title_field=goal
date:Date, procedure:Link→Quality Procedure, additional_information:Text, reviews:Table→Quality Review Objective, status:Select(Open|Passed|Failed), goal:Link→Quality Goal*

## Quality Review Objective [istable]
objective:Text, target:Data, uom:Link→UOM, review:Text Editor, status:Select(Open|Passed|Failed)
