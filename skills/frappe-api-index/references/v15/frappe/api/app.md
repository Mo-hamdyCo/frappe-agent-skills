# API: app

### frappe.app
- `get_after_response_callbacks()` — Yield default callbacks, then any deferred during the request, in order of addition. L84
- `run_after_response_callbacks()` — Run all after-response callbacks. L101
- `after_response_wrapper(app)` — Wrap a WSGI application to call after_response hooks after we have responded. L116
- `application(request: Request)` L136
- `run_after_request_hooks(request, response)` L206
- `init_request(request)` L214
- `setup_read_only_mode()` — During maintenance_mode reads to DB can still be performed to reduce downtime. This L249
- `log_request(request, response)` L267
- `process_response(response)` L284
- `set_cors_headers(response)` L304
- `make_form_dict(request: Request)` L339
- `handle_exception(e)` L361
- `sync_database(rollback: bool)` L451
- `serve(port=8000, profile=False, no_reload=False, no_threading=False, site=None, sites_path='.', proxy=False)` L516
- `application_with_statics()` L562
