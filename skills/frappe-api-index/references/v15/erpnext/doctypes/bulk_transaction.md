# DocTypes: Bulk Transaction
(`*` = mandatory, `→` = Link/Table target)

## Bulk Transaction Log [is_virtual]
title_field=date
date:Date, log_entries:Int, succeeded:Int, failed:Int

## Bulk Transaction Log Detail
transaction_name:Dynamic Link→from_doctype, transaction_status:Data, error_description:Long Text, from_doctype:Link→DocType, to_doctype:Link→DocType, date:Date, time:Time, retried:Int
