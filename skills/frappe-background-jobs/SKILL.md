---
name: frappe-background-jobs
description: Frappe v15 background jobs and scheduler. Use when queueing work with frappe.enqueue or enqueue_doc, avoiding duplicate jobs, choosing queues and timeouts, defining scheduler_events (hourly, daily, cron, long variants), or writing safe batched sync and report jobs.
---

# Background Jobs and Scheduler (v15)

Source: `frappe/utils/background_jobs.py`, `core/doctype/scheduled_job_type/scheduled_job_type.json`.

## frappe.enqueue

Signature (v15):
```python
frappe.enqueue(method, queue="default", timeout=None, event=None, is_async=True,
               job_name=None, now=False, enqueue_after_commit=False, *,
               on_success=None, on_failure=None, at_front=False,
               job_id=None, deduplicate=False, **kwargs)
```

- `queue`: `"short"`, `"default"` or `"long"`. Pick by expected runtime; set `timeout` for anything long.
- `enqueue_after_commit=True`: queue only after the current transaction commits. Use it when the job reads data written in this request, otherwise the worker may not see it.
- `job_id` + `deduplicate=True`: skip queuing if a job with that id is already queued. Use a stable id such as `f"sync::{doc.name}"`.
- `job_name` is deprecated in favour of `job_id`.
- `now=True` runs it immediately in-process (useful in tests).
- `frappe.enqueue_doc(doctype, name, method, queue="default", timeout=300, ...)` runs a method on a document in a worker.
- Pass only JSON-friendly arguments (names, ids, primitives). Never pass documents or connections.

```python
frappe.enqueue(
    "my_app.jobs.sync_invoice",
    queue="long", timeout=1800,
    job_id=f"sync::{doc.name}", deduplicate=True,
    enqueue_after_commit=True,
    invoice=doc.name,
)
```

## Job rules

- Idempotent: running twice must not duplicate data. Key on a unique external id.
- Re-load documents inside the job; do not trust stale arguments.
- Process in batches; a job may call `frappe.db.commit()` per batch (this is the one place commits are normal).
- Catch per-item errors, call `frappe.log_error(title=..., message=...)`, and continue; fail the whole job only for systemic errors.
- Set the right user if permissions matter (`frappe.set_user`).

## Scheduler events (hooks.py)

```python
scheduler_events = {
    "daily": ["my_app.tasks.daily_cleanup"],
    "hourly": ["my_app.tasks.sync"],
    "cron": {
        "*/15 * * * *": ["my_app.tasks.every_15_min"],
    },
}
```
Frequencies available in v15 (Scheduled Job Type options): All, Hourly, Hourly Long, Hourly Maintenance, Daily, Daily Long, Daily Maintenance, Weekly, Weekly Long, Monthly, Monthly Long, Cron, Yearly, Annual. The `*_long` variants run on the long queue for slow jobs. Cron uses standard 5-field expressions.

- After changing `scheduler_events`, run `bench migrate` so Scheduled Job Types are synced.
- Verify with `bench --site <site> doctor` and the Scheduled Job Log DocType.
- Keep each scheduled function short: enqueue heavy work instead of doing it inline.

## Checklist

1. Is it idempotent and deduplicated?
2. Does it need `enqueue_after_commit`?
3. Right queue and timeout?
4. Batched, with error logging and no silent failures?
5. Is the schedule frequency realistic for the data volume?
