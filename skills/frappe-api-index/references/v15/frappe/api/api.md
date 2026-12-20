# API: api

### frappe.api
- **class ApiVersion**(StrEnum) L18
- `handle(request: Request)` — Entry point for `/api` methods. L23
- `get_api_version()` L92

### frappe.api.v1
- `document_list(doctype: str)` L11
- `handle_rpc_call(method: str)` L34
- `create_doc(doctype: str)` L43
- `update_doc(doctype: str, name: str)` L49
- `delete_doc(doctype: str, name: str)` L66
- `read_doc(doctype: str, name: str)` L73
- `get_values_for_link_and_dynamic_link_fields(doc_dict)` L91
- `get_values_for_table_and_multiselect_fields(doc_dict)` L106
- `execute_doc_method(doctype: str, name: str, method: str | None=None)` L115
- `get_request_form_data()` L132

### frappe.api.v2
- `handle_rpc_call(method: str, doctype: str | None=None)` L28
- `login()` — Login happens implicitly, this function doesn't do anything. L54
- `logout()` L59
- `read_doc(doctype: str, name: str)` L64
- `document_list(doctype: str)` L71
- `count(doctype: str)` L82
- `create_doc(doctype: str)` L90
- `copy_doc(doctype: str, name: str, ignore_no_copy: bool=True)` — Return a clean copy of the given document that can be modified and posted as a new documen L101
- `update_doc(doctype: str, name: str)` L112
- `delete_doc(doctype: str, name: str)` L128
- `get_meta(doctype: str)` L134
- `execute_doc_method(doctype: str, name: str, method: str | None=None)` — Get a document from DB and execute method on it. L139
- `run_doc_method(method: str, document: dict[str, Any] | str, kwargs=None)` — run a whitelisted controller method on in-memory document. L157
