# API: monitor

### frappe.monitor
- `start(transaction_type='request', method=None, kwargs=None)` L28
- `stop(response=None)` L33
- `add_data_to_monitor(**kwargs)` — Add additional custom key-value pairs along with monitor log. L38
- `get_trace_id()` — Get unique ID for current transaction. L45
- `log_file()` L51
- **class Monitor**() L55
  - `collect_request_meta(self)` L76
  - `collect_job_meta(self, method, kwargs)` L90
  - `add_custom_data(self, **kwargs)` L101
  - `dump(self, response=None)` L105
  - `store(self)` L128
- `flush()` L141
