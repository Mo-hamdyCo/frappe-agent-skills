# API: defaults

### frappe.defaults
- `set_user_default(key, value, user=None, parenttype=None)` L12
- `add_user_default(key, value, user=None, parenttype=None)` L16
- `get_user_default(key, user=None)` L20
- `get_user_permission_default(key, defaults)` L42
- `get_user_default_as_list(key, user=None)` L60
- `is_a_user_permission_key(key)` L78
- `not_in_user_permission(key, value, user=None)` L82
- `get_user_permissions(user=None)` L96
- `get_defaults(user=None)` L105
- `clear_user_default(key, user=None)` L121
- `set_global_default(key, value)` L128
- `add_global_default(key, value)` L132
- `get_global_default(key)` L136
- `set_default(key, value, parent, parenttype='__default')` — Override or add a default value. L149
- `add_default(key, value, parent, parenttype=None)` L176
- `clear_default(key=None, value=None, parent=None, name=None, parenttype=None)` — Clear a default value by any of the given parameters and delete caches. L191
- `get_defaults_for(parent='__default')` — get all defaults L232
