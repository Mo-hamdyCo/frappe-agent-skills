# API: startup

### erpnext.startup.boot
- `boot_session(bootinfo)` — boot session - send website info if guest L29
- `get_boot_companies()` L91
- `get_readable_company_defaults()` L103
- `remove_disabled_price_list_defaults(bootinfo)` L111
- `update_page_info(bootinfo)` L123
- `bootinfo(bootinfo)` L136

### erpnext.startup.filters
- `get_filters_config()` L1

### erpnext.startup.leaderboard
- `get_leaderboards()` L5
- `get_all_customers(date_range, company, field, limit=None)` [W] L56
- `get_all_items(date_range: str, company: str, field: str, limit: int | None=None)` [W] L91
- `get_all_suppliers(date_range, company, field, limit=None)` [W] L137
- `get_all_sales_partner(date_range, company, field, limit=None)` [W] L173
- `get_all_sales_person(date_range, company, field=None, limit=0)` [W] L198
- `get_date_condition(date_range, field)` L222
- `parse_date_range(date_range)` L231

### erpnext.startup.notifications
- `get_notification_config()` L8
