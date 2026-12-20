# API: share

### frappe.share
- `add(doctype: str, name: str | int, user: str | None=None, read: str | bool | int=1, write: str | bool | int=0, submit: str | bool | int=0, share: str | bool | int=0, everyone: str | bool | int=0, notify: str | bool | int=0, **kwargs)` [W] — Expose function without flags to the client-side L21
- `validate_user_access(user: str | None, label: str)` — Raise the same error as for a missing user when User Permissions hide `user` from the call L48
- `add_docshare(doctype, name, user=None, read=1, write=0, submit=0, share=0, everyone=0, flags=None, notify=0)` — Share the given document with a user. L58
- `remove(doctype, name, user, flags=None)` L97
- `set_permission(doctype: str, name: str | int, user: str | None, permission_to: str, value: str | bool | int=1, everyone: str | bool | int=0)` [W] — Expose function without flags to the client-side L105
- `set_docshare_permission(doctype, name, user, permission_to, value=1, everyone=0, flags=None)` — Set share permission. L119
- `get_users(doctype: str, name: str)` [W] — Get list of users with which this document is shared L157
- `get_shared(doctype, user=None, rights=None, *, filters=None, limit=None)` — Get list of shared document names for given user and DocType. L186
- `get_shared_doctypes(user=None)` — Return list of doctypes in which documents are shared for the given user. L220
- `get_share_name(doctype, name, user, everyone)` L234
- `check_share_permission(doctype, name, permissions=None)` — Check if the user can share with other users and has the permissions they are trying to gr L247
- `notify_assignment(shared_by, doctype, doc_name, everyone, notify=0)` L278
