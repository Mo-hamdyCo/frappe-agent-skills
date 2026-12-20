# DocTypes: Portal
(`*` = mandatory, `→` = Link/Table target)

## Homepage [issingle]
title_field=company
company:Link→Company*, hero_section_based_on:Select(Default|Slideshow|Homepage Section), title:Data, tag_line:Data*, description:Text*, hero_image:Attach Image, slideshow:Link→Website Slideshow, hero_section:Link→Homepage Section

## Homepage Section
autoname=Prompt
section_based_on:Select(Cards|Custom HTML), section_cards:Table→Homepage Section Card, no_of_columns:Select(1|2|3|4|6), section_html:Code, section_order:Int

## Homepage Section Card [istable]
title:Data*, subtitle:Data, image:Attach Image, content:Text, route:Data

## Website Attribute [istable]
attribute:Link→Item Attribute*

## Website Filter Field [istable]
fieldname:Autocomplete
