# API: erpnext_integrations

### erpnext.erpnext_integrations.doctype.plaid_settings.plaid_connector
- **class PlaidConnector**() L11
  - `get_access_token(self, public_token)` L24
  - `get_token_request(self, update_mode=False)` L31
  - `get_link_token(self, update_mode=False)` L58
  - `get_transactions(self, start_date, end_date, account_id=None)` L72

### erpnext.erpnext_integrations.doctype.plaid_settings.plaid_settings
- **class PlaidSettings**(Document) L18
  - `get_link_token()` [W] L37
- `get_plaid_configuration()` [W] L43
- `add_institution(token: str, response: str | dict)` [W] L60
- `add_bank_accounts(response: str | dict, bank: str | dict, company: str)` [W] L90
- `get_existing_bank_account(integration_id: str, bank_account_name: str, company: str)` — Return the company's Bank Account already linked to this Plaid account, or one with the sa L194
- `add_account_type(account_type)` L203
- `add_account_subtype(account_subtype)` L210
- `sync_transactions(bank, bank_account)` — Sync transactions based on the last integration date as the start date, after sync is comp L217
- `get_transactions(bank, bank_account=None, start_date=None, end_date=None)` L263
- `new_bank_transaction(transaction)` L292
- `automatic_synchronization()` L351
- `enqueue_synchronization()` [W] L358
- `get_link_token_for_update(bank: str)` [W] L374
- `get_company(bank_account_name)` L388
- `update_bank_account_ids(response)` [W] L403

### erpnext.erpnext_integrations.utils
- `get_webhook_address(connector_name, method, exclude_uri=False, force_https=False)` L6
