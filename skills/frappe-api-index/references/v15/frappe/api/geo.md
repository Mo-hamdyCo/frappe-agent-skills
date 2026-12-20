# API: geo

### frappe.geo.country_info
- `get_country_info(country=None)` L15
- `get_all()` L26
- `get_country_timezone_info()` [W guest] L33
- `get_translated_dict()` L43
- `get_translated_countries()` L47
- `update()` L62

### frappe.geo.doctype.country.country
- **class Country**(Document) L8
- `import_country_and_currency()` L27
- `get_countries_and_currencies()` L38

### frappe.geo.doctype.currency.currency
- **class Currency**(Document) L10
  - `validate(self)` L42
- `enable_default_currencies()` L46

### frappe.geo.utils
- `get_coords(doctype: str, filters: str | list | dict | None, type: str)` [W] — Get a geojson dict representing a doctype. L10
- `convert_to_geojson(type, coords)` — Converts GPS coordinates to geoJSON string. L21
- `merge_location_features_in_one(coords)` — Merging all features from location field. L33
- `create_gps_markers(coords)` — Build Marker based on latitude and longitude. L48
- `return_location(doctype, filters)` — Get name and location fields for Doctype. L66
- `return_coordinates(doctype, filters)` — Get name, latitude and longitude fields for Doctype. L82
- `get_title_field(meta)` L101
