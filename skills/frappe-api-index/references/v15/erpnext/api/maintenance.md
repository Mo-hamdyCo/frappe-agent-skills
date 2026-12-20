# API: maintenance

### erpnext.maintenance.doctype.maintenance_schedule.maintenance_schedule
- **class MaintenanceSchedule**(TransactionBase) L15
  - `generate_schedule(self)` [W] L51
  - `validate_end_date_visits(self)` [W] L74
  - `on_submit(self)` L97
  - `create_schedule_list(self, start_date, end_date, no_of_visit, sales_person)` L163
  - `validate_schedule_date_for_holiday_list(self, schedule_date, sales_person, start_date)` L188
  - `validate_maintenance_detail(self)` L210
  - `validate_sales_order(self)` L232
  - `validate_items_table_change(self)` L244
  - `validate_no_of_visits(self)` L264
  - `validate(self)` L267
  - `validate_serial_no_bundle(self)` L276
  - `on_update(self)` L293
  - `update_amc_date(self, serial_nos, amc_expiry_date=None)` L296
  - `validate_serial_no(self, item_code, serial_nos, amc_start_date)` L302
  - `get_delivery_dates(self, item_code, serial_nos)` — Latest Delivery Note or Sales Invoice posting per serial, read once for all serials. L356
  - `validate_schedule(self)` L381
  - `check_serial_no_added(self)` L403
  - `on_cancel(self)` L418
  - `get_other_amc_expiry_dates(self, item_code, serial_nos)` — Latest end date per serial across the item's other submitted schedules. L433
  - `on_trash(self)` L457
  - `get_pending_data(self, data_type, s_date=None, item_name=None)` [W] L461
- `validate_serial_no_for_customer(serial, customer)` — Refuse a serial still in stock; warn when it was sold to another customer. L486
- `get_legacy_delivery_dates(item_code: str, serial_nos: list[str])` — Latest delivery per serial kept on the Stock Ledger Entry itself, from before Serial and B L505
- `get_serial_nos_from_schedule(item_code, schedule=None)` [W] L528
- `make_maintenance_visit(source_name, target_doc=None, item_name=None, s_id=None)` [W] L543

### erpnext.maintenance.doctype.maintenance_schedule_detail.maintenance_schedule_detail
- **class MaintenanceScheduleDetail**(Document) L8

### erpnext.maintenance.doctype.maintenance_schedule_item.maintenance_schedule_item
- **class MaintenanceScheduleItem**(Document) L8

### erpnext.maintenance.doctype.maintenance_visit.maintenance_visit
- **class MaintenanceVisit**(TransactionBase) L19
  - `validate_serial_no(self)` L56
  - `validate_purpose_table(self)` L69
  - `get_schedule_details(self)` L73
  - `validate_maintenance_date(self)` L82
  - `validate_schedule_details(self)` L98
  - `validate_schedule_customer(self)` L104
  - `validate_warranty_claims(self)` L126
  - `validate_schedule_rows(self, details)` L149
  - `validate(self)` L173
  - `update_status_and_actual_date(self)` L181
  - `get_submitted_schedule_visits(self, details)` — Submitted visits referencing the schedule rows, latest first, locked so concurrent cancels L200
  - `update_customer_issue(self, flag)` L230
  - `is_superseded_by_completed_visit(self, warranty_claim: str)` — Submitting or cancelling a non-final visit must not reopen a claim closed by a completed v L284
  - `check_if_last_visit(self)` — check if last maintenance visit against same Warranty Claim L307
  - `on_submit(self)` L332
  - `on_cancel(self)` L337
  - `on_update(self)` L342
- `get_user_of_sales_person(sales_person: str | None)` — Resolved By on a Warranty Claim is a User; a Sales Person maps to one through its Employee L346
- `was_delivered_to(serial_no: str, item_code: str, customer: str)` — Whether the serial was ever delivered to the customer, e.g. before coming back for repair. L352
- `has_delivery_to(deliveries: list, customer: str)` L359
- `get_bundle_deliveries(serial_no: str)` L367
- `get_legacy_deliveries(serial_no: str, item_code: str)` — Deliveries kept on the Stock Ledger Entry itself, from before Serial and Batch Bundles. L382

### erpnext.maintenance.doctype.maintenance_visit_purpose.maintenance_visit_purpose
- **class MaintenanceVisitPurpose**(Document) L8
