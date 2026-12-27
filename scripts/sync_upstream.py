#!/usr/bin/env python3
"""Download and normalize selected MetaCubeX GeoSite lists."""

from __future__ import annotations

import sys
import json
import ipaddress
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ROOT, RuleError, UPSTREAM_CATEGORIES, UPSTREAM_EXTRAS, parse_source_line

UPSTREAM_ROOT = "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta"


def normalize_list(text: str, source: str, kind: str = "domain") -> str:
    output: list[str] = []
    seen: set[str] = set()
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if kind == "ip":
            rule = f"{'IP-CIDR6' if ':' in line else 'IP-CIDR'},{line}"
        elif line.startswith("+."):
            rule = f"DOMAIN-SUFFIX,{line[2:]}"
        elif line.startswith("regexp:"):
            raise RuleError(f"{source}:{lineno}: regexp entries need manual review")
        elif line.startswith("domain:"):
            rule = f"DOMAIN-SUFFIX,{line[7:]}"
        elif line.startswith("full:"):
            rule = f"DOMAIN,{line[5:]}"
        else:
            rule = f"DOMAIN,{line}"
        parsed = parse_source_line(rule, lineno, Path(source))
        if parsed is None:
            continue
        canonical = parsed.source_line()
        if canonical not in seen:
            output.append(canonical)
            seen.add(canonical)
    if not output:
        raise RuleError(f"{source}: upstream list is empty")
    return "# Synced from MetaCubeX/meta-rules-dat (meta/geo/geosite)\n" + "\n".join(output) + "\n"


def sync() -> int:
    pending: list[tuple[Path, str]] = []
    sources = [
        (name, f"geo/geosite/{geosite}.list", f"{geosite}.list", "domain")
        for name, geosite in UPSTREAM_CATEGORIES
    ] + [
        (name, upstream_path, source_name, kind)
        for name, upstream_path, source_name, kind, _policy in UPSTREAM_EXTRAS
    ]
    for name, upstream_path, source_name, kind in sources:
        url = f"{UPSTREAM_ROOT}/{upstream_path}"
        request = Request(url, headers={"User-Agent": "fisholv-rules-sync/1.0"})
        try:
            with urlopen(request, timeout=30) as response:
                text = response.read().decode("utf-8")
        except (URLError, TimeoutError, UnicodeDecodeError) as exc:
            raise RuleError(f"failed to fetch {name} ({upstream_path}): {exc}") from exc
        path = ROOT / "source" / "upstream" / source_name
        pending.append((path, normalize_list(text, upstream_path, kind)))

    # Build a single global GeoIP snapshot from upstream country-code lists.
    # There is no equivalent geo-lite global GeoIP list, so only the full
    # aggregate is published. China is omitted to keep the Global policy from
    # shadowing the China direct-IP rules.
    api_url = "https://api.github.com/repos/MetaCubeX/meta-rules-dat/contents/geo/geoip?ref=meta"
    request = Request(api_url, headers={"User-Agent": "fisholv-rules-sync/1.0", "Accept": "application/vnd.github+json"})
    try:
        with urlopen(request, timeout=30) as response:
            entries = json.loads(response.read().decode("utf-8"))
    except (URLError, TimeoutError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuleError(f"failed to list upstream GeoIP country files: {exc}") from exc
    country_files = sorted(
        entry["name"] for entry in entries
        if entry.get("type") == "file"
        and re.fullmatch(r"[a-z]{2}\.list", entry.get("name", ""))
        and entry["name"] != "cn.list"
    )
    if not country_files:
        raise RuleError("upstream GeoIP country file listing is empty")

    def fetch_country(filename: str) -> tuple[str, str]:
        upstream_path = f"geo/geoip/{filename}"
        url = f"{UPSTREAM_ROOT}/{upstream_path}"
        req = Request(url, headers={"User-Agent": "fisholv-rules-sync/1.0"})
        try:
            with urlopen(req, timeout=45) as response:
                text = response.read().decode("utf-8")
        except (URLError, TimeoutError, UnicodeDecodeError) as exc:
            raise RuleError(f"failed to fetch global GeoIP source {upstream_path}: {exc}") from exc
        return filename, normalize_list(text, upstream_path, "ip")

    fetched: dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        futures = {pool.submit(fetch_country, filename): filename for filename in country_files}
        for future in as_completed(futures):
            filename, content = future.result()
            fetched[filename] = content
    aggregate_lines = ["# Synced from MetaCubeX/meta-rules-dat (meta/geo/geoip country-code lists; cn excluded)"]
    networks: dict[int, list[ipaddress.IPv4Network | ipaddress.IPv6Network]] = {4: [], 6: []}
    for filename in country_files:
        for line in fetched[filename].splitlines()[1:]:
            prefix, value, *_extra = line.split(",")
            network = ipaddress.ip_network(value)
            networks[network.version].append(network)
    # Country files contain many adjacent and nested CIDRs. Collapse them by
    # address family to represent the exact same union with fewer QX rules.
    for version, prefix in ((4, "IP-CIDR"), (6, "IP-CIDR6")):
        collapsed = ipaddress.collapse_addresses(networks[version])
        aggregate_lines.extend(f"{prefix},{network},no-resolve" for network in collapsed)
    if len(aggregate_lines) == 1:
        raise RuleError("global GeoIP aggregate is empty")
    pending.append((ROOT / "source" / "upstream" / "global-ip-full.list", "\n".join(aggregate_lines) + "\n"))

    # Do not partially replace snapshots if any upstream fetch or parse failed.
    for path, content in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"synced {path.relative_to(ROOT)}")
    return 0


def main() -> int:
    try:
        return sync()
    except RuleError as exc:
        print(f"upstream sync failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
