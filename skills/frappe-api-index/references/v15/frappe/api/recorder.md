# API: recorder

### frappe.recorder
- **class RecorderConfig**() L36
  - `store(self)` L50
  - `retrieve(cls)` L54
  - `delete()` L58
- `record_sql(*args, **kwargs)` L62
- `get_current_stack_frames()` L88
- `post_process()` — post process all recorded values. L105
- `mark_duplicates(request)` L140
- `normalize_query(query: str)` — Attempt to normalize query by removing variables. L154
- `record(force=False)` L182
- `dump()` L189
- **class Recorder**() L195
  - `register(self, data)` L241
  - `cleanup(self)` L244
  - `process_profiler(self)` L249
  - `dump(self)` L258
- `do_not_record(function)` L297
- `administrator_only(function)` L308
- `status(*args, **kwargs)` [W] L321
- `start(record_jobs: bool=True, record_requests: bool=True, record_sql: bool=True, profile: bool=False, capture_stack: bool=True, explain: bool=True, request_filter: str='/', jobs_filter: str='', *args, **kwargs)` [W] L328
- `stop(*args, **kwargs)` [W] L356
- `get(uuid: str | None=None, *args, **kwargs)` [W] L364
- `export_data(*args, **kwargs)` [W] L375
- `delete(*args, **kwargs)` [W] L382
- `record_queries(func: Callable)` — Decorator to profile a specific function using recorder. L387
- `import_data(file: str)` [W] L407
