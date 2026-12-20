# API: accounts.test

### erpnext.accounts.test.accounts_mixin
- **class AccountsTestMixin**() L7
  - `create_customer(self, customer_name='_Test Customer', currency=None, default_account=None, company=None)` L8
  - `create_supplier(self, supplier_name='_Test Supplier', currency=None)` L44
  - `create_item(self, item_name='_Test Item', is_stock=0, warehouse=None, company=None)` L58
  - `create_company(self, company_name='_Test Company', abbr='_TC')` L62
  - `enable_advance_as_liability(self)` L150
  - `disable_advance_as_liability(self)` L157
  - `identify_default_warehouses(self)` L163
  - `create_usd_receivable_account(self)` L169
  - `create_usd_payable_account(self)` L191
  - `clear_old_entries(self)` L213
