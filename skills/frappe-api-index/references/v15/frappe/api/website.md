# API: website

### frappe.website.dashboard_fixtures
- `get_data()` L4
- `get_dashboards()` L14
- `get_charts()` L24

### frappe.website.doctype.about_us_settings.about_us_settings
- **class AboutUsSettings**(Document) L10
  - `on_update(self)` L32
- `get_args()` L38

### frappe.website.doctype.about_us_team_member.about_us_team_member
- **class AboutUsTeamMember**(Document) L10

### frappe.website.doctype.blog_category.blog_category
- **class BlogCategory**(WebsiteGenerator) L8
  - `autoname(self)` L24
  - `on_update(self)` L28
  - `set_route(self)` L31

### frappe.website.doctype.blog_post.blog_post
- **class BlogPost**(WebsiteGenerator) L28
  - `make_route(self)` [W] L61
  - `validate(self)` L69
  - `reset_featured_for_other_blogs(self)` L100
  - `on_update(self)` L105
  - `on_trash(self)` L109
  - `get_context(self, context)` L112
  - `fetch_cta(self)` L161
  - `fetch_social_links_info(self)` L175
  - `load_comments(self, context)` L200
  - `load_likes(self, context)` L208
  - `set_read_time(self)` L226
- `get_list_context(context=None)` L235
- `get_blog_categories()` L284
- `clear_blog_cache()` L305
- `get_blog_list(doctype, txt=None, filters=None, limit_start=0, limit_page_length=20, order_by=None)` L312

### frappe.website.doctype.blog_settings.blog_settings
- **class BlogSettings**(Document) L10
  - `on_update(self)` L34
- `get_like_limit()` L41
- `get_comment_limit()` L45

### frappe.website.doctype.blogger.blogger
- **class Blogger**(Document) L11
  - `validate(self)` L28
  - `on_update(self)` — if user is set, then update all older blogs L35

### frappe.website.doctype.color.color
- **class Color**(Document) L8

### frappe.website.doctype.company_history.company_history
- **class CompanyHistory**(Document) L10

### frappe.website.doctype.contact_us_settings.contact_us_settings
- **class ContactUsSettings**(Document) L10
  - `on_update(self)` L37

### frappe.website.doctype.discussion_reply.discussion_reply
- **class DiscussionReply**(Document) L9
  - `on_update(self)` L22
  - `after_insert(self)` L32
  - `after_delete(self)` L71
- `delete_message(reply_name: str)` [W] L81

### frappe.website.doctype.discussion_topic.discussion_topic
- **class DiscussionTopic**(Document) L8
- `submit_discussion(doctype: str, docname: str | int, reply: str, title: str, topic_name: str | None=None, reply_name: str | None=None)` [W] L25
- `save_message(reply, topic)` L58

### frappe.website.doctype.help_article.help_article
- **class HelpArticle**(WebsiteGenerator) L12
  - `validate(self)` L33
  - `set_route(self)` — Set route from category and title if missing L36
  - `on_update(self)` L43
  - `update_category(self)` L47
  - `get_context(self, context)` L57
  - `get_parents(self, context)` L68
- `get_list_context(context=None)` L72
- `get_level_class(level)` L101
- `get_sidebar_items()` L105
- `clear_cache()` L123
- `clear_website_cache(path=None)` L131
- `add_feedback(article: str, helpful: str)` [W guest] L138

### frappe.website.doctype.help_category.help_category
- **class HelpCategory**(WebsiteGenerator) L9
  - `before_insert(self)` L26
  - `autoname(self)` L29
  - `validate(self)` L32
  - `set_route(self)` L40
  - `on_update(self)` L44

### frappe.website.doctype.marketing_campaign.marketing_campaign
- **class MarketingCampaign**(Document) L8

### frappe.website.doctype.personal_data_deletion_request.personal_data_deletion_request
- **class PersonalDataDeletionRequest**(Document) L17
  - `autoname(self)` L52
  - `after_insert(self)` L67
  - `generate_url_for_confirmation(self)` L70
  - `disable_user(self)` L83
  - `send_verification_mail(self)` L88
  - `notify_system_managers(self)` L104
  - `validate_data_anonymization(self)` L115
  - `trigger_data_deletion(self)` [W] — Redact user data defined in current site's hooks under `user_data_fields` L122
  - `anonymize_data(self)` L129
  - `notify_user_after_deletion(self)` L139
  - `add_deletion_steps(self)` L151
  - `redact_partial_match_data(self, doctype)` L169
  - `rename_documents(self, doctype)` L173
  - `redact_full_match_data(self, ref, email)` — Replaces the entire field value by the values set in the anonymization_value_map L192
  - `generate_anonymization_dict(self, ref)` L211
  - `redact_doc(self, doc, ref)` L235
  - `set_step_status(self, step, status='Deleted')` L301
  - `put_on_hold(self)` [W] L352
- `process_data_deletion_request()` L357
- `remove_unverified_record()` L378
- `confirm_deletion(email: str, name: str, host_name: str)` [W guest] L388
- `get_pattern(full_match)` L416

### frappe.website.doctype.personal_data_deletion_step.personal_data_deletion_step
- **class PersonalDataDeletionStep**(Document) L8

### frappe.website.doctype.personal_data_download_request.personal_data_download_request
- **class PersonalDataDownloadRequest**(Document) L12
  - `as_dict(self, *args, **kwargs)` L25
  - `insert(self, *args, **kwargs)` L30
  - `after_insert(self)` L40
  - `generate_file_and_send_mail(self, personal_data)` — generate the file link for download L52
- `get_user_data(user)` — returns user data not linked to User doctype L91

### frappe.website.doctype.portal_menu_item.portal_menu_item
- **class PortalMenuItem**(Document) L8

### frappe.website.doctype.portal_settings.portal_settings
- **class PortalSettings**(Document) L9
  - `add_item(self, item)` — insert new portal menu item if route is not set, or role is different L26
  - `reset(self)` [W] — Restore defaults L39
  - `sync_menu(self)` — Sync portal menu items L44
  - `on_update(self)` L57
  - `clear_cache(self)` L60
  - `remove_deleted_doctype_items(self)` L72
  - `validate(self)` L78

### frappe.website.doctype.social_link_settings.social_link_settings
- **class SocialLinkSettings**(Document) L8

### frappe.website.doctype.top_bar_item.top_bar_item
- **class TopBarItem**(Document) L8

### frappe.website.doctype.web_form.web_form
- **class WebForm**(WebsiteGenerator) L28
  - `validate(self)` L81
  - `validate_guest_key_link_fields(self)` L108
  - `validate_fields(self)` — Validate all fields are present L123
  - `validate_hidden_and_mandatory(self)` L137
  - `raise_if_unpublished(self)` — Unpublishing is the only control that takes a web form offline, so it must L149
  - `reset_field_parent(self)` — Convert link fields to select with names as options L155
  - `on_update(self)` — Writes the .txt for this page and if write_content is checked, L161
  - `get_context(self, context)` — Build context to render the `web_form.html` template L190
  - `add_metatags(self, context)` L329
  - `load_translations(self, context)` L341
  - `load_list_data(self, context)` L446
  - `redirect_to(self, path: str)` L455
  - `get_web_form_request(self, key: str | None, *, docname: str | int | None=None, for_update=False, allow_used=False)` L458
  - `load_form_data(self, context, web_form_request=None)` — Load document `doc` and `layout` properties for template L484
  - `add_custom_context_and_script(self, context)` — Update context from module if standard and append script L564
  - `get_parents(self, context)` L593
  - `validate_mandatory(self, doc)` — Validate mandatory web form fields L603
  - `allow_website_search_indexing(self)` L613
  - `has_web_form_permission(self, doctype, name, ptype='read')` L616
  - `get_webform_attachments(self, context)` — Returns permitted attachments for the webform. L636
- `process_link_field(field, web_form_name, web_form_request_key=None, docname=None)` L682
- `get_web_form_module(doc)` L694
- `accept(web_form: str, data: str | dict, web_form_request_key: str | None=None)` [W guest] — Save the web form L701
- `delete(web_form_name: str, docname: str | int, web_form_request_key: str | None=None)` [W guest] L839
- `delete_multiple(web_form_name: str, docnames: str | list)` [W] L876
- `check_webform_perm(doctype, name)` L904
- `get_web_form_filters(web_form_name: str)` [W guest] L912
- `get_web_form_list(web_form: str, web_form_request_key: str, limit_start: int=0, limit: int=20, **kwargs)` [W guest] — Return documents bound to a Web Form Request key for the list view. L921
- `get_form_data(doctype: str, docname: str | None=None, web_form_name: str | None=None, web_form_request_key: str | None=None)` [W guest] L980
- `get_web_form_list_fields(web_form_doc: 'WebForm', web_form_request_key: str | None=None)` L1030
- `get_in_list_view_fields(doctype, web_form_name=None, web_form_request_key=None, docname=None)` L1045
- `is_guest_key_web_form(web_form)` L1071
- `ensure_guest_key_link_doctype_allowed(web_form, link_doctype)` L1075
- `has_link_option(fields, doctype)` L1086
- `get_link_options(web_form_name, doctype, allow_read_on_all_link_options=False, web_form_request_key=None, docname=None)` L1104
- `get_published_web_forms()` L1161

### frappe.website.doctype.web_form_field.web_form_field
- **class WebFormField**(Document) L8

### frappe.website.doctype.web_form_list_column.web_form_list_column
- **class WebFormListColumn**(Document) L8

### frappe.website.doctype.web_form_request.web_form_request
- **class InvalidFieldsInValuesError**(frappe.ValidationError) L14
- **class WebFormRequest**(Document) L20
  - `before_insert(self)` L39
  - `validate(self)` L42
  - `validate_key(self, *, allow_used=False)` L57
  - `get_web_form_values(self)` L64
  - `get_doc_values(self)` L67
  - `has_reference(self, link_name: str | int)` L70
  - `find_reference(self, link_name: str | int)` L73
- `parse_json_object(json_string: str | None)` L77
- `validate_json_object(json_string: str)` L92
- `validate_web_form_values(web_form, values: dict)` L96
- `validate_doc_values(doctype: str, values: dict)` L101
- `validate_value_fields(values: dict, valid_fields: set[str], label: str)` L107
- `get_web_form_request_query(key: str | None=None)` L117
- `get_web_form_request(web_form: str, key: str | None, *, for_update=False, required=False, allow_used=False)` L124

### frappe.website.doctype.web_page.web_page
- **class WebPage**(WebsiteGenerator) L27
  - `validate(self)` L69
  - `get_context(self, context)` L75
  - `render_dynamic(self, context)` L117
  - `set_breadcrumbs(self, context)` — Build breadcrumbs template L139
  - `set_title_and_header(self, context)` — Extract and set title and header from content or context. L147
  - `set_page_blocks(self, context)` L173
  - `add_hero(self, context)` — Add a hero element if specified in content or hooks. L181
  - `check_for_redirect(self, context)` L191
  - `set_metatags(self, context)` L198
  - `validate_dates(self)` L207
- `check_publish_status()` L220
- `get_web_blocks_html(blocks)` — Converts a list of blocks into Raw HTML and extracts out their scripts for deduplication L240
- `extract_script_and_style_tags(html)` L272
- `get_dynamic_web_pages()` L291

### frappe.website.doctype.web_page_block.web_page_block
- **class WebPageBlock**(Document) L8

### frappe.website.doctype.web_page_view.web_page_view
- **class WebPageView**(Document) L11
  - `clear_old_logs(days=180)` L34
- `make_view_log(referrer: str | None=None, browser: str | None=None, version: str | None=None, user_tz: str | None=None, source: str | None=None, campaign: str | None=None, medium: str | None=None, visitor_id: str | None=None)` [W guest] L43
- `get_page_view_count(path: str)` [W] L101
- `is_tracking_enabled()` L105

### frappe.website.doctype.web_template.web_template
- **class WebTemplate**(Document) L14
  - `validate(self)` L32
  - `before_save(self)` L40
  - `on_update(self)` — Clear cache for all Web Pages in which this template is used L51
  - `on_trash(self)` L64
  - `export_to_files(self)` — Export Web Template to a new folder. L69
  - `import_from_files(self)` L80
  - `create_template_file(self, html=None)` — Touch a HTML file for the Web Template and add existing content, if any. L84
  - `get_template_folder(self)` — Return the absolute path to the template's folder. L93
  - `get_template_path(self)` — Return the absolute path to the template's HTML file. L101
  - `get_template(self, standard=False)` — Get the jinja template string. L108
  - `render(self, values=None)` L123

### frappe.website.doctype.web_template_field.web_template_field
- **class WebTemplateField**(Document) L8

### frappe.website.doctype.website_meta_tag.website_meta_tag
- **class WebsiteMetaTag**(Document) L8
  - `get_content(self)` L24
  - `get_meta_dict(self)` L28
  - `set_in_context(self, context)` L31

### frappe.website.doctype.website_route_meta.website_route_meta
- **class WebsiteRouteMeta**(Document) L7
  - `autoname(self)` L20

### frappe.website.doctype.website_route_redirect.website_route_redirect
- **class WebsiteRouteRedirect**(Document) L8

### frappe.website.doctype.website_script.website_script
- **class WebsiteScript**(Document) L10
  - `on_update(self)` — clear cache L22

### frappe.website.doctype.website_settings.google_indexing
- `authorize_access(reauthorize: bool=False, code: str | None=None)` [W] — If no Authorization code get it from Google and then request for Refresh Token. L15
- `get_google_indexing_object()` — Returns an object of Google Indexing object. L39
- `publish_site(url, operation_type='URL_UPDATED')` — Send an update/remove url request. L50

### frappe.website.doctype.website_settings.website_settings
- **class WebsiteSettings**(Document) L13
  - `validate(self)` L70
  - `validate_home_page(self)` L77
  - `validate_top_bar_items(self)` — validate url in top bar items L88
  - `validate_footer_items(self)` — validate url in top bar items L108
  - `validate_google_settings(self)` L128
  - `validate_redirects(self)` L132
  - `on_update(self)` L142
  - `clear_cache(self)` L145
  - `get_access_token(self)` L157
- `get_website_settings(context=None)` L172
- `get_items(parentfield: str)` L269
- `modify_header_footer_items(items: list)` L279
- `get_auto_account_deletion()` [W guest] L300

### frappe.website.doctype.website_sidebar.website_sidebar
- **class WebsiteSidebar**(Document) L8
  - `get_items(self)` L22

### frappe.website.doctype.website_sidebar_item.website_sidebar_item
- **class WebsiteSidebarItem**(Document) L8

### frappe.website.doctype.website_slideshow.website_slideshow
- **class WebsiteSlideshow**(Document) L11
  - `validate(self)` L28
  - `on_update(self)` L31
  - `validate_images(self)` — atleast one image file should be public for slideshow L37
- `get_slideshow(doc)` L46

### frappe.website.doctype.website_slideshow_item.website_slideshow_item
- **class WebsiteSlideshowItem**(Document) L10

### frappe.website.doctype.website_theme.website_theme
- **class WebsiteTheme**(Document) L15
  - `validate(self)` L49
  - `on_update(self)` L53
  - `is_standard_and_not_valid_user(self)` L63
  - `on_trash(self)` L70
  - `validate_if_customizable(self)` L74
  - `export_doc(self)` — Export to standard folder `[module]/website_theme/[name]/[name].json`. L78
  - `clear_cache_if_current_theme(self)` L84
  - `generate_bootstrap_theme(self)` L91
  - `delete_old_theme_files(self, folder_path)` L139
  - `set_as_default(self)` [W] L147
  - `get_apps(self)` [W] L155
- `get_active_theme()` L162
- `get_scss(website_theme)` — Render `website_theme_template.scss` with the values defined in Website Theme. L171
- `get_scss_paths()` — Return a set of SCSS import paths from all apps that provide `website.scss`. L186
- `after_migrate()` — Regenerate Active Theme CSS file after migration. L206

### frappe.website.doctype.website_theme_ignore_app.website_theme_ignore_app
- **class WebsiteThemeIgnoreApp**(Document) L8

### frappe.website.page_renderers.base_renderer
- **class BaseRenderer**() L5
  - `can_render(self)` L18
  - `render(self)` L21
  - `build_response(self, data, http_status_code=None, headers=None)` L24

### frappe.website.page_renderers.base_template_page
- **class BaseTemplatePage**(BaseRenderer) L7
  - `init_context(self)` L13
  - `add_csrf_token(self, html)` L18
  - `post_process_context(self)` L27
  - `set_base_template_if_missing(self)` L38
  - `set_title_with_prefix(self)` L43
  - `set_missing_values(self)` L51
  - `update_website_context(self)` L69

### frappe.website.page_renderers.document_page
- **class DocumentPage**(BaseTemplatePage) L12
  - `can_render(self)` — Find a document with matching `route` from all doctypes with `has_web_view`=1 L13
  - `search_in_doctypes_with_web_view(self)` L25
  - `search_web_page_dynamic_routes(self)` L31
  - `render(self)` L40
  - `get_html(self)` L47
  - `update_context(self)` L54
  - `get_condition_field(meta)` L75

### frappe.website.page_renderers.error_page
- **class ErrorPage**(TemplatePage) L4
  - `can_render(self)` L10
  - `init_context(self)` L13

### frappe.website.page_renderers.list_page
- **class ListPage**(TemplatePage) L5
  - `can_render(self)` L6
  - `render(self)` L9

### frappe.website.page_renderers.not_found_page
- **class NotFoundPage**(TemplatePage) L11
  - `can_render(self)` L19
  - `render(self)` L22
  - `can_cache_404(self)` L27
  - `is_custom_home_page(self)` L31

### frappe.website.page_renderers.not_permitted_page
- **class NotPermittedPage**(TemplatePage) L9
  - `can_render(self)` L15
  - `render(self)` L18

### frappe.website.page_renderers.print_page
- **class PrintPage**(TemplatePage) L5
  - `can_render(self)` L11
  - `render(self)` L18

### frappe.website.page_renderers.redirect_page
- **class RedirectPage**() L5
  - `can_render(self)` L10
  - `render(self)` L13

### frappe.website.page_renderers.static_page
- **class StaticPage**(BaseRenderer) L26
  - `set_file_path(self)` L33
  - `can_render(self)` L48
  - `is_valid_file_path(self)` L51
  - `render(self)` L57

### frappe.website.page_renderers.template_page
- **class TemplatePage**(BaseTemplatePage) L42
  - `set_template_path(self)` — Searches for file matching the path in the /www L47
  - `can_render(self)` L70
  - `get_index_path_options(search_path)` L78
  - `render(self)` L83
  - `get_html(self)` L89
  - `post_process_context(self)` L106
  - `add_sidebar_and_breadcrumbs(self)` L111
  - `set_pymodule(self)` — A template may have a python module with a `get_context` method along with it in the L131
  - `setup_template_source(self)` — Setup template source, frontmatter and markdown conversion L149
  - `update_context(self)` L155
  - `set_pymodule_properties(self)` L173
  - `set_page_properties(self)` L178
  - `set_properties_from_source(self)` L187
  - `set_properties_via_comments(self)` L209
  - `run_pymodule_method(self, method_name)` L217
  - `render_template(self)` L227
  - `extends_template(self)` L240
  - `get_raw_template(self)` L245
  - `load_colocated_files(self)` — load co-located css/js files with the same name L248
  - `get_colocated_file(self, path)` L258
  - `extract_frontmatter(self)` L262
  - `convert_from_markdown(self)` L275
  - `update_toc(self, html)` L283
  - `set_standard_path(self, path)` L292
  - `set_missing_values(self)` L298
  - `set_user_info(self)` L303
- `get_start_folders()` L312

### frappe.website.page_renderers.web_form
- **class WebFormPage**(DocumentPage) L6
  - `can_render(self)` L7
  - `set_headers(self)` L17

### frappe.website.path_resolver
- **class PathResolver**() L31
  - `resolve(self)` — Returns endpoint and a renderer instance that can render the endpoint L38
  - `is_valid_path(self)` L88
  - `get_custom_page_renderers()` L93
- `resolve_redirect(path, query_string=None)` — Resolve redirects from hooks L113
- `resolve_path(path)` L169
- `resolve_from_map(path)` — transform dynamic route to a static one from hooks and route defined in doctype L187
- `get_website_rules()` — Get website route rules from hooks and DocType route L196
- `validate_path(path: str)` L214

### frappe.website.report.website_analytics.website_analytics
- `execute(filters=None)` L12
- **class WebsiteAnalytics**() L16
  - `run(self)` L33
  - `get_columns(self)` L41
  - `get_data(self)` L56
  - `get_chart_data(self)` L124
  - `prepare_chart_data(self, data)` L136
  - `get_report_summary(self)` L178

### frappe.website.router
- `get_page_info_from_web_page_with_dynamic_routes(path)` — Query Web Page with dynamic_route = 1 and evaluate if any of the routes match L14
- `get_page_info_from_web_form(path)` — Query published web forms and evaluate if the route matches L32
- `evaluate_dynamic_routes(rules, path)` — Use Werkzeug routing to evaluate dynamic routes like /project/<name> L59
- `get_pages(app=None)` — Get all pages. Called for docs / sitemap L81
- `get_pages_from_path(start, app, app_path)` L103
- `get_page_info(path, app, start, basepath=None, app_path=None, fname=None)` — Load page info L126
- `setup_source(page_info)` — Get the HTML source of the template L183
- `get_base_template(path=None)` — Returns the `base_template` for given `path`. L246
- `setup_index(page_info)` — Build page sequence from index.txt L264
- `load_properties_from_controller(page_info)` L274
- `get_doctypes_with_web_view()` — Return doctypes with Has Web View or set via hooks L287
- `get_start_folders()` L307
- `clear_routing_cache()` L311

### frappe.website.serve
- `get_response(path=None, http_status_code=200)` — Resolves path and renders page L12
- `handle_exception(e, endpoint, path, http_status_code)` L27
- `get_response_content(path=None, http_status_code=200)` L40
- `get_response_without_exception_handling(path=None, http_status_code=200)` — Resolves path and renders page. L45

### frappe.website.utils
- `delete_page_cache(path)` L35
- `find_first_image(html)` L46
- `can_cache(no_cache=False)` L54
- `get_comment_list(doctype, name)` L64
- `get_home_page()` L117
- `get_home_page_via_hooks()` L158
- `get_boot_data()` L186
- `is_signup_disabled()` L217
- `cleanup_page_name(title: str)` — make page name from title L221
- `abs_url(path)` — Deconstructs and Reconstructs a URL into an absolute URL or a URL relative from root '/' L235
- `get_toc(route, url_prefix=None, app=None)` — Insert full index (table of contents) for {index} tag L250
- `get_next_link(route, url_prefix=None, app=None)` L260
- `get_full_index(route=None, app=None)` — Returns full index of the website for www upto the n-th level L284
- `extract_title(source, path)` — Returns title from `&lt;!-- title --&gt;` or &lt;h1&gt; or path L338
- `extract_comment_tag(source: str, tag: str)` — Extract custom tags in comments from source. L365
- `get_html_content_based_on_type(doc, fieldname, content_type)` — Set content based on content_type L375
- `clear_cache(path=None)` — Clear website caches L392
- `clear_website_cache(path=None)` L430
- `clear_sitemap()` L434
- `get_frontmatter(string)` — Reference: https://github.com/jonbeebe/frontmatter L438
- `get_sidebar_items(parent_sidebar, basepath=None)` L454
- `get_portal_sidebar_items()` L479
- `get_sidebar_items_from_sidebar_file(basepath, look_for_sidebar_json)` L508
- `get_sidebar_json_path(path, look_for=False)` — Get _sidebar.json path from directory path L524
- `cache_html(func)` L543
- `build_response(path, data, http_status_code, headers: dict | None=None)` L566
- `set_content_type(response, data, path)` L583
- `add_preload_for_bundled_assets(response)` L603
- `is_binary_file(path)` L619

### frappe.website.web_form.request_data.request_data
- `get_context(context)` L1

### frappe.website.web_form.request_to_delete_data.request_to_delete_data
- `get_context(context)` L1

### frappe.website.website_components.metatags
- **class MetaTags**() L6
  - `init_metatags_from_context(self)` L17
  - `set_opengraph_tags(self)` L30
  - `set_twitter_tags(self)` L38
  - `set_meta_published_on(self)` L48
  - `set_metatags_from_website_route_meta(self)` — Get meta tags from Website Route meta L53

### frappe.website.website_generator
- **class WebsiteGenerator**(Document) L11
  - `get_website_properties(self, key=None, default=None)` L18
  - `autoname(self)` L28
  - `onload(self)` L32
  - `validate(self)` L35
  - `set_route(self)` L38
  - `make_route(self)` — Returns the default route. If `route` is specified in DocType it will be L45
  - `scrubbed_title(self)` L54
  - `get_title_field(self)` — return title field from website properties or meta.title_field L57
  - `clear_cache(self)` L70
  - `scrub(self, text)` L74
  - `get_parents(self, context)` — Return breadcrumbs L77
  - `on_update(self)` L81
  - `on_change(self)` L85
  - `on_trash(self)` L90
  - `is_website_published(self)` — Return true if published in website L97
  - `get_condition_field(self)` L104
  - `get_page_info(self)` L112
  - `send_indexing_request(self, operation_type='URL_UPDATED')` — Send indexing request on update/trash operation. L134
  - `allow_website_search_indexing(self)` L151
  - `remove_old_route_from_index(self)` — Remove page from the website index if the route has changed. L154
  - `update_website_search_index(self)` — Update the full test index executed on document change event. L164
