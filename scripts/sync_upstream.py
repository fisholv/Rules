#!/usr/bin/env python3
"""Download and normalize selected MetaCubeX GeoSite lists."""

from __future__ import annotations

import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    ROOT,
    RuleError,
    UPSTREAM_CATEGORIES,
    UPSTREAM_EXTRAS,
    UPSTREAM_SOURCE_ONLY,
    is_comment_or_blank,
    parse_source_line,
)

UPSTREAM_ROOT = "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta"
MAX_RULE_COUNT_DROP = 0.30


def normalize_list(text: str, source: str, kind: str = "domain") -> str:
    output: list[str] = []
    seen: set[str] = set()
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if kind == "wechat" and not any(token in line.lower() for token in ("wechat", "weixin", "servicewechat")):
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
    ] + [
        (source_name, upstream_path, source_name, kind)
        for source_name, upstream_path, kind in UPSTREAM_SOURCE_ONLY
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
        normalized = normalize_list(text, upstream_path, kind)
        new_count = sum(not is_comment_or_blank(line) for line in normalized.splitlines())
        if path.is_file():
            previous_count = sum(
                not is_comment_or_blank(line)
                for line in path.read_text(encoding="utf-8").splitlines()
            )
            if previous_count and new_count < previous_count * (1 - MAX_RULE_COUNT_DROP):
                drop = 1 - new_count / previous_count
                raise RuleError(
                    f"{name} ({upstream_path}): rule count dropped from {previous_count} "
                    f"to {new_count} ({drop:.1%}); exceeds {MAX_RULE_COUNT_DROP:.0%} safety limit. "
                    "Snapshot was not updated; inspect upstream before accepting this change."
                )
        pending.append((path, normalized))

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
