# API: types

### frappe.types.exporter
- **class TypeExporter**() L54
  - `export_types(self)` L66

### frappe.types.filter
- **class Sentinel**() L29
- `is_unspecified(value: T | Sentinel)` L43
- **class FilterTuple**(_FilterTuple) L65
- **class Filters**(list[FilterTuple]) L155
  - `extend(self, values: Iterable[FilterTuple | FilterTupleSpec | FilterMappingSpec], doctype: Doct | Sentinel=UNSPECIFIED)` L218
  - `append(self, value: FilterTuple | FilterTupleSpec | FilterMappingSpec, doctype: Doct | Sentinel=UNSPECIFIED)` L227
  - `optimize(self)` — Optimize the filters by grouping '=' operators into 'in' operators where possible. L250
