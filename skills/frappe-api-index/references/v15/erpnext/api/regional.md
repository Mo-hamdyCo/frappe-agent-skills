# API: regional

### erpnext.regional
- `check_deletion_permission(doc, method)` L11
- `create_transaction_log(doc, method)` — Appends the transaction to a chain of hashed logs for legal resons. L17

### erpnext.regional.address_template.setup
- `set_up_address_templates(default_country=None)` L7
- `get_address_templates()` — Return country and path for all HTML files in this directory. L13
- `update_address_template(country, html, is_default=0)` — Update existing Address Template or create a new one. L43

### erpnext.regional.australia.setup
- `setup(company=None, patch=True)` L5
- `update_regional_tax_settings(country=None, company=None)` L9

### erpnext.regional.doctype.import_supplier_invoice.import_supplier_invoice
- **class ImportSupplierInvoice**(Document) L24
  - `validate(self)` L43
  - `autoname(self)` L47
  - `import_xml_data(self)` L53
  - `import_zip_file(self)` L77
  - `log_unreadable_file(self, file_name: str)` L94
  - `prepare_data_for_import(self, file_content, file_name, encoded_content)` L102
  - `create_invoice_from_file(self, line, file_content, file_name)` L120
  - `prepare_items_for_invoice(self, file_content, invoices_args)` L148
  - `append_item(self, line, invoices_args)` L153
  - `process_file_data(self)` [W] L181
  - `publish(self, title, message, count, total)` L188
- `attach_file_to_invoice(pi_name, file_name, encoded_content)` L196
- `get_file_content(file_name, zip_file_object)` L207
- `get_supplier_details(file_content)` L222
- `get_taxes_from_file(file_content, tax_account, is_return: bool=False)` L251
- `get_payment_terms_from_file(file_content)` L274
- `get_destination_code_from_file(file_content)` L297
- `create_supplier(supplier_group, args)` L305
- `get_unique_supplier_name(supplier_name: str)` L345
- `create_address(supplier_name, args)` L350
- `validate_invoice_not_imported(supplier_name: str, args: dict)` L390
- `create_purchase_invoice(supplier_name, file_name, args, name)` L410
- `get_country(code)` L459
- `create_uom(uom)` L467

### erpnext.regional.doctype.lower_deduction_certificate.lower_deduction_certificate
- **class LowerDeductionCertificate**(Document) L13
  - `validate(self)` L34
  - `set_pan_from_supplier(self)` — Certificates are matched to invoices by the supplier's PAN, so keep the PAN in line with i L40
  - `validate_dates(self)` L47
  - `validate_rate_and_limit(self)` L59
  - `validate_supplier_against_tax_category(self)` L65
  - `are_dates_overlapping(self, duplicate_certificate)` L87

### erpnext.regional.doctype.south_africa_vat_settings.south_africa_vat_settings
- **class SouthAfricaVATSettings**(Document) L11
  - `validate(self)` L28
  - `validate_company_region(self)` L31

### erpnext.regional.doctype.uae_vat_account.uae_vat_account
- **class UAEVATAccount**(Document) L9

### erpnext.regional.doctype.uae_vat_settings.uae_vat_settings
- **class UAEVATSettings**(Document) L9

### erpnext.regional.italy.setup
- `setup(company=None, patch=True)` L19
- `make_custom_fields(update=True)` L25
- `setup_report()` L465
- `add_permissions()` L479

### erpnext.regional.italy.utils
- `update_itemised_tax_data(doc)` L14
- `export_invoices(filters=None)` [W] L34
- `prepare_invoice(invoice, progressive_number)` L49
- `get_conditions(filters)` L107
- `download_zip(files, output_filename)` L128
- `get_invoice_summary(items, taxes)` L144
- `sales_invoice_validate(doc)` L253
- `set_payment_schedule_swift_number(doc)` — Set the SWIFT/BIC of each Payment Schedule bank account (used in <DatiPagamento><BIC>). L338
- `sales_invoice_on_submit(doc, method)` L353
- `prepare_and_attach_invoice(doc, replace=False)` L380
- `generate_single_invoice(docname)` [W] L411
- `sales_invoice_on_cancel(doc, method)` L420
- `get_company_country(company)` L433
- `get_e_invoice_attachments(invoices)` L437
- `validate_address(address_name)` L471
- `get_unamended_name(doc)` L483
- `get_progressive_name_and_number(doc, replace=False)` L495
- `set_state_code(doc, method)` L509

### erpnext.regional.report.electronic_invoice_register.electronic_invoice_register
- `execute(filters=None)` L9

### erpnext.regional.report.irs_1099.irs_1099
- `execute(filters=None)` L21
- `get_payments(filters)` — Supplier payments from the ledger, plus those made directly on paid Purchase Invoices. L60
- `is_payment_voucher(gl)` — Payment Entries and Journal Entries through a bank or cash account, so invoices and debit  L92
- `get_columns()` L103
- `get_payer_address_html(company)` L124
- `get_street_address_html(party_type, party)` L149

### erpnext.regional.report.uae_vat_201.uae_vat_201
- `execute(filters=None)` L17
- `validate_company(filters)` L26
- `validate_company_region(filters)` L32
- `get_columns()` — Creates a list of dictionaries that are used to generate column headers of the data table. L41
- `get_data(filters=None)` — Returns the list of dictionaries. Each dictionary is a row in the datatable and chart data L61
- `append_vat_on_sales(data, filters)` — Appends Sales and All Other Outputs. L69
- `standard_rated_expenses_emiratewise(data, filters)` — Append emiratewise standard rated expenses and vat. L100
- `append_emiratewise_expenses(data, emirates, amounts_by_emirate)` — Append emiratewise standard rated expenses and vat. L117
- `append_supplies_without_emirate(data, emirates, amounts_by_emirate)` — Append standard rated supplies of invoices with no VAT Emirate, so they are not left out o L136
- `append_vat_on_expenses(data, filters)` — Appends Expenses and All Other Inputs. L150
- `append_data(data, no, legend, amount, vat_amount)` — Returns data with appended value. L169
- `get_total_emiratewise(filters)` — Returns Emiratewise Amount and Taxes. L174
- `get_emiratewise_standard_rated_amount(filters)` — Returns emiratewise net amount of standard rated supplies in company currency. L184
- `get_emiratewise_vat_amount(filters)` — Returns emiratewise VAT on standard rated supplies in company currency. L201
- `get_emirates()` — Returns a List of emirates in the order that they are to be displayed. L251
- `get_filters(filters)` — The conditions to be used to filter data to calculate the total sale. L256
- `get_reverse_charge_total(filters)` — Returns the sum of the total of each Purchase invoice made. L268
- `get_reverse_charge_tax(filters)` — Returns the reverse charge VAT of Purchase Invoices, net of their debit notes. L284
- `get_reverse_charge_recoverable_total(filters)` — Returns the sum of the total of each Purchase invoice made with recoverable reverse charge L289
- `get_reverse_charge_recoverable_tax(filters)` — Returns the recoverable reverse charge VAT of Purchase Invoices, net of their debit notes. L306
- `get_reverse_charge_vat(filters, recoverable=False)` — Sums the UAE VAT rows of reverse charge invoices, so debit notes reduce the total. L311
- `get_conditions_join(filters, p)` — The conditions to be used to filter data to calculate the total vat. L343
- `get_standard_rated_expenses_total(filters)` — Returns the net amount of the Purchase Invoice lines with UAE VAT, on invoices with recove L355
- `get_purchase_items_with_vat(filters)` — Returns the (invoice, item) pairs of Purchase Invoices that carry UAE VAT. L377
- `get_standard_rated_expenses_tax(filters)` — Returns the sum of the tax of each Purchase invoice made. L413
- `get_tourist_tax_return_total(filters)` — Returns the sum of the total of each Sales invoice with non zero tourist_tax_return. L433
- `get_tourist_tax_return_tax(filters)` — Returns the sum of the tax of each Sales invoice with non zero tourist_tax_return. L449
- `get_zero_rated_total(filters)` — Returns the sum of each Sales Invoice Item Amount which is zero rated. L469
- `get_exempt_total(filters)` — Returns the sum of each Sales Invoice Item Amount which is Vat Exempt. L494
- `get_conditions(filters)` — The conditions to be used to filter data to calculate the total sale. L519
- `get_sales_conditions(filters, sales_invoice)` — Return Query Builder conditions for Sales Invoice report filters. L532

### erpnext.regional.report.vat_audit_report.vat_audit_report
- `execute(filters=None)` L16
- **class VATAuditReport**() L21
  - `run(self)` L28
  - `validate_company_region(self)` L44
  - `get_sa_vat_accounts(self)` L52
  - `get_invoice_data(self, doctype)` L62
  - `get_invoice_filters(self)` L84
  - `get_invoice_items(self, doctype)` L94
  - `get_items_based_on_tax_rate(self, doctype)` L115
  - `add_item_tax(self, tax_detail: dict, item: str, taxes: list)` — Add input (Add) and output (Deduct) VAT separately, counting each item's net amount once. L165
  - `get_data(self, doctype)` L183
  - `get_consolidated_data(self, doctype)` L209
  - `get_columns(self)` L231
- `get_actual_tax_rate(item_wise_tax_detail: dict, items: dict)` — Rate of an Actual tax row on its whole taxable amount, so its items aren't split by roundi L276

### erpnext.regional.south_africa.setup
- `setup(company=None, patch=True)` L10
- `make_custom_fields(update=True)` L15
- `add_permissions()` — Add Permissions for South Africa VAT Settings and South Africa VAT Account L41

### erpnext.regional.turkey.setup
- `setup(company=None, patch=True)` L1

### erpnext.regional.united_arab_emirates.setup
- `setup(company=None, patch=True)` L10
- `make_custom_fields()` L17
- `add_print_formats()` L249
- `add_custom_roles_for_reports()` — Add Access Control to UAE VAT 201. L260
- `add_permissions()` — Add Permissions for UAE VAT Settings and UAE VAT Account. L272

### erpnext.regional.united_arab_emirates.utils
- `update_itemised_tax_data(doc)` L9
- `get_account_currency(account)` — Helper function to get account currency. L60
- `get_tax_accounts(company)` — Get the list of tax accounts for a specific company. L77
- `update_grand_total_for_rcm(doc, method)` — If the Reverse Charge is Applicable subtract the tax amount from the grand total and updat L91
- `update_totals(vat_tax, base_vat_tax, doc)` — Update the grand total values in the form. L123
- `make_regional_gl_entries(gl_entries, doc)` — Hooked to make_regional_gl_entries in Purchase Invoice.It appends the region specific gene L146
- `make_gl_entry(tax, gl_entries, doc, tax_accounts)` L162
- `validate_returns(doc, method)` — Standard Rated expenses should not be set when Reverse Charge Applicable is set. L186

### erpnext.regional.united_states.setup
- `setup(company=None, patch=True)` L8
- `setup_company_independent_fixtures(company=None, patch=True)` L14
- `make_custom_fields(update=True)` L19
- `add_print_formats()` L65
