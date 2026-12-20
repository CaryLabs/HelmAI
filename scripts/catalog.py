"""Validate the HelmAI catalog and generate its Chinese and English Markdown views."""

import argparse
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("zh", "en")
HOME_README = {"en": "README.md", "zh": "README.zh.md"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
THREADKEEP = re.compile(r"(?i)(?:^|\.)threadkp\.com\Z")
GENERATED = "<!-- Generated from catalog/*.json; do not edit this page directly. -->"
ATX_ID = re.compile(r'<a (?:id|name)="([^"]+)"></a>')


def fail(where, message):
    raise ValueError(f"{where}: {message}")


def reject_duplicate_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key {key!r}")
        out[key] = value
    return out


def exact_fields(obj, required, optional, where):
    if not isinstance(obj, dict):
        fail(where, "expected an object")
    missing, extra = required - obj.keys(), obj.keys() - required - optional
    if missing or extra:
        fail(where, f"missing keys {sorted(missing)}; unexpected keys {sorted(extra)}")


def one_line(value, where, allow_empty=False):
    if not isinstance(value, str) or value != value.strip():
        fail(where, "expected a trimmed string")
    if not value and not allow_empty:
        fail(where, "must not be empty")
    if any(ord(c) < 32 for c in value) or "|" in value:
        fail(where, "table fields must be one line without pipes")
    return value


def url_key(url, where):
    if not isinstance(url, str) or re.search(r"[\s|<>()\\]", url):
        fail(where, "expected a clean HTTPS URL")
    try:
        u = urlsplit(url)
        port = u.port
    except ValueError as exc:
        fail(where, f"invalid URL: {exc}")
    if u.scheme != "https" or not u.hostname or "." not in u.hostname or u.username is not None:
        fail(where, "expected an HTTPS URL with a public-looking hostname and no credentials")
    host = u.hostname.rstrip(".")
    if THREADKEEP.search(host):
        fail(where, "Threadkeep belongs only in the English case-study document")
    domain = host + (f":{port}" if port is not None and port != 443 else "")
    query = urlencode(sorted(parse_qsl(u.query, keep_blank_values=True)))
    return urlunsplit(("https", domain, u.path.rstrip("/") or "/", query, ""))


def valid_product_icon(asset):
    data = asset.read_bytes()
    if asset.suffix == ".png":
        return data.startswith(b"\x89PNG\r\n\x1a\n")
    if b"<!" in data:
        return False
    try:
        svg = ElementTree.fromstring(data)
    except ElementTree.ParseError:
        return False
    ns = "{http://www.w3.org/2000/svg}"
    allowed = {
        ns + "svg": {"fill", "role", "viewBox"},
        ns + "title": set(),
        ns + "path": {"d", "fill"},
    }
    return (svg.tag == ns + "svg"
            and all(el.tag in allowed and el.attrib.keys() <= allowed[el.tag]
                    and re.fullmatch(r"#[0-9a-fA-F]{3,8}|none",
                                     el.get("fill", "none"))
                    for el in svg.iter()))


def load_catalog(data_dir):
    records = []
    seen_urls, seen_orders = {}, set()
    for path in sorted(data_dir.glob("*.json")):
        if path.name == "_layers.json":
            continue
        if not SLUG.fullmatch(path.stem):
            fail(path.name, "filename must be a kebab-case category slug")
        try:
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        except (ValueError, OSError) as exc:
            fail(path.name, str(exc))
        exact_fields(data, {"order", "title", "tools"}, {"notes"}, path.name)
        order = data["order"]
        if type(order) is not int or order < 1 or order in seen_orders:
            fail(path.name, "category order must be a unique positive integer")
        seen_orders.add(order)
        exact_fields(data["title"], set(LANGUAGES), set(), f"{path.name}.title")
        for lang, title in data["title"].items():
            one_line(title, f"{path.name}.title.{lang}")
        notes = data.get("notes")
        if "notes" in data:
            exact_fields(notes, set(LANGUAGES), set(), f"{path.name}.notes")
            if not all(isinstance(v, str) and v.strip() for v in notes.values()):
                fail(path.name, "category notes must be non-empty in both languages")
        tools = data["tools"]
        if not isinstance(tools, list) or not tools:
            fail(path.name, "tools must be a non-empty array")
        for i, tool in enumerate(tools, 1):
            where = f"{path.name}.tools[{i}]"
            exact_fields(tool, {"url", *LANGUAGES}, {"icon"}, where)
            if "icon" in tool:
                slug = tool["icon"]
                if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.(png|svg)", slug):
                    fail(where, "icon must be a kebab-case PNG or SVG filename")
                asset = data_dir.parent / "assets" / "products" / slug
                if not asset.is_file() or not valid_product_icon(asset):
                    fail(where, f"missing or invalid product icon: {asset.name}")
            key = url_key(tool["url"], where)
            if key in seen_urls:
                fail(where, f"duplicate tool URL (also in {seen_urls[key]})")
            seen_urls[key] = where
            for lang in LANGUAGES:
                copy = tool[lang]
                exact_fields(copy, {"name", "use", "limits"}, {"note"}, f"{where}.{lang}")
                for field, value in copy.items():
                    one_line(value, f"{where}.{lang}.{field}", allow_empty=(field == "note"))
                if re.search(r"[\[\]\\]", copy["name"]):
                    fail(f"{where}.{lang}.name", "link names cannot contain square brackets or backslashes")
        records.append((path.stem, data))
    if not records:
        fail(data_dir, "no category files found")
    return sorted(records, key=lambda x: x[1]["order"])


def load_layers(root, records):
    path = root / "catalog/_layers.json"
    try:
        items = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    except (ValueError, OSError) as exc:
        fail(path.name, str(exc))
    if not isinstance(items, list) or not items:
        fail(path.name, "expected a non-empty array of layers")
    known, seen, layer_ids = dict(records), set(), set()
    for i, item in enumerate(items, 1):
        where = f"{path.name}[{i}]"
        exact_fields(item, {"id", "title", "description", "categories"}, set(), where)
        slug = item["id"]
        if not isinstance(slug, str) or not SLUG.fullmatch(slug) or slug in layer_ids or slug in known:
            fail(where, "layer id must be a unique slug distinct from category slugs")
        layer_ids.add(slug)
        for key in ("title", "description"):
            exact_fields(item[key], set(LANGUAGES), set(), f"{where}.{key}")
            for locale, value in item[key].items():
                one_line(value, f"{where}.{key}.{locale}")
        categories = item["categories"]
        if not isinstance(categories, list) or not categories:
            fail(where, "expected at least one category")
        for category in categories:
            if not isinstance(category, str) or category not in known or category in seen:
                fail(where, f"unknown or repeated category {category!r}")
            seen.add(category)
    if missing := known.keys() - seen:
        fail(path.name, f"unassigned categories {sorted(missing)}")
    return items


def tool_link(item, lang, prefix):
    label = f"[{item[lang]['name']}]({item['url']})"
    if "icon" not in item:
        return label
    asset = f"{prefix}assets/products/{item['icon']}"
    return f'<img src="{asset}" width="20" height="20" alt=""> {label}'


def languages(lang, other_path):
    if lang == "en":
        return f"[简体中文]({other_path}) · **English**"
    return f"**简体中文** · [English]({other_path})"


def render_index(records, lang, layers):
    en = lang == "en"
    other = "zh" if en else "en"
    switch = languages(lang, f"../{other}/catalog.md")
    home = f"../../{HOME_README[lang]}"
    name = "# Tool Directory" if en else "# 工具目录"
    count = sum(len(c["tools"]) for _, c in records)
    number = f"{count} tools in {len(records)} categories." if en else f"共 {len(records)} 个分类，{count} 个工具。"
    out = [GENERATED, "", name, "", f"{switch} · [HelmAI]({home})", "", number, ""]
    lookup = dict(records)
    out.extend(f'- [{layer["title"][lang]}](#{layer["id"]})' for layer in layers)
    for layer in layers:
        out.extend(["", f'<a name="{layer["id"]}"></a>',
                    f'## {layer["title"][lang]}',
                    "", layer["description"][lang], ""])
        for slug in layer["categories"]:
            c = lookup[slug]
            n = len(c["tools"])
            suffix = f'{n} tool' + ('' if n == 1 else 's') if en else f'{n} 个工具'
            # Keep legacy catalog.md#category URLs useful after splitting out the tables.
            out.append(f'- <a name="{slug}"></a> [{c["title"][lang]}](tools/{slug}.md) · {suffix}')
    return "\n".join(out) + "\n"


def render_category(slug, records, lang, layer):
    lookup = dict(records)
    cat = lookup[slug]
    en = lang == "en"
    home = f"../../../{HOME_README[lang]}"
    other = "zh" if en else "en"
    switch = languages(lang, f"../../{other}/tools/{slug}.md")
    directory = "Tool directory" if en else "工具目录"
    cols = "| Tool | Use it for | Watch for |" if en else "| 工具 | 适合做什么 | 使用边界 |"
    out = [GENERATED, "", f'# {cat["title"][lang]}', "",
           f'[HelmAI]({home}) / [{directory}](../catalog.md) / [{layer["title"][lang]}](../catalog.md#{layer["id"]})', "",
           switch, "", cols, "| --- | --- | --- |"]
    for item in cat["tools"]:
        t = item[lang]
        note = f" {t['note']}" if t.get("note") else ""
        out.append(f"| {tool_link(item, lang, '../../../')}{note} | {t['use']} | {t['limits']} |")
    if "notes" in cat:
        out.extend(["", cat["notes"][lang]])
    siblings = [s for s in layer["categories"] if s != slug]
    if siblings:
        out.extend(["", "## In this layer" if en else "## 同层分类", ""])
        out.extend(f'- [{lookup[s]["title"][lang]}]({s}.md)' for s in siblings)
    return "\n".join(out) + "\n"


def readme_with_layers(path, lang, layers, records):
    start, end = "<!-- layers:start -->", "<!-- layers:end -->"
    text = path.read_text(encoding="utf-8")
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        fail(path.name, "expected one ordered layer navigation marker pair")
    heading = "## Tool layers" if lang == "en" else "## 按层浏览"
    header = "| Layer | What you will find |" if lang == "en" else "| 层级 | 这一层解决什么 |"
    rows = [start, ""]
    models = dict(records).get("models")
    if models:
        model_heading = "## AI models and providers" if lang == "en" else "## AI 模型与模型服务"
        rows.extend([model_heading, "",
                     " · ".join(tool_link(tool, lang, "") for tool in models["tools"]),
                     ""])
    rows.extend([heading, "", header, "| --- | --- |"])
    for layer in layers:
        rows.append(f'| [{layer["title"][lang]}](docs/{lang}/catalog.md#{layer["id"]}) | {layer["description"][lang]} |')
    rows += ["", end]
    return text[:text.index(start)] + "\n".join(rows) + text[text.index(end) + len(end):]


def verify_local_links(root, pages):
    root = root.resolve()
    content = {path.resolve(): body for path, body in pages.items()}
    for source, body in content.items():
        found = re.findall(r'\]\(([^\s)]+)\)|<img[^>]+src="([^"]+)"', body)
        for pair in found:
            href = next(iter(filter(None, pair)))
            u = urlsplit(href)
            if u.scheme or u.netloc:
                continue
            dest = (source.parent / unquote(u.path)).resolve() if u.path else source
            if not dest.is_relative_to(root) or (dest not in content and not dest.exists()):
                fail(source.relative_to(root), f"missing local link {href}")
            if u.fragment and dest.suffix == ".md":
                target = content[dest] if dest in content else dest.read_text(encoding="utf-8")
                if unquote(u.fragment) not in ATX_ID.findall(target):
                    fail(source.relative_to(root), f"unknown local anchor {href}")


def verify_orphans(root, generated):
    for lang in LANGUAGES:
        for path in (root / "docs" / lang / "tools").glob("*.md"):
            if path not in generated:
                fail(path.relative_to(root), "not generated by any catalog category; move or remove this page explicitly")
            if not path.read_text(encoding="utf-8").startswith(GENERATED):
                fail(path.relative_to(root), "refusing to replace a hand-written category page")


def verify_case_link_policy(root, generated):
    if any(re.search(r"(?i)threadkp\.com", content) for content in generated.values()):
        fail("editorial policy", "Threadkeep cannot appear in a generated tool listing")
    allowed = root / "docs/en/playbooks.md"
    md_files = [*root.glob("*.md"), *(root / "docs").rglob("*.md")]
    for path in md_files:
        body = path.read_text(encoding="utf-8")
        if path == allowed:
            before, marker, tail = body.partition('\n<a name="threadkeep-keyword-example"></a>\n')
            _, end, after = tail.partition('\n### B. Compare models by usable results')
            if marker and end:
                body = before + after
        if re.search(r"(?i)threadkp\.com", body):
            fail("editorial policy", "Threadkeep's outbound link must be in the English keyword-validation example only")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check generated files without editing them")
    args = parser.parse_args()
    try:
        records = load_catalog(ROOT / "catalog")
        layers = load_layers(ROOT, records)
        generated = {}
        pages = {}
        for lang in LANGUAGES:
            loc = ROOT / "docs" / lang
            generated[loc / "catalog.md"] = render_index(records, lang, layers)
            for layer in layers:
                for slug in layer["categories"]:
                    generated[loc / "tools" / f"{slug}.md"] = render_category(slug, records, lang, layer)
            home = ROOT / HOME_README[lang]
            pages[home] = readme_with_layers(home, lang, layers, records)
        verify_case_link_policy(ROOT, generated)
        verify_orphans(ROOT, generated)
        pages.update(generated)
        verify_local_links(ROOT, pages)
        for path, body in pages.items():
            if args.check:
                if not path.is_file() or path.read_text(encoding="utf-8") != body:
                    fail(path.relative_to(ROOT), "out of date; run python3 scripts/catalog.py")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    print(f"{'Checked' if args.check else 'Generated'} both catalogs: {sum(len(c['tools']) for _, c in records)} tools, {len(records)} categories.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
