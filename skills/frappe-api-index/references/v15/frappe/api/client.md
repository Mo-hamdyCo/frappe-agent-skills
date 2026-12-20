# API: client

### frappe.client
- `get_list(doctype: str, fields: str | list[str | dict[str, Any]] | None=None, filters: str | list | dict[str, Any] | None=None, group_by: str | list[str] | None=None, order_by: str | list[str] | None=None, limit_start: int | str | None=None, limit_page_length: int | str=20, parent: str | None=None, debug: bool | int=False, as_dict: bool | int=True, or_filters: str | list[list] | dict[str, Any] | None=None, expand: str | list[str] | None=None)` [W] — Returns a list of records by filters, fields, ordering and limit L28
- `get_count(doctype: str, filters: str | list | dict[str, Any] | None=None, debug: int | bool=False, cache: int | bool=False)` [W] L82
- `get(doctype: str, name: str | int | None=None, filters: str | list | dict[str, Any] | None=None, parent: str | None=None)` [W] — Returns a document by name or filters L98
- `get_value(doctype: str, fieldname: str | list[str] | dict[str, Any], filters: str | list | dict[str, Any] | None=None, as_dict: int | bool=True, debug: int | bool=False, parent: str | None=None)` [W] — Return a value from a document. L126
- `get_single_values(doctype: str, fields: list, filters, as_dict: int | bool=True, debug: int | bool=False)` — Read `fields` of a single doctype, limited to the fields the user may read, as `get_list`  L182
- `get_single_value(doctype: str, field: str)` [W] L216
- `set_value(doctype: str, name: str | int, fieldname: str | dict[str, Any], value: Any | None=None)` [W] — Set a value using get_doc, group of values L224
- `insert(doc: str | dict[str, Any] | None=None)` [W] — Insert a document L261
- `insert_many(docs: str | list[dict[str, Any]] | None=None)` [W] — Insert multiple documents L272
- `save(doc: str | dict[str, Any])` [W] — Update (save) an existing document L286
- `rename_doc(doctype: str, old_name: str | int, new_name: str | int, merge: bool=False)` [W] — Rename document L300
- `submit(doc: str | dict[str, Any])` [W] — Submit a document L311
- `cancel(doctype: str, name: str | int)` [W] — Cancel a document L325
- `delete(doctype: str, name: str | int)` [W] — Delete a remote document L337
- `bulk_update(docs: str)` [W] — Bulk update documents L346
- `has_permission(doctype: str, docname: str | int, perm_type: str='read')` [W] — Return a JSON with data whether the document has the requested permission. L365
- `get_doc_permissions(doctype: str, docname: str | int)` [W] — Return an evaluated document permissions dict like `{"read":1, "write":1}`. L376
- `get_password(doctype: str, name: str | int, fieldname: str)` [W] — Return a password type property. Only applicable for System Managers L396
- `get_js(items)` [W] — Load JS code files.  Will also append translations L409
- `get_time_zone()` [W guest] — Returns default time zone L432
- `attach_file(filename: str | None=None, filedata: str | None=None, doctype: str | None=None, docname: str | int | None=None, folder: str | None=None, decode_base64: int | bool=False, is_private: int | bool | None=None, docfield: str | None=None)` [W] — Attach a file to Document L438
- `is_document_amended(doctype: str, docname: str)` [W] L484
- `validate_link(doctype: str, docname: str, fields: list[str] | str | None=None)` [W] L495
- `insert_doc(doc)` — Inserts document and returns parent document object with appended child document L550
- `delete_doc(doctype, name)` — Deletes document L570
