# API: handler

### frappe.handler
- `handle()` — handle request L49
- `execute_cmd(cmd, from_async=False)` — execute a request as python module L68
- `run_server_script(server_script)` L92
- `is_valid_http_method(method)` L102
- `throw_permission_error()` L116
- `logout()` [W guest] L121
- `web_logout()` [W guest] L127
- `uploadfile()` [W] L136
- `upload_file()` [W guest] L179
- `check_write_permission(doctype: str | None=None, name: str | None=None)` L271
- `download_file(file_url: str)` [W guest] — Download file using token and REST API. Valid session or L291
- `get_attr(cmd)` — get method object from cmd L309
- `run_doc_method(method, docs=None, dt=None, dn=None, arg=None, args=None)` — run a whitelisted controller method L321
