# API: github

### .github.helper.roulette
- `fetch_pr_data(pr_number, repo, endpoint='')` L14
- `req(url)` — Simple resilient request call to handle rate limits. L24
- `get_files_list(pr_number, repo='frappe/frappe')` L44
- `get_queue_files(repo, base, head)` — Files a merge queue group changes, or None when GitHub cuts the list short. L48
- `queue_runs(build_type, files)` L58
- `get_output(command, shell=True)` L67
- `has_skip_ci_label(pr_number, repo='frappe/frappe')` L73
- `has_run_server_tests_label(pr_number, repo='frappe/frappe')` L77
- `has_run_ui_tests_label(pr_number, repo='frappe/frappe')` L81
- `is_hotfix_pr(pr_number, repo='frappe/frappe')` — Check if the PR targets a hotfix branch, whose tests run on the weekly release PR instead. L85
- `has_label(pr_number, label, repo='frappe/frappe')` L90
- `is_py(file)` L100
- `is_ci(file)` L104
- `is_frontend_code(file)` L108
- `is_docs(file)` — Check if the file is documentation, image or the translation template (no runtime effect). L116
