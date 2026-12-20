# API: rate_limiter

### frappe.rate_limiter
- `apply()` L16
- `update()` L23
- `respond()` L28
- **class RateLimiter**() L33
  - `apply(self)` L70
  - `reject(self)` L75
  - `update(self)` L78
  - `headers(self)` L82
  - `record_request_end(self)` L94
  - `respond(self)` L100
- `rate_limit(key: str | None=None, limit: int | Callable=5, seconds: int=24 * 60 * 60, methods: str | list='ALL', ip_based: bool=True)` — Decorator to rate limit an endpoint. L105
