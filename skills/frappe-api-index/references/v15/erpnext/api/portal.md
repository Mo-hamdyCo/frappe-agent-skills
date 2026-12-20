# API: portal

### erpnext.portal.doctype.homepage.homepage
- **class Homepage**(Document) L10
  - `validate(self)` L29

### erpnext.portal.doctype.homepage_section.homepage_section
- **class HomepageSection**(Document) L9
  - `column_value(self)` L30

### erpnext.portal.doctype.homepage_section_card.homepage_section_card
- **class HomepageSectionCard**(Document) L8

### erpnext.portal.doctype.website_attribute.website_attribute
- **class WebsiteAttribute**(Document) L8

### erpnext.portal.doctype.website_filter_field.website_filter_field
- **class WebsiteFilterField**(Document) L8

### erpnext.portal.utils
- `set_default_role(doc, method)` — Set customer, supplier, student, guardian based on email L4
- `create_customer_or_supplier()` — Based on the default Role (Customer, Supplier), create a Customer / Supplier. L22
- `create_party(doctype, fullname)` L62
- `create_party_contact(doctype, fullname, user, party_name)` L79
- `party_exists(doctype, user)` L88
