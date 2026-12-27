#!/usr/bin/env python3
"""Compile client-agnostic source rules into Quantumult X lists.

Shadowrocket and Clash exporters can be registered later in ENABLED_EXPORTERS
without changing files under source/.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    CATEGORIES,
    ENABLED_EXPORTERS,
    QX_TYPE_MAP,
    ROOT,
    Rule,
    RuleError,
    compile_category,
)


def render_quantumultx(category: dict, rules: list[Rule]) -> str:
    counts = Counter(QX_TYPE_MAP[rule.type] for rule in rules)
    lines = [
        f"# NAME: {category['name']}",
        f"# REPO: https://github.com/fisholv/Rules",
        f"# HOST: {counts.get('HOST', 0)}",
        f"# HOST-SUFFIX: {counts.get('HOST-SUFFIX', 0)}",
        f"# HOST-KEYWORD: {counts.get('HOST-KEYWORD', 0)}",
        f"# IP-CIDR: {counts.get('IP-CIDR', 0)}",
        f"# IP6-CIDR: {counts.get('IP6-CIDR', 0)}",
        f"# TOTAL: {len(rules)}",
    ]
    for note in category.get("qx_notes", ()):
        lines.append(f"# {note}")
    policy = category["policy"]
    lines.extend(rule.qx_line() for rule in rules)
    return "\n".join(lines) + "\n"


EXPORTERS = {
    "quantumultx": ("quantumultx", render_quantumultx),
    # "shadowrocket": ...
    # "clash": ...
}


def write_output(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build() -> int:
    unknown = [name for name in ENABLED_EXPORTERS if name not in EXPORTERS]
    if unknown:
        raise RuleError(f"unknown exporters: {unknown}")

    expected_outputs = {
        category.get("quantumultx") for category in CATEGORIES if category.get("quantumultx") is not None
    }
    output_dir = ROOT / "QuantumultX" / "Rules"
    # Remove retired rule sets and source snapshots.
    retired_paths = [
        output_dir / f"{name}.list"
        for name in (
            "GlobalDomainFull", "GlobalDomainLite", "GlobalIPFull", "GlobalFull",
            "ChinaFull", "ChinaLite", "ChinaIPFull", "ChinaIPLite",
            "ChinaCombinedFull", "ChinaCombinedLite", "Blizzard", "EA", "Epic", "UBI", "Xbox", "GPT", "Claude",
            "AppleMedia", "AppleServers", "Cloudflare", "Instagram", "OneDrive", "Oracle", "WeChat", "OKX",
        )
    ] + [
        ROOT / "source" / "upstream" / name
        for name in (
            "global-domain-full.list", "global-domain-lite.list", "global-ip-full.list",
            "cn-full.list", "cn-lite.list", "cn-ip-full.list", "cn-ip-lite.list",
            "blizzard.list", "ea.list", "epicgames.list", "ubisoft.list", "xbox.list",
            "openai.list", "anthropic.list", "apple-pki.list", "apple-music.list",
            "apple-podcasts.list", "apple-tvplus.list", "cloudflare.list",
            "instagram.list", "onedrive.list", "oracle.list", "wechat.list", "okx.list",
        )
    ]
    for retired_path in retired_paths:
        if retired_path.exists() and retired_path not in expected_outputs:
            retired_path.unlink()
            print(f"removed retired {retired_path.relative_to(ROOT)}")

    sync_failure_file = ROOT / ".upstream-sync-failures.json"
    sync_failures = json.loads(sync_failure_file.read_text(encoding="utf-8")) if sync_failure_file.is_file() else []
    skipped_names = {item["name"] for item in sync_failures}
    build_failures: list[dict[str, str]] = []

    for category in CATEGORIES:
        name = category["name"]
        if name in skipped_names:
            print(f"skipped {name}: upstream sync failed; previous QX rule file preserved")
            continue
        try:
            rules = compile_category(category)
            for exporter_name in ENABLED_EXPORTERS:
                key, renderer = EXPORTERS[exporter_name]
                output = category.get(key)
                if output is None:
                    continue
                write_output(output, renderer(category, rules))
                print(f"wrote {output.relative_to(ROOT)} ({len(rules)} rules)")
        except RuleError as exc:
            build_failures.append({"name": name, "error": str(exc)})
            print(f"skipped {name}: build failed; previous QX rule file preserved: {exc}", file=sys.stderr)

    build_failure_file = ROOT / ".rule-build-failures.json"
    if build_failures:
        build_failure_file.write_text(
            json.dumps(build_failures, ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )
    else:
        build_failure_file.unlink(missing_ok=True)
    return 1 if build_failures else (1 if sync_failures else 0)


def main() -> int:
    try:
        return build()
    except RuleError as exc:
        print(f"build failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
