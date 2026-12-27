#!/usr/bin/env python3
"""Download selected MetaCubeX lists without blocking unrelated categories."""

from __future__ import annotations

import json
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
FAILURE_FILE = ROOT / ".upstream-sync-failures.json"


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
    pending: list[tuple[Path, str, str]] = []
    failures: list[dict[str, str]] = []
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
        path = ROOT / "source" / "upstream" / source_name
        try:
            url = f"{UPSTREAM_ROOT}/{upstream_path}"
            request = Request(url, headers={"User-Agent": "fisholv-rules-sync/1.0"})
            with urlopen(request, timeout=30) as response:
                text = response.read().decode("utf-8")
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
                        f"rule count dropped from {previous_count} to {new_count} "
                        f"({drop:.1%}); exceeds {MAX_RULE_COUNT_DROP:.0%} safety limit"
                    )
            pending.append((path, normalized, name))
        except (URLError, TimeoutError, UnicodeDecodeError, OSError, RuleError) as exc:
            failure = {
                "name": name,
                "upstream": upstream_path,
                "error": str(exc),
            }
            failures.append(failure)
            print(
                f"warning: skipped {name} ({upstream_path}); previous snapshot preserved: {exc}",
                file=sys.stderr,
            )

    # Successful categories are committed even if another category failed.
    for path, content, name in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"synced {path.relative_to(ROOT)} ({name})")

    if failures:
        FAILURE_FILE.write_text(
            json.dumps(failures, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"{len(failures)} upstream category/categories skipped")
        return 1
    FAILURE_FILE.unlink(missing_ok=True)
    return 0


def main() -> int:
    try:
        return sync()
    except RuleError as exc:
        print(f"upstream sync failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
