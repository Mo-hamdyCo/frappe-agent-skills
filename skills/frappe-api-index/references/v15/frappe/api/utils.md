# API: utils

### frappe.utils
- `get_fullname(user=None)` — get the full name (first name + last name) of the user from User L48
- `get_email_address(user=None)` — get the email address of the user from User L68
- `get_formatted_email(user, mail=None)` — get Email Address of user formatted as: `John Doe <johndoe@example.com>` L76
- `extract_email_id(email: str)` — fetch only the email part of the Email Address L95
- `validate_phone_number_with_country_code(phone_number: str, fieldname: str | None=None, label: str | None=None)` L102
- `validate_phone_number(phone_number, throw=False)` — Returns True if valid phone number L134
- `validate_name(name, throw=False)` — Returns True if the name is valid L153
- `validate_email_address(email_str, throw=False)` — Validates the email string L172
- `split_emails(txt)` L215
- `validate_url(txt: str, throw: bool=False, valid_schemes: str | Container[str] | None=None)` — Checks whether `txt` has a valid URL string L228
- `has_unsafe_url_scheme(txt: str)` — Return True if `txt` has a scheme that runs code when the URL is opened. L258
- `validate_iban(iban: str, throw: bool=False)` L263
- `is_valid_iban(iban: str)` — Algorithm: https://en.wikipedia.org/wiki/International_Bank_Account_Number#Validating_the_ L273
- `random_string(length: int)` — generate a random string L301
- `has_gravatar(email: str)` — Deprecated: Gravatar integration has been removed. Always returns empty string. L311
- `get_gravatar_url(email: str, default: str='mm')` — Deprecated: Gravatar integration has been removed. Always returns empty string. L317
- `get_gravatar(email: str)` — Return an identicon image (base64) for the given email. L323
- `get_identicon(email: str)` — Return an identicon image (base64) for the given email. L328
- `get_traceback(with_context=False)` — Returns the traceback of the Exception L335
- `log(event, details)` L450
- `dict_to_str(args: dict[str, Any], sep: str='&')` — Converts a dictionary to URL L454
- `list_to_str(seq, sep=', ')` — Convert a sequence into a string using seperator. L461
- `get_defaults(key=None)` — Get dictionary of default values from the defaults, or a value if key is passed L473
- `set_default(key, val)` — Set / add a default value to defaults` L480
- `remove_blanks(d: dict)` — Returns d with empty ('' or None) values stripped. Mutates inplace. L487
- `strip_html_tags(text)` — Remove html tags from text L497
- `get_file_timestamp(fn)` — Returns timestamp of the given file L502
- `make_esc(esc_chars)` — Function generator for Escaping special characters L518
- `esc(s, esc_chars)` — Escape special characters L526
- `unesc(s, esc_chars)` — UnEscape special characters L538
- `execute_in_shell(cmd, verbose=False, low_priority=False, check_exit_code=False)` L548
- `get_path(*path, **kwargs)` L594
- `get_site_base_path()` L601
- `get_site_path(*path)` L605
- `get_files_path(*path, **kwargs)` L609
- `get_bench_path()` L613
- `get_bench_id()` L619
- `get_site_id(site=None)` L623
- `get_backups_path()` L627
- `get_request_site_address(full_address=False)` L631
- `get_site_url(site)` L635
- `encode_dict(d, encoding='utf-8')` L642
- `decode_dict(d, encoding='utf-8')` L650
- `get_site_name(hostname)` L658
- `get_disk_usage()` — get disk usage of files folder L662
- `touch_file(path)` L671
- `get_test_client(use_cookies=True)` — Returns an test instance of the Frappe WSGI L677
- `get_hook_method(hook_name, fallback=None)` L684
- `call_hook_method(hook, *args, **kwargs)` L693
- `is_cli()` — Returns True if current instance is being run via a terminal L701
- `update_progress_bar(txt, i, l, absolute=False)` L711
- `get_html_format(print_path)` L739
- `is_markdown(text)` L756
- `is_a_property(x)` — Get properties (@property, @cached_property) in a controller class L765
- `get_sites(sites_path=None)` L770
- `get_request_session(max_retries=5)` L789
- `markdown(text, sanitize=True, linkify=True)` L802
- `sanitize_email(emails)` L819
- `parse_addr(email_string)` — Return email_id and user_name based on email string L831
- `check_format(email_id)` — Check if email_id is valid. valid email:text@example.com L850
- `get_name_from_email_string(email_string, email_id, name)` L866
- `get_installed_apps_info()` L874
- `get_site_info()` L889
- `parse_json(val)` — Parses json if string else return L941
- `get_db_count(*args)` — Pass a doctype or a series of doctypes to get the count of docs in them L952
- `call(fn, *args, **kwargs)` — Pass a doctype or a series of doctypes to get the count of docs in them L972
- `gzip_compress(data, compresslevel=9)` — Compress data in one shot and return the compressed string. L993
- `gzip_decompress(data)` — Decompress a gzip compressed string in one shot. L1006
- `get_safe_filters(filters)` L1016
- `create_batch(iterable: Iterable, size: int)` — Convert an iterable to multiple batches of constant size of batch_size L1029
- `set_request(**kwargs)` L1044
- `get_html_for_route(route)` L1052
- `get_file_size(path, format=False)` L1060
- `get_build_version()` L1076
- `get_assets_json()` L1085
- `get_bench_relative_path(file_path)` — Fixes paths relative to the bench root directory if exists and returns the absolute path L1109
- `groupby_metric(iterable: dict[str, list], key: str)` — Group records by a metric. L1134
- `get_table_name(table_name: str, wrap_in_backticks: bool=False)` L1159
- `squashify(what)` L1168
- `safe_json_loads(*args)` L1175
- `dictify(arg)` L1189
- `add_user_info(user: str | list[str] | set[str], user_info: dict[str, _UserInfo])` L1207
- `is_git_url(url: str)` L1234
- **class CallbackManager**() L1240
  - `add(self, func: Callable)` — Add a function to queue, functions are executed in order of addition. L1265
  - `run(self)` — Run all functions in queue L1272
  - `reset(self)` L1278
- `get_frappe_version()` L1282
- `get_app_version(app_name: str)` L1286

### frappe.utils.background_jobs
- `get_queues_timeout()` L42
- `enqueue(method: str | Callable, queue: str='default', timeout: int | None=None, event=None, is_async: bool=True, job_name: str | None=None, now: bool=False, enqueue_after_commit: bool=False, *, on_success: Callable | None=None, on_failure: Callable | None=None, at_front: bool=False, job_id: str | None=None, deduplicate=False, **kwargs)` — Enqueue method to be executed using a background worker L59
- `enqueue_doc(doctype, name=None, method=None, queue='default', timeout=300, now=False, **kwargs)` — Enqueue a method to be run on a document L175
- `run_doc_method(doctype, name, doc_method, **kwargs)` L189
- `execute_job(site, method, event, job_name, kwargs, user=None, is_async=True, retry=0)` — Executes job in a worker, performs commit/rollback and logs if there is any error L193
- **class FrappeWorker**(Worker) L271
  - `work(self, *args, **kwargs)` L272
  - `run_maintenance_tasks(self, *args, **kwargs)` — Attempt to start a scheduler in case the worker doing scheduling died. L276
  - `start_frappe_scheduler(self)` L281
- `start_worker(queue: str | None=None, quiet: bool=False, rq_username: str | None=None, rq_password: str | None=None, burst: bool=False, strategy: DequeueStrategy | None=DequeueStrategy.DEFAULT)` — Wrapper to start rq worker. Connects to redis and monitors these queues. L287
- `start_worker_pool(queue: str | None=None, num_workers: int=1, quiet: bool=False, burst: bool=False)` — Start worker pool with specified number of workers. L330
- `get_worker_name(queue)` — When limiting worker to a specific queue, also append queue name to default worker name L386
- `get_jobs(site=None, queue=None, key='method')` — Gets jobs per queue or per site or both L397
- `get_queue_list(queue_list=None, build_queue_name=False)` — Defines possible queues. Also wraps a given queue in a list after validating. L425
- `get_workers(queue=None)` — Returns a list of Worker objects tied to a queue object if queue is passed, else returns a L439
- `get_running_jobs_in_queue(queue)` — Returns a list of Jobs objects that are tied to a queue object and are currently running L447
- `get_queue_args(job: Job)` — Return the arguments `enqueue` stored on the job, or an empty dict when they no longer loa L458
- `get_queue(qtype, is_async=True)` — Returns a Queue object tied to a redis connection L466
- `validate_queue(queue, default_queue_list=None)` L472
- `get_redis_conn(username=None, password=None)` L486
- `get_redis_connection_without_auth()` L528
- `get_queues(connection=None)` — Get all the queues linked to the current bench. L536
- `generate_qname(qtype: str)` — Generate qname by combining bench ID and queue type. L542
- `is_queue_accessible(qobj: Queue)` — Checks whether queue is relate to current bench or not. L552
- `enqueue_test_job()` L558
- `test_job(s)` L562
- `create_job_id(job_id: str)` — Generate unique job id for deduplication L569
- `is_job_enqueued(job_id: str)` L577
- `get_job_status(job_id: str)` — Get RQ job status, returns None if job is not found. L581
- `get_job(job_id: str)` L588
- `set_niceness()` — Background processes should have slightly lower priority than web processes. L598
- `truncate_failed_registry(job, connection, type, value, traceback)` — Ensures that number of failed jobs don't exceed specified limits. L616

### frappe.utils.backups
- **class BackupGenerator**() L34
  - `setup_backup_directory(self)` L92
  - `setup_backup_tables(self)` — Sets self.backup_includes, self.backup_excludes based on passed args L119
  - `site_config_backup_path(self)` L155
  - `get_backup(self, older_than=24, ignore_files=False, force=False)` — Takes a new dump if existing file is old L164
  - `set_backup_file_name(self)` L211
  - `backup_encryption(self)` — Encrypt all the backups created using gpg. L232
  - `get_recent_backup(self, older_than, partial=False)` L258
  - `zip_files(self)` L302
  - `get_summary(self)` L310
  - `print_summary(self)` L338
  - `backup_files(self)` L349
  - `copy_site_config(self)` L375
  - `take_dump(self)` L382
  - `send_email(self)` — Sends the link to backup file located at erpnext/backups L470
  - `add_to_rollback(self, func: Callable)` — Adds the given callable to the rollback CallbackManager stack L496
  - `delete_if_step_fails(self, step: Callable, *paths: str)` — Deletes the given path if the given step fails L506
- `fetch_latest_backups(partial: bool=False)` [W] — Fetches paths of the latest backup taken in the last 30 days L526
- `scheduled_backup(older_than=6, ignore_files=False, backup_path=None, backup_path_db=None, backup_path_files=None, backup_path_private_files=None, backup_path_conf=None, ignore_conf=False, include_doctypes='', exclude_doctypes='', compress=False, force=False, verbose=False, old_backup_metadata=False, rollback_callback=None)` — this function is called from scheduler L548
- `new_backup(older_than=6, ignore_files=False, backup_path=None, backup_path_db=None, backup_path_files=None, backup_path_private_files=None, backup_path_conf=None, ignore_conf=False, include_doctypes='', exclude_doctypes='', compress=False, force=False, verbose=False, old_backup_metadata=False, rollback_callback=None)` L587
- `delete_temp_backups(older_than=23)` — Cleans up the backup_link_path directory by deleting older files L630
- `is_file_old(file_path, older_than=24)` — Checks if file exists and is older than specified hours L644
- `get_backup_path()` L670
- `get_backup_encryption_key()` [W] L675
- `get_or_generate_backup_encryption_key()` L680
- `decrypt_backup(file_path: str, passphrase: str)` L694
- `backup(with_files=False, backup_path_db=None, backup_path_files=None, backup_path_private_files=None, backup_path_conf=None)` — Backup L723

### frappe.utils.bench_helper
- `main()` L17
- `get_app_groups()` — Get all app groups, put them in main group "frappe" since bench is L23
- `get_app_group(app: str)` L33
- `app_group(ctx, site=False, force=False, verbose=False, profile=False)` L43
- `get_sites(site_arg: str)` L49
- `get_app_commands(app: str)` L72
- `get_frappe_commands()` L90
- `get_frappe_help()` L102
- `get_apps()` L106

### frappe.utils.boilerplate
- `make_boilerplate(dest, app_name, no_git=False)` L22
- `is_valid_email(email)` L80
- `is_valid_title(title)` L91
- `get_license_options()` L100
- `get_license_text(license_name: str)` L115
- `copy_from_frappe(rel_path: str, new_app_path: str)` — Copy files from frappe app to new app. L127
- **class PatchCreator**() L234
  - `fetch_user_inputs(self)` L245
  - `create_patch_file(self)` L290

### frappe.utils.caching
- `request_cache(func: Callable)` — Decorator to cache function calls mid-request. Cache is stored in L24
- `site_cache(ttl: int | None=None, maxsize: int | None=None)` — Decorator to cache method calls across requests. The cache is stored in L66
- `redis_cache(ttl: int | None=3600, user: str | bool | None=None, shared: bool=False)` — Decorator to cache method calls and its return values in Redis L135

### frappe.utils.change_log
- `get_change_log(user=None)` L18
- `get_change_log_for_app(app, from_version, to_version)` L60
- `update_last_known_versions()` [W] L90
- `get_versions()` [W] — Get versions of all installed apps. L101
- `get_app_branch(app)` — Return branch of an app. L134
- `get_app_last_commit_ref(app)` L151
- `check_for_update()` L167
- `has_app_update_notifications()` L217
- `parse_latest_non_beta_release(response: list, current_version: Version)` — Parse the response JSON for all the releases and return the latest non prerelease. L221
- `check_release_on_github(owner: str, repo: str, current_version: Version)` — Check the latest release for a repo URL on GitHub. L253
- `security_issues_count(owner: str, repo: str, current_version: Version, target_version: Version)` L274
- `parse_github_url(remote_url: str)` — Parse the remote URL to get the owner and repo name. L317
- `get_source_url(app: str)` — Get the remote URL of the app. L330
- `add_message_to_redis(update_json)` L339
- `show_update_popup()` [W] L349
- `get_pyproject(app: str)` L410

### frappe.utils.commands
- `get_first_party_apps()` — Get list of all apps under orgs: frappe. erpnext from GitHub L5
- `render_table(data)` L17
- `add_line_after(function)` — Adds an extra line to STDOUT after the execution of a function this decorates L23
- `add_line_before(function)` — Adds an extra line to STDOUT before the execution of a function this decorates L34
- `log(message, colour='')` — Coloured log outputs to STDOUT L45
- `warn(message, category=None, stacklevel=3)` L60

### frappe.utils.connections
- `can_connect(sock: socket.socket, address: tuple[str, int] | str, timeout: int | float)` — Check whether we can connect to a socket address. L10
- `is_open(scheme: str, hostname: str | None, port: int | str | None, path: str | None, timeout: int | float=10)` — Check if a service is reachable via socket connection. L33
- `check_database()` L78
- `check_redis(redis_services=None)` L88
- `check_connection(redis_services=None)` L98

### frappe.utils.csvutils
- `escape_formula_injection(value)` — Prefix a leading single quote so spreadsheet apps render, but don't evaluate, formula-like L18
- `unescape_formula_injection(value)` — Reverse escape_formula_injection on the way back in via CSV import. L25
- `read_csv_content_from_attached_file(doc)` L46
- `read_csv_content(fcontent)` L71
- `send_csv_to_client(args: str | dict[str, Any])` [W] L114
- `to_csv(data)` L125
- `build_csv_response(data, filename)` L133
- **class UnicodeWriter**() L139
  - `writerow(self, row)` L145
  - `getvalue(self)` L148
- `check_record(d)` — check for mandatory, select options, dates. these should ideally be in doclist L152
- `import_doc(d, doctype, overwrite, row_idx, submit=False, ignore_links=False)` — import main (non child) document L181
- `getlink(doctype, name)` L208
- `get_csv_content_from_google_sheets(url)` L212
- `validate_google_sheets_url(url)` L247

### frappe.utils.dashboard
- `cache_source(function)` L13
- `generate_and_cache_results(args, function, cache_key, chart)` L38
- `get_dashboards_with_link(docname, doctype)` L74
- `sync_dashboards(app=None)` — Import, overwrite dashboards from `[app]/[app]_dashboard` L85
- `make_records_in_module(app, module)` L97
- `make_records(path, filters=None)` L107

### frappe.utils.data
- **class Weekday**(Enum) L62
- `get_first_day_of_the_week()` L72
- `get_start_of_week_index()` L76
- `is_invalid_date_string(date_string: str)` L80
- `getdate(string_date: Optional['DateTimeLikeObject']=None, parse_day_first: bool=False)` — Converts string date (yyyy-mm-dd) to datetime.date object. L87
- `get_datetime(datetime_str: Optional['DateTimeLikeObject']=None)` L113
- `get_timedelta(time: str | datetime.timedelta | None=None)` — Return `datetime.timedelta` object from string value of a valid time format. L139
- `to_timedelta(time_str: str | datetime.time)` L172
- `add_to_date(date, years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0, as_string: Literal[False]=False, as_datetime: Literal[False]=False)` L187
- `add_to_date(date, years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0, as_string: Literal[False]=False, as_datetime: Literal[True]=True)` L202
- `add_to_date(date, years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0, as_string: Literal[True]=True, as_datetime: bool=False)` L217
- `add_to_date(date: DateTimeLikeObject | None=None, years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0, as_string=False, as_datetime=False)` — Adds `days` to the given date L231
- `add_days(date, days)` L273
- `add_months(date, months)` L277
- `add_years(date, years)` L281
- `date_diff(string_ed_date: DateTimeLikeObject, string_st_date: DateTimeLikeObject)` — Returns the difference between given two dates in days. L285
- `days_diff(string_ed_date: DateTimeLikeObject, string_st_date: DateTimeLikeObject)` — Returns the difference between given two dates in days. L290
- `month_diff(string_ed_date, string_st_date)` L295
- `time_diff(string_ed_date, string_st_date)` L301
- `time_diff_in_seconds(string_ed_date, string_st_date)` L305
- `time_diff_in_hours(string_ed_date, string_st_date)` L309
- `now_datetime()` L313
- `get_timestamp(date)` L318
- `get_eta(from_time, percent_complete)` L322
- `get_system_timezone()` — Return the system timezone. L327
- `convert_utc_to_timezone(utc_timestamp, time_zone)` L332
- `get_datetime_in_timezone(time_zone)` L343
- `convert_utc_to_system_timezone(utc_timestamp)` L348
- `now()` — return current datetime as yyyy-mm-dd hh:mm:ss L353
- `nowdate()` — return current date as yyyy-mm-dd L365
- `today()` L370
- `get_abbr(string: str, max_len: int=2)` L374
- `nowtime()` — return current time in hh:mm L383
- `get_first_day(dt, d_years=0, d_months=0, as_str: Literal[False]=False)` L389
- `get_first_day(dt, d_years=0, d_months=0, as_str: Literal[True]=False)` L393
- `get_first_day(dt, d_years: int=0, d_months: int=0, as_str: bool=False)` — Returns the first day of the month for the date specified by date object L397
- `get_quarter_start(dt, as_str: Literal[False]=False)` L416
- `get_quarter_start(dt, as_str: Literal[True]=False)` L420
- `get_quarter_start(dt, as_str: bool=False)` L423
- `get_first_day_of_week(dt, as_str=False)` L430
- `get_week_start_offset_days(dt)` L436
- `get_normalized_weekday_index(dt)` L446
- `get_year_start(dt, as_str=False)` L451
- `get_last_day_of_week(dt)` L457
- `get_last_day(dt)` — Returns last day of the month using: L462
- `is_last_day_of_the_month(dt)` L470
- `get_quarter_ending(date)` L476
- `get_year_ending(date)` — returns year ending of the given date L491
- `get_time(time_str: str)` L498
- `get_datetime_str(datetime_obj)` L513
- `get_date_str(date_obj)` L519
- `get_time_str(timedelta_obj)` L525
- `get_user_date_format()` — Get the current user date format. The result will be cached. L534
- `get_user_time_format()` — Get the current user time format. The result will be cached. L545
- `format_date(string_date=None, format_string: str | None=None, parse_day_first: bool=False)` — Converts the given string date to :data:`user_date_format` L553
- `format_time(time_string=None, format_string: str | None=None)` — Converts the given string time to :data:`user_time_format` L586
- `format_datetime(datetime_string: DateTimeLikeObject, format_string: str | None=None)` — Converts the given string time to :data:`user_datetime_format` L613
- `format_duration(seconds: float | int, hide_days: bool=False)` — Convert the given duration value in seconds to duration format. L641
- `duration_to_seconds(duration)` — Converts the given duration formatted value to duration value in seconds L676
- `validate_duration_format(duration)` L706
- `get_weekdays()` L713
- `get_weekday(datetime: datetime.datetime | None=None)` L717
- `get_month(datetime: DateTimeLikeObject | None=None)` — Return the month name (e.g. 'January') for the given datetime like object (datetime.date,  L724
- `get_timespan_date_range(timespan: str)` L737
- `global_date_format(date, format='long')` — returns localized date in the form of January 1, 2012 L833
- `has_common(l1: typing.Hashable, l2: typing.Hashable)` — Returns truthy value if there are common elements in lists l1 and l2 L841
- `cast_fieldtype(fieldtype, value, show_warning=True)` L846
- `cast(fieldtype, value=None)` — Cast the value to the Python native object of the Frappe fieldtype provided. L884
- `flt(s: NumericType | str, precision: Literal[0])` L934
- `flt(s: NumericType | str, precision: int | None=None)` L938
- `flt(s: NumericType | str, precision: int | None=None, rounding_method: str | None=None)` — Convert to float (ignoring commas in string) L941
- `cint(s: NumericType | str, default: int=0)` — Convert to integer L976
- `floor(s)` — A number representing the largest integer less than or equal to the specified number L1000
- `ceil(s)` — The smallest integer greater than or equal to the given number L1022
- `cstr(s, encoding='utf-8')` L1044
- `sbool(x: str)` — Converts str object to Boolean if possible. L1048
- `rounded(num, precision=0, rounding_method=None)` — Round according to method set in system setting, defaults to banker's rounding L1072
- `remainder(numerator: NumericType, denominator: NumericType, precision: int=2)` L1170
- `safe_div(numerator: NumericType, denominator: NumericType, precision: int=2)` — SafeMath division that returns zero when divided by zero. L1182
- `round_based_on_smallest_currency_fraction(value, currency, precision=2)` L1196
- `encode(obj, encoding='utf-8')` L1213
- `parse_val(v)` — Converts to simple datatypes from SQL query results L1228
- `fmt_money(amount: str | float | int | None, precision: int | None=None, currency: str | None=None, format: str | None=None)` — Convert to string with commas for thousands, millions etc L1239
- `get_number_format_info(format: str)` L1341
- `money_in_words(number: str | float | int, main_currency: str | None=None, fraction_currency: str | None=None)` — Returns string in words with currency and fraction currency. L1348
- `in_words(integer: int, in_million=True)` — Returns string in words for the given integer. L1430
- `is_html(text: str)` L1447
- `is_image(filepath: str)` L1453
- `get_thumbnail_base64_for_image(src)` L1461
- `image_to_base64(image, extn: str)` L1502
- `pdf_to_base64(filename: str)` L1512
- `strip_html(text: str)` — removes anything enclosed in and including <> L1532
- `escape_html(text: str)` L1537
- `pretty_date(iso_datetime: datetime.datetime | str)` — Return a localized string representation of the delta to the current system time. L1552
- `comma_or(some_list, add_quotes=True)` L1570
- `comma_and(some_list, add_quotes=True)` L1574
- `comma_sep(some_list, pattern, add_quotes=True)` L1578
- `new_line_sep(some_list)` L1595
- `filter_strip_join(some_list: list[str], sep: str)` — given a list, filter None values, strip spaces and join L1610
- `get_url(uri: str | None=None, full_address: bool=False, allow_header_override: bool=True)` — Get app url from request. L1615
- `get_request_host(request: 'Request')` L1674
- `get_host_name_from_request()` L1678
- `url_contains_port(url: str)` L1688
- `get_host_name()` L1693
- `get_link_to_form(doctype: str, name: str, label: str | None=None)` L1697
- `get_link_to_report(name: str, label: str | None=None, report_type: str | None=None, doctype: str | None=None, filters: dict | None=None)` L1704
- `get_absolute_url(doctype: str, name: str)` L1734
- `get_url_to_form(doctype: str, name: str)` L1738
- `get_url_to_list(doctype: str)` L1742
- `get_url_to_report(name, report_type: str | None=None, doctype: str | None=None)` L1746
- `get_url_to_report_with_filters(name, filters, report_type=None, doctype=None)` L1753
- `get_filtered_list_url(doctype: str, docnames: list[str] | None=None)` — Get a filtered list view URL for a doctype with specific document names. L1760
- `get_filtered_list_link(doctype: str, docnames: list[str] | None=None, label: str | None=None)` — Get an HTML link to a filtered list view for a doctype with specific document names. L1777
- `sql_like(value: str, pattern: str)` L1795
- `filter_operator_is(value: str | None, pattern: str)` — Operator `is` can have two values: 'set' or 'not set'. L1809
- `filter_operator_timespan(value: str, pattern: str)` L1828
- `convert_type_for_between_filters(value: DateTimeLikeObject, set_time: datetime.time)` — Expand a date-only bound to a datetime using set_time; leave datetimes as-is. L1836
- `filter_operator_between(value: Any, pattern: list | tuple)` — Return True if value is between pattern[0] and pattern[1] (inclusive). L1852
- `evaluate_filters(doc, filters: dict | list | tuple)` — Returns true if doc matches filters L1884
- `compare(val1: Any, condition: str, val2: Any, fieldtype: str | None=None)` — Compare two values using the specified operator with optional fieldtype casting. L1901
- `get_filter(doctype: str, f: dict | list | tuple, filters_config=None)` — Returns a _dict like L1950
- `make_filter_tuple(doctype, key, value)` — return a filter tuple like [doctype, key, operator, value] L2034
- `make_filter_dict(filters)` — convert this [[doctype, key, operator, value], ..] L2042
- `sanitize_column(column_name: str)` L2053
- `scrub_urls(html: str)` L2105
- `expand_relative_urls(html: str)` L2109
- `quoted(url: str)` L2134
- `quote_urls(html: str)` L2138
- `unique(seq: typing.Sequence['T'])` — use this instead of list(set()) to preserve order of the original list. L2147
- `strip(val: str, chars: str | None=None)` L2156
- `get_string_between(start: str, string: str, end: str)` L2161
- `to_markdown(html: str)` L2170
- `md_to_html(markdown_text: str)` L2181
- `markdown(markdown_text)` L2200
- `is_subset(list_a: list, list_b: list)` — Returns whether list_a is a subset of list_b L2204
- `generate_hash(*args, **kwargs)` L2209
- `sha256_hash(input: str | bytes)` — Return hash of the string using sha256 algorithm. L2213
- `dict_with_keys(dict, keys)` — Returns a new dict with a subset of keys L2220
- `guess_date_format(date_string: str)` L2229
- `validate_json_string(string: str)` L2311
- `get_user_info_for_avatar(user_id: str)` L2324
- `validate_python_code(string: str, fieldname: str | None=None, is_expression: bool=True)` — Validate python code fields by using compile_command to ensure that expression is valid py L2334
- **class UnicodeWithAttrs**(str) L2365
- `format_timedelta(o: datetime.timedelta | str)` L2371
- `parse_timedelta(s: str)` L2391
- `get_job_name(key: str, doctype: str | None=None, doc_name: str | None=None)` L2401
- `get_imaginary_pixel_response()` L2410
- `is_site_link(link: str)` L2423
- `add_trackers_to_url(url: str, source: str, campaign: str, medium: str='email')` L2431
- `attach_expanded_links(doctype: str, docs: list, fields_to_expand: list)` — Expands specified link or dynamic link fields in a list of documents by replacing L2458

### frappe.utils.dateutils
- `user_to_str(date, date_format=None)` L35
- `parse_date(date)` — tries to parse given date to system's format i.e. yyyy-mm-dd. returns a string L48
- `get_user_date_format()` L76
- `datetime_in_user_format(date_time)` L83
- `get_dates_from_timegrain(from_date, to_date, timegrain='Daily')` L93
- `get_from_date_from_timespan(to_date, timespan)` L120
- `get_period(date, interval='Monthly')` L135
- `get_period_beginning(date, timegrain, as_str=True)` L147
- `get_period_ending(date, timegrain)` L159

### frappe.utils.deprecations
- `deprecated(func)` — Decorator to wrap a function/method as deprecated. L11
- `deprecation_warning(message, category=DeprecationWarning, stacklevel=1)` — like warnings.warn but with auto incremented sane stacklevel. L25

### frappe.utils.diff
- `get_version_diff(from_version: int | str, to_version: int | str, fieldname: str='script')` [W] L11
- `version_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L48

### frappe.utils.doctor
- `get_workers()` L10
- `purge_pending_jobs(event=None, site=None, queue=None)` — Purge tasks of the event event type. Passing 'all' will not purge all L15
- `get_jobs_by_queue(site=None)` L45
- `get_pending_jobs(site=None)` L71
- `any_job_pending(site: str)` L84
- `check_number_of_workers()` L99
- `get_running_tasks()` L103
- `doctor(site=None)` — Prints diagnostic information for the scheduler L108
- `pending_jobs(site=None)` L155

### frappe.utils.error
- `log_error(title=None, message=None, reference_doctype=None, reference_name=None, *, defer_insert=False)` — Log error to Error Log L36
- `log_error_snapshot(exception: Exception)` L79
- `get_default_args(func)` — Get default arguments of a function from its signature. L92
- `raise_error_on_no_output(error_message, error_type=None, keep_quiet=None)` — Decorate any function to throw error incase of missing output. L98
- `guess_exception_source(exception: str)` — Attempts to guess source of error based on traceback. L137

### frappe.utils.file_lock
- **class LockTimeoutError**(Exception) L21
- `create_lock(name)` — Creates a file in the /locks folder by the given name. L25
- `lock_exists(name)` — Returns True if lock of the given name exists L40
- `lock_age(name)` — Return time in seconds since lock was created. L45
- `check_lock(path, timeout=600)` L50
- `delete_lock(name)` L58
- `get_lock_path(name)` L67
- `release_document_locks()` — Unlocks all documents that were locked by the current context. L71

### frappe.utils.file_manager
- **class MaxFileSizeReachedError**(frappe.ValidationError) L19
- `safe_b64decode(binary: bytes)` — Adds padding if doesn't already exist before decoding. L23
- `get_file_url(file_data_name)` L37
- `upload()` L42
- `get_file_doc(dt=None, dn=None, folder=None, is_private=None, df=None)` — returns File object (Document) from given parameters or form_dict L74
- `save_uploaded(dt, dn, folder, is_private, df=None)` L98
- `save_url(file_url, filename, dt, dn, folder, is_private, df=None)` L106
- `get_uploaded_content()` L135
- `save_file(fname, content, dt, dn, folder=None, decode=False, is_private=0, df=None)` L148
- `get_file_data_from_hash(content_hash, is_private=0)` L192
- `save_file_on_filesystem(fname, content, content_type=None, is_private=0)` L201
- `get_max_file_size()` L212
- `check_max_file_size(content)` L216
- `write_file(content, fname, is_private=0)` — write file to disk with a random name (to compare) L229
- `remove_all(dt, dn, from_delete=False, delete_permanently=False)` — remove all files in a transaction L249
- `remove_file(fid=None, attached_to_doctype=None, attached_to_name=None, from_delete=False, delete_permanently=False)` — Remove file and File entry L270
- `delete_file_data_content(doc, only_thumbnail=False)` L300
- `delete_file_from_filesystem(doc, only_thumbnail=False)` — Delete file, thumbnail from File document L305
- `delete_file(path)` — Delete file from `public folder` L314
- `get_file(fname)` — Returns [`file_name`, `content`] for given file name `fname` L334
- `get_file_path(file_name)` — Returns file path from given file name L351
- `get_content_hash(content)` L393
- `get_file_name(fname, optional_suffix)` L399
- `add_attachments(doctype: str, name: str | int, attachments: str | list[str])` [W] — Add attachments to the given DocType L415
- `is_safe_path(path: str)` L441

### frappe.utils.fixtures
- `sync_fixtures(app=None)` — Import, overwrite fixtures from `[app]/fixtures` L12
- `import_fixtures(app)` L28
- `import_custom_scripts(app)` — Import custom scripts from `[app]/fixtures/custom_scripts` L47
- `export_fixtures(app=None)` — Export fixtures as JSON to `[app]/fixtures` L63

### frappe.utils.formatters
- `format_value(value, df=None, doc=None, currency=None, translated=False, format=None)` — Format value based on given fieldtype, document reference, currency reference. L26

### frappe.utils.frappecloud
- `on_frappecloud()` — Returns true if running on Frappe Cloud. L6

### frappe.utils.global_search
- `setup_global_search_table()` — Creates __global_search table L19
- `reset()` — Deletes all data in __global_search L27
- `get_doctypes_with_global_search(with_child_tables=True)` — Return doctypes with global search fields L35
- `rebuild_for_doctype(doctype)` — Rebuild entries of doctype's documents in __global_search on change of L66
- `delete_global_search_records_for_doctype(doctype)` L155
- `get_selected_fields(meta, global_search_fields)` L159
- `get_children_data(doctype, meta)` — Get all records from all the child tables of a doctype L172
- `insert_values_for_multiple_docs(all_contents)` L211
- `update_global_search(doc)` — Add values marked with `in_global_search` to L233
- `update_global_search_for_all_web_pages()` L280
- `get_routes_to_index()` L291
- `add_route_to_global_search(route)` L315
- `get_formatted_value(value, field)` — Prepare field from raw data L347
- `sync_global_search()` — Inserts / updates values from `global_search_queue` to __global_search. L362
- `sync_values(values: list)` L394
- `sync_value_in_queue(value)` L416
- `sync_value(value: dict)` — Sync a given document to global search L425
- `delete_for_document(doc)` — Delete the __global_search entry of a document that has L456
- `search(text: str, start: int=0, limit: int=20, doctype: str='')` [W] — Search for given text in __global_search L466
- `web_search(text: str, scope: str | None=None, start: int=0, limit: int=20)` [W guest] — Search for given text in __global_search where published = 1 L535
- `get_distinct_words(text)` L595

### frappe.utils.goal
- `get_monthly_results(goal_doctype: str, goal_field: str, date_col: str, filters: dict, aggregation: str='sum')` — Get monthly aggregation values for given field of doctype L14
- `get_monthly_goal_graph_data(title: str, doctype: str, docname: str, goal_value_field: str, goal_total_field: str, goal_history_field: str, goal_doctype: str, goal_doctype_link: str, goal_field: str, date_field: str, aggregation: str='sum', filters: str | dict | None=None)` [W] — Get month-wise graph data for a doctype based on aggregation values of a field in the goal L55

### frappe.utils.html_utils
- `clean_html(html)` L20
- `clean_email_html(html)` L52
- `clean_script_and_style(html)` L135
- `sanitize_html(html, linkify=False, always_sanitize=False, disallowed_tags=None)` — Sanitize HTML tags, attributes and style to prevent XSS attacks L145
- `is_json(text)` L207
- `get_icon_html(icon, small=False)` L216
- `unescape_html(value)` L234

### frappe.utils.identicon
- **class Identicon**() L20
  - `digest(self, str_)` — Returns a md5 numeric hash L31
  - `calculate(self)` — Creates the identicon. L37
  - `generate(self)` — Save and show calculated identicon L60
  - `base64(self, format='PNG')` — Return the identicon's base64 L69

### frappe.utils.image
- `resize_images(path, maxdim=700)` L11
- `strip_exif_data(content, content_type)` — Strips EXIF from image files which support it. L25
- `optimize_image(content, content_type, max_width=1024, max_height=768, optimize=True, quality=85)` L51

### frappe.utils.inplacevar
- `protected_inplacevar(op, var, expr)` — Do an inplace operation L112

### frappe.utils.install
- `before_install()` L11
- `after_install()` L23
- `create_user_type()` L61
- `install_basic_docs()` L69
- `get_admin_password()` L126
- `before_tests()` L141
- `complete_setup_wizard()` L160
- `add_standard_navbar_items()` L176

### frappe.utils.jinja
- `get_jenv(*, restrict_globals=None)` L8
- `get_template(path)` L52
- `get_email_from_template(name, args)` L56
- `validate_template(html, restrict_globals=None)` — Throws exception if there is a syntax error in the Jinja Template L73
- `render_template(template, context=None, is_path=None, safe_render=True, *, restrict_globals=None)` — Render a template using Jinja L88
- `guess_is_path(template)` L138
- `get_jloader()` L149
- `set_filters(jenv)` L176
- `get_jinja_hooks()` — Returns a tuple of (methods, filters) each containing a dict of method name and method def L191
- `safe_render_flags()` L230

### frappe.utils.jinja_globals
- `resolve_class(*classes)` L5
- `inspect(var, render=True)` L23
- `web_block(template, values=None, **kwargs)` L34
- `web_blocks(blocks)` L40
- `get_dom_id(seed=None)` L92
- `include_script(path, preload=True)` — Get path of bundled script files. L98
- `include_style(path, rtl=None, preload=True)` — Get path of bundled style files. L113
- `bundled_asset(path, rtl=None)` L128
- `is_rtl(rtl=None)` L141

### frappe.utils.lazy_loader
- `lazy_import(name, package=None)` — Import a module lazily. L5

### frappe.utils.legacy_gravatar_cleanup
- **class Action**(Enum) L23
- `get_gravatar_image_fields()` L28
- `should_show_gravatar_deletion_prompt()` L35
- `has_gravatar_image_urls()` L48
- `skip_gravatar_deletion_prompt_if_no_urls()` L55
- `submit_gravatar_deletion_prompt(action: str)` [W] L64
- `delete_gravatar_image_urls()` L85

### frappe.utils.logger
- `get_logger(module=None, with_more_info=False, allow_site=True, filter=None, max_size=100000, file_count=20, stream_only=stream_logging)` — Application Logger for your given module L16
- **class SiteContextFilter**(logging.Filter) L90
  - `filter(self, record)` L93
- `set_log_level(level: Literal['ERROR', 'WARNING', 'WARN', 'INFO', 'DEBUG'])` — Use this method to set log level to something other than the default DEBUG L101
- `sanitized_dict(form_dict)` L107

### frappe.utils.make_random
- `add_random_children(doc: 'Document', fieldname: str, rows, randomize: dict, unique=None)` L16
- `get_random(doctype: str, filters: dict | None=None, doc: bool=False)` L36
- `can_make(doctype: str)` L58
- `how_many(doctype: str)` L62

### frappe.utils.momentjs
- `update(tz, out)` L2
- `get_all_timezones()` L16

### frappe.utils.nestedset
- **class NestedSetRecursionError**(frappe.ValidationError) L24
- **class NestedSetMultipleRootsError**(frappe.ValidationError) L28
- **class NestedSetChildExistsError**(frappe.ValidationError) L32
- **class NestedSetInvalidMergeError**(frappe.ValidationError) L36
- `update_nsm(doc)` L41
- `update_add_node(doc, parent, parent_field)` — insert a new node L67
- `update_move_node(doc: Document, parent_field: str)` L101
- `rebuild_tree(doctype, parent_field=None)` [W] — Call rebuild_node for all root nodes. L168
- `rebuild_node(doctype, parent, left, parent_field)` — reset lft, rgt and recursive call for all children L206
- `validate_loop(doctype, name, lft, rgt)` — check if item not an ancestor (loop) L234
- `remove_subtree(doctype: str, name: str, throw=True)` — Remove doc and all its children. L240
- **class NestedSet**(Document) L267
  - `after_insert(self)` L272
  - `on_update(self)` L285
  - `on_trash(self, allow_root_deletion=False)` — Runs on deletion of a document/node L289
  - `validate_if_child_exists(self)` L316
  - `before_rename(self, olddn, newdn, merge=False, group_fname='is_group')` L323
  - `after_rename(self, olddn, newdn, merge=False)` L332
  - `validate_one_root(self)` L349
  - `get_root_node_count(self)` L354
  - `validate_ledger(self, group_identifier='is_group')` L357
  - `get_ancestors(self)` L364
  - `get_parent(self)` — Return the parent Document. L367
  - `get_children(self)` — Return a generator that yields child Documents. L373
- `get_root_of(doctype)` — Get root element of a DocType with a tree structure L380
- `get_ancestors_of(doctype, name, order_by='lft desc', limit=None)` — Get ancestor elements of a DocType with a tree structure L394
- `get_descendants_of(doctype, name, order_by='lft desc', limit=None, ignore_permissions=False)` — Return descendants of the current record L408

### frappe.utils.oauth
- **class SignupDisabledError**(frappe.PermissionError) L19
- `build_oauth_url(base_url: str, url: str | None=None)` — Build a complete OAuth authorization URL. L22
- `get_oauth2_providers()` L48
- `get_oauth_keys(provider: str)` — get client_id and client_secret from database or conf L82
- `create_oauth_state(redirect_to: str | None)` — Create a single-use token referencing this login attempt's `redirect_to`. L97
- `consume_oauth_state(state: str)` — Look up and invalidate the redirect_to stored for this login attempt. L107
- `get_oauth2_authorize_url(provider: str, redirect_to: str)` L120
- `get_oauth2_flow(provider: str)` L138
- `get_redirect_uri(provider: str)` L153
- `login_via_oauth2(provider: str, code: str, state: str, decoder: Callable | None=None)` L167
- `login_via_oauth2_id_token(provider: str, code: str, state: str, decoder: Callable | None=None)` L172
- `get_info_via_oauth(provider: str, code: str, decoder: Callable | None=None, id_token: bool=False)` L177
- `login_oauth_user(data: dict | str, *, provider: str | None=None, state: str, generate_login_token: bool=False)` L220
- `get_user_record(user: str, data: dict, provider: str)` L280
- `update_oauth_user(user: str, data: dict, provider: str)` L314
- `get_first_name(data: dict)` L355
- `get_last_name(data: dict)` L359
- `get_email(data: dict)` L363
- `redirect_post_login(desk_user: bool, redirect_to: str | None=None, provider: str | None=None)` L367

### frappe.utils.password
- `get_decrypted_password(doctype, name, fieldname='password', raise_exception=True)` L24
- `set_encrypted_password(doctype, name, pwd, fieldname='password')` L52
- `remove_encrypted_password(doctype, name, fieldname='password')` L74
- `check_password(user, pwd, doctype='User', fieldname='password', delete_tracker_cache=True)` — Checks if user and password are correct, else raises frappe.AuthenticationError L78
- `delete_login_failed_cache(user)` L111
- `update_password(user, pwd, doctype='User', fieldname='password', logout_all_sessions=False)` — Update the password for the User L117
- `delete_all_passwords_for(doctype, name)` L156
- `rename_password(doctype, old_name, new_name)` L164
- `rename_password_field(doctype, old_fieldname, new_fieldname)` L171
- `create_auth_table()` L177
- `encrypt(txt, encryption_key=None)` L182
- `decrypt(txt, encryption_key=None, key: str | None=None)` L194
- `get_encryption_key()` L216
- `get_password_reset_limit()` L227

### frappe.utils.password_strength
- `test_password_strength(password, user_inputs=None)` — Wrapper around zxcvbn.password_strength L11
- `get_feedback(score, sequence)` — Returns the feedback dictionary consisting of ("warning","suggestions") for the given sequ L40
- `get_match_feedback(match, is_sole_match)` — Returns feedback as a dictionary for a certain match L70
- `get_dictionary_match_feedback(match, is_sole_match)` — Returns feedback for a match that is found in a dictionary L143

### frappe.utils.pdf
- **class FrappePDFKit**(OriginalPDFKit) L34
  - `handle_error(exit_code, stderr)` L45
- `pdf_header_html(soup, head, content, styles, html_id, css, path=None)` L57
- `pdf_body_html(template, args, **kwargs)` L74
- `pdf_footer_html(soup, head, content, styles, html_id, css, path=None)` L104
- `get_pdf(html, options=None, output: PdfWriter | None=None, smart_shrinking: bool=False)` — Render `html` to PDF. L110
- `get_file_data_from_writer(writer_obj)` L170
- `prepare_options(html, options)` L213
- `get_cookie_options()` L260
- `read_options_from_html(html)` L277
- `get_print_format_styles(soup: BeautifulSoup)` — Get styles purely on class 'print-format'. L302
- `inline_private_images(html)` L340
- `prepare_header_footer(soup: BeautifulSoup)` L368
- `cleanup(options)` L416
- `toggle_visible_pdf(soup)` L422
- `is_wkhtmltopdf_valid()` [W] L434
- `get_wkhtmltopdf_version()` L442
- `pdf_contains_js(file_content: bytes)` — Check if a PDF file contains JavaScript. L456

### frappe.utils.print_format
- `download_multi_pdf(doctype: str | dict[str, list[str]], name: str | list[str], format: str | None=None, no_letterhead: bool=False, letterhead: str | None=None, options: str | None=None)` [W] — Calls _download_multi_pdf with the given parameters and returns the response L29
- `download_multi_pdf_async(doctype: str | dict[str, list[str]], name: str | list[str], format: str | None=None, no_letterhead: bool=False, letterhead: str | None=None, options: str | None=None)` [W] — Calls _download_multi_pdf with the given parameters in a background job, returns task ID L44
- `read_multi_pdf(output: PdfWriter)` L230
- `download_pdf(doctype: str, name: str, format: str | None=None, doc: Document | None=None, no_letterhead: bool | int=0, language: str | None=None, letterhead: str | None=None, pdf_generator: Literal['wkhtmltopdf', 'chrome'] | None=None)` [W guest] L237
- `report_to_pdf(html: str, orientation: str='Landscape')` [W] L268
- `render_letterhead_for_print(letterhead: str | None=None, doc: dict | str | None=None)` [W] — Render letterhead HTML (header/footer) with Jinja for report printing. L283
- `print_by_server(doctype: str, name: str | int, printer_setting: str, print_format: str | None=None, doc: Document | None=None, no_letterhead: bool | int=0, file_path: str | None=None)` [W] L329

### frappe.utils.print_utils
- `get_print(doctype=None, name=None, print_format=None, style=None, as_pdf=False, doc=None, output=None, no_letterhead=0, password=None, pdf_options=None, letterhead=None, pdf_generator: Literal['wkhtmltopdf', 'chrome'] | None=None)` — Get Print Format for given document. L6

### frappe.utils.redis_queue
- **class RedisQueue**() L7
  - `add_user(self, username, password=None)` — Create or update the user. L11
  - `get_connection(cls, username=None, password=None)` L19
  - `new(cls, username='default', password=None)` L39
  - `set_admin_password(cls, cur_password=None, new_password=None, reset_passwords=False)` L43
  - `get_new_user_settings(cls, username, password)` L51
  - `get_acl_key_rules(cls, include_key_prefix=False)` — FIXME: Find better way L62
  - `get_acl_command_rules(cls)` L70
  - `gen_acl_list(cls, set_admin_password=False)` — Generate list of ACL users needed for this branch. L74

### frappe.utils.redis_wrapper
- **class RedisearchWrapper**(Search) L13
  - `sugadd(self, key, *suggestions, **kwargs)` L14
  - `suglen(self, key)` L17
  - `sugdel(self, key, string)` L20
  - `sugget(self, key, *args, **kwargs)` L23
- **class RedisWrapper**(redis.Redis) L27
  - `connected(self)` L30
  - `make_key(self, key, user=None, shared=False)` L41
  - `set_value(self, key, val, user=None, expires_in_sec=None, shared=False)` — Sets cache value. L52
  - `get_value(self, key, generator=None, user=None, expires=False, shared=False)` — Returns cache value. If not found and generator function is L74
  - `get_all(self, key)` L109
  - `get_keys(self, key)` — Return keys starting with `key`. L116
  - `delete_keys(self, key)` — Delete keys with wildcard `*`. L126
  - `delete_key(self, *args, **kwargs)` L130
  - `delete_value(self, keys, user=None, make_keys=True, shared=False)` — Delete value, list of values. L133
  - `lpush(self, key, value)` L153
  - `rpush(self, key, value)` L156
  - `lpop(self, key)` L159
  - `rpop(self, key)` L162
  - `llen(self, key)` L165
  - `lrange(self, key, start, stop)` L168
  - `ltrim(self, key, start, stop)` L171
  - `hset(self, name: str, key: str, value, shared: bool=False, *args, **kwargs)` L174
  - `hexists(self, name: str, key: str, shared: bool=False)` L197
  - `exists(self, *names: str, user=None, shared=None)` L206
  - `hgetall(self, name)` L214
  - `hget(self, name, key, generator=None, shared=False)` L218
  - `hdel(self, name, key, shared=False)` L245
  - `hdel_keys(self, name_starts_with, key)` — Delete hash names with wildcard `*` and key L256
  - `hkeys(self, name)` L262
  - `sadd(self, name, *values)` — Add a member/members to a given set L268
  - `srem(self, name, *values)` — Remove a specific member/list of members from the set L272
  - `sismember(self, name, value)` — Returns True or False based on if a given value is present in the set L276
  - `spop(self, name)` — Removes and returns a random member from the set L280
  - `srandmember(self, name, count=None)` — Returns a random member from the set L284
  - `smembers(self, name)` — Return all members of the set L288
  - `ft(self, index_name='idx')` L292
- `setup_cache()` L296
- `get_sentinel_connection(sentinels: list[tuple[str, int]], sentinel_username=None, sentinel_password=None, master_username=None, master_password=None)` L314

### frappe.utils.response
- `report_error(status_code)` — Build error. Show traceback in developer mode L33
- `is_traceback_allowed()` L72
- `build_response(response_type=None)` L93
- `as_csv()` L111
- `as_txt()` L121
- `as_raw()` L131
- `as_json()` L148
- `as_pdf()` L161
- `as_binary()` L170
- `make_logs()` — make strings for msgprint and errprint L180
- `json_handler(obj)` — serialize non-serializable data for json L222
- `as_page()` — print web page L263
- `redirect()` L270
- `download_backup(path)` L274
- `download_private_file(path: str)` — Checks permissions and sends back private file L293
- `send_private_file(path: str)` L326
- `handle_session_stopped()` L360

### frappe.utils.safe_exec
- **class ServerScriptNotEnabled**(frappe.PermissionError) L41
- **class NamespaceDict**(frappe._dict) L53
- **class FrappeTransformer**(RestrictingNodeTransformer) L67
  - `check_name(self, node, name, *args, **kwargs)` L68
- **class FrappePrintCollector**(PrintCollector) L75
- `is_safe_exec_enabled()` L85
- `is_render_exec_enabled()` L90
- `safe_exec(script: str, _globals: dict | None=None, _locals: dict | None=None, *, restrict_commit_rollback: bool=False, script_filename: str | None=None)` L94
- `safe_eval(code, eval_globals=None, eval_locals=None)` L134
- `expression_safe_globals()` L154
- `safe_exec_flags()` L168
- **class SafeDoc**(frappe._dict) L181
  - `meta(self)` L199
  - `get_formatted(self, fieldname, doc=None, currency=None, absolute_value=False, translated=False, format=None)` L206
  - `get_label_from_fieldname(self, fieldname)` L247
  - `in_format_data(self, fieldname)` L252
  - `is_print_hide(self, fieldname, df=None, for_print=True)` L259
- `get_doc_as_dict(*args, **kwargs)` L280
- `safer_get_last_doc(*args, **kwargs)` L284
- `safer_get_cached_doc(*args, **kwargs)` L288
- `remove_unsafe_fields(fields)` L292
- `safe_get_list(*args, **kwargs)` L296
- `safe_get_all(*args, **kwargs)` L312
- `safer_get_meta(doctype, cached=True)` L320
- `safer_log_error(title=None, message=None, reference_doctype=None, reference_name=None, *, defer_insert=False)` L328
- `safer_get_visible_columns(data, _table_meta, df)` L347
- `safe_get_value(*args, **kwargs)` L357
- `safe_get_single_value(*args, **kwargs)` L362
- `safe_render_template(*args, **kwargs)` L366
- `make_safe_get_request(url: str, **kwargs)` L374
- `render_safe_globals()` — Safer subset of globals for rendering ops. L405
- `exec_safe_globals()` — Safer subset of globals for exec. ops. L538
- `get_keys_for_autocomplete(key: str, value: Any, prefix: str='', offset: int=0, meta: str='ctx', depth: int=0, max_depth: int | None=None)` L595
- `is_job_queued(job_name, queue='default')` — :param job_name: used to identify a queued job, usually dotted path to function L641
- `safe_enqueue(function, **kwargs)` — Enqueue function to be executed using a background worker L652
- `call_whitelisted_function(function, **kwargs)` — Executes a whitelisted function or Server Script of type API L664
- `run_script(script, **kwargs)` — run another server script L670
- `call_with_form_dict(function, kwargs)` L676
- `get_python_builtins()` L697
- `get_hooks(hook: str | None=None, default=None, app_name: str | None=None)` — Get hooks via `app/hooks.py` L718
- `read_sql(query, *args, **kwargs)` — a wrapper for frappe.db.sql to allow reads L729
- `check_safe_sql_query(query: str, throw: bool=True)` L736
- `add_data_utils(data)` L888
- `add_module_properties(module, data, filter_method)` L894

### frappe.utils.scheduler
- `cprint(*args, **kwargs)` — Prints only if called from STDOUT L27
- `start_scheduler()` — Run enqueue_events_for_all_sites based on scheduler tick. L36
- `is_schduler_process_running()` — Checks if any other process is holding the lock. L61
- `enqueue_events_for_all_sites()` — Loop through sites and enqueue events that are not already queued L76
- `enqueue_events_for_site(site: str)` L92
- `enqueue_events(site: str)` L114
- `is_scheduler_inactive(verbose=True)` L132
- `is_scheduler_disabled(verbose=True)` L149
- `toggle_scheduler(enable)` L164
- `enable_scheduler()` L168
- `disable_scheduler()` L172
- `schedule_jobs_based_on_activity(check_time=None)` — Returns True for active sites defined by Activity Log L177
- `is_dormant(check_time=None)` L198
- `activate_scheduler()` [W] L226
- `get_scheduler_status()` [W] L241
- `get_scheduler_tick()` L247

### frappe.utils.sentry
- **class FrappeIntegration**(Integration) L19
  - `setup_once()` L23
- `set_scope(scope)` L50
- `set_sentry_context()` L85
- `before_send(event, hint)` L94
- `capture_exception(message: str | None=None)` — Function to upload exception data to entry L100

### frappe.utils.synchronization
- `filelock(lock_name: str, *, timeout=30, is_global=False)` — Create a lockfile to prevent concurrent operations acrosss processes. L18

### frappe.utils.telemetry
- `add_bootinfo(bootinfo)` L23
- `capture(event, app, **kwargs)` L38
- `site_age()` L47

### frappe.utils.telemetry.posthog
- `is_enabled()` L13
- `init_telemetry()` — Init posthog for server side telemetry. L21
- `flush_telemetry()` L45
- `capture(event, app, **kwargs)` L51
- `capture_doc(doc, action)` L58

### frappe.utils.telemetry.pulse.app_heartbeat_event
- `capture_app_heartbeat(app)` L7
- `should_capture()` L24

### frappe.utils.telemetry.pulse.client
- `is_enabled()` [W] L17
- `boot_config()` [W guest] — Telemetry config for frappe-ui apps, which fetch it since they can't read desk's boot. L27
- `capture(event_name: str, site: str | None=None, app: str | None=None, user: str | None=None, captured_at: str | None=None, properties: dict[str, Any] | None=None, interval: int | str | None=None)` [W] L51
- `bulk_capture(events: str | list[dict[str, Any]])` [W] L81
- `send_queued_events()` L100
- `post(events)` L108
- **class EventQueue**() L143
  - `length(self)` L150
  - `add(self, event, interval=None)` L153
  - `batch_process(self, fn, batch_size=100, max_batches=10, max_retries=3, backoff_seconds=1)` L188
  - `collect(self, batch_size=100)` L213
  - `get_events(self, limit=20)` L235
  - `get_last_sent_events(self, limit=20)` L246
- `get_debug_info(fetch_events: int | str | bool | None=None, fetch_rate_limited_events: int | str | bool | None=None)` [W] L262

### frappe.utils.telemetry.pulse.utils
- `anonymize_user(user)` — Create consistent anonymous ID from user email. L7
- `parse_interval(interval)` — Parse interval string or integer into seconds. L26
- `utc_iso()` L81
- `ensure_http(url: str)` L85

### frappe.utils.testutils
- `add_custom_field(doctype, fieldname, fieldtype='Data', options=None)` L6
- `clear_custom_fields(doctype)` L18

### frappe.utils.typing_validations
- `validate_argument_types(func: Callable, apply_condition: Callable=lambda: True)` L21
- `qualified_name(obj)` — Return the qualified name (e.g. package.module.Type) for the given object. L37
- `raise_type_error(arg_name: str, arg_type: type, arg_value: object, current_exception: Exception | None=None)` — Raise a TypeError with a message that includes the name of the argument, the expected type L56
- `TypeAdapter(type_)` L71
- `transform_parameter_types(func: Callable, args: tuple, kwargs: dict)` — Validate the types of the arguments passed to a function with the type annotations L82

### frappe.utils.user
- **class UserPermissions**() L20
  - `setup_user(self)` L48
  - `get_roles(self)` — get list of roles L67
  - `build_doctype_map(self)` — build map of special doctype properties L73
  - `build_perm_map(self)` — build map of permissions at level 0 L95
  - `build_permissions(self)` — build lists of what the user can read / write / create L108
  - `get_defaults(self)` L193
  - `get_can_read(self)` — return list of doctypes that the user can read L204
  - `load_user(self)` L210
  - `get_all_reports(self)` L270
- `get_user_fullname(user: str)` L274
- `get_fullname_and_avatar(user: str)` L286
- `get_system_managers(only_name: bool=False)` — returns all system manager's user details L299
- `add_role(user: str, role: str)` L331
- `add_system_manager(email: str, first_name: str | None=None, last_name: str | None=None, send_welcome_email: bool=False, password: str | None=None)` L335
- `get_enabled_system_users()` L374
- `is_website_user(username: str | None=None)` L386
- `is_system_user(username: str | None=None)` L390
- `get_users()` L404
- `get_users_with_role(role: str)` L419

### frappe.utils.verified_command
- `get_signed_params(params)` — Sign a url by appending `&_signature=xxxxx` to given params (string or dict). L12
- `get_secret()` L23
- `verify_request()` — Verify if the incoming signed request if it is correct. L29
- `get_url(cmd, params, nonce=None, secret=None)` L59
- `get_signature(params, nonce, secret=None)` L67
- `verify_using_doc(doc, signature, cmd)` L78
- `get_url_using_doc(doc, cmd)` L83

### frappe.utils.weasyprint
- `download_pdf(doctype: str, name: str | int, print_format: str, letterhead: str | None=None)` [W] L11
- `get_html(doctype, name, print_format, letterhead=None)` L22
- **class PrintFormatGenerator**() L29
  - `build_context(self)` L60
  - `get_html_preview(self)` L83
  - `get_main_html(self)` L89
  - `get_header_footer_html(self)` L93
  - `render_pdf(self)` — Returns L101
  - `get_layout(self, print_format)` L193
  - `set_field_renderers(self, layout)` L199
  - `process_margin_texts(self, layout)` L210
  - `get_element(boxes, element)` — Given a set of boxes representing the elements of a PDF page in a DOM-like way, find the L227
- `import_weasyprint()` L240

### frappe.utils.xlsxutils
- `get_excel_date_format()` L24
- `make_xlsx(data, sheet_name, wb=None, column_widths=None)` L35
- `handle_html(data)` L87
- `read_xlsx_file_from_attached_file(file_url=None, fcontent=None, filepath=None, *, read_only=False)` L109
- `read_xls_file_from_attached_file(content)` L130
- `build_xlsx_response(data, filename)` L137
