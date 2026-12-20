# API: query_builder

### frappe.query_builder.builder
- **class Base**() L30
  - `functions(name: str, *args, **kwargs)` L45
  - `DocType(table_name: str, *args, **kwargs)` L49
  - `into(cls, table, *args, **kwargs)` L55
  - `update(cls, table, *args, **kwargs)` L61
  - `validate_doctype(doctype)` L67
- **class MariaDB**(Base, MySQLQuery) L74
  - `from_(cls, table, *args, **kwargs)` L84
- **class Postgres**(Base, PostgreSQLQuery) L90
  - `Field(cls, field_name, *args, **kwargs)` L109
  - `from_(cls, table, *args, **kwargs)` L115

### frappe.query_builder.custom
- **class GROUP_CONCAT**(DistinctOptionFunction) L10
- **class STRING_AGG**(DistinctOptionFunction) L20
- **class MATCH**(DistinctOptionFunction) L32
  - `get_function_sql(self, **kwargs)` L43
  - `Against(self, text: str)` — [ Text that has to be searched against ] L51
- **class TO_TSVECTOR**(DistinctOptionFunction) L60
  - `get_function_sql(self, **kwargs)` L71
  - `Against(self, text: str)` — [ Text that has to be searched against ] L78
- **class ConstantColumn**(Term) L87
  - `get_sql(self, quote_char: str | None=None, **kwargs: Any)` L98

### frappe.query_builder.functions
- **class Concat_ws**(Function) L14
- **class Locate**(Function) L19
- **class Ifnull**(IfNull) L27
- **class Timestamp**(Function) L36
- **class Round**(Function) L44
- **class Truncate**(Function) L49
- **class Cast_**(Function) L103
  - `get_special_params_sql(self, **kwargs)` L120
- **class SqlFunctions**(Enum) L139

### frappe.query_builder.terms
- **class NamedParameterWrapper**() L11
  - `get_sql(self, param_value: Any, **kwargs)` — returns SQL for a parameter, while adding the real value in a dict L17
  - `get_parameters(self)` — get dict with parameters and values L30
- **class ParameterizedValueWrapper**(ValueWrapper) L39
  - `get_sql(self, quote_char: str | None=None, secondary_quote_char: str="'", param_wrapper: NamedParameterWrapper | None=None, **kwargs: Any)` L46
- **class ParameterizedFunction**(Function) L73
  - `get_sql(self, **kwargs: Any)` L80
- **class SubQuery**(Criterion) L106
  - `get_sql(self, **kwg: Any)` L115

### frappe.query_builder.utils
- **class PseudoColumnMapper**(PseudoColumn) L15
  - `get_sql(self, **kwargs)` L19
- **class db_type_is**(Enum) L29
- **class ImportMapper**() L34
- **class BuilderIdentificationFailed**(Exception) L43
- `get_query_builder(type_of_db: str)` — [return the query builder object] L48
- `get_query(*args, **kwargs)` L62
- `get_attr(method_string)` L68
- `DocType(*args, **kwargs)` L74
- `Table(*args, **kwargs)` L78
- `patch_query_execute()` — Patch the Query Builder with helper execute method L82
- `patch_query_aggregation()` — Patch aggregation functions to frappe.qb L153
