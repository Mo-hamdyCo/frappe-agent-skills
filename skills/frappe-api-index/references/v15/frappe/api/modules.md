# API: modules

### frappe.modules.export_file
- `export_doc(doc)` L13
- `export_to_files(record_list=None, record_module=None, verbose=0, create_init=None)` — Export record_list to files. record_list is a list of lists ([doctype, docname, folder nam L17
- `write_document_file(doc, record_module=None, create_init=True, folder_name=None)` L35
- `strip_default_fields(doc, doc_export)` L61
- `write_code_files(folder, fname, doc, doc_export)` — Export code files and strip from values L75
- `get_module_name(doc)` L90
- `delete_folder(module, dt, dn)` L103
- `create_folder(module, dt, dn, create_init, is_custom_module)` L118
- `get_custom_module_path(module)` L138
- `get_package_path(package)` L153
- `create_init_py(module_path, dt, dn)` L162

### frappe.modules.import_file
- `calculate_hash(path: str)` — Calculate md5 hash of the file in binary mode L14
- `import_files(module, dt=None, dn=None, force=False, pre_process=None, reset_permissions=False)` L43
- `import_file(module, dt, dn, force=False, pre_process=None, reset_permissions=False)` — Sync a file from txt if modifed, return false if not updated L62
- `get_file_path(module, dt, dn)` L68
- `import_file_by_path(path: str, force: bool=False, data_import: bool=False, pre_process=None, ignore_version: bool | None=None, reset_permissions: bool=False)` — Import file from the given path L76
- `read_doc_from_file(path)` L173
- `update_modified(original_modified, doc)` L188
- `import_doc(docdict, data_import=False, pre_process=None, ignore_version=None, reset_permissions=False, path=None)` L204
- `load_code_properties(doc, path)` — Load code files stored in separate files with extensions L246
- `delete_old_doc(doc, reset_permissions)` L258
- `reset_tree_properties(doc)` L279

### frappe.modules.patch_handler
- **class PatchError**(Exception) L57
- **class PatchType**(Enum) L61
- `run_all(skip_failing: bool=False, patch_type: PatchType | None=None)` — run all pending patches L66
- `get_all_patches(patch_type: PatchType | None=None)` L101
- `get_patches_from_app(app: str, patch_type: PatchType | None=None)` — Get patches from an app's patches.txt L112
- `parse_as_configfile(patches_file: str, patch_type: PatchType | None=None)` L132
- `reload_doc(args)` L156
- `run_single(patchmodule=None, method=None, methodargs=None, force=False)` L162
- `execute_patch(patchmodule: str, method=None, methodargs=None)` — execute the patch L174
- `should_never_skip(patchmodule: str, never_skip: set[str])` — return True if patch is listed in the `never_skip_patches` hook L226
- `update_patch_log(patchmodule, skipped=False)` — update patch_file in patch log L242
- `executed(patchmodule)` — return True if is executed L256

### frappe.modules.utils
- `export_module_json(doc: 'Document', is_standard: bool, module: str)` — Make a folder for the given doc and add its json file (make it a standard L27
- `get_doc_module(module: str, doctype: str, name: str)` — Get custom module for given document L46
- `export_customizations(module: str, doctype: str, sync_on_migrate: bool=False, with_permissions: bool=False)` [W] — Export Custom Field and Property Setter for the current document to the app folder. L58
- `sync_customizations(app=None)` — Sync custom fields and property setters from custom folder in each app module L103
- `sync_customizations_for_doctype(data: dict, folder: str, filename: str='')` — Sync doctype customzations for a particular data set L125
- `scrub_dt_dn(dt: str, dn: str)` — Returns in lowercase and code friendly names of doctype and name for certain types L220
- `get_doc_path(module: str, doctype: str, name: str)` — Return path of a doc in a module. L225
- `reload_doc(module: str, dt: str | None=None, dn: str | None=None, force: bool=False, reset_permissions: bool=False)` — Reload Document from model (`[module]/<doctype>/[name]/[name].json`) files L234
- `export_doc(doctype, name, module=None)` — Write a doc to standard path. L247
- `get_doctype_module(doctype: str)` — Returns **Module Def** name of given doctype. L256
- `load_doctype_module(doctype, module=None, prefix='', suffix='')` — Returns the module object for given doctype. L269
- `get_module_name(doctype: str, module: str, prefix: str='', suffix: str='', app: str | None=None)` L291
- `get_module_app(module: str)` L298
- `get_doctype_app_map()` L306
- `get_app_publisher(module: str)` L318
- `make_boilerplate(template: str, doc: Union['Document', 'frappe._dict'], opts: Union[dict, 'frappe._dict']=None)` L325
