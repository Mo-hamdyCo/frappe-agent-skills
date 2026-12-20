# API: edi

### erpnext.edi.doctype.code_list.code_list
- **class CodeList**(Document) L15
  - `on_trash(self)` L34
  - `get_codes_for(self, doctype: str, name: str)` — Get the applicable codes for a doctype and name L50
  - `get_docnames_for(self, doctype: str, code: str)` — Get the mapped docnames for a doctype and code L54
  - `get_default_code(self)` — Get the default common code for this code list L58
  - `from_genericode(self, root: 'Element')` — Extract Code List details from genericode XML L66
- `resolve_code_list(code_list: str)` — Return the Code List for a document name or a canonical URI. L91
- `get_codes_for(code_list: str, doctype: str, name: str)` — Return the common code for a given record. L116
- `get_docnames_for(code_list: str, doctype: str, code: str)` — Return the record name for a given common code. L144
- `get_default_code(code_list: str)` — Return the default common code for a given code list. L172

### erpnext.edi.doctype.code_list.code_list_import
- **class RemoteGenericodeUrlNotAllowedError**(Exception) L17
- **class CodeListSelectionMismatchError**(Exception) L21
- `import_genericode()` [W] L26
- `import_genericode_from_url(url: str, doctype: str='Code List', docname: str | None=None)` — Import a Code List from a trusted backend URL. L53
- `get_uploaded_genericode_file()` L70
- `read_file_bytes(file_doc)` — Return the raw bytes of a File document. L88
- `is_local_file_url(file_url: str | None)` L100
- `fetch_genericode_from_url(url: str)` L108
- `import_genericode_content(doctype: str, docname: str | None, content: bytes, file_name: str | None)` L114
- `parse_genericode_content(content: bytes)` L159
- `process_genericode_import(code_list_name: str, file_name: str, code_column: str, title_column: str | None=None, description_column: str | None=None, filters: str | None=None)` [W] L170
- `get_genericode_columns_and_examples(root)` L190

### erpnext.edi.doctype.common_code.common_code
- **class CommonCode**(Document) L15
  - `validate(self)` L34
  - `validate_distinct_references(self)` — Ensure no two Common Codes of the same Code List are linked to the same document. L37
  - `from_genericode(self, column_map: dict, xml_element: 'etree.Element')` — Populate the Common Code document from a genericode XML element L61
- `simple_hash(input_string, length=6)` L85
- `import_genericode(code_list: str, file_name: str, column_map: dict, filters: dict | None=None)` — Import genericode file and create Common Code entries L89
- `on_doctype_update()` L116
