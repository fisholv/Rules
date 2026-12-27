#!/usr/bin/env python3
"""Validate generated Quantumult X lists and source constraints."""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    CATEGORIES,
    QX_TYPES,
    ROOT,
    RuleError,
    compile_category,
    is_comment_or_blank,
)

QX_LINE_RE_TYPES = set(QX_TYPES)


def parse_qx_rules(path: Path, policy: str) -> list[tuple[str, str, str]]:
    if not path.is_file():
        raise RuleError(f"missing generated file: {path}")
    rules: list[tuple[str, str, str]] = []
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
            raise RuleError(f"{path}:{lineno}: invalid QX syntax {line!r}")
        rule_type, value, line_policy = parts[0], parts[1], parts[2]
        extra = parts[3] if len(parts) == 4 else ""
        if rule_type not in QX_LINE_RE_TYPES:
            raise RuleError(f"{path}:{lineno}: unsupported QX type {rule_type!r}")
        if not value:
            raise RuleError(f"{path}:{lineno}: empty match value")
        if line_policy != policy:
            raise RuleError(
                f"{path}:{lineno}: expected policy {policy!r}, got {line_policy!r}"
            )
        if extra and extra != "no-resolve":
            raise RuleError(f"{path}:{lineno}: unexpected extra field {extra!r}")
        if extra and rule_type not in {"IP-CIDR", "IP6-CIDR"}:
            raise RuleError(f"{path}:{lineno}: no-resolve is only valid on IP CIDR rules")
        key = (rule_type, value.lower())
        if key in seen:
            raise RuleError(f"{path}:{lineno}: duplicate rule {rule_type},{value}")
        seen.add(key)
        rules.append((rule_type, value, line_policy))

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
    for category in CATEGORIES:
        expected = compile_category(category)
        qx_path = category["quantumultx"]
        generated = parse_qx_rules(qx_path, category["policy"])
        if category.get("forbid_mcc460"):
            offenders = [
                f"{rule_type},{value}"
                for rule_type, value, _ in generated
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
        counts = Counter(rule_type for rule_type, _, _ in generated)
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

    validate_cross_category_overlaps()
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


def validate_cross_category_overlaps() -> None:
    from common import ALLOWED_SUFFIX_OVERLAPS

    compiled = {category["name"]: compile_category(category) for category in CATEGORIES}
    names = [category["name"] for category in CATEGORIES]
    allowed = {(specific, broader) for specific, broader, _ in ALLOWED_SUFFIX_OVERLAPS}
    unexpected: list[str] = []

    for i, left_name in enumerate(names):
        for right_name in names[i + 1 :]:
            left_rules = compiled[left_name]
            right_rules = compiled[right_name]
            for left in left_rules:
                for right in right_rules:
                    left_covers_right = _rule_covers_value(left, right)
                    right_covers_left = _rule_covers_value(right, left)
                    if not left_covers_right and not right_covers_left:
                        continue
                    # Broader suffix in an earlier category covering a later one
                    # is only allowed for documented first-match cases.
                    if left_covers_right and left.type in {"DOMAIN-SUFFIX", "DOMAIN-KEYWORD"}:
                        if (right_name, left_name) not in allowed and (left_name, right_name) not in allowed:
                            unexpected.append(
                                f"{left_name} {left.source_line()} covers {right_name} {right.source_line()}"
                            )
                    elif right_covers_left and right.type in {"DOMAIN-SUFFIX", "DOMAIN-KEYWORD"}:
                        if (left_name, right_name) not in allowed and (right_name, left_name) not in allowed:
                            unexpected.append(
                                f"{right_name} {right.source_line()} covers {left_name} {left.source_line()}"
                            )
                    elif left.value == right.value and left.type == right.type:
                        unexpected.append(
                            f"duplicate {left.source_line()} in {left_name} and {right_name}"
                        )

    if unexpected:
        preview = "\n  ".join(unexpected[:30])
        more = "" if len(unexpected) <= 30 else f"\n  ... {len(unexpected) - 30} more"
        raise RuleError(f"unexpected cross-category overlaps:\n  {preview}{more}")
    print("ok cross-category overlaps: VoWiFi is the only configured category")


def main() -> int:
    try:
        return validate()
    except RuleError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
