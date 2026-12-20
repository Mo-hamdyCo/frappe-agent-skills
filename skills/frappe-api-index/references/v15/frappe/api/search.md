# API: search

### frappe.search
- `web_search(query: str, scope: str | None=None, limit: int=20)` [W guest] L12

### frappe.search.full_text_search
- **class FullTextSearch**() L14
  - `get_schema(self)` L23
  - `get_fields_to_search(self)` L26
  - `get_id(self)` L29
  - `get_items_to_index(self)` — Get all documents to be indexed conforming to the schema L32
  - `get_document_to_index(self)` L36
  - `build(self)` — Build search index for all documents L39
  - `update_index_by_name(self, doc_name)` — Wraps `update_index` method, gets the document from name L44
  - `remove_document_from_index(self, doc_name)` — Remove document from search index L57
  - `update_index(self, document)` — Update search index for a document L73
  - `get_index(self)` L88
  - `create_index(self)` L94
  - `build_index(self)` — Build index for all parsed documents L98
  - `search(self, text, scope=None, limit=20)` — Search from the current index L110
- **class FuzzyTermExtended**(FuzzyTerm) L148
- `get_index_path(index_name)` L160

### frappe.search.sqlite_search
- **class WarningType**(Enum) L23
- **class IndexWarning**() L36
- **class SQLiteSearchIndexMissingError**(Exception) L50
- **class SQLiteSearch**(ABC) L79
  - `scoring_function(func)` — Decorator to mark methods as scoring functions that should be automatically L93
  - `get_search_filters(self)` — Return filters to apply to search results. L217
  - `search(self, query, title_only=False, filters=None)` — Main search method with advanced filtering support. L232
  - `build_index(self)` — Build the complete search index from scratch using atomic replacement. L294
  - `index_exists(self)` — Check if FTS index exists. L364
  - `drop_index(self)` — Drop the search index by removing the database file. L377
  - `is_search_enabled(self)` — Override this to enable/disable search L386
  - `raise_if_not_indexed(self)` — Raise exception if search index doesn't exist. L390
  - `get_documents(self)` — Get all records to be indexed. L395
  - `get_scoring_pipeline(self)` — Return the scoring pipeline, a list of methods to calculate the final score. L557
  - `index_doc(self, doctype, docname)` — Index a single document. L974
  - `remove_doc(self, doctype, docname)` — Remove a single document from the index. L982
  - `sql(self, query, params=None, read_only=False, commit=False)` — Execute a SQL query on the search database. L1057
  - `prepare_document(self, doc)` — Prepare a document for indexing by validating and transforming it. L1076
  - `get_warning_statistics(self)` — Get warning statistics for programmatic use. L1300
- `build_index_if_not_exists()` — Build index if it doesn't exist. L1332
- `build_index(SearchClass: type[SQLiteSearch] | None=None, search_class_path: str | None=None, force: bool=False)` — Build search index for SearchClass L1340
- `build_index_in_background()` — Enqueue index building in background. L1358
- `update_doc_index(doc: Document, method=None)` L1378
- `delete_doc_index(doc: Document, method=None)` L1399
- `get_search_classes()` L1418

### frappe.search.website_search
- **class WebsiteSearch**(FullTextSearch) L17
  - `get_schema(self)` L20
  - `get_fields_to_search(self)` L23
  - `get_id(self)` L26
  - `get_items_to_index(self)` — Get all routes to be indexed, this includes the static pages L29
  - `get_document_to_index(self, route)` — Render a page and parse it using BeautifulSoup L52
  - `parse_result(self, result)` L78
- `slugs_with_web_view(_items_to_index)` L90
- `get_static_pages_from_all_apps()` L114
- `update_index_for_path(path)` L133
- `remove_document_from_index(path)` L138
- `build_index_for_all_routes()` L143
