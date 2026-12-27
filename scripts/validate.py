#!/usr/bin/env python3
"""Validate generated client lists and source constraints."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    CATEGORIES,
    EXPORTER_OUTPUT_DIRS,
    QX_TYPES,
    ROOT,
    RuleError,
    compile_category,
    is_comment_or_blank,
)

QX_LINE_RE_TYPES = set(QX_TYPES)


def parse_qx_rules(path: Path) -> list[tuple[str, str, str, str]]:
    if not path.is_file():
        raise RuleError(f"missing generated file: {path}")
    rules: list[tuple[str, str, str, str]] = []
    seen: set[tuple[str, str]] = set()
    total_header = None
    name_header = None

    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if is_comment_or_blank(line):
            if line.startswith("# NAME:"):
                name_header = line.split(":", 1)[1].strip()
            elif line.startswith("# TOTAL:"):
                try:
                    total_header = int(line.split(":", 1)[1].strip())
                except ValueError as exc:
                    raise RuleError(f"{path}:{lineno}: invalid TOTAL header") from exc
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) not in {3, 4}:
            raise RuleError(f"{path}:{lineno}: expected rule with a policy field, got {line!r}")
        rule_type, value = parts[0], parts[1]
        if len(parts) == 4:
            extra, policy = parts[2], parts[3]
        else:
            policy, extra = parts[2], ""
        if rule_type not in QX_LINE_RE_TYPES:
            raise RuleError(f"{path}:{lineno}: unsupported QX type {rule_type!r}")
        if not value:
            raise RuleError(f"{path}:{lineno}: empty match value")
        if not policy:
            raise RuleError(f"{path}:{lineno}: empty policy field")
        if extra and extra != "no-resolve":
            raise RuleError(f"{path}:{lineno}: unexpected extra field {extra!r}")
        if extra and rule_type not in {"IP-CIDR", "IP6-CIDR"}:
            raise RuleError(f"{path}:{lineno}: no-resolve is only valid on IP CIDR rules")
        key = (rule_type, value.lower())
        if key in seen:
            raise RuleError(f"{path}:{lineno}: duplicate rule {rule_type},{value}")
        seen.add(key)
        rules.append((rule_type, value, policy, extra))

    if name_header is None:
        raise RuleError(f"{path}: missing '# NAME:' header")
    if total_header is None:
        raise RuleError(f"{path}: missing '# TOTAL:' header")
    if total_header != len(rules):
        raise RuleError(
            f"{path}: TOTAL header {total_header} does not match {len(rules)} rules"
        )
    return rules


def validate() -> int:
    failure_names: set[str] = set()
    for filename in (".upstream-sync-failures.json", ".rule-build-failures.json"):
        failure_path = ROOT / filename
        if failure_path.is_file():
            failure_names.update(
                item["name"] for item in json.loads(failure_path.read_text(encoding="utf-8"))
            )

    active_categories = []
    for category in CATEGORIES:
        if category["name"] in failure_names:
            print(f"skipped validation for {category['name']}: previous QX rule file retained")
            continue
        active_categories.append(category)
        expected = compile_category(category)
        qx_path = category["quantumultx"]
        generated = parse_qx_rules(qx_path)
        if category.get("forbid_mcc460"):
            offenders = [
                f"{rule_type},{value}"
                for rule_type, value, _policy, _extra in generated
                if "mcc460" in value.lower()
            ]
            if offenders:
                raise RuleError(
                    f"{qx_path.relative_to(ROOT)}: mcc460 entries found: {offenders}"
                )
        expected_lines = [rule.qx_line(category["policy"]) for rule in expected]
        actual_lines = []
        for raw in qx_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if is_comment_or_blank(line):
                continue
            actual_lines.append(line)
        if expected_lines != actual_lines:
            raise RuleError(
                f"{qx_path.relative_to(ROOT)} is stale; run python scripts/build.py"
            )

        source_lines = [rule.source_line() for rule in expected]
        for exporter_name in ("shadowrocket", "clash"):
            export_path = EXPORTER_OUTPUT_DIRS[exporter_name] / f"{category['name']}.list"
            if not export_path.is_file():
                raise RuleError(f"missing generated file: {export_path}")
            exported = [
                line.strip()
                for line in export_path.read_text(encoding="utf-8").splitlines()
                if not is_comment_or_blank(line)
            ]
            if source_lines != exported:
                raise RuleError(
                    f"{export_path.relative_to(ROOT)} is stale or contains unsupported fields; "
                    "run python scripts/build.py"
                )
            print(f"ok {export_path.relative_to(ROOT)}: {len(exported)} rules")

        counts = Counter(rule_type for rule_type, _, _, _ in generated)
        print(
            f"ok {qx_path.relative_to(ROOT)}: {len(generated)} rules "
            f"(HOST={counts.get('HOST', 0)}, "
            f"HOST-SUFFIX={counts.get('HOST-SUFFIX', 0)}, "
            f"HOST-KEYWORD={counts.get('HOST-KEYWORD', 0)}, "
            f"IP-CIDR={counts.get('IP-CIDR', 0)}, "
            f"IP6-CIDR={counts.get('IP6-CIDR', 0)})"
        )
        extra = "zero mcc460 entries" if category.get("forbid_mcc460") else "no mcc460 constraint"
        print(f"  no duplicates, valid QX syntax, {extra}")

    validate_cross_category_overlaps(active_categories)
    return 0


def _rule_covers_value(rule, other) -> bool:
    if rule.type == "DOMAIN-KEYWORD":
        return other.type in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"} and rule.value in other.value
    if other.type == "DOMAIN-KEYWORD":
        return False
    if rule.type == "DOMAIN":
        return other.type == "DOMAIN" and rule.value == other.value
    if rule.type == "DOMAIN-SUFFIX" and other.type in {"DOMAIN", "DOMAIN-SUFFIX"}:
        return other.value == rule.value or other.value.endswith("." + rule.value)
    return False


def validate_cross_category_overlaps(categories: list[dict]) -> None:
    compiled = {category["name"]: compile_category(category) for category in categories}
    category_by_name = {category["name"]: category for category in categories}
    names = list(compiled)
    overlap_counts: Counter[tuple[str, str]] = Counter()

    for i, left_name in enumerate(names):
        for right_name in names[i + 1 :]:
            if category_by_name[left_name].get("fallback") or category_by_name[right_name].get("fallback"):
                continue
            left_rules = compiled[left_name]
            right_rules = compiled[right_name]
            left_suffixes = {rule.value for rule in left_rules if rule.type == "DOMAIN-SUFFIX"}
            right_suffixes = {rule.value for rule in right_rules if rule.type == "DOMAIN-SUFFIX"}
            left_keywords = [rule.value for rule in left_rules if rule.type == "DOMAIN-KEYWORD"]
            right_keywords = [rule.value for rule in right_rules if rule.type == "DOMAIN-KEYWORD"]
            left_exact = {(rule.type, rule.value) for rule in left_rules}
            right_exact = {(rule.type, rule.value) for rule in right_rules}
            count = len(left_exact & right_exact)

            def covered(rule, suffixes, keywords) -> bool:
                if rule.type in {"DOMAIN", "DOMAIN-SUFFIX"}:
                    labels = rule.value.split(".")
                    first_parent = 1 if rule.type == "DOMAIN-SUFFIX" else 0
                    if any(".".join(labels[start:]) in suffixes for start in range(first_parent, len(labels) - 1)):
                        return True
                    return any(keyword in rule.value for keyword in keywords)
                return False

            count += sum(covered(rule, right_suffixes, right_keywords) for rule in left_rules)
            count += sum(covered(rule, left_suffixes, left_keywords) for rule in right_rules)
            if count:
                overlap_counts[(left_name, right_name)] = count

    if overlap_counts:
        summary = ", ".join(
            f"{left}/{right}={count}"
            for (left, right), count in sorted(overlap_counts.items())
        )
        print(f"reported cross-category domain overlaps: {summary}")
        print("  load narrower service filters before broad platform filters (see README)")
    else:
        print("ok cross-category overlaps: none")


def main() -> int:
    try:
        return validate()
    except RuleError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
