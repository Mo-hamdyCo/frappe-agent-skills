# API: build

### frappe.build
- **class AssetsNotDownloadedError**(Exception) L24
- **class AssetsDontExistError**(Exception) L28
- `download_file(url, prefix)` L32
- `build_missing_files()` — Check which files dont exist yet from the assets.json and run build for those files L45
- `get_assets_link(frappe_head)` L78
- `fetch_assets(url, frappe_head)` L99
- `setup_assets(assets_archive)` L113
- `download_frappe_assets(verbose=True)` — Downloads and sets up Frappe assets if they exist based on the current L137
- `symlink(target, link_name, overwrite=False)` — Create a symbolic link named link_name pointing to target. L170
- `setup()` L210
- `bundle(mode, apps=None, hard_link=False, verbose=False, skip_frappe=False, files=None, save_metafiles=False)` — concat / minify js files L223
- `watch(apps=None)` — watch and rebuild if necessary L261
- `check_node_executable()` L279
- `get_node_env()` L289
- `get_safe_max_old_space_size()` L293
- `generate_assets_map()` L309
- `setup_assets_dirs()` L345
- `clear_broken_symlinks()` L350
- `unstrip(message: str)` — Pads input string on the right side until the last available column in the terminal L357
- `make_asset_dirs(hard_link=False)` L373
- `link_assets_dir(source, target, hard_link=False)` L393
- `scrub_html_template(content)` — Returns HTML content with removed whitespace and comments L409
- `html_to_js_template(path, content)` — returns HTML template content as Javascript code, adding it to `frappe.templates` L420
