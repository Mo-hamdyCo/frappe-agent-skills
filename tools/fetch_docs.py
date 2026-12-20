#!/usr/bin/env python3
"""
Download Frappe/ERPNext wiki docs as Markdown (via the site's own llms.txt + per-page .md) into a LOCAL cache.

The cache is for distilling skills (summaries + source links). Do NOT commit it (it is gitignored).

Steps:
  1) See what the index contains and which version prefixes exist:
       python tools/fetch_docs.py --index https://docs.frappe.io/llm/framework.txt --list-prefixes
       python tools/fetch_docs.py --index https://docs.frappe.io/llm/erpnext.txt   --list-prefixes
  2) Download only v15 pages (adjust the regex to what step 1 shows):
       python tools/fetch_docs.py --index https://docs.frappe.io/llm/framework.txt --include '/v15/' --out docs-cache/framework-v15
       python tools/fetch_docs.py --index https://docs.frappe.io/llm/erpnext.txt   --include '/v15/' --out docs-cache/erpnext-v15
Resumable: existing files are skipped. Writes <out>/_manifest.json (url, title, bytes).
"""
import argparse, collections, concurrent.futures as cf, json, pathlib, re, sys, time, urllib.parse, urllib.request

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
UA = {"User-Agent": "frappe-agent-skills-docs-fetch/1.0 (+personal research cache)"}


def get(url, tries=4, timeout=30):
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url}: {last}")


def parse_index(text, index_url):
    seen, out = set(), []
    for title, url in LINK.findall(text):
        url = urllib.parse.urljoin(index_url, url)
        if url in seen or url.endswith(".txt"):
            continue
        seen.add(url)
        out.append((title, url))
    return out


def md_url(url):
    return url if url.endswith(".md") else url.rstrip("/") + ".md"


def local_path(out, url):
    p = urllib.parse.urlparse(url).path.strip("/")
    p = re.sub(r"\.md$", "", p) or "index"
    return out / (p + ".md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--include", help="regex; keep only matching URLs")
    ap.add_argument("--exclude", help="regex; drop matching URLs")
    ap.add_argument("--out", default="docs-cache/out")
    ap.add_argument("--list-prefixes", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--delay", type=float, default=0.2)
    a = ap.parse_args()

    pages = parse_index(get(a.index), a.index)
    if a.list_prefixes:
        c = collections.Counter("/".join(urllib.parse.urlparse(u).path.strip("/").split("/")[:4]) for _, u in pages)
        print(f"{len(pages)} pages in index")
        for k, v in c.most_common(40):
            print(f"{v:5d}  /{k}")
        return
    if a.include:
        pages = [(t, u) for t, u in pages if re.search(a.include, u)]
    if a.exclude:
        pages = [(t, u) for t, u in pages if not re.search(a.exclude, u)]
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    print(f"{len(pages)} pages → {out}")

    def work(item):
        title, url = item
        dest = local_path(out, url)
        if dest.exists() and dest.stat().st_size:
            return {"title": title, "url": url, "file": str(dest), "bytes": dest.stat().st_size, "cached": True}
        time.sleep(a.delay)
        body = get(md_url(url))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding="utf-8")
        return {"title": title, "url": url, "file": str(dest), "bytes": len(body.encode()), "cached": False}

    manifest, failed = [], []
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(work, p): p for p in pages}
        for i, f in enumerate(cf.as_completed(futs), 1):
            try:
                manifest.append(f.result())
            except Exception as e:  # noqa
                failed.append({"url": futs[f][1], "error": str(e)})
            if i % 25 == 0:
                print(f"  {i}/{len(pages)}")
    manifest.sort(key=lambda m: m["url"])
    (out / "_manifest.json").write_text(json.dumps({"pages": manifest, "failed": failed}, indent=1, ensure_ascii=False))
    print(f"ok={len(manifest)} failed={len(failed)} bytes={sum(m['bytes'] for m in manifest)}")
    if failed:
        print("failed urls listed in _manifest.json (re-run to retry)")


if __name__ == "__main__":
    sys.exit(main())
