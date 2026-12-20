# DocTypes: Website
(`*` = mandatory, `→` = Link/Table target)

## About Us Settings [issingle]
company_introduction:Text Editor, company_history_heading:Data, company_history:Table→Company History, team_members_heading:Data, team_members:Table→About Us Team Member, footer:Text Editor, page_title:Data, team_members_subtitle:Small Text, is_disabled:Check

## About Us Team Member [istable]
full_name:Data*, image_link:Attach, bio:Small Text*

## Blog Category
title_field=title
title:Data*, published:Check, route:Data, description:Small Text, preview_image:Attach Image

## Blog Post
title_field=title
title:Data*, published_on:Date, published:Check, blog_category:Link→Blog Category*, blogger:Link→Blogger*, route:Data, blog_intro:Small Text, content_type:Select(Markdown|Rich Text|HTML)*, content:Text Editor, content_md:Markdown Editor, content_html:HTML Editor, email_sent:Check, disable_comments:Check, meta_description:Small Text, meta_image:Attach Image, read_time:Int, featured:Check, hide_cta:Check, meta_title:Data, enable_email_notification:Check, disable_likes:Check

## Blog Settings [issingle]
blog_title:Data, blog_introduction:Small Text, enable_social_sharing:Check, show_cta_in_blog:Check, title:Data, subtitle:Data, cta_label:Data, cta_url:Data, comment_limit:Int, allow_guest_to_comment:Check, browse_by_category:Check, like_limit:Int, preview_image:Attach Image

## Blogger
autoname=field:short_name title_field=full_name
disabled:Check, short_name:Data*, full_name:Data*, user:Link→User, bio:Small Text, avatar:Attach Image

## Color
autoname=Prompt
color:Color*

## Company History [istable]
year:Data, highlight:Text

## Contact Us Settings [issingle]
forward_to_email:Data, heading:Data, introduction:Text Editor, query_options:Small Text, address_title:Data, address_line1:Data, address_line2:Data, city:Data, state:Data, pincode:Data, country:Data, phone:Data, email_id:Data, skype:Data, is_disabled:Check, send_acknowledgement_email:Check

## Discussion Reply
autoname=REPLY.####
reply:Text Editor, topic:Link→Discussion Topic

## Discussion Topic
autoname=TOPIC.#### title_field=title
title:Data, reference_doctype:Link→DocType, reference_docname:Dynamic Link→reference_doctype

## Help Article
title_field=title
title:Data*, category:Link→Help Category*, published:Check, author:Data, level:Select(Beginner|Intermediate|Expert), content:Text Editor*, likes:Int, route:Data, helpful:Int, not_helpful:Int

## Help Category
category_name:Data*, category_description:Text, published:Check, help_articles:Int, route:Data

## Marketing Campaign
autoname=prompt
campaign_description:Small Text

## Personal Data Deletion Request
email:Data*, status:Select(Pending Verification|Pending Approval|On Hold|Deleted), anonymization_matrix:Code, deletion_steps:Table→Personal Data Deletion Step

## Personal Data Deletion Step [istable]
document_type:Data*, status:Select(Pending|Deleted), partial:Check, fields:Small Text, filtered_by:Data

## Personal Data Download Request
user:Link→User*, user_name:Data, amended_from:Link→Personal Data Download Request

## Portal Menu Item [istable]
title:Data*, enabled:Check, route:Data*, reference_doctype:Link→DocType, role:Link→Role, target:Data

## Portal Settings [issingle]
default_role:Link→Role, hide_standard_menu:Check, menu:Table→Portal Menu Item, custom_menu:Table→Portal Menu Item, default_portal_home:Data

## Social Link Settings [istable]
social_link_type:Select(|facebook|linkedin|twitter|email), color:Color, background_color:Color

## Top Bar Item [istable]
label:Data*, parent_label:Select, url:Data, right:Check, open_in_new_tab:Check

## Web Form
title_field=title
title:Data*, route:Data, doc_type:Link→DocType*, module:Link→Module Def, is_standard:Check, published:Check, login_required:Check, allow_edit:Check, allow_multiple:Check, allow_delete:Check, allow_print:Check, print_format:Link→Print Format, allow_comments:Check, show_attachments:Check, allow_incomplete:Check, introduction_text:Text Editor, web_form_fields:Table→Web Form Field, max_attachment_size:Int, client_script:Code, button_label:Data, success_message:Text, success_url:Data, show_sidebar:Check, breadcrumbs:Code, custom_css:Code, apply_document_permissions:Check, show_list:Check, list_title:Data, list_columns:Table→Web Form List Column, website_sidebar:Link→Website Sidebar, success_title:Data, banner_image:Attach Image, meta_title:Data, meta_description:Small Text, meta_image:Attach Image, anonymous:Check, condition_json:JSON, allowed_embedding_domains:Small Text, key_required:Check

## Web Form Field [istable]
fieldname:Select, fieldtype:Select(Attach|Attach Image|Check|Currency|Color|Data|Date|Datetime|Duration|Float|HTML|), label:Data, allow_read_on_all_link_options:Check, reqd:Check, depends_on:Code, read_only:Check, show_in_filter:Check, hidden:Check, options:Text, max_length:Int, max_value:Int, description:Text, default:Data, mandatory_depends_on:Code, read_only_depends_on:Code, precision:Select(|0|1|2|3|4|5|6|7|8|9)

## Web Form List Column [istable]
autoname=autoincrement
fieldname:Select*, label:Data, fieldtype:Data, options:Text

## Web Form Request
autoname=hash
web_form:Link→Web Form*, key:Data, expires_on:Datetime, web_form_values:Code, doc_values:Code, references:Table→Dynamic Link, first_used_on:Datetime

## Web Page
title_field=title
title:Data*, route:Data, slideshow:Link→Website Slideshow, published:Check, show_title:Check, start_date:Datetime, end_date:Datetime, content_type:Select(Rich Text|Markdown|HTML|Page Builder|Slideshow), main_section:Text Editor, main_section_md:Markdown Editor, main_section_html:HTML Editor, javascript:Code, insert_style:Check, text_align:Select(Left|Center|Right), css:Code, show_sidebar:Check, website_sidebar:Link→Website Sidebar, enable_comments:Check, idx:Int, header:HTML Editor, breadcrumbs:Code, set_meta_tags:Button, dynamic_template:Check, page_blocks:Table→Web Page Block, full_width:Check, meta_title:Data, meta_description:Small Text, meta_image:Attach Image, dynamic_route:Check, context_script:Code, module:Link→Module Def

## Web Page Block [istable]
web_template:Link→Web Template, edit_values:Button, web_template_values:Code, css_class:Small Text, add_shade:Check, add_container:Check, hide_block:Check, add_top_padding:Check, add_bottom_padding:Check, add_border_at_top:Check, add_border_at_bottom:Check, add_background_image:Check, background_image:Attach Image, section_id:Data

## Web Page View
title_field=path
path:Data, referrer:Data, browser:Data, browser_version:Data, is_unique:Data, time_zone:Data, user_agent:Data, visitor_id:Data, source:Data, campaign:Data, medium:Data

## Web Template
autoname=Prompt
template:Code, fields:Table→Web Template Field, standard:Check, type:Select(Component|Section|Navbar|Footer), module:Link→Module Def

## Web Template Field [istable]
label:Data*, fieldname:Data, fieldtype:Select(Attach Image|Check|Data|Int|Link|Select|Small Text|Text|Markdown Editor|Section )*, reqd:Check, options:Small Text, default:Small Text

## Website Meta Tag [istable]
key:Data*, value:Text*

## Website Route Meta
autoname=Prompt
meta_tags:Table→Website Meta Tag*

## Website Route Redirect [istable]
source:Small Text*, target:Small Text*, redirect_http_status:Select(301|302|307|308)

## Website Script [issingle]
javascript:Code

## Website Settings [issingle]
home_page:Data, title_prefix:Data, website_theme:Link→Website Theme, website_theme_image:Image, website_theme_image_link:Code, banner_image:Attach Image, brand_html:Code, set_banner_from_image:Button, navbar_search:Check, top_bar_items:Table→Top Bar Item, banner_html:Code, copyright:Data, address:Small Text, footer_items:Table→Top Bar Item, hide_footer_signup:Check, google_analytics_id:Data, favicon:Attach, subdomain:Small Text, disable_signup:Check, head_html:Code, robots_txt:Code, route_redirects:Table→Website Route Redirect, enable_google_indexing:Check, indexing_refresh_token:Data, indexing_refresh_token_secret:Password, indexing_authorization_code:Data, authorize_api_indexing_access:Button, enable_view_tracking:Check, footer_logo:Attach Image, call_to_action:Data, call_to_action_url:Data, hide_login:Check, navbar_template:Link→Web Template, navbar_template_values:Code, edit_navbar_template_values:Button, footer_template:Link→Web Template, footer_template_values:Code, edit_footer_template_values:Button, google_analytics_anonymize_ip:Check, show_language_picker:Check, app_name:Data, app_logo:Attach Image, show_account_deletion_link:Check, auto_account_deletion:Int, footer_powered:Small Text, splash_image:Attach Image, show_footer_on_login:Check

## Website Sidebar
autoname=field:title
title:Data*, sidebar_items:Table→Website Sidebar Item*

## Website Sidebar Item [istable]
title:Data*, route:Data, group:Data

## Website Slideshow
autoname=field:slideshow_name
slideshow_name:Data*, slideshow_items:Table→Website Slideshow Item, header:HTML Editor

## Website Slideshow Item [istable]
image:Attach, heading:Data, description:Text, url:Data

## Website Theme
autoname=field:theme
theme:Data*, module:Link→Module Def*, custom:Check, theme_scss:Code, theme_url:Data, js:Code, google_font:Data, font_size:Data, primary_color:Link→Color, text_color:Link→Color, dark_color:Link→Color, background_color:Link→Color, custom_scss:Code, light_color:Link→Color, font_properties:Data, button_rounded_corners:Check, button_shadows:Check, button_gradients:Check, custom_overrides:Code, ignored_apps:Table→Website Theme Ignore App

## Website Theme Ignore App [istable]
app:Data*
