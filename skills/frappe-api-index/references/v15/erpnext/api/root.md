# API: root

### erpnext
- `get_default_company(user=None)` — Get default company for user L10
- `get_default_currency()` — Returns the currency of the default company L26
- `get_default_cost_center(company)` — Returns the default cost center of the company L33
- `get_company_currency(company)` — Returns the default company currency L45
- `set_perpetual_inventory(enable=1, company=None)` L56
- `encode_company_abbr(name, company=None, abbr=None)` — Returns name encoded with company abbreviation L65
- `is_perpetual_inventory_enabled(company)` L76
- `get_default_finance_book(company=None)` L91
- `get_party_account_type(party_type)` L106
- `get_region(company=None)` — Return the default country based on flag, company or global settings L118
- `allow_regional(fn)` — Decorator to make a function regionally overridable L133
- `check_app_permission()` L155
- `require_user_permission(doctype: str, name)` L167
- `require_permission(doctype: str, name, ptype: str='read')` L188
- `require_party_permission(party_type: str | None, party)` L193
