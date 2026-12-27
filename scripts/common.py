#!/usr/bin/env python3
"""Shared parsing, normalization, and category config for rule builds."""

from __future__ import annotations

import ipaddress
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCE_TYPES = ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR", "IP-CIDR6")
QX_TYPE_MAP = {
    "DOMAIN": "HOST",
    "DOMAIN-SUFFIX": "HOST-SUFFIX",
    "DOMAIN-KEYWORD": "HOST-KEYWORD",
    "IP-CIDR": "IP-CIDR",
    "IP-CIDR6": "IP6-CIDR",
}
QX_TYPES = tuple(QX_TYPE_MAP.values())

# Future exporters (Shadowrocket, Clash classical/text) register here
# without changing source/ rule files.
ENABLED_EXPORTERS = ("quantumultx",)

UPSTREAM_CATEGORIES = (
    ("Google", "google"),
    ("Bilibili", "bilibili"),
    ("Apple", "apple"),
    ("Microsoft", "microsoft"),
    ("Steam", "steam"),
    ("PayPal", "paypal"),
    ("X", "x"),
    ("YouTube", "youtube"),
    ("Spotify", "spotify"),
    ("GitHub", "github"),
    ("Disney", "disney"),
    ("TikTok", "tiktok"),
    ("Telegram", "telegram"),
    ("Meta", "meta"),
    ("OKX", "okx"),
    ("Cloudflare", "cloudflare"),
    ("HBO", "hbo"),
    ("Instagram", "instagram"),
    ("Netflix", "netflix"),
    ("OneDrive", "onedrive"),
    ("Oracle", "oracle"),
    ("PrimeVideo", "primevideo"),
    ("Reddit", "reddit"),
    ("Bahamut", "bahamut"),
    ("Game", "category-games"),
    ("Nintendo", "nintendo"),
)

UPSTREAM_EXTRAS = (
    ("AI-CN", "geo/geosite/category-ai-cn.list", "category-ai-cn.list", "domain", "direct"),
    ("AI", "geo/geosite/category-ai-!cn.list", "category-ai-!cn.list", "domain", "AI"),
    ("ChinaDomain", "geo/geosite/cn.list", "cn-domain.list", "domain", "direct"),
    ("ChinaIP", "geo/geoip/cn.list", "cn-ip.list", "ip", "direct"),
    ("AppleCN", "geo/geosite/apple@cn.list", "apple-cn.list", "domain", "AppleCN"),
    ("AppleServers", "geo/geosite/apple-pki.list", "apple-pki.list", "domain", "AppleServers"),
    ("CDN", "geo/geosite/category-cdn-!cn.list", "cdn.list", "domain", "CDN"),
    ("Porn", "geo/geosite/category-porn.list", "category-porn.list", "domain", "Porn"),
    ("WeChat", "geo/geosite/tencent.list", "wechat.list", "wechat", "WeChat"),
)

UPSTREAM_SOURCE_ONLY = (
    ("apple-music.list", "geo/geosite/apple-music.list", "domain"),
    ("apple-podcasts.list", "geo/geosite/apple-podcasts.list", "domain"),
    ("apple-tvplus.list", "geo/geosite/apple-tvplus.list", "domain"),
)

COMBINED_CATEGORIES = (
    ("AppleMedia", ("apple-music.list", "apple-podcasts.list", "apple-tvplus.list"), "AppleMedia"),
)

CATEGORIES = (
    {
        "name": "VoWiFi",
        "source": ROOT / "source" / "VoWiFi.list",
        "policy": "VoWiFi",
        "quantumultx": ROOT / "QuantumultX" / "Rules" / "VoWiFi.list",
        "forbid_mcc460": True,
        "forbid_blanket_3gpp": True,
        "qx_notes": ("Chinese carriers (MCC 460) are excluded.",),
    },
    *(
        {
            "name": name,
            "upstream_geosite": geosite,
            "source": ROOT / "source" / "upstream" / f"{geosite}.list",
            "policy": name,
            "quantumultx": ROOT / "QuantumultX" / "Rules" / f"{name}.list",
            "qx_notes": (f"Upstream: MetaCubeX/meta-rules-dat meta/geo/geosite/{geosite}.list",),
        }
        for name, geosite in UPSTREAM_CATEGORIES
    ),
    *(
        {
            "name": name,
            "source": ROOT / "source" / "upstream" / source_name,
            "policy": policy,
            "quantumultx": ROOT / "QuantumultX" / "Rules" / f"{name}.list",
            "fallback": True,
            "qx_notes": (f"Upstream: MetaCubeX/meta-rules-dat {upstream_path}",),
        }
        for name, upstream_path, source_name, _kind, policy in UPSTREAM_EXTRAS
    ),
    *(
        {
            "name": name,
            "sources": tuple(ROOT / "source" / "upstream" / source for source in source_names),
            "policy": policy,
            "quantumultx": ROOT / "QuantumultX" / "Rules" / f"{name}.list",
            "fallback": True,
            "qx_notes": ("Combined domain and IP rules.",),
        }
        for name, source_names, policy in COMBINED_CATEGORIES
    ),
)

# Service categories intentionally retain upstream overlaps. The validator reports
# them so users can put narrower service filters before broad platform filters.
ALLOWED_SUFFIX_OVERLAPS = ()

DOMAIN_RE = re.compile(
    r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.(?!-)[A-Za-z0-9-]{1,63}(?<!-))*$"
)
KEYWORD_RE = re.compile(r"^[A-Za-z0-9._-]+$")
BLANKET_3GPP = {
    "pub.3gppnetwork.org",
    "3gppnetwork.org",
}


@dataclass(frozen=True, order=True)
class Rule:
    type: str
    value: str
    extra: str = ""

    def source_line(self) -> str:
        if self.extra:
            return f"{self.type},{self.value},{self.extra}"
        return f"{self.type},{self.value}"

    def qx_line(self) -> str:
        qx_type = QX_TYPE_MAP[self.type]
        if self.extra:
            return f"{qx_type},{self.value},{self.extra}"
        return f"{qx_type},{self.value}"


class RuleError(ValueError):
    pass


def is_comment_or_blank(line: str) -> bool:
    stripped = line.strip()
    return not stripped or stripped.startswith("#") or stripped.startswith(";")


def parse_source_line(line: str, lineno: int, path: Path) -> Rule | None:
    stripped = line.strip()
    if is_comment_or_blank(stripped):
        return None
    parts = [p.strip() for p in stripped.split(",")]
    if len(parts) < 2 or len(parts) > 3:
        raise RuleError(f"{path}:{lineno}: expected TYPE,VALUE[,no-resolve], got {stripped!r}")
    rule_type = parts[0].upper()
    value = parts[1]
    extra = parts[2].lower() if len(parts) == 3 else ""
    if rule_type not in SOURCE_TYPES:
        raise RuleError(f"{path}:{lineno}: unsupported source type {parts[0]!r}")
    if extra and extra != "no-resolve":
        raise RuleError(
            f"{path}:{lineno}: source rules must not include policy names; extra field {parts[2]!r}"
        )
    if extra and rule_type not in {"IP-CIDR", "IP-CIDR6"}:
        raise RuleError(f"{path}:{lineno}: no-resolve is only valid on IP-CIDR rules")
    return normalize_rule(Rule(rule_type, value, extra), lineno, path)


def normalize_rule(rule: Rule, lineno: int, path: Path) -> Rule:
    rule_type = rule.type
    value = rule.value.strip()
    extra = rule.extra
    if rule_type in {"DOMAIN", "DOMAIN-SUFFIX"}:
        value = value.rstrip(".").lower()
        if value.startswith("*."):
            value = value[2:]
            rule_type = "DOMAIN-SUFFIX"
        if not DOMAIN_RE.match(value):
            raise RuleError(f"{path}:{lineno}: invalid domain {rule.value!r}")
    elif rule_type == "DOMAIN-KEYWORD":
        value = value.lower()
        if not KEYWORD_RE.match(value):
            raise RuleError(f"{path}:{lineno}: invalid keyword {rule.value!r}")
    elif rule_type == "IP-CIDR":
        try:
            network = ipaddress.IPv4Network(value, strict=False)
        except ValueError as exc:
            raise RuleError(f"{path}:{lineno}: invalid IPv4 CIDR {rule.value!r}") from exc
        value = str(network)
        extra = extra or "no-resolve"
    elif rule_type == "IP-CIDR6":
        try:
            network = ipaddress.IPv6Network(value, strict=False)
        except ValueError as exc:
            raise RuleError(f"{path}:{lineno}: invalid IPv6 CIDR {rule.value!r}") from exc
        value = str(network)
        extra = extra or "no-resolve"
    return Rule(rule_type, value, extra)


def load_source(path: Path) -> list[Rule]:
    if not path.is_file():
        raise RuleError(f"missing source file: {path}")
    rules: list[Rule] = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        parsed = parse_source_line(line, lineno, path)
        if parsed is not None:
            rules.append(parsed)
    return rules


def suffix_covers(broader: str, narrower: str) -> bool:
    return narrower == broader or narrower.endswith("." + broader)


def dedupe_rules(rules: list[Rule]) -> list[Rule]:
    seen: set[tuple[str, str, str]] = set()
    unique: list[Rule] = []
    for rule in rules:
        key = (rule.type, rule.value, rule.extra)
        if key in seen:
            continue
        seen.add(key)
        unique.append(rule)

    suffixes = {r.value for r in unique if r.type == "DOMAIN-SUFFIX"}
    kept: list[Rule] = []
    for rule in unique:
        if rule.type in {"DOMAIN", "DOMAIN-SUFFIX"}:
            labels = rule.value.split(".")
            first_parent = 1 if rule.type == "DOMAIN-SUFFIX" else 0
            covered = any(".".join(labels[start:]) in suffixes for start in range(first_parent, len(labels) - 1))
            if covered:
                continue
        kept.append(rule)
    return kept


def assert_category_constraints(category: dict, rules: list[Rule]) -> None:
    name = category["name"]
    if category.get("forbid_mcc460"):
        offenders = [r.source_line() for r in rules if "mcc460" in r.value.lower()]
        if offenders:
            raise RuleError(f"{name}: Chinese carrier MCC 460 entries are forbidden: {offenders}")
    if category.get("forbid_blanket_3gpp"):
        offenders = [
            r.source_line()
            for r in rules
            if r.type in {"DOMAIN", "DOMAIN-SUFFIX"} and r.value.lower() in BLANKET_3GPP
        ]
        if offenders:
            raise RuleError(
                f"{name}: blanket 3GPP suffix is forbidden because it matches mcc460: {offenders}"
            )


def compile_category(category: dict) -> list[Rule]:
    source_paths = category.get("sources", (category.get("source"),))
    rules = dedupe_rules([rule for source in source_paths for rule in load_source(source)])
    if not rules:
        raise RuleError(f"{category['name']}: no rules after normalization")
    assert_category_constraints(category, rules)
    return rules
