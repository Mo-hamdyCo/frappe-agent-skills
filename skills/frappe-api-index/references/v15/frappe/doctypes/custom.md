# DocTypes: Custom
(`*` = mandatory, `→` = Link/Table target)

## Client Script
autoname=Prompt
dt:Link→DocType*, script:Code, enabled:Check, view:Select(List|Form), module:Link→Module Def

## Custom Field
dt:Link→DocType*, label:Data, fieldname:Data, insert_after:Select, fieldtype:Select(Autocomplete|Attach|Attach Image|Attachment Gallery|Barcode|Button|Check|Code|Co)*, precision:Select(|0|1|2|3|4|5|6|7|8|9), options:Small Text, fetch_from:Small Text, fetch_if_empty:Check, collapsible:Check, collapsible_depends_on:Code, default:Text, depends_on:Code, description:Text, permlevel:Int, width:Data, columns:Int, reqd:Check, unique:Check, is_virtual:Check, read_only:Check, ignore_user_permissions:Check, hidden:Check, print_hide:Check, print_hide_if_no_value:Check, print_width:Data, no_copy:Check, allow_on_submit:Check, in_list_view:Check, in_standard_filter:Check, in_global_search:Check, bold:Check, report_hide:Check, search_index:Check, ignore_xss_filter:Check, translatable:Check, length:Int, mandatory_depends_on:Code, read_only_depends_on:Code, allow_in_quick_entry:Check, in_preview:Check, hide_seconds:Check, hide_days:Check, hide_border:Check, non_negative:Check, module:Link→Module Def, is_system_generated:Check, sort_options:Check, link_filters:JSON, show_dashboard:Check, placeholder:Data

## Customize Form [issingle]
autoname=DL.####
naming_rule:Select(|Set by user|By fieldname|By "Naming Series" field|Expression|Expression (old st), doc_type:Link→DocType, label:Data, default_print_format:Link→Print Format, max_attachments:Int, allow_copy:Check, istable:Check, editable_grid:Check, quick_entry:Check, track_changes:Check, title_field:Data, image_field:Data, search_fields:Data, sort_field:Select, sort_order:Select(ASC|DESC), fields:Table→Customize Form Field*, track_views:Check, allow_auto_repeat:Check, allow_import:Check, subject_field:Data, sender_field:Data, email_append_to:Check, show_preview_popup:Check, links:Table→DocType Link, actions:Table→DocType Action, default_email_template:Link→Email Template, autoname:Data, states:Table→DocType State, show_title_field_in_link:Check, translated_doctype:Check, make_attachments_public:Check, queue_in_background:Check, default_view:Select, force_re_route_to_default_view:Check, is_calendar_and_gantt:Check, link_filters:JSON, sender_name_field:Data, grid_page_length:Int, protect_attached_files:Check, recipient_account_field:Data, rows_threshold_for_grid_search:Int, show_name_in_global_search:Check

## Customize Form Field [istable]
autoname=hash
label:Data, fieldtype:Select(Autocomplete|Attach|Attach Image|Attachment Gallery|Barcode|Button|Check|Code|Co)*, fieldname:Data, reqd:Check, unique:Check, is_virtual:Check, in_list_view:Check, in_standard_filter:Check, in_global_search:Check, bold:Check, translatable:Check, precision:Select(|0|1|2|3|4|5|6|7|8|9), length:Int, options:Small Text, fetch_from:Small Text, fetch_if_empty:Check, depends_on:Code, permlevel:Int, hidden:Check, read_only:Check, collapsible:Check, allow_bulk_edit:Check, collapsible_depends_on:Code, ignore_user_permissions:Check, allow_on_submit:Check, report_hide:Check, remember_last_selected_value:Check, default:Small Text, in_filter:Check, description:Text, print_hide:Check, print_hide_if_no_value:Check, print_width:Data, columns:Int, width:Data, is_custom_field:Check, allow_in_quick_entry:Check, mandatory_depends_on:Code, read_only_depends_on:Code, in_preview:Check, hide_seconds:Check, hide_days:Check, hide_border:Check, non_negative:Check, show_dashboard:Check, no_copy:Check, is_system_generated:Check, ignore_xss_filter:Check, sort_options:Check, link_filters:JSON, placeholder:Data

## DocType Layout
autoname=prompt
document_type:Link→DocType*, fields:Table→DocType Layout Field*, client_script:Code, route:Data*

## DocType Layout Field [istable]
fieldname:Select*, label:Data

## Property Setter
doctype_or_field:Select(|DocField|DocType|DocType Link|DocType Action|DocType State)*, value:Small Text, doc_type:Link→DocType*, field_name:Data, property:Data*, property_type:Data, default_value:Data, row_name:Data, module:Link→Module Def, is_system_generated:Check
