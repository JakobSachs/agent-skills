#!/usr/bin/env python3
import argparse
import csv
import html
import json
import math
import queue
import re
import sqlite3
import statistics
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib import error, parse, request

API_URL = "https://geizhals.de/api/gh0/price_history"
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
VALID_DAYS = ("7", "31", "91", "183", "365", "9999")
VALID_LOCS = ("at", "de", "eu", "pl", "uk")
METRIC_COLUMNS = {"average": 1, "median": 2, "min": 3, "max": 4}
METRIC_TITLES = {
    "average": "average",
    "median": "median",
    "min": "minimum",
    "max": "maximum",
}
METRIC_PHRASES = {
    "average": "Daily mean of available prices",
    "median": "Daily median of available prices",
    "min": "Daily minimum of available prices",
    "max": "Daily maximum of available prices",
}
LOC_BY_HOST = (
    ("geizhals.at", "at"),
    ("geizhals.de", "de"),
    ("geizhals.eu", "eu"),
    ("geizhals.pl", "pl"),
    ("geizhals.co.uk", "uk"),
    ("geizhals.uk", "uk"),
)
HOST_BY_LOC = {
    "at": "geizhals.at",
    "de": "geizhals.de",
    "eu": "geizhals.eu",
    "pl": "geizhals.pl",
    "uk": "geizhals.co.uk",
}
PRESETS_PATH = Path(__file__).resolve().parent.parent / "presets.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    url TEXT,
    name TEXT,
    canonical_url TEXT,
    first_seen_at TEXT NOT NULL,
    metadata_fetched_at TEXT
);

CREATE TABLE IF NOT EXISTS price_history (
    product_id INTEGER NOT NULL,
    loc TEXT NOT NULL,
    ts_ms INTEGER NOT NULL,
    date TEXT NOT NULL,
    price REAL,
    item_count INTEGER,
    fetched_at TEXT NOT NULL,
    PRIMARY KEY (product_id, loc, ts_ms)
);

CREATE INDEX IF NOT EXISTS price_history_product_date
    ON price_history (product_id, date);

CREATE TABLE IF NOT EXISTS fetch_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    loc TEXT NOT NULL,
    days TEXT NOT NULL,
    requested_at TEXT NOT NULL,
    status TEXT NOT NULL,
    http_status INTEGER,
    points INTEGER NOT NULL DEFAULT 0,
    error TEXT
);

CREATE TABLE IF NOT EXISTS collections (
    collection_id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    label TEXT,
    loc TEXT NOT NULL,
    days TEXT NOT NULL,
    created_at TEXT NOT NULL,
    product_count INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS collection_products (
    collection_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    PRIMARY KEY (collection_id, product_id)
);
"""


class ScrapeError(Exception):
    pass


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def day_from_ms(ts_ms):
    return datetime.fromtimestamp(ts_ms / 1000, timezone.utc).date().isoformat()


def infer_loc(url):
    host = (parse.urlparse(url).hostname or "").lower()
    for suffix, loc in LOC_BY_HOST:
        if host == suffix or host.endswith("." + suffix):
            return loc
    return "de"


def parse_input(value):
    value = value.strip()
    if not value:
        raise ScrapeError("empty input")
    if value.isdigit():
        return int(value), None
    match = re.search(r"(?:^|[-/])a(\d+)(?:\.html)?(?:[?#]|$)", value)
    if not match:
        raise ScrapeError("could not find a product id in: " + value)
    product_id = int(match.group(1))
    url = value
    if not url.startswith(("http://", "https://")):
        url = "https://geizhals.de/" + url.lstrip("/")
    return product_id, url


def clean_text(value):
    return html.unescape(re.sub(r"<[^>]+>", " ", value)).strip()


def parse_metadata(page):
    metadata = {}
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.IGNORECASE | re.DOTALL)
    if h1:
        metadata["name"] = " ".join(clean_text(h1.group(1)).split())
    canonical = re.search(
        r"<link[^>]+rel=[\"']canonical[\"'][^>]*href=[\"']([^\"']+)[\"']",
        page,
        re.IGNORECASE,
    )
    if not canonical:
        canonical = re.search(
            r"<link[^>]+href=[\"']([^\"']+)[\"'][^>]*rel=[\"']canonical[\"']",
            page,
            re.IGNORECASE,
        )
    if canonical:
        metadata["canonical_url"] = html.unescape(canonical.group(1))
    return metadata


class ListingParser(HTMLParser):
    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.products = {}
        self.next_href = None

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a":
            classes = (data.get("class") or "").split()
            if "pagination__page--next" in classes and data.get("href"):
                self.next_href = html.unescape(data["href"])
        href = data.get("data-href")
        if href:
            match = re.search(r"-a(\d+)\.html", href)
            if match:
                product_id = int(match.group(1))
                if product_id not in self.products:
                    name = " ".join(html.unescape(data.get("data-name", "")).split())
                    product_url = parse.urljoin(self.base_url, html.unescape(href))
                    self.products[product_id] = {
                        "product_id": product_id,
                        "name": name,
                        "url": product_url,
                    }


def strip_page_param(url):
    parts = parse.urlsplit(url)
    query = parse.parse_qsl(parts.query, keep_blank_values=True)
    query = [(key, value) for key, value in query if key != "pg"]
    return parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path, parse.urlencode(query), parts.fragment)
    )


def normalize_label(value):
    value = " ".join(value.casefold().split())
    return re.sub(r"(\d)\s+(tb|gb|mb)\b", r"\1\2", value)


def build_filter_aliases(page):
    exact = defaultdict(set)
    short = defaultdict(set)
    anchors = re.compile(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.S | re.I)
    for match in anchors.finditer(page):
        href = html.unescape(match.group(1))
        params = parse.parse_qs(parse.urlsplit(href).query)
        xf = params.get("xf", [""])[0]
        if not xf:
            continue
        tokens = xf.split("~")
        if len(tokens) != 1:
            continue
        token = parse.unquote_plus(tokens[0])
        label_match = re.search(
            r'class="filter-tag-label[^"]*"[^>]*>(.*?)</span>',
            match.group(2),
            re.S | re.I,
        )
        if not label_match:
            continue
        label = clean_text(label_match.group(1))
        label = re.sub(r"\s*\(\d+\)\s*$", "", label).strip()
        if not label:
            continue
        exact[normalize_label(label)].add(token)
        short_match = re.match(r"^(.*?)\s*\(([^)]*)\)$", label)
        if short_match and re.search(r"\d", short_match.group(2)):
            short[normalize_label(short_match.group(1))].add(token)
    alias_tokens = {}
    for alias, tokens in exact.items():
        if len(tokens) == 1:
            alias_tokens[alias] = next(iter(tokens))
    for alias, tokens in short.items():
        if alias not in alias_tokens and len(tokens) == 1:
            alias_tokens[alias] = next(iter(tokens))
    return alias_tokens


def resolve_phrases(page, phrases):
    aliases = build_filter_aliases(page)
    ordered_aliases = sorted(aliases, key=len, reverse=True)
    selected = []
    for phrase in phrases:
        text = normalize_label(phrase)
        matches = []
        for alias in ordered_aliases:
            pattern = r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])"
            for match in re.finditer(pattern, text):
                matches.append((match.start(), match.end(), alias))
        matches.sort(key=lambda item: (-(item[1] - item[0]), item[0]))
        used = []
        for start, end, alias in matches:
            if any(not (end <= left or start >= right) for left, right in used):
                continue
            used.append((start, end))
            selected.append((alias, aliases[alias]))
    tokens = []
    for alias, token in selected:
        if token not in tokens:
            tokens.append(token)
        print("  filter {} -> {}".format(alias, token), file=sys.stderr)
    return tokens


def load_presets():
    with open(PRESETS_PATH, "r", encoding="utf-8") as handle:
        return json.load(handle)


def preset_url(preset, loc):
    host = HOST_BY_LOC.get(loc, "geizhals.de")
    query = parse.urlencode(
        {
            "cat": preset["category"],
            "xf": "~".join(preset["filters"]),
            "pagesize": "30",
            "sort": "p",
            "promode": "true",
        }
    )
    return "https://{}/?{}".format(host, query)


def category_url(category, loc):
    host = HOST_BY_LOC.get(loc, "geizhals.de")
    query = parse.urlencode(
        {
            "cat": category,
            "pagesize": "30",
            "sort": "p",
            "promode": "true",
        }
    )
    return "https://{}/?{}".format(host, query)


def resolve_category_url(client, category, phrases, loc):
    base_url = category_url(category, loc)
    _, page = client.get_text(base_url)
    tokens = resolve_phrases(page, phrases)
    if not tokens:
        raise ScrapeError(
            "no Geizhals filters matched {!r} in category {}".format(phrases, category)
        )
    host = HOST_BY_LOC.get(loc, "geizhals.de")
    query = parse.urlencode(
        {
            "cat": category,
            "xf": "~".join(tokens),
            "pagesize": "30",
            "sort": "p",
            "promode": "true",
        }
    )
    return "https://{}/?{}".format(host, query)


def discover_products(client, start_url, max_pages, max_products):
    url = strip_page_param(start_url)
    seen = set()
    products = []
    page_number = 1
    while url and (max_pages is None or page_number <= max_pages):
        _, page = client.get_text(url)
        parser = ListingParser(url)
        parser.feed(page)
        if not parser.products and "Sichere Verbindung" in page:
            raise ScrapeError("blocked by Cloudflare challenge while reading " + url)
        for product_id, product in parser.products.items():
            if product_id in seen:
                continue
            seen.add(product_id)
            products.append(product)
            if max_products is not None and len(products) >= max_products:
                break
        print(
            "  listing page {}: {} products, {} total".format(
                page_number, len(parser.products), len(products)
            ),
            file=sys.stderr,
        )
        if max_products is not None and len(products) >= max_products:
            break
        if not parser.next_href:
            break
        next_url = parse.urljoin(url, parser.next_href)
        if next_url == url:
            break
        url = next_url
        page_number += 1
    return products


class Client:
    def __init__(self, delay, timeout, retries):
        self.delay = delay
        self.timeout = timeout
        self.retries = retries
        self.last_request = 0.0

    def _pace(self):
        wait = self.delay - (time.monotonic() - self.last_request)
        if wait > 0:
            time.sleep(wait)
        self.last_request = time.monotonic()

    def _send(self, req):
        for attempt in range(self.retries + 1):
            self._pace()
            try:
                with request.urlopen(req, timeout=self.timeout) as response:
                    return response.status, response.read()
            except error.HTTPError as exc:
                status = exc.code
                body = exc.read()
                if status in (429, 500, 502, 503, 504) and attempt < self.retries:
                    retry_after = exc.headers.get("Retry-After")
                    backoff = min(60.0, 2.0 ** attempt * 2.0)
                    if retry_after and retry_after.isdigit():
                        backoff = min(120.0, float(retry_after))
                    time.sleep(backoff)
                    continue
                raise ScrapeError(
                    "HTTP {}: {}".format(status, body[:300].decode("utf-8", "replace"))
                )
            except (error.URLError, TimeoutError, OSError) as exc:
                if attempt < self.retries:
                    time.sleep(min(60.0, 2.0 ** attempt * 2.0))
                    continue
                raise ScrapeError("request failed: {}".format(exc))
        raise ScrapeError("request retries exhausted")

    def get_text(self, url):
        req = request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "text/html,application/xhtml+xml",
                "Accept-Language": "de-DE,de;q=0.9,en;q=0.8",
            },
        )
        status, body = self._send(req)
        return status, body.decode("utf-8", "replace")

    def post_json(self, url, payload):
        body = json.dumps(payload).encode("utf-8")
        req = request.Request(
            url,
            data=body,
            method="POST",
            headers={
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Origin": "https://geizhals.de",
                "Referer": "https://geizhals.de/",
            },
        )
        status, response_body = self._send(req)
        try:
            data = json.loads(response_body.decode("utf-8"))
        except json.JSONDecodeError as exc:
            raise ScrapeError("invalid JSON response: {}".format(exc))
        if isinstance(data, dict) and data.get("error"):
            raise ScrapeError("API error: {}".format(data["error"]))
        return status, data


def connect(db_path):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    return conn


def log_fetch(conn, product_id, loc, days, status, http_status, points, error_text):
    conn.execute(
        """
        INSERT INTO fetch_log
            (product_id, loc, days, requested_at, status, http_status, points, error)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            product_id,
            loc,
            days,
            utc_now(),
            status,
            http_status,
            points,
            error_text,
        ),
    )


def upsert_product(conn, product_id, url, metadata):
    now = utc_now()
    name = metadata.get("name") if metadata else None
    canonical_url = metadata.get("canonical_url") if metadata else None
    metadata_fetched_at = now if metadata else None
    conn.execute(
        """
        INSERT INTO products
            (product_id, url, name, canonical_url, first_seen_at, metadata_fetched_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(product_id) DO UPDATE SET
            url = COALESCE(excluded.url, products.url),
            name = COALESCE(excluded.name, products.name),
            canonical_url = COALESCE(excluded.canonical_url, products.canonical_url),
            metadata_fetched_at = COALESCE(
                excluded.metadata_fetched_at, products.metadata_fetched_at
            )
        """,
        (product_id, url, name, canonical_url, now, metadata_fetched_at),
    )


def upsert_listing_product(conn, product_id, url, name):
    now = utc_now()
    conn.execute(
        """
        INSERT INTO products
            (product_id, url, name, canonical_url, first_seen_at, metadata_fetched_at)
        VALUES (?, ?, ?, NULL, ?, ?)
        ON CONFLICT(product_id) DO UPDATE SET
            url = COALESCE(excluded.url, products.url),
            name = COALESCE(excluded.name, products.name),
            metadata_fetched_at = COALESCE(
                excluded.metadata_fetched_at, products.metadata_fetched_at
            )
        """,
        (product_id, url, name or None, now, now if name else None),
    )


def store_points(conn, product_id, loc, points, fetched_at):
    stored = 0
    for point in points:
        if not isinstance(point, list) or len(point) < 2:
            continue
        ts_ms = int(point[0])
        price = point[1]
        item_count = point[2] if len(point) > 2 else 1
        if price is not None:
            price = float(price)
        if item_count is not None:
            item_count = int(item_count)
        conn.execute(
            """
            INSERT INTO price_history
                (product_id, loc, ts_ms, date, price, item_count, fetched_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(product_id, loc, ts_ms) DO UPDATE SET
                date = excluded.date,
                price = excluded.price,
                item_count = excluded.item_count,
                fetched_at = excluded.fetched_at
            """,
            (
                product_id,
                loc,
                ts_ms,
                day_from_ms(ts_ms),
                price,
                item_count,
                fetched_at,
            ),
        )
        stored += 1
    return stored


def product_exists(conn, product_id):
    row = conn.execute(
        "SELECT 1 FROM products WHERE product_id = ? AND metadata_fetched_at IS NOT NULL",
        (product_id,),
    ).fetchone()
    return row is not None


def request_history(client, product_id, loc, days):
    payload = {
        "id": [product_id],
        "params": {"days": str(days), "loc": loc},
    }
    status, data = client.post_json(API_URL, payload)
    points = data.get("response") or []
    current_best = data.get("meta", {}).get("current_best")
    return status, points, current_best


def store_history_result(conn, product_id, loc, days, status, points, current_best):
    fetched_at = utc_now()
    stored = store_points(conn, product_id, loc, points, fetched_at)
    log_fetch(conn, product_id, loc, str(days), "ok", status, stored, None)
    if points:
        first = day_from_ms(int(points[0][0]))
        last = day_from_ms(int(points[-1][0]))
        return stored, first, last, current_best
    return 0, None, None, current_best


def fetch_history(conn, client, product_id, loc, days):
    try:
        status, points, current_best = request_history(client, product_id, loc, days)
    except ScrapeError as exc:
        log_fetch(conn, product_id, loc, str(days), "error", None, 0, str(exc))
        raise
    return store_history_result(
        conn, product_id, loc, days, status, points, current_best
    )


def fetch_histories_parallel(conn, products, loc, days, args):
    worker_count = max(1, args.workers)
    clients = queue.Queue()
    for _ in range(worker_count):
        clients.put(Client(args.delay, args.timeout, args.retries))

    def task(product):
        product_id = product["product_id"]
        client = clients.get()
        try:
            status, points, current_best = request_history(
                client, product_id, loc, days
            )
            return product_id, status, points, current_best, None
        except ScrapeError as exc:
            return product_id, None, None, None, str(exc)
        finally:
            clients.put(client)

    failures = 0
    completed = 0
    total = len(products)
    with ThreadPoolExecutor(max_workers=worker_count) as executor:
        futures = [executor.submit(task, product) for product in products]
        for future in as_completed(futures):
            product_id, status, points, current_best, error_text = future.result()
            completed += 1
            if error_text is not None:
                log_fetch(conn, product_id, loc, str(days), "error", None, 0, error_text)
                conn.commit()
                failures += 1
                print(
                    "  [{}/{}] {} failed: {}".format(
                        completed, total, product_id, error_text
                    ),
                    file=sys.stderr,
                )
            else:
                stored, first, last, current_best = store_history_result(
                    conn, product_id, loc, days, status, points, current_best
                )
                conn.commit()
                print(
                    "  [{}/{}] {}: {} points, {} to {}, current best {}".format(
                        completed,
                        total,
                        product_id,
                        stored,
                        first,
                        last,
                        current_best,
                    ),
                    file=sys.stderr,
                )
    return failures


def fetch_one(conn, client, product_id, url, loc, days, metadata, refresh_metadata):
    metadata_result = None
    if metadata and url and (refresh_metadata or not product_exists(conn, product_id)):
        try:
            _, page = client.get_text(url)
            parsed = parse_metadata(page)
            if parsed:
                metadata_result = parsed
                print(
                    "  metadata: {}".format(parsed.get("name") or "no title"),
                    file=sys.stderr,
                )
            else:
                print("  metadata: not found, continuing", file=sys.stderr)
        except ScrapeError as exc:
            print("  metadata failed: {}, continuing".format(exc), file=sys.stderr)
    upsert_product(conn, product_id, url, metadata_result)
    return fetch_history(conn, client, product_id, loc, days)


def read_inputs(values, files):
    inputs = list(values)
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                line = line.split("#", 1)[0].strip()
                if line:
                    inputs.append(line)
    return inputs


def cmd_fetch(args):
    days = "9999" if args.days == "all" else args.days
    inputs = read_inputs(args.inputs, args.input_file)
    if not inputs:
        raise ScrapeError("provide at least one URL, product id or --input-file")
    conn = connect(args.db)
    client = Client(args.delay, args.timeout, args.retries)
    failures = 0
    for raw in inputs:
        try:
            product_id, url = parse_input(raw)
        except ScrapeError as exc:
            print("{}: {}".format(raw, exc), file=sys.stderr)
            failures += 1
            continue
        loc = args.loc or (infer_loc(url) if url else "de")
        print("product {} [{}]".format(product_id, loc), file=sys.stderr)
        try:
            stored, first, last, current_best = fetch_one(
                conn,
                client,
                product_id,
                url,
                loc,
                days,
                not args.no_metadata,
                args.refresh_metadata,
            )
            conn.commit()
            print(
                "  stored {} points, {} to {}, current best {}".format(
                    stored, first, last, current_best
                ),
                file=sys.stderr,
            )
        except ScrapeError as exc:
            conn.commit()
            print("  failed: {}".format(exc), file=sys.stderr)
            failures += 1
    conn.close()
    return 1 if failures else 0


def export_rows(conn, args):
    where = []
    params = []
    if args.loc:
        where.append("h.loc = ?")
        params.append(args.loc)
    if args.product:
        where.append("h.product_id IN ({})".format(",".join("?" for _ in args.product)))
        params.extend(args.product)
    clause = "WHERE " + " AND ".join(where) if where else ""
    return conn.execute(
        """
        SELECT
            h.product_id AS product_id,
            COALESCE(p.name, '') AS name,
            COALESCE(p.url, '') AS url,
            COALESCE(p.canonical_url, '') AS canonical_url,
            h.loc AS loc,
            h.date AS date,
            h.ts_ms AS ts_ms,
            h.price AS price,
            h.item_count AS item_count,
            h.fetched_at AS fetched_at
        FROM price_history h
        LEFT JOIN products p ON p.product_id = h.product_id
        {}
        ORDER BY h.product_id, h.loc, h.ts_ms
        """.format(clause),
        params,
    )


def write_export(rows, output_format, out_path):
    cursor = rows
    columns = [item[0] for item in cursor.description]
    if out_path != "-":
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    handle = sys.stdout if out_path == "-" else open(out_path, "w", encoding="utf-8", newline="")
    try:
        if output_format == "csv":
            writer = csv.writer(handle)
            writer.writerow(columns)
            for row in cursor:
                writer.writerow(row)
        elif output_format == "jsonl":
            for row in cursor:
                handle.write(json.dumps(dict(zip(columns, row)), ensure_ascii=False) + "\n")
        else:
            data = [dict(zip(columns, row)) for row in cursor]
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    finally:
        if handle is not sys.stdout:
            handle.close()


def cmd_export(args):
    conn = connect(args.db)
    rows = export_rows(conn, args)
    write_export(rows, args.format, args.out)
    conn.close()
    return 0


def cmd_list(args):
    conn = connect(args.db)
    rows = conn.execute(
        """
        SELECT
            p.product_id,
            COALESCE(p.name, '') AS name,
            h.loc,
            COUNT(h.ts_ms) AS points,
            MIN(h.date) AS first_date,
            MAX(h.date) AS last_date,
            MAX(h.fetched_at) AS last_fetched_at
        FROM products p
        JOIN price_history h ON h.product_id = p.product_id
        GROUP BY p.product_id, h.loc
        ORDER BY p.product_id, h.loc
        """
    ).fetchall()
    if args.format == "csv":
        writer = csv.writer(sys.stdout)
        writer.writerow(
            ["product_id", "name", "loc", "points", "first_date", "last_date", "last_fetched_at"]
        )
        writer.writerows(rows)
    else:
        for row in rows:
            print(
                "{} [{}] {} points, {} to {}, fetched {}".format(
                    row[0], row[2], row[3], row[4], row[5], row[6]
                )
            )
            if row[1]:
                print("  {}".format(row[1]))
    conn.close()
    return 0


def create_collection(conn, url, label, loc, days, product_ids):
    cursor = conn.execute(
        """
        INSERT INTO collections (url, label, loc, days, created_at, product_count)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (url, label, loc, str(days), utc_now(), len(product_ids)),
    )
    collection_id = cursor.lastrowid
    conn.executemany(
        "INSERT OR IGNORE INTO collection_products (collection_id, product_id) VALUES (?, ?)",
        [(collection_id, product_id) for product_id in product_ids],
    )
    return collection_id


def days_cutoff(days):
    if str(days) == "9999":
        return None
    return (
        datetime.now(timezone.utc).date() - timedelta(days=int(days))
    ).isoformat()


def bucket_key(day_text, bucket):
    day = datetime.strptime(day_text, "%Y-%m-%d").date()
    if bucket == "week":
        iso = day.isocalendar()
        return iso[0], iso[1]
    if bucket == "month":
        return day.year, day.month
    return day_text


def resample_rows(rows, bucket):
    if bucket == "day":
        return rows
    groups = defaultdict(list)
    for row in rows:
        groups[bucket_key(row[0], bucket)].append(row)
    result = []
    for key in sorted(groups):
        group = groups[key]
        result.append(
            (
                group[-1][0],
                round(statistics.fmean(float(row[1]) for row in group), 4),
                round(statistics.median(float(row[2]) for row in group), 4),
                round(min(float(row[3]) for row in group), 4),
                round(max(float(row[4]) for row in group), 4),
                round(statistics.fmean(int(row[5]) for row in group)),
            )
        )
    return result


def aggregate_collection(conn, collection_id, loc, days, bucket="day"):
    cutoff = days_cutoff(days)
    rows = conn.execute(
        """
        SELECT h.date, h.price
        FROM price_history h
        JOIN collection_products cp ON cp.product_id = h.product_id
        WHERE cp.collection_id = ?
          AND h.loc = ?
          AND h.price IS NOT NULL
          AND h.price > 0
          AND (? IS NULL OR h.date >= ?)
        ORDER BY h.date
        """,
        (collection_id, loc, cutoff, cutoff),
    ).fetchall()
    by_date = defaultdict(list)
    for date, price in rows:
        by_date[date].append(float(price))
    result = []
    for date in sorted(by_date):
        prices = by_date[date]
        result.append(
            (
                date,
                round(statistics.fmean(prices), 4),
                round(statistics.median(prices), 4),
                round(min(prices), 4),
                round(max(prices), 4),
                len(prices),
            )
        )
    return resample_rows(result, bucket)


def write_table(columns, rows, output_format, out_path):
    if out_path != "-":
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    handle = sys.stdout if out_path == "-" else open(out_path, "w", encoding="utf-8", newline="")
    try:
        if output_format == "csv":
            writer = csv.writer(handle)
            writer.writerow(columns)
            writer.writerows(rows)
        elif output_format == "jsonl":
            for row in rows:
                handle.write(json.dumps(dict(zip(columns, row)), ensure_ascii=False) + "\n")
        else:
            data = [dict(zip(columns, row)) for row in rows]
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    finally:
        if handle is not sys.stdout:
            handle.close()


def nice_ticks(vmin, vmax, count=5):
    if vmax - vmin < 1e-9:
        pad = max(abs(vmin) * 0.05, 1.0)
        vmin -= pad
        vmax += pad
    raw_step = (vmax - vmin) / count
    magnitude = 10 ** math.floor(math.log10(raw_step))
    residual = raw_step / magnitude
    if residual <= 1:
        step = magnitude
    elif residual <= 2:
        step = 2 * magnitude
    elif residual <= 5:
        step = 5 * magnitude
    else:
        step = 10 * magnitude
    lower = math.floor(vmin / step) * step
    upper = math.ceil(vmax / step) * step
    ticks = []
    value = lower
    while value <= upper + step * 0.5:
        ticks.append(round(value, 10))
        value += step
    return ticks, step


def write_svg(rows, out_path, title, metric="average", bucket="day"):
    if not rows:
        raise ScrapeError("no aggregate rows to plot")
    width = 1000
    height = 560
    left = 92
    right = 36
    top = 78
    bottom = 64
    plot_width = width - left - right
    plot_height = height - top - bottom
    value_index = METRIC_COLUMNS.get(metric, 1)
    dates = [row[0] for row in rows]
    values = [float(row[value_index]) for row in rows]
    vmin = min(values)
    vmax = max(values)
    if vmax - vmin < 1e-9:
        pad = max(abs(vmin) * 0.05, 1.0)
        vmin -= pad
        vmax += pad
    else:
        pad = (vmax - vmin) * 0.12
        vmin -= pad
        vmax += pad
    ticks, step = nice_ticks(vmin, vmax)
    ymin = ticks[0]
    ymax = ticks[-1]
    ordinals = [datetime.strptime(day, "%Y-%m-%d").toordinal() for day in dates]
    xmin = ordinals[0]
    xmax = ordinals[-1]
    if xmax == xmin:
        xmax = xmin + 1

    def x_for(ordinal):
        return left + (ordinal - xmin) / (xmax - xmin) * plot_width

    def y_for(value):
        return top + (ymax - value) / (ymax - ymin) * plot_height

    points = [(x_for(ordinal), y_for(value)) for ordinal, value in zip(ordinals, values)]
    line = "M {:.2f} {:.2f}".format(*points[0])
    for x, y in points[1:]:
        line += " L {:.2f} {:.2f}".format(x, y)
    area = line + " L {:.2f} {:.2f} L {:.2f} {:.2f} Z".format(
        points[-1][0], top + plot_height, points[0][0], top + plot_height
    )
    start_day = dates[0]
    end_day = dates[-1]
    latest_count = rows[-1][5] if len(rows[-1]) > 5 else None
    if bucket == "day":
        phrase = METRIC_PHRASES.get(metric, METRIC_PHRASES["average"])
    else:
        metric_label = {
            "average": "mean",
            "median": "median",
            "min": "minimum",
            "max": "maximum",
        }.get(metric, "mean")
        prefix = "Weekly" if bucket == "week" else "Monthly"
        phrase = "{} {} of daily prices".format(prefix, metric_label)
    subtitle = "{}, {} to {}".format(phrase, start_day, end_day)
    if latest_count is not None:
        subtitle += ", {} products on latest day".format(latest_count)
    escaped_title = html.escape(title)
    escaped_subtitle = html.escape(subtitle)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {} {}" width="{}" height="{}" role="img" aria-label="{}">'.format(
            width, height, width, height, escaped_title
        ),
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="{}" y="38" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="24" font-weight="650" fill="#1f2937">{}</text>'.format(
            left, escaped_title
        ),
        '<text x="{}" y="62" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="13" fill="#6b7280">{}</text>'.format(
            left, escaped_subtitle
        ),
    ]
    for tick in ticks:
        y = y_for(tick)
        label = "\u20ac {:,.0f}".format(tick) if step >= 1 else "\u20ac {:,.2f}".format(tick)
        parts.append(
            '<line x1="{}" x2="{}" y1="{:.2f}" y2="{:.2f}" stroke="#e5e7eb" stroke-width="1"/>'.format(
                left, width - right, y, y
            )
        )
        parts.append(
            '<text x="{}" y="{:.2f}" text-anchor="end" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="12" fill="#6b7280">{}</text>'.format(
                left - 12, y + 4, html.escape(label)
            )
        )
    tick_count = min(6, len(rows))
    if tick_count == 1:
        tick_indices = [0]
    else:
        tick_indices = sorted(
            set(round(index * (len(rows) - 1) / (tick_count - 1)) for index in range(tick_count))
        )
    for index in tick_indices:
        x = points[index][0]
        parts.append(
            '<line x1="{:.2f}" x2="{:.2f}" y1="{}" y2="{}" stroke="#d1d5db" stroke-width="1"/>'.format(
                x, x, top + plot_height, top + plot_height + 5
            )
        )
        parts.append(
            '<text x="{:.2f}" y="{}" text-anchor="middle" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="12" fill="#6b7280">{}</text>'.format(
                x, height - 34, html.escape(dates[index])
            )
        )
    parts.append(
        '<line x1="{}" x2="{}" y1="{}" y2="{}" stroke="#9ca3af" stroke-width="1"/>'.format(
            left, left, top, top + plot_height
        )
    )
    parts.append(
        '<line x1="{}" x2="{}" y1="{}" y2="{}" stroke="#9ca3af" stroke-width="1"/>'.format(
            left, width - right, top + plot_height, top + plot_height
        )
    )
    parts.append(
        '<path d="{}" fill="#2f6f5e" fill-opacity="0.10"/>'.format(area)
    )
    parts.append(
        '<path d="{}" fill="none" stroke="#2f6f5e" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'.format(
            line
        )
    )
    last_x, last_y = points[-1]
    parts.append(
        '<circle cx="{:.2f}" cy="{:.2f}" r="4" fill="#2f6f5e"/>'.format(
            last_x, last_y
        )
    )
    label_y = last_y - 12 if last_y - top > 26 else last_y + 22
    parts.append(
        '<text x="{:.2f}" y="{:.2f}" text-anchor="end" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="13" font-weight="600" fill="#1f2937">\u20ac {:,.2f}</text>'.format(
            min(last_x + 8, width - right), label_y, values[-1]
        )
    )
    parts.append("</svg>\n")
    svg = "".join(parts)
    if out_path == "-":
        sys.stdout.write(svg)
    else:
        target = Path(out_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(svg, encoding="utf-8")


def cmd_query(args):
    days = "9999" if args.days == "all" else args.days
    loc = args.loc or (infer_loc(args.url) if args.url else "de")
    conn = connect(args.db)
    client = Client(args.delay, args.timeout, args.retries)
    if args.preset:
        presets = load_presets()
        if args.preset not in presets:
            raise ScrapeError(
                "unknown preset {!r}; use the presets command to list them".format(
                    args.preset
                )
            )
        preset = presets[args.preset]
        url = preset_url(preset, loc)
        label = preset.get("label", args.preset)
    elif args.url:
        url = args.url
        label = None
    else:
        phrases = list(args.filter)
        if args.text:
            phrases.append(args.text)
        if not phrases:
            raise ScrapeError("provide --text or --filter with --category")
        url = resolve_category_url(client, args.category, phrases, loc)
        label = " ".join(phrases)
    print("collection URL: {}".format(url), file=sys.stderr)
    products = discover_products(client, url, args.max_pages, args.max_products)
    if not products:
        raise ScrapeError("no products found at " + url)
    print("found {} products".format(len(products)), file=sys.stderr)
    product_ids = [product["product_id"] for product in products]
    collection_id = create_collection(conn, url, label, loc, days, product_ids)
    for product in products:
        upsert_listing_product(
            conn, product["product_id"], product["url"], product["name"]
        )
    conn.commit()
    print(
        "fetching histories with {} workers".format(max(1, args.workers)),
        file=sys.stderr,
    )
    failures = fetch_histories_parallel(conn, products, loc, days, args)
    rows = aggregate_collection(conn, collection_id, loc, days, args.bucket)
    write_table(
        [
            "date",
            "average_price",
            "median_price",
            "min_price",
            "max_price",
            "product_count",
        ],
        rows,
        args.format,
        args.out,
    )
    if args.plot_out:
        metric_word = METRIC_TITLES.get(args.metric, args.metric)
        plot_title = args.title or (
            "Geizhals {} price: {}".format(metric_word, label)
            if label
            else "Geizhals {} price history".format(metric_word)
        )
        write_svg(rows, args.plot_out, plot_title, args.metric, args.bucket)
        print("plot: {}".format(args.plot_out), file=sys.stderr)
    if rows:
        print(
            "collection {}: {} products, {} points, {} to {}".format(
                collection_id, len(products), len(rows), rows[0][0], rows[-1][0]
            ),
            file=sys.stderr,
        )
    else:
        print("collection {}: no price rows".format(collection_id), file=sys.stderr)
    conn.close()
    return 1 if failures else 0


def cmd_aggregate(args):
    days = "9999" if args.days == "all" else args.days
    conn = connect(args.db)
    selected = conn.execute(
        "SELECT loc, days, COALESCE(label, '') FROM collections WHERE collection_id = ?",
        (args.collection_id,),
    ).fetchone()
    if selected is None:
        conn.close()
        raise ScrapeError("collection {} not found".format(args.collection_id))
    loc = args.loc or selected[0]
    days = days or selected[1]
    rows = aggregate_collection(conn, args.collection_id, loc, days, args.bucket)
    write_table(
        [
            "date",
            "average_price",
            "median_price",
            "min_price",
            "max_price",
            "product_count",
        ],
        rows,
        args.format,
        args.out,
    )
    if args.plot_out:
        metric_word = METRIC_TITLES.get(args.metric, args.metric)
        plot_title = args.title or (
            "Geizhals {} price: {}".format(metric_word, selected[2])
            if selected[2]
            else "Geizhals {} price history".format(metric_word)
        )
        write_svg(rows, args.plot_out, plot_title, args.metric, args.bucket)
        print("plot: {}".format(args.plot_out), file=sys.stderr)
    if rows:
        print(
            "collection {}: {} points, {} to {}".format(
                args.collection_id, len(rows), rows[0][0], rows[-1][0]
            ),
            file=sys.stderr,
        )
    else:
        print("collection {}: no price rows".format(args.collection_id), file=sys.stderr)
    conn.close()
    return 0


def cmd_presets(args):
    presets = load_presets()
    if args.format == "json":
        print(json.dumps(presets, indent=2, ensure_ascii=False))
        return 0
    for name, preset in presets.items():
        print("{}: {}".format(name, preset.get("label", name)))
        if preset.get("description"):
            print("  {}".format(preset["description"]))
        print(
            "  cat={} xf={}".format(
                preset["category"], "~".join(preset["filters"])
            )
        )
    return 0


def cmd_collections(args):
    conn = connect(args.db)
    rows = conn.execute(
        """
        SELECT collection_id, product_count, loc, days, created_at,
               COALESCE(label, ''), url
        FROM collections
        ORDER BY collection_id
        """
    ).fetchall()
    if args.format == "csv":
        writer = csv.writer(sys.stdout)
        writer.writerow(
            ["collection_id", "product_count", "loc", "days", "created_at", "label", "url"]
        )
        writer.writerows(rows)
    else:
        for row in rows:
            print(
                "{}: {} products [{}], {} days, created {}".format(
                    row[0], row[1], row[2], row[3], row[4]
                )
            )
            if row[5]:
                print("  {}".format(row[5]))
            print("  {}".format(row[6]))
    conn.close()
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        description="Fetch and store Geizhals product price history."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    fetch = subparsers.add_parser("fetch", help="fetch price history for one or more products")
    fetch.add_argument("inputs", nargs="*", help="Geizhals URLs, a123456 ids or product ids")
    fetch.add_argument(
        "--input-file",
        action="append",
        default=[],
        help="file with one URL or product id per line",
    )
    fetch.add_argument("--db", default="geizhals_prices.sqlite")
    fetch.add_argument("--loc", choices=VALID_LOCS, help="country/locale (default inferred)")
    fetch.add_argument(
        "--days",
        choices=("7", "31", "91", "183", "365", "9999", "all"),
        default="9999",
        help="history window accepted by the Geizhals API; all means 9999",
    )
    fetch.add_argument("--delay", type=float, default=1.5, help="seconds between requests")
    fetch.add_argument("--timeout", type=float, default=30.0)
    fetch.add_argument("--retries", type=int, default=3)
    fetch.add_argument("--no-metadata", action="store_true", help="skip product page HTML")
    fetch.add_argument(
        "--refresh-metadata",
        action="store_true",
        help="fetch product page title again even if already stored",
    )
    fetch.set_defaults(func=cmd_fetch)

    export = subparsers.add_parser("export", help="export stored history as CSV or JSON")
    export.add_argument("--db", default="geizhals_prices.sqlite")
    export.add_argument("--format", choices=("csv", "json", "jsonl"), default="csv")
    export.add_argument("--out", default="-", help="output path, default stdout")
    export.add_argument("--loc", choices=VALID_LOCS)
    export.add_argument("--product", type=int, action="append", default=[])
    export.set_defaults(func=cmd_export)

    listing = subparsers.add_parser("list", help="list stored products and date ranges")
    listing.add_argument("--db", default="geizhals_prices.sqlite")
    listing.add_argument("--format", choices=("text", "csv"), default="text")
    listing.set_defaults(func=cmd_list)

    query = subparsers.add_parser(
        "query", help="discover products from a Geizhals listing and aggregate prices"
    )
    source = query.add_mutually_exclusive_group(required=True)
    source.add_argument("--url", help="Geizhals category or filter listing URL")
    source.add_argument("--category", help="Geizhals category, for example hdssd")
    source.add_argument("--preset", help="named preset from presets.json")
    query.add_argument(
        "--text", help="filter words resolved against a category, for example '1TB M.2'"
    )
    query.add_argument(
        "--filter", action="append", default=[], help="additional filter words to resolve"
    )
    query.add_argument("--db", default="geizhals_prices.sqlite")
    query.add_argument("--loc", choices=VALID_LOCS, help="country/locale (default inferred)")
    query.add_argument(
        "--days", choices=("7", "31", "91", "183", "365", "9999", "all"), default="365"
    )
    query.add_argument("--format", choices=("csv", "json", "jsonl"), default="csv")
    query.add_argument("--out", default="-", help="aggregate output path, default stdout")
    query.add_argument("--plot-out", help="write the aggregate as an SVG plot")
    query.add_argument("--title", help="plot title")
    query.add_argument(
        "--metric", choices=("average", "median", "min", "max"), default="average"
    )
    query.add_argument(
        "--bucket", choices=("day", "week", "month"), default="day", help="resample the aggregate"
    )
    query.add_argument("--workers", type=int, default=8, help="parallel history requests")
    query.add_argument("--delay", type=float, default=1.5, help="seconds between requests per worker")
    query.add_argument("--timeout", type=float, default=30.0)
    query.add_argument("--retries", type=int, default=3)
    query.add_argument("--max-pages", type=int)
    query.add_argument("--max-products", type=int)
    query.set_defaults(func=cmd_query)

    aggregate = subparsers.add_parser(
        "aggregate", help="recompute an aggregate for a stored collection"
    )
    aggregate.add_argument("--db", default="geizhals_prices.sqlite")
    aggregate.add_argument("--collection-id", type=int, required=True)
    aggregate.add_argument("--loc", choices=VALID_LOCS)
    aggregate.add_argument("--days", choices=("7", "31", "91", "183", "365", "9999", "all"))
    aggregate.add_argument("--format", choices=("csv", "json", "jsonl"), default="csv")
    aggregate.add_argument("--out", default="-", help="aggregate output path, default stdout")
    aggregate.add_argument("--plot-out", help="write the aggregate as an SVG plot")
    aggregate.add_argument("--title", help="plot title")
    aggregate.add_argument(
        "--metric", choices=("average", "median", "min", "max"), default="average"
    )
    aggregate.add_argument(
        "--bucket", choices=("day", "week", "month"), default="day", help="resample the aggregate"
    )
    aggregate.set_defaults(func=cmd_aggregate)

    collections = subparsers.add_parser("collections", help="list stored collections")
    collections.add_argument("--db", default="geizhals_prices.sqlite")
    collections.add_argument("--format", choices=("text", "csv"), default="text")
    collections.set_defaults(func=cmd_collections)

    presets = subparsers.add_parser("presets", help="list premade product-group presets")
    presets.add_argument("--format", choices=("text", "json"), default="text")
    presets.set_defaults(func=cmd_presets)
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except ScrapeError as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
