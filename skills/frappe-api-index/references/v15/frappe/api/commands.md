# API: commands

### frappe.commands
- `pass_context(f)` L20
- `get_site(context, raise_err=True)` L53
- `popen(command, *args, **kwargs)` L62
- `call_command(cmd, context)` L102
- `get_commands()` L106

### frappe.commands.gettext
- `generate_pot_file(context, app: str | None=None)` L10
- `compile_translations(context, app: str | None=None, locale: str | None=None, force=False)` L29
- `csv_to_po(context, app: str | None=None, locale: str | None=None)` L42
- `update_po_files(context, app: str | None=None, locale: str | None=None)` L59
- `create_po_file(context, locale: str, app: str | None=None)` — Create PO file for lang code L72
- `update_csv_from_po(app: str, locale: str | None=None)` — Add missing translations from PO file to CSV file. L85
- `connect_to_site(site)` L101

### frappe.commands.redis_utils
- `create_rq_users(set_admin_password=False, use_rq_auth=False)` — Create Redis Queue users and add to acl and app configs. L16

### frappe.commands.scheduler
- `trigger_scheduler_event(context, event)` L13
- `enable_scheduler(context)` — Enable scheduler L38
- `disable_scheduler(context)` — Disable scheduler L57
- `scheduler(context, state: str, format: str, verbose: bool=False, site: str | None=None)` — Control scheduler state. L80
- `set_maintenance_mode(context, state, site=None)` — Put the site in maintenance mode for upgrades. L114
- `doctor(context, site=None)` — Get diagnostic info about background workers L132
- `show_pending_jobs(context, site=None)` — Get diagnostic info about background jobs L144
- `purge_jobs(site=None, queue=None, event=None)` — Purge any pending periodic tasks, if event option is not given, it will purge everything f L165
- `start_scheduler()` — Start scheduler process which is responsible for enqueueing the scheduled job types. L175
- `start_worker(queue, quiet=False, rq_username=None, rq_password=None, burst=False, strategy=None)` — Start a background worker L201
- `start_worker_pool(queue, quiet=False, num_workers=2, burst=False)` — Start a pool of background workers L224
- `ready_for_migration(context, site=None)` L234

### frappe.commands.site
- `new_site(site, db_root_username=None, db_root_password=None, admin_password=None, verbose=False, source_sql=None, force=None, no_mariadb_socket=False, mariadb_user_host_login_scope=False, install_app=None, db_name=None, db_password=None, db_type=None, db_socket=None, db_host=None, db_port=None, set_default=False, setup_db=True)` — Create a new site L66
- `restore(context, sql_file_path, encryption_key=None, non_interactive=False, db_root_username=None, db_root_password=None, db_name=None, verbose=None, install_app=None, admin_password=None, force=None, with_public_files=None, with_private_files=None)` — Restore site database from an sql file L172
- `restore_backup(sql_file_path: str, site, db_root_username, db_root_password, verbose, install_app, admin_password, force)` L308
- `partial_restore(context, sql_file_path, verbose, encryption_key=None, non_interactive=False)` L378
- `reinstall(context, admin_password=None, db_root_username=None, db_root_password=None, yes=False)` — Reinstall site ie. wipe all data and start over L460
- `install_app(context, apps, force=False)` — Install a new app to site, supports multiple apps L511
- `list_apps(context, format)` — List apps in site. L549
- `add_db_index(context, doctype, column)` — Adds a new DB index and creates a property setter to persist it. L595
- `describe_database_table(context, doctype, column)` — Describes various statistics about the table. L619
- `add_system_manager(context, email, first_name, last_name, send_welcome_email, password)` — Add a new system manager to a site L656
- `add_user_for_sites(context, email, first_name, last_name, user_type, send_welcome_email, password, add_role)` — Add user to a site L681
- `disable_user(context, email)` — Disable a user account on site. L702
- `migrate(context, skip_failing=False, skip_search_index=False)` — Run patches, sync schema and rebuild files/translations L717
- `migrate_to()` — Migrates site to the specified provider L736
- `run_patch(context, module, force)` — Run a particular patch L747
- `reload_doc(context, module, doctype, docname)` — Reload schema for a DocType L767
- `reload_doctype(context, doctype)` — Reload schema for a DocType L784
- `add_to_hosts(context)` — Add site to hosts L800
- `use(site, sites_path='.')` L815
- `backup(context, with_files=False, backup_path=None, backup_path_db=None, backup_path_files=None, backup_path_private_files=None, backup_path_conf=None, ignore_backup_conf=False, verbose=False, compress=False, include='', exclude='', old_backup_metadata=False)` — Backup L859
- `remove_from_installed_apps(context, app)` — Remove app from site's installed-apps list L939
- `uninstall(context, app, dry_run, yes, no_backup, force)` — Remove app and linked modules from site L968
- `drop_site(site, db_root_username='root', db_root_password=None, archived_sites_path=None, force=False, no_backup=False)` — Remove a site from database and filesystem. L1003
- `move(dest_dir, site)` L1061
- `set_password(context, user, password=None, logout_all_sessions=False)` — Set password for a user on a site L1087
- `set_admin_password(context, admin_password=None, logout_all_sessions=False)` — Set Administrator password for a site L1100
- `set_user_password(site, user, password, logout_all_sessions=False)` L1109
- `set_last_active_for_user(context, user=None)` — Set users last active date to current datetime L1133
- `publish_realtime(context, event, message, room, user, doctype, docname, after_commit)` — Publish realtime event from bench L1162
- `browse(context, site, user: str | None=None, session_end: str | None=None, user_for_audit: str | None=None)` — Opens the site on web browser L1196
- `start_recording(context)` — Start Frappe Recorder. L1239
- `stop_recording(context)` — Stop Frappe Recorder. L1253
- `start_ngrok(context, bind_tls, use_default_authtoken)` — Start a ngrok tunnel to your local development server. L1274
- `build_search_index(context)` — Rebuild search index used by global search. L1309
- `clear_log_table(context, doctype, days, no_backup)` — If any logtype table grows too large then clearing it with DELETE query L1331
- `trim_database(context, dry_run, format, no_backup, yes=False)` — Remove database tables for deleted DocTypes. L1384
- `get_standard_tables()` L1459
- `trim_tables(context, dry_run, format, no_backup)` — Remove columns from tables where fields are deleted from doctypes. L1487
- `handle_data(data: dict, format='json')` L1515
- `add_new_user(email, first_name=None, last_name=None, user_type='System User', send_welcome_email=False, password=None, role=None)` L1527
- `ensure_app_not_frappe(app: str)` — Ensure that the app name passed is not 'frappe' L1556

### frappe.commands.translate
- `build_message_files(context)` — Build message files for translation L10
- `new_language(context, lang_code, app)` — Create lang-code.csv for given app L29
- `get_untranslated(context, lang, untranslated_file, app='_ALL_APPS', all=None)` — Get untranslated strings for language L51
- `update_translations(context, lang, untranslated_file, translated_file, app='_ALL_APPS')` — Update translated strings L70
- `import_translations(context, lang, path)` — Update translated strings L87
- `migrate_translations(context, source_app, target_app)` — Migrate target-app-specific translations from source-app to target-app L104

### frappe.commands.utils
- `build(app=None, apps=None, hard_link=False, production=False, verbose=False, force=False, save_metafiles=False)` — Compile JS and CSS source files L46
- `run_after_build_hook(built_apps: list[str])` — Run build hooks after assets are built. L101
- `watch(apps=None)` — Watch and compile JS and CSS files as and when they change L126
- `clear_cache(context)` — Clear cache, doctype cache and defaults L136
- `clear_website_cache(context)` — Clear website cache L155
- `destroy_all_sessions(context, reason=None)` — Clear sessions of all users (logs them out) L173
- `show_config(context, format)` — Print configuration file to STDOUT in speified format L192
- `reset_perms(context)` — Reset permissions for all doctypes L242
- `execute(context, method, args=None, kwargs=None, profile=False)` — Execute a function L268
- `add_to_email_queue(context, email_path)` — Add an email to the Email Queue L326
- `export_doc(context, doctype, docname)` — Export a single document to csv L345
- `export_json(context, doctype, path, name=None)` — Export doclist as json to the given path, use '-' as name for Singles. L365
- `export_csv(context, doctype, path)` — Export data import template with data for DocType L384
- `export_fixtures(context, app=None)` — Export fixtures L402
- `import_doc(context, path, force=False)` — Import (insert/update) doclist. If the argument is a directory, all files ending with .jso L420
- `data_import(context, file_path, doctype, import_type=None, submit_after_import=False, mute_emails=True)` — Import documents in bulk from CSV or XLSX using data import L462
- `bulk_rename(context, doctype, path)` — Rename multiple records via CSV file L478
- `database(context, extra_args)` — Enter into the Database console for given site. L499
- `mariadb(context, extra_args)` — Enter into mariadb console for a given site. L511
- `postgres(context, extra_args)` — Enter into postgres console for a given site. L524
- `jupyter(context)` — Start an interactive jupyter notebook L562
- `store_logs(terminal: 'InteractiveShellEmbed')` L613
- `console(context, autoreload=False)` — Start ipython console for a site L628
- `transform_database(context, table, engine, row_format, failfast)` — Transform site database through given parameters L694
- `run_tests(context, app=None, module=None, doctype=None, module_def=None, test=(), profile=False, coverage=False, junit_xml_output=False, doctype_list_path=None, skip_test_records=False, skip_before_tests=False, failfast=False, case=None)` — Run python unit-tests L779
- `run_parallel_tests(context, app, build_number, total_builds, with_coverage=False, use_orchestrator=False, dry_run=False)` L847
- `run_ui_tests(context, app, headless=False, browser=None, parallel_site=(), runnerargs=None, spec=None, parallel=False, with_coverage=False, ci_build_id=None)` — Run UI tests with Playwright, or with Cypress for apps that still have a cypress config L938
- `serve(context, port=None, profile=False, proxy=False, no_reload=False, no_threading=False, sites_path='.', site=None, with_coverage=False)` — Start development web server L1091
- `request(context, args=None, path=None)` — Run a request as an admin L1129
- `make_app(destination, app_name, no_git=False)` — Creates a boilerplate app L1167
- `create_patch()` — Creates a new patch interactively L1183
- `set_config(context, key, value, global_=False, parse=False)` — Insert/Update a value in site_config.json L1198
- `get_version(output)` — Show the versions of all the installed apps. L1229
- `rebuild_global_search(context, static_pages=False)` — Setup help table in the current site (called after migrate) L1274
