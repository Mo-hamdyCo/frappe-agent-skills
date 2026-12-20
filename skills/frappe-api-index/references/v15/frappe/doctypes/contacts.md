# DocTypes: Contacts
(`*` = mandatory, `→` = Link/Table target)

## Address
address_title:Data, address_type:Select(Billing|Shipping|Office|Personal|Plant|Postal|Shop|Subsidiary|Warehouse|Current|)*, address_line1:Data*, address_line2:Data, city:Data*, county:Data, state:Data, country:Link→Country*, pincode:Data, email_id:Data, phone:Data, fax:Data, is_primary_address:Check, is_shipping_address:Check, disabled:Check, links:Table→Dynamic Link

## Address Template
autoname=field:country
country:Link→Country*, is_default:Check, template:Code

## Contact
title_field=full_name
first_name:Data, last_name:Data, email_id:Data, user:Link→User, status:Select(Passive|Open|Replied), salutation:Link→Salutation, gender:Link→Gender, phone:Data, image:Attach Image, is_primary_contact:Check, links:Table→Dynamic Link, department:Data, designation:Data, unsubscribed:Check, middle_name:Data, email_ids:Table→Contact Email, address:Link→Address, phone_nos:Table→Contact Phone, mobile_no:Data, pulled_from_google_contacts:Check, sync_with_google_contacts:Check, google_contacts:Link→Google Contacts, google_contacts_id:Data, company_name:Data, full_name:Data

## Contact Email [istable]
email_id:Data*, is_primary:Check

## Contact Phone [istable]
phone:Data*, is_primary_phone:Check, is_primary_mobile_no:Check

## Gender
autoname=field:gender
gender:Data

## Salutation
autoname=field:salutation
salutation:Data
