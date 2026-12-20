# API: assets

### erpnext.assets.dashboard_fixtures
- `get_data()` L14
- `get_dashboards()` L32
- `get_charts(fiscal_year, year_start_date, year_end_date)` L51
- `get_number_cards(fiscal_year, year_start_date, year_end_date)` L149

### erpnext.assets.doctype.asset.asset
- **class Asset**(AccountsController) L46
  - `validate(self)` L127
  - `before_save(self)` L163
  - `before_submit(self)` L167
  - `get_original_asset(self)` — Return the asset this one was (transitively) split from, or itself. L171
  - `on_submit(self)` L179
  - `on_cancel(self)` L189
  - `after_insert(self)` L204
  - `on_trash(self)` L218
  - `after_delete(self)` L222
  - `delete_draft_depreciation_schedules(self)` L225
  - `set_purchase_doc_row_item(self)` L232
  - `get_linked_item(self, purchase_doc_type, purchase_doc)` L247
  - `validate_asset_and_reference(self)` L278
  - `prepare_depreciation_data(self)` L293
  - `validate_item(self)` L300
  - `validate_cost_center(self)` L313
  - `validate_in_use_date(self)` L342
  - `set_missing_values(self)` L355
  - `validate_finance_books(self)` L369
  - `sync_salvage_values(self)` — Derive salvage percentage or expected value from the other when only one changed, as the f L390
  - `validate_category(self)` L420
  - `validate_precision(self)` L431
  - `validate_asset_values(self)` L442
  - `validate_opening_accumulated_depreciation(self)` L487
  - `validate_linked_purchase_docs(self)` L500
  - `validate_gross_and_purchase_amount(self)` L515
  - `make_asset_movement(self)` L527
  - `set_depreciation_rate(self)` L558
  - `is_entered_depreciation_rate(self, settings)` — A Written Down Value rate is entered when it differs from the rate derived from the salvag L570
  - `get_initial_depreciation_rate(self, settings)` L583
  - `validate_asset_finance_books(self, row)` L600
  - `validate_written_down_value_rate(self, row)` L633
  - `validate_depreciation_start_date(self, row)` L645
  - `validate_total_number_of_depreciations_and_frequency(self, row)` L664
  - `validate_opening_depreciation_values(self, row)` L673
  - `set_total_booked_depreciations(self)` L703
  - `validate_expected_value_after_useful_life(self)` L714
  - `validate_cancellation(self)` L746
  - `cancel_asset_capitalizations(self)` — Cancel the submitted capitalizations into this asset, as the asset holds their value. L756
  - `cancel_movement_entries(self)` L765
  - `delete_depreciation_entries(self)` L780
  - `set_status(self, status=None)` — Get and update status L799
  - `get_maintenance_status(self, status: str)` — Out of Order during a pending repair, In Maintenance while maintenance is due. L805
  - `has_due_maintenance(self)` L814
  - `has_pending_repair(self)` L820
  - `get_status(self)` — Returns status based on whether it is draft, submitted, scrapped or depreciated L826
  - `is_sold(self)` L862
  - `get_value_after_depreciation(self, finance_book=None)` L878
  - `get_default_finance_book_idx(self)` L891
  - `get_manual_depreciation_entries(self)` [W] L901
  - `validate_make_gl_entry(self)` L919
  - `get_purchase_document(self)` L956
  - `get_fixed_asset_account(self)` L964
  - `get_cwip_account(self, cwip_enabled=False)` L979
  - `make_gl_entries(self)` L992
  - `check_asset_capitalization_gl_entries(self)` L1040
  - `get_depreciation_rate(self, args, on_validate=False)` [W] L1059
- `has_gl_entries(doctype, docname, target_account)` L1112
- `update_maintenance_status()` L1128
- `has_due_maintenance(asset_name: str)` L1137
- `make_post_gl_entry()` L1151
- `get_asset_naming_series()` L1168
- `make_sales_invoice(asset, item_code, company, serial_no=None)` [W] L1174
- `create_asset_maintenance(asset, item_code, item_name, asset_category, company)` [W] L1207
- `create_asset_repair(company, asset, asset_name)` [W] L1222
- `create_asset_capitalization(company, asset, asset_name, item_code)` [W] L1229
- `create_asset_value_adjustment(asset, asset_category, company)` [W] L1244
- `transfer_asset(args)` [W] L1251
- `get_item_details(item_code, asset_category, gross_purchase_amount)` [W] L1272
- `get_asset_account(account_name, asset=None, asset_category=None, company=None)` L1296
- `make_journal_entry(asset_name)` [W] L1323
- `make_asset_movement(assets, purpose=None)` [W] L1366
- `is_cwip_accounting_enabled(asset_category)` L1406
- `get_asset_value_after_depreciation(asset_name, finance_book=None)` [W] L1411
- `has_active_capitalization(asset)` [W] L1436
- `get_values_from_purchase_doc(purchase_doc_name, item_code, doctype, asset=None)` [W] L1446
- `split_asset(asset_name: str, split_qty: int)` [W] L1498
- `validate_asset_split(existing_asset, split_qty)` L1511
- `update_existing_asset(asset, remaining_qty, new_asset)` L1523
- `create_new_asset_after_split(asset, split_qty)` L1614
- `add_reference_in_jv_on_split(entry_name, new_asset_name, old_asset_name, depreciation_amount)` L1702

### erpnext.assets.doctype.asset.asset_dashboard
- `get_data()` L4

### erpnext.assets.doctype.asset.depreciation
- `post_depreciation_entries(date=None)` L37
- `get_depreciable_asset_depr_schedules_data(date)` L110
- `make_depreciation_entry_for_all_asset_depr_schedules(asset_doc, date=None)` L151
- `get_acc_frozen_upto()` L157
- `get_credit_and_debit_accounts_for_asset_category_and_company(asset_category, company)` L171
- `get_depreciation_cost_center_and_depreciation_series_for_company()` L185
- `make_depreciation_entry(asset_depr_schedule_name, date=None, sch_start_idx=None, sch_end_idx=None, credit_and_debit_accounts=None, depreciation_cost_center_and_depreciation_series=None, accounting_dimensions=None)` [W] L200
- `get_credit_and_debit_accounts(accumulated_depreciation_account, depreciation_expense_account)` L358
- `set_depr_entry_posting_status_for_failed_assets(failed_asset_names)` L373
- `notify_depr_entry_posting_error(failed_asset_names, error_log_names)` L378
- `get_comma_separated_links(names, doctype)` L408
- `scrap_asset(asset_name, scrap_date=None)` [W] L420
- `get_last_depreciation_date(asset_name, finance_book: str | None=None)` L467
- `validate_scrap_date(scrap_date, today_date, purchase_date, calculate_depreciation, asset_name)` L489
- `restore_asset(asset_name)` [W] L520
- `depreciate_asset(asset_doc, date, notes)` L546
- `cancel_depreciation_entries(asset_doc, date)` L565
- `reset_depreciation_schedule(asset_doc, date, notes)` L569
- `modify_depreciation_schedule_for_asset_repairs(asset, notes)` L583
- `reverse_depreciation_entry_made_after_disposal(asset, date)` L596
- `get_depreciation_amount_in_je(journal_entry)` L636
- `disposal_was_made_on_original_schedule_date(schedule_idx, row, posting_date_of_disposal)` L644
- `disposal_happens_in_the_future(posting_date_of_disposal)` L658
- `get_gl_entries_on_asset_regain(asset, selling_amount=0, finance_book=None, voucher_type=None, voucher_no=None, date=None, disposal_values: dict | None=None)` L665
- `get_gl_entries_on_asset_disposal(asset, selling_amount=0, finance_book=None, voucher_type=None, voucher_no=None, date=None, disposal_values: dict | None=None)` L725
- `get_asset_details(asset, finance_book=None, disposal_values: dict | None=None)` L789
- `get_asset_disposal_values(asset, finance_book: str | None=None)` — Current value after depreciation and gross value of the asset, used to post its disposal. L815
- `get_gross_asset_value(asset, finance_book: str | None=None)` — Value carried in the fixed asset account: cost and revaluations. L823
- `get_value_adjustment_amount(asset, finance_book: str | None=None)` — Net Asset Value Adjustments, kept on the asset so that a split shares them. L831
- `get_depreciation_accounts(asset_category, company)` L843
- `get_profit_gl_entries(asset, profit_amount, gl_entries, disposal_account, depreciation_cost_center, date=None)` L889
- `get_disposal_account_and_cost_center(company)` [W] L911
- `get_value_after_depreciation_on_disposal_date(asset: str, disposal_date: DateTimeLikeObject, finance_book: str | None=None)` [W] L930
- `calculate_value_after_depreciation_on_disposal_date(asset: str, disposal_date: DateTimeLikeObject, finance_book: str | None=None)` L937

### erpnext.assets.doctype.asset_activity.asset_activity
- **class AssetActivity**(Document) L9
- `add_asset_activity(asset, subject)` L27
- `get_permission_query_conditions(user: str | None=None, doctype: str | None=None)` — Apply the user's restrictions on Asset (user permissions, query conditions) to its activit L39
- `has_permission(doc, user=None, ptype=None)` L49

### erpnext.assets.doctype.asset_capitalization.asset_capitalization
- **class AssetCapitalization**(StockController) L51
  - `validate(self)` L103
  - `on_update(self)` L118
  - `before_submit(self)` L122
  - `on_submit(self)` L126
  - `before_cancel(self)` L134
  - `cancel_target_asset(self)` — A submitted target asset carries the capitalised value, so it is cancelled together with t L137
  - `on_cancel(self)` L147
  - `set_title(self)` L162
  - `set_missing_values(self, for_validate=False)` L165
  - `split_valuation_rate_for_grouped_stock_items(self)` L209
  - `validate_target_item(self)` L233
  - `validate_target_asset(self)` L250
  - `validate_consumed_stock_item(self)` L281
  - `validate_consumed_asset_item(self)` L294
  - `validate_duplicate_consumed_assets(self)` L327
  - `validate_consumed_asset_disposal_date(self)` L334
  - `validate_service_item(self)` L344
  - `validate_source_mandatory(self)` L363
  - `validate_item(self, item)` L380
  - `get_asset_for_validation(self, asset)` L385
  - `set_warehouse_details(self)` [W] L394
  - `set_asset_values(self)` [W] L406
  - `get_args_for_incoming_rate(self, item)` L419
  - `calculate_totals(self)` L437
  - `update_stock_ledger(self)` L464
  - `make_gl_entries(self, gl_entries=None, from_repost=False)` L481
  - `get_gl_entries(self, warehouse_account=None, default_expense_account=None, default_cost_center=None)` L493
  - `get_target_account(self)` L515
  - `get_gl_entries_for_consumed_stock_items(self, gl_entries, target_account, target_against, precision)` L529
  - `get_gl_entries_for_consumed_asset_items(self, gl_entries, target_account, target_against, precision)` L558
  - `get_gl_entries_for_consumed_service_items(self, gl_entries, target_account, target_against, precision)` L576
  - `get_gl_entries_for_target_item(self, gl_entries, target_account, target_against, precision)` — Debit the target with the net of the consumed credits, which follow the stock ledger on re L598
  - `create_target_asset(self)` L616
  - `update_target_asset(self)` L655
  - `add_to_target_asset_cost(self, amount: float)` L671
  - `update_stock_item_rate(self, row_name: str, valuation_rate: float)` — Called on repost when the stock ledger revalues a consumed stock row. L681
  - `dispose_consumed_assets(self)` — Depreciate consumed assets up to the posting date and mark them capitalized. L707
  - `restore_consumed_asset_items(self)` L729
  - `set_consumed_asset_status(self, asset)` L744
- `check_capitalization_access()` — Every lookup in this file feeds the Asset Capitalization form, so that form is the boundar L764
- `get_target_item_details(item_code=None, company=None)` [W] L770
- `get_target_asset_details(asset=None, company=None)` [W] L809
- `get_consumed_stock_item_details(args)` [W] L837
- `get_warehouse_details(args)` [W] L902
- `get_consumed_asset_details(args)` [W] L928
- `get_service_item_details(args)` [W] L979
- `get_items_tagged_to_wip_composite_asset(params)` [W] L1009
- `process_stock_item(d)` L1060
- `process_fixed_asset(d)` L1079

### erpnext.assets.doctype.asset_capitalization_asset_item.asset_capitalization_asset_item
- **class AssetCapitalizationAssetItem**(Document) L8

### erpnext.assets.doctype.asset_capitalization_service_item.asset_capitalization_service_item
- **class AssetCapitalizationServiceItem**(Document) L8

### erpnext.assets.doctype.asset_capitalization_stock_item.asset_capitalization_stock_item
- **class AssetCapitalizationStockItem**(Document) L8

### erpnext.assets.doctype.asset_category.asset_category
- **class AssetCategory**(Document) L19
  - `validate(self)` L38
  - `validate_finance_books(self)` L45
  - `validate_account_currency(self)` L53
  - `validate_account_types(self)` L75
  - `valide_cwip_account(self)` L103
  - `validate_account_change_for_existing_assets(self)` L121
  - `has_active_assets(self, company: str)` — Submitted assets not disposed of, or draft assets whose purchase is already booked. L143
- `get_asset_category_account(fieldname, item=None, asset=None, account=None, asset_category=None, company=None)` L164

### erpnext.assets.doctype.asset_category_account.asset_category_account
- **class AssetCategoryAccount**(Document) L8

### erpnext.assets.doctype.asset_depreciation_schedule.asset_depreciation_schedule
- **class AssetDepreciationSchedule**(Document) L26
  - `before_save(self)` L62
  - `validate(self)` L69
  - `validate_another_asset_depr_schedule_does_not_exist(self)` L73
  - `validate_manual_schedule(self)` L101
  - `validate_manual_row(self, row, available_for_use_date)` L113
  - `validate_manual_total(self)` L124
  - `set_manual_accumulated_depreciation(self)` L147
  - `on_submit(self)` L155
  - `validate_asset(self)` L159
  - `on_cancel(self)` L174
  - `cancel_depreciation_entries(self)` L179
  - `update_shift_depr_schedule(self)` L191
  - `prepare_draft_asset_depr_schedule_data_from_asset_name_and_fb_name(self, asset_name, fb_name)` L201
  - `prepare_draft_asset_depr_schedule_data(self, asset_doc, row, date_of_disposal=None, date_of_return=None, update_asset_finance_book_row=True)` L216
  - `have_asset_details_been_modified(self, asset_doc)` L238
  - `not_manual_depr_or_have_manual_depr_details_been_modified(self, row)` L245
  - `should_prepare_depreciation_schedule(self, have_asset_details_been_modified, not_manual_depr_or_have_manual_depr_details_been_modified)` L254
  - `set_draft_asset_depr_schedule_details(self, asset_doc, row)` L270
  - `make_depr_schedule(self, asset_doc, row, date_of_disposal=None, update_asset_finance_book_row=True, value_after_depreciation=None)` L286
  - `truncate_manual_depr_schedule(self, asset_doc, row, date_of_disposal)` L312
  - `get_disposal_period_start_date(self, asset_doc, row)` L337
  - `clear_depr_schedule(self)` — Keep the booked rows; rows booked after an unbooked one are put back in place later. L353
  - `add_booked_row(self, schedule_date, schedule_idx: int)` — Keep a row booked after an unbooked one in place of regenerating it. L366
  - `add_remaining_booked_rows(self)` L385
  - `get_adjusted_depreciation_amount(self, depreciation_amount_without_pro_rata, depreciation_amount_for_last_row)` L610
  - `get_depreciation_amount_for_first_row(self)` L626
  - `add_depr_schedule_row(self, schedule_date, depreciation_amount, schedule_idx)` L629
  - `set_accumulated_depreciation(self, asset_doc, row, date_of_disposal=None, date_of_return=None, ignore_booked_entry=False)` L648
- `get_total_days(date, frequency)` L799
- `get_depreciation_amount(asset_depr_schedule, asset, depreciable_value, yearly_opening_wdv, fb_row, schedule_idx=0, prev_depreciation_amount=0, has_wdv_or_dd_non_yearly_pro_rata=False, number_of_pending_depreciations=0, prev_per_day_depr=0)` L806
- `get_straight_line_or_manual_depr_amount(asset_depr_schedule, asset, row, schedule_idx, number_of_pending_depreciations)` L836
- `get_daily_prorata_based_straight_line_depr(asset, row, schedule_idx, number_of_pending_depreciations, amount)` L882
- `get_daily_depr_amount(asset, row, schedule_idx, amount)` L893
- `get_shift_depr_amount(asset_depr_schedule, asset, row, schedule_idx)` L949
- `get_asset_shift_factors_map()` L980
- `get_default_shift_name()` L984
- `get_wdv_or_dd_depr_amount(asset, fb_row, depreciable_value, yearly_opening_wdv, schedule_idx, prev_depreciation_amount, has_wdv_or_dd_non_yearly_pro_rata, asset_depr_schedule, prev_per_day_depr)` L992
- `get_default_wdv_or_dd_depr_amount(asset, fb_row, depreciable_value, schedule_idx, prev_depreciation_amount, has_wdv_or_dd_non_yearly_pro_rata, asset_depr_schedule, prev_per_day_depr)` L1015
- `get_monthly_depr_amount(fb_row, schedule_idx, depreciable_value)` — Returns monthly depreciation amount when year changes L1107
- `get_monthly_depr_amount_based_on_prev_per_day_depr(fb_row, schedule_idx, prev_per_day_depr)` — " L1120
- `get_per_day_depr(fb_row, depreciable_value, from_date)` L1131
- `make_draft_asset_depr_schedules_if_not_present(asset_doc)` L1151
- `make_draft_asset_depr_schedules(asset_doc)` L1166
- `make_draft_asset_depr_schedule(asset_doc, row)` L1176
- `update_draft_asset_depr_schedules(asset_doc)` L1186
- `convert_draft_asset_depr_schedules_into_active(asset_doc)` L1198
- `cancel_asset_depr_schedules(asset_doc)` L1208
- `make_new_active_asset_depr_schedules_and_cancel_current_ones(asset_doc, notes, date_of_disposal=None, date_of_return=None, value_after_depreciation=None, ignore_booked_entry=False, difference_amount=None)` L1218
- `is_depreciation_rate_entered(asset_doc, row)` — Finance books saved before the flag existed are judged by their first schedule. L1270
- `get_first_depreciation_schedule(asset: str, finance_book: str | None)` L1279
- `get_temp_asset_depr_schedule_doc(asset_doc, row, date_of_disposal=None, date_of_return=None, update_asset_finance_book_row=False, new_depr_schedule=None)` L1296
- `get_asset_depreciation_schedule(asset_name, status, finance_book=None)` [W] L1342
- `get_depr_schedule(asset_name, status, finance_book=None)` L1347
- `get_asset_depr_schedule_doc(asset_name, status, finance_book=None)` L1356
- `get_asset_depr_schedule_name(asset_name, status, finance_book=None)` L1367
- `is_first_day_of_the_month(date)` L1389

### erpnext.assets.doctype.asset_finance_book.asset_finance_book
- **class AssetFinanceBook**(Document) L8

### erpnext.assets.doctype.asset_maintenance.asset_maintenance
- **class AssetMaintenance**(Document) L12
  - `validate(self)` L34
  - `is_schedule_changed(self, task)` — Schedule changed but the next due date did not, e.g. through the API. L50
  - `on_update(self)` L60
  - `after_delete(self)` L65
  - `sync_maintenance_tasks(self)` L70
- `assign_tasks(asset_maintenance_name, assign_to_member, maintenance_task, next_due_date)` L95
- `calculate_next_due_date(periodicity, start_date=None, end_date=None, last_completion_date=None, next_due_date=None)` [W] L116
- `update_maintenance_log(asset_maintenance, item_code, item_name, task)` L151
- `get_team_members(doctype, txt, searchfield, start, page_len, filters)` [W] L193
- `get_maintenance_log(asset_name)` [W] L200

### erpnext.assets.doctype.asset_maintenance_log.asset_maintenance_log
- **class AssetMaintenanceLog**(Document) L15
  - `validate(self)` L45
  - `validate_task(self)` L59
  - `on_submit(self)` L69
  - `on_cancel(self)` L75
  - `revert_maintenance_task(self)` L79
  - `drives_task_schedule(self, task)` L94
  - `update_maintenance_task(self)` L111
  - `update_asset_status(self)` L128
- `update_asset_maintenance_log_status()` L134
- `get_maintenance_tasks(doctype, txt, searchfield, start, page_len, filters)` [W] L147

### erpnext.assets.doctype.asset_maintenance_task.asset_maintenance_task
- **class AssetMaintenanceTask**(Document) L8

### erpnext.assets.doctype.asset_maintenance_team.asset_maintenance_team
- **class AssetMaintenanceTeam**(Document) L9
  - `validate(self)` L29
  - `validate_unique_members(self)` L32

### erpnext.assets.doctype.asset_movement.asset_movement
- **class AssetMovement**(Document) L17
  - `validate(self)` L37
  - `validate_asset(self, d)` L43
  - `validate_movement(self, d)` L51
  - `validate_transaction_date(self, d)` L59
  - `validate_location_and_employee(self, d)` L71
  - `validate_location(self, d)` L75
  - `validate_employee(self, d)` L98
  - `on_submit(self)` L119
  - `on_cancel(self)` L122
  - `set_latest_location_and_custodian_in_asset(self)` L125
  - `get_latest_location_and_custodian(self, asset)` — Location and custodian each come from the latest submitted movement that sets them. L134
  - `get_latest_movement_value(self, asset: str, field, condition)` L148
  - `update_asset_location_and_custodian(self, asset_id, location, employee)` — Return the changed location and the previous custodian (None if the custodian is unchanged L165
  - `log_asset_activity(self, asset_id, location, employee, previous_custodian=None)` L179

### erpnext.assets.doctype.asset_movement_item.asset_movement_item
- **class AssetMovementItem**(Document) L9

### erpnext.assets.doctype.asset_repair.asset_repair
- **class AssetRepair**(AccountsController) L32
  - `validate(self)` L68
  - `validate_purchase_invoice_status(self)` L78
  - `on_update(self)` L88
  - `validate_asset(self)` L91
  - `validate_dates(self)` L104
  - `update_status(self)` L110
  - `set_stock_items_cost(self)` L122
  - `calculate_total_repair_cost(self)` L126
  - `before_submit(self)` L132
  - `cancel_sabb(self)` L178
  - `before_cancel(self)` L185
  - `on_cancel(self)` L227
  - `cancel_stock_entry(self)` L231
  - `after_delete(self)` L238
  - `check_repair_status(self)` L241
  - `set_downtime(self)` L245
  - `check_for_stock_items_and_warehouse(self)` L252
  - `increase_asset_value(self)` L256
  - `decrease_asset_value(self)` L268
  - `update_value_after_depreciation(self, total_repair_cost: float)` L280
  - `get_total_value_of_stock_consumed(self)` L289
  - `decrease_stock_quantity(self)` L297
  - `set_consumed_items_cost_from_stock_entry(self)` — Use the stock ledger's outgoing value, which the GL also uses, instead of the entered rate L335
  - `validate_serial_no(self, stock_item)` L353
  - `make_gl_entries(self, cancel=False)` L368
  - `get_gl_entries(self)` L373
  - `get_gl_entries_for_repair_cost(self, gl_entries, fixed_asset_account)` L382
  - `get_gl_entries_for_consumed_items(self, gl_entries, fixed_asset_account)` L431
  - `modify_depreciation_schedule(self)` L484
  - `calculate_last_schedule_date(self, asset, row, extra_months)` L494
  - `revert_depreciation_schedule_on_cancellation(self)` L518
  - `calculate_last_schedule_date_before_modification(self, asset, row, extra_months)` L527
- `get_downtime(failure_date, completion_date)` [W] L553
- `get_repair_cost_for_purchase_invoice(purchase_invoice: str)` [W] — Get the total repair cost from GL entries for a purchase invoice. L559

### erpnext.assets.doctype.asset_repair_consumed_item.asset_repair_consumed_item
- **class AssetRepairConsumedItem**(Document) L8

### erpnext.assets.doctype.asset_shift_allocation.asset_shift_allocation
- **class AssetShiftAllocation**(Document) L25
  - `after_insert(self)` L46
  - `validate(self)` L49
  - `before_submit(self)` L56
  - `on_submit(self)` L59
  - `on_cancel(self)` L62
  - `fetch_and_set_depr_schedule(self)` L67
  - `set_booked_journal_entries(self)` — Take booked entries from the active schedule, as depreciation may be posted after the allo L97
  - `validate_invalid_shift_change(self)` L106
  - `update_depr_schedule(self)` L115
  - `allocate_shift_diff_in_depr_schedule(self)` L141
  - `create_new_asset_depr_schedule(self)` L237
  - `restore_previous_depr_schedule(self)` L271
  - `validate_previous_depr_schedule_restorable(self, active_schedule_doc: Document)` L283
- `replace_active_depr_schedule(active_schedule_doc: Document, new_schedule_doc: Document)` L294
- `get_schedule_rows(schedule: list)` L302
- `find_subsets_with_sum(numbers, k, target_sum, current_subset, result)` L314

### erpnext.assets.doctype.asset_shift_factor.asset_shift_factor
- **class AssetShiftFactor**(Document) L10
  - `validate(self)` L24
  - `validate_shift_factor(self)` L28
  - `validate_default(self)` L32

### erpnext.assets.doctype.asset_value_adjustment.asset_value_adjustment
- **class AssetValueAdjustment**(Document) L24
  - `validate(self)` L47
  - `before_cancel(self)` L56
  - `validate_asset_not_split(self)` L60
  - `validate_finance_book(self)` L74
  - `validate_asset_submitted(self)` L90
  - `validate_asset_not_disposed(self)` L94
  - `on_submit(self)` L103
  - `on_cancel(self)` L113
  - `validate_date(self)` L123
  - `validate_new_asset_value(self)` L142
  - `set_difference_amount(self)` L146
  - `set_current_asset_value(self)` L149
  - `make_depreciation_entry(self)` L153
  - `cancel_asset_revaluation_entry(self)` L223
  - `update_asset(self, asset_value=None)` L233
  - `update_asset_value_after_depreciation(self, difference_amount)` L266
  - `get_adjusted_salvage_value_amount(self, row, difference_amount)` L284
- `get_value_of_accounting_dimensions(asset_name)` [W] L289

### erpnext.assets.doctype.depreciation_schedule.depreciation_schedule
- **class DepreciationSchedule**(Document) L8

### erpnext.assets.doctype.linked_location.linked_location
- **class LinkedLocation**(Document) L8

### erpnext.assets.doctype.location.location
- **class Location**(NestedSet) L15
  - `validate(self)` L39
  - `on_update(self)` L45
  - `on_trash(self)` L49
  - `calculate_location_area(self)` L55
  - `get_location_features(self)` L62
  - `set_location_features(self, features)` L73
  - `update_ancestor_location_features(self)` L82
  - `remove_ancestor_location_features(self)` L110
  - `add_child_property(self)` L121
  - `feature_seperator(self, child_feature=None)` L133
- `compute_area(features)` — Calculate the total area for a set of location features. L146
- `get_children(doctype, parent=None, location=None, is_root=False)` [W] L214
- `add_node()` [W] L233
- `on_doctype_update()` L245

### erpnext.assets.doctype.maintenance_team_member.maintenance_team_member
- **class MaintenanceTeamMember**(Document) L8

### erpnext.assets.report.fixed_asset_register.fixed_asset_register
- `execute(filters=None)` L22
- `get_data(filters)` L35
- `get_asset_value(asset, depreciation_amount: float, revaluation_amount: float, end_date=None)` — An asset disposed by the end of the period is no longer in the books, so it carries no val L122
- `is_disposed_by(asset, end_date)` L135
- `get_report_end_date(filters)` L142
- `get_conditions(filters)` L149
- `prepare_chart_data(data, filters)` L195
- `get_assets_linked_to_fb(filters)` L254
- `get_asset_depreciation_amount_map(filters, finance_book)` L281
- `get_asset_value_adjustment_map(filters, finance_book)` L332
- `get_group_by_data(group_by, conditions, assets_linked_to_fb, depreciation_amount_map, revaluation_amount_map, end_date)` L383
- `get_purchase_receipt_supplier_map()` L427
- `get_purchase_invoice_supplier_map()` L442
- `get_columns(filters)` L457
