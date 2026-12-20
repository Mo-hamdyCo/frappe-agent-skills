# DocTypes: Geo
(`*` = mandatory, `→` = Link/Table target)

## Country
autoname=field:country_name
country_name:Data*, date_format:Data, time_format:Data, time_zones:Text, code:Data

## Currency
autoname=field:currency_name
currency_name:Data*, enabled:Check, fraction:Data, fraction_units:Int, smallest_currency_fraction_value:Currency, symbol:Data, number_format:Select(|#,###.##|#.###,##|# ###.##|# ###,##|#'###.##|#, ###.##|#,##,###.##|#,###.###|#.), symbol_on_right:Check
