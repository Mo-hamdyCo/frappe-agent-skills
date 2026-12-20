# DocTypes: Printing
(`*` = mandatory, `→` = Link/Table target)

## Letter Head
autoname=field:letter_head_name
letter_head_name:Data*, source:Select(Image|HTML), disabled:Check, is_default:Check, image:Attach Image, content:HTML Editor, footer:HTML Editor, align:Select(Left|Right|Center), image_height:Float, image_width:Float, footer_image:Attach Image, footer_image_height:Float, footer_image_width:Float, footer_align:Select(Left|Right|Center), footer_source:Select(Image|HTML), header_script:Code, footer_script:Code

## Network Printer Settings
autoname=Prompt
server_ip:Data*, port:Int*, printer_name:Select*

## Print Format
autoname=Prompt
doc_type:Link→DocType, module:Link→Module Def, disabled:Check, standard:Select(No|Yes)*, custom_format:Check, print_format_type:Select(Jinja|JS), raw_printing:Check, html:Code, raw_commands:Code, align_labels_right:Check, show_section_headings:Check, line_breaks:Check, default_print_language:Link→Language, font:Data, css:Code, format_data:Code, print_format_builder:Check, absolute_value:Check, print_format_builder_beta:Check, margin_top:Float, margin_bottom:Float, margin_left:Float, margin_right:Float, font_size:Int, page_number:Select(Hide|Top Left|Top Center|Top Right|Bottom Left|Bottom Center|Bottom Right), pdf_generator:Select(wkhtmltopdf), print_format_for:Select(DocType|Report), report:Link→Report

## Print Format Field Template
autoname=Prompt
document_type:Link→DocType*, field:Data, template:Code, module:Link→Module Def, standard:Check, template_file:Data

## Print Heading
autoname=field:print_heading
print_heading:Data*, description:Small Text

## Print Settings [issingle]
send_print_as_pdf:Check, repeat_header_footer:Check, pdf_page_size:Select(A0|A1|A2|A3|A4|A5|A6|A7|A8|A9|B0|B1|B2|B3|B4|B5|B6|B7|B8|B9|B10|C5E|Comm10E|DLE|), with_letterhead:Check, allow_print_for_draft:Check, add_draft_heading:Check, allow_page_break_inside_tables:Check, allow_print_for_cancelled:Check, enable_print_server:Check, enable_raw_printing:Check, print_style:Link→Print Style, font:Select(Default|Helvetica Neue|Arial|Helvetica|Inter|Verdana|Monospace), font_size:Float, pdf_page_height:Float, pdf_page_width:Float

## Print Style
autoname=field:print_style_name
print_style_name:Data*, disabled:Check, standard:Check, css:Code*, preview:Attach Image
