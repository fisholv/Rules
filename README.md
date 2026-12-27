<div align="center">

# Quantumult X Rules

**为 Quantumult X 整理的分流规则：手动维护 VoWiFi，其余分类由 MetaCubeX 上游数据自动生成。**

[![Build and validate rules](https://github.com/fisholv/Rules/actions/workflows/build.yml/badge.svg)](https://github.com/fisholv/Rules/actions/workflows/build.yml)
[查看规则文件](https://github.com/fisholv/Rules/tree/main/QuantumultX/Rules) · [查看构建流程](https://github.com/fisholv/Rules/actions)

</div>

## 目录

- [规则集](#规则集)
- [怎么选](#怎么选)
- [推荐加载顺序](#推荐加载顺序)
- [配置示例](#配置示例)
- [免责声明](#免责声明)
- [自动更新与本地构建](#自动更新与本地构建)

## 规则集

### VoWiFi 与常用服务

| 规则 | 上游分类 | 用途 |
|:--|:--|:--|
| `VoWiFi` | 手动维护 | Ultra Mobile / T-Mobile 的 ePDG 域名；排除 MCC 460，避免匹配中国移动等中国号码。 |
| `Google` | `google` | Google 服务，包含 Gemini。 |
| `GPT` | `openai` | OpenAI / ChatGPT。 |
| `Claude` | `anthropic` | Claude。 |
| `Meta` | `meta` | Meta 服务，包含 Muse 相关域名。 |
| `X` | `x` | X 服务，包含 Grok 相关域名。 |
| `Apple` · `Microsoft` | `apple` · `microsoft` | Apple 与 Microsoft 服务。 |
| `Bilibili` · `Steam` · `PayPal` | 同名上游分类 | 哔哩哔哩、Steam、PayPal。 |
| `YouTube` · `Spotify` · `GitHub` | 同名上游分类 | YouTube、Spotify、GitHub。 |
| `Disney` · `TikTok` · `Telegram` | 同名上游分类 | Disney、TikTok、Telegram。 |

### 中国规则

| 规则 | 内容 | 适用场景 |
|:--|:--|:--|
| `ChinaFull` | 完整版域名 | 只需要中国域名直连规则。 |
| `ChinaLite` | 精简版域名 | 只需要精简中国域名规则。 |
| `ChinaIPFull` | 完整版 IPv4 / IPv6 | 只需要中国 IP 直连规则。 |
| `ChinaIPLite` | 精简版 IPv4 / IPv6 | 只需要精简中国 IP 规则。 |
| `ChinaCombinedFull` | 完整版域名 + IP | 一份规则覆盖中国域名与 IP。 |
| `ChinaCombinedLite` | 精简版域名 + IP | 一份精简规则覆盖中国域名与 IP。 |

中国规则的策略名为 `direct`。

### 全球规则

| 规则 | 内容 | 适用场景 |
|:--|:--|:--|
| `GlobalDomainFull` | 完整版全球域名 | 使用上游 `geolocation-!cn` 域名分类。 |
| `GlobalDomainLite` | 精简版代理域名 | 使用上游 `geo-lite/proxy`；范围小于完整版。 |
| `GlobalIPFull` | 全球 IP 网段 | 汇总上游国家代码 GeoIP 列表，排除中国，并无损合并 CIDR。 |
| `GlobalFull` | 完整版全球域名 + IP | 一份规则覆盖全球域名与 IP。 |

全球规则的策略名为 `Proxy`。上游没有全球精简版 GeoIP 清单，因此仓库不生成 `GlobalIPLite` 或全球合并精简版；需要精简全球域名规则时，单独使用 `GlobalDomainLite`。

规则源快照位于 `source/upstream/`，生成的 QX 文件位于 [`QuantumultX/Rules`](https://github.com/fisholv/Rules/tree/main/QuantumultX/Rules)。

## 怎么选

| 需求 | 建议选择 |
|:--|:--|
| 中国域名和 IP 都要直连，尽量精简 | `ChinaCombinedLite` |
| 中国域名和 IP 都要直连，使用完整集 | `ChinaCombinedFull` |
| 想分别控制中国域名与 IP | `ChinaFull` / `ChinaLite` 搭配 `ChinaIPFull` / `ChinaIPLite`，各选一份 |
| 只要全球精简代理域名 | `GlobalDomainLite` |
| 全球完整域名和 IP 都走代理 | `GlobalFull` |
| 分别加载全球域名与 IP | `GlobalDomainFull` 或 `GlobalDomainLite`，再加 `GlobalIPFull` |

> 同一组完整与精简版本不要同时加载。`lite` 是上游数据分支名称，不保证所有分类的规则条数都比完整版少；例如中国 IP 精简源当前可能包含更多 CIDR。

## 推荐加载顺序

Quantumult X 按规则顺序匹配。VoWiFi 和具体服务放前面，较宽的平台规则及兜底规则放后面：

1. `VoWiFi`
2. `GPT`、`Claude`、`Bilibili`、`Steam`、`PayPal`、`X`、`YouTube`、`Spotify`、`GitHub`、`Disney`、`TikTok`、`Telegram`
3. `Apple`、`Microsoft`、`Meta`、`Google`
4. 中国规则：一份合并版，或一份域名版加一份 IP 版
5. 全球规则：`GlobalFull`，或按需加载全球域名与 IP 规则
6. 最后由 `[filter_local]` 中的 `FINAL,Proxy` 处理未命中流量

分类之间可能存在上游域名重叠，例如 Google 与 YouTube、Microsoft 与 Azure 托管域名；X 分类包含 Grok。Gemini 归入 Google，Muse 归入 Meta，Grok 归入 X，均不单独拆分。

全球 IP 规则由上游国家代码网段汇总并排除 `cn.list`。生成时会合并相邻或包含的 CIDR，但保持地址并集不变；这意味着未在上游国家规则中出现的地址仍交给最终规则处理。

## 配置示例

将选用的规则 URL 加入 `[filter_remote]`。下面示例使用 VoWiFi、中国精简合并版和全球完整版；按需增删服务规则：

```ini
[filter_remote]
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GPT.list, tag=GPT, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Claude.list, tag=Claude, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaCombinedLite.list, tag=ChinaCombinedLite, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GlobalFull.list, tag=GlobalFull, update-interval=86400, opt-parser=false, enabled=true
```

在 `[policy]` 中配置与规则文件相同的策略名，例如 `VoWiFi`、`direct` 和 `Proxy`。`direct`、`Proxy` 需要与你自己的策略组名称一致。

## 免责声明

本仓库中的脚本及规则整理结果仅供个人学习、研究和配置参考，不保证准确、完整、持续可用或适用于特定用途。规则效果可能受上游数据、网络环境和客户端实现影响，使用者应自行判断并承担使用相关内容所产生的责任。

仓库聚合或转换的第三方数据仍归相应权利人所有。本项目不代表上游项目或相关服务，也不主张拥有第三方数据的权利。使用者应遵守所在地法律法规及相关服务条款，并尊重第三方的知识产权、隐私和其他合法权益；不得将本仓库用于违法活动或侵害他人权益。

如权利人认为仓库内容涉及其合法权益，请通过 GitHub Issue 提供具体文件或规则链接及权属证明。维护者核实后会尽快处理。

本声明参考了 [Repcz/Tool](https://github.com/Repcz/Tool/tree/X) 的公开声明原则，并按本仓库用途重新编写。

## 自动更新与本地构建

GitHub Actions 每日 UTC 22:30（北京时间次日 06:30）同步 MetaCubeX `meta` / `geo-lite` 数据并生成规则；推送、PR 和手动触发时也会构建和校验。定时或手动运行发现上游快照及规则有变化时，会自动提交更新。

如果上游下载或解析失败，脚本会中止同步，避免只更新一部分快照；遇到未识别的条目格式时会报错，不会静默丢弃。

本地完整同步、构建和校验：

```bash
python3 scripts/sync_upstream.py
python3 scripts/build.py
python3 scripts/validate.py
```

校验会检查规则格式、策略名、重复项、IPv4 / IPv6 CIDR、VoWiFi 的 MCC 460 排除条件，并报告服务分类之间的域名重叠。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。

