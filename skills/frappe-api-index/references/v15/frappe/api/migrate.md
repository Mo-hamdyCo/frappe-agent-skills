# API: migrate

### frappe.migrate
- `atomic(method)` L42
- **class SiteMigration**() L59
  - `setUp(self)` — Complete setup required for site migration L77
  - `tearDown(self)` — Run operations that should be run post schema updation processes L90
  - `pre_schema_updates(self)` — Executes `before_migrate` hooks L111
  - `run_schema_updates(self)` — Run patches as defined in patches.txt, sync schema changes as defined in the {doctype}.jso L118
  - `post_schema_updates(self)` — Execute pending migration tasks post patches execution & schema sync L129
  - `required_services_running(self)` — Returns True if all required services are running. Returns False and prints L159
  - `run(self, site: str)` — Run Migrate operation on site specified. This method initializes L174
- **class DBQueryProgressMonitor**(threading.Thread) L200
  - `run(self)` L212
  - `stop(self)` L257
