# DocTypes: Regional
(`*` = mandatory, `→` = Link/Table target)

## Import Supplier Invoice
company:Link→Company*, item_code:Link→Item*, supplier_group:Link→Supplier Group*, tax_account:Link→Account*, zip_file:Attach, import_invoices:Button, status:Data, invoice_series:Select(ACC-PINV-.YYYY.-)*, default_buying_price_list:Link→Price List*

## Lower Deduction Certificate
autoname=field:certificate_no
certificate_no:Data*, supplier:Link→Supplier*, pan_no:Data*, valid_upto:Date*, rate:Percent*, certificate_limit:Currency*, valid_from:Date*, fiscal_year:Link→Fiscal Year*, tax_withholding_category:Link→Tax Withholding Category*, company:Link→Company*

## South Africa VAT Settings
autoname=field:company
company:Link→Company*, vat_accounts:Table→South Africa VAT Account*

## UAE VAT Account [istable]
autoname=account
account:Link→Account

## UAE VAT Settings
autoname=field:company
company:Link→Company*, uae_vat_accounts:Table→UAE VAT Account*
