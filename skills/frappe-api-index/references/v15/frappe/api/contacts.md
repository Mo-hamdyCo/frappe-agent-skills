# API: contacts

### frappe.contacts.address_and_contact
- `load_address_and_contact(doc, key=None)` — Loads address list and contact list in `__onload` L10
- `has_permission(doc, ptype, user)` L19
- `get_permission_query_conditions_for_contact(user)` L40
- `get_permission_query_conditions_for_address(user)` L44
- `get_permission_query_conditions(doctype)` L48
- `get_permitted_and_not_permitted_links(doctype)` L71
- `delete_contact_and_address(doctype: str, docname: str)` L90
- `filter_dynamic_link_doctypes(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L114
- `set_link_title(doc)` L145

### frappe.contacts.doctype.address.address
- **class Address**(Document) L17
  - `autoname(self)` L61
  - `validate(self)` L75
  - `link_address(self)` — Link address based on owner L81
  - `validate_preferred_address(self)` L93
  - `get_display(self)` L104
  - `has_link(self, doctype, name)` L107
  - `has_common_link(self, doc)` L112
- `get_preferred_address(doctype, name, preferred_key='is_primary_address')` L121
- `get_default_address(doctype: str, name: str | None, sort_key: str='is_primary_address')` [W] — Returns default Address name for the given doctype, name L144
- `get_address_display(address_dict: dict | str | None)` [W] L165
- `render_address(address: dict | str | None, check_permissions=True)` L169
- `get_territory_from_address(address)` — Tries to match city, state and country of address to existing territory L187
- `get_list_context(context=None)` L205
- `get_address_list(doctype, txt, filters, limit_start, limit_page_length=20, order_by=None)` L214
- `has_website_permission(doc, ptype, user, verbose=False)` — Returns true if there is a related lead or contact related to this document L226
- `get_address_templates(address)` L237
- `get_company_address(company)` L255
- `address_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L267
- `get_condensed_address(doc)` L291
- `update_preferred_address(address, field)` L296
- `get_address_display_list(doctype: str, name: str)` L300

### frappe.contacts.doctype.address_template.address_template
- **class AddressTemplate**(Document) L10
  - `validate(self)` L24
  - `on_update(self)` L35
  - `on_trash(self)` L39
- `get_default_address_template()` [W] — Return the default address template. L48

### frappe.contacts.doctype.contact.contact
- **class Contact**(Document) L15
  - `autoname(self)` L54
  - `validate(self)` L65
  - `validate_primary_contact(self)` L80
  - `set_user(self)` L131
  - `get_link_for(self, link_doctype)` — Return the link name, if exists for the given link DocType L135
  - `has_link(self, doctype, name)` L143
  - `has_common_link(self, doc)` L148
  - `add_email(self, email_id, is_primary=0, autosave=False)` L154
  - `add_phone(self, phone, is_primary_phone=0, is_primary_mobile_no=0, autosave=False)` L161
  - `set_primary_email(self)` L175
  - `set_primary(self, fieldname)` L196
  - `get_vcard(self)` L224
- `download_vcard(contact: str)` [W] — Download vCard for the contact L275
- `download_vcards(contacts: str)` [W] — Download vCard for the contact L289
- `get_default_contact(doctype, name)` — Returns default contact for the given doctype, name L317
- `invite_user(contact: str)` [W] L343
- `get_contact_details(contact: str)` [W] L365
- `update_contact(doc, method)` — Update contact when user is updated, if contact is found. Called via hooks L380
- `contact_query(doctype: str, txt: str, searchfield: str, start: int, page_len: int, filters: dict[str, Any])` [W] L394
- `address_query(links: str)` [W] L434
- `get_contact_with_phone_number(number)` L469
- `get_contact_name(email_id: str)` — Return the contact ID for the given email ID. L480
- `get_contacts_linking_to(doctype, docname, fields=None)` — Return a list of contacts containing a link to the given document. L489
- `get_contacts_linked_from(doctype, docname, fields=None)` — Return a list of contacts that are contained in (linked from) the given document. L501
- `get_full_name(first: str | None=None, middle: str | None=None, last: str | None=None, company: str | None=None)` L514
- `get_contact_display_list(doctype: str, name: str)` L527

### frappe.contacts.doctype.contact_email.contact_email
- **class ContactEmail**(Document) L8

### frappe.contacts.doctype.contact_phone.contact_phone
- **class ContactPhone**(Document) L8

### frappe.contacts.doctype.gender.gender
- **class Gender**(Document) L7

### frappe.contacts.doctype.salutation.salutation
- **class Salutation**(Document) L7

### frappe.contacts.report.addresses_and_contacts.addresses_and_contacts
- `execute(filters=None)` L28
- `get_columns(filters)` L33
- `get_data(filters)` L53
- `get_reference_addresses_and_contact(reference_doctype, reference_name)` L60
- `get_reference_details(reference_doctype, doctype, reference_list, reference_details)` L104
- `add_blank_columns_for(doctype)` L121
