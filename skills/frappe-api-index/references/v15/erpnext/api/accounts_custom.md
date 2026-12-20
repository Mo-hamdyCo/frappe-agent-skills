# API: accounts.custom

### erpnext.accounts.custom.address
- **class ERPNextAddress**(Address) L14
  - `validate(self)` L15
  - `link_address(self)` — Link address based on owner L20
  - `update_compnay_address(self)` — A Company link marks the address as the company's own, so a user who cannot set the flag L27
  - `get_company_links(doc)` L50
  - `validate_reference(self)` L53
  - `on_update(self)` — After Address is updated, update the related 'Primary Address' on Customer. L64
- `address_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict | str | None=None)` [W] L80
- `get_shipping_address(company, address=None)` [W] L133
