# DocTypes: EDI
(`*` = mandatory, `→` = Link/Table target)

## Code List
autoname=prompt title_field=title
title:Data, publisher:Data, version:Data, description:Small Text, canonical_uri:Data, publisher_id:Data, url:Data, default_common_code:Link→Common Code

## Common Code
autoname=hash title_field=title
code_list:Link→Code List*, title:Data*, applies_to:Table→Dynamic Link, common_code:Data*, additional_data:Code, description:Small Text, canonical_uri:Data
