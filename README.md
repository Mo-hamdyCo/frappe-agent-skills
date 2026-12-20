# Frappe Agent Skills

Skills that make an AI coding agent (AntiGravity, Claude Code, Codex, Cursor, etc.) productive on **Frappe Framework v15 and ERPNext** without re-reading the whole codebase or re-implementing functions that already exist.

| Skill | Purpose |
|---|---|
| `frappe-api-index` | Generated index of all public functions, whitelisted endpoints, DocType schemas and hooks for `frappe` + `erpnext` v15. Pinned to a commit. |
| `frappe-conventions` | How to extend Frappe safely: extension points, DB/permission rules, jobs, fixtures, patches, tests. |
| `frappe-document-lifecycle` | Exact event order for insert/save/submit/cancel/delete, doc_events hooks, naming, writes that skip events. |
| `frappe-permissions-and-api` | Permission layers, permission hooks, whitelisted methods, REST endpoints, get_list vs get_all. |
| `frappe-background-jobs` | `frappe.enqueue` (queues, dedup, after-commit) and `scheduler_events`. |
| `erpnext-domain` | Ledgers, repost tools, submit/cancel, frozen dates, stock rules for ERPNext customizations. |

The index is **generated from source with Python's `ast` module** (nothing imported or executed, no LLM-written API text), so it cannot hallucinate functions.

## Install

```bash
npx skills add <Mo-hamdyCo>/frappe-agent-skills
# single skill
npx skills add <Mo-hamdyCo>/frappe-agent-skills --skill frappe-api-index
```

Manual (AntiGravity): copy the folders in `skills/` to your workspace `.agent/skills/` or your global skills directory. Check the exact path for your AntiGravity version.

Other agents: copy to the agent's skills directory (e.g. `~/.claude/skills/` for Claude Code).

## Regenerate for your bench

```bash
python tools/build_index.py --version v15 \
  --app frappe=~/frappe-bench/apps/frappe \
  --app erpnext=~/frappe-bench/apps/erpnext \
  --app hrms=~/frappe-bench/apps/hrms \
  --out skills/frappe-api-index/references
```

Pass any custom app the same way to index your own functions.

## Versions

| Version | Status |
|---|---|
| v15 | Included (frappe 15.131.1 @ c8cb10b, erpnext 15.129.3 @ cd8b39d) |
| v16 | Run the GitHub Action with `version-16`, then update the skills' text for v16 differences |

The `regenerate-index` workflow opens a PR with the refreshed index.

## Status and provenance

- `frappe-api-index`: generated from the v15 source code (verified by construction).
- `frappe-conventions`, `frappe-document-lifecycle`, `frappe-permissions-and-api`, `frappe-background-jobs`, `erpnext-domain`: each claim was checked with grep against the v15 source (frappe 15.131.1, erpnext 15.129.3); source paths are cited in brackets. Claims that could not be verified were removed. These skills were **not** built from the official docs site.
- Official docs can be cached locally with `tools/fetch_docs.py` (uses the site's `llms.txt` and per-page `.md`). The cache is gitignored; skills should summarise and link to the source page, not copy it.

## Roadmap

- Topic skills distilled from the v15 docs (permissions, workflow, naming, print, reports, REST, background jobs, accounting, stock, ...)

- JS client API index (`frm`, `frappe.ui`)
- HRMS index
- MCP server exposing the same index plus live-site read/write (v15)

## License

MIT
