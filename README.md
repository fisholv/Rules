<div align="center">

# Multi-client Routing Rules

**为 Quantumult X、小火箭和 Clash 维护共享的分流规则，并分别生成各客户端格式。VoWiFi 由本仓库手动维护，其余分类由 MetaCubeX 上游数据自动生成。**

[![Build and validate rules](https://github.com/fisholv/Rules/actions/workflows/build.yml/badge.svg)](https://github.com/fisholv/Rules/actions/workflows/build.yml)


</div>

## 目录

- [规则集](#规则集)
- [怎么选](#怎么选)
- [推荐加载顺序](#推荐加载顺序)
- [客户端使用方式](#客户端使用方式)
- [免责声明](#免责声明)
- [自动更新与本地构建](#自动更新与本地构建)

## 规则集

### VoWiFi

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `VoWiFi` | 手动维护 | Ultra Mobile / T-Mobile 的 ePDG 域名；排除 MCC 460，避免匹配中国大陆运营商。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |

### CN规则

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `ChinaDomain` | mihomo `geo/geosite/cn` | 中国域名规则，建议设置为 `DIRECT` 或 `direct`。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `ChinaIP` | mihomo `geo/geoip/cn` | 中国 IPv4 / IPv6 规则，建议设置为 `DIRECT` 或 `direct`。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |

### 常用服务

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `AI` | `category-ai-!cn` | 非中国 AI 服务及相关工具；策略由客户端配置指定。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `AI-CN` | `category-ai-cn` | 中国 AI 服务；建议设置为直连。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Apple` | `apple` | Apple 服务基础分类。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `AppleCN` | `apple@cn` | 中国 Apple 域名；应放在 `Apple` 前。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Bahamut` | `bahamut` | 游戏服务分类；上游 `Game` 未覆盖，单独保留。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `BiliBili` | `bilibili` | 哔哩哔哩。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `CDN` | `category-cdn-!cn` | 上游非中国 CDN 分类。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Disney` | `disney` | Disney。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Game` | `category-games` | 上游游戏分类。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `GitHub` | `github` | GitHub。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Google` | `google` | Google 服务，包含 Gemini。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `HBO` | `hbo` | HBO。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Meta` | `meta` | Meta 服务，覆盖 Instagram、Facebook 和 Muse 相关域名。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Microsoft` | `microsoft` | Microsoft 服务，覆盖 OneDrive。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Netflix` | `netflix` | Netflix。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Nintendo` | `nintendo` | Nintendo 游戏服务。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `PayPal` | `paypal` | PayPal。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `PikPak` | `pikpak` | PikPak 云盘及相关服务。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Porn` | `category-porn` | 上游成人内容分类。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `PrimeVideo` | `primevideo` | Prime Video。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Reddit` | `reddit` | Reddit。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Spotify` | `spotify` | Spotify。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Steam` | `steam` | Steam。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `Telegram` | `telegram` | Telegram。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `TikTok` | `tiktok` | TikTok。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `X` | `x` | X 服务，包含 Grok 相关域名。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |
| `YouTube` | `youtube` | YouTube。 | [QX](QuantumultX/README.md#规则列表) · [小火箭](Shadowrocket/README.md#规则列表) · [Clash](Clash/README.md#规则列表) |

三个客户端的规则文件分别位于 `QuantumultX/Rules/`、`Shadowrocket/Rules/` 和 `Clash/Rules/`。表中“订阅URL”链接到对应客户端的目录说明，具体规则文件链接和配置写法请查看该客户端 README。

## 怎么选

| 需求 | 建议选择 |
|:--|:--|
| 中国域名和 IP 都要直连 | `ChinaDomain` 与 `ChinaIP` 分别加载 |
| 未命中前面规则的流量走代理 | 在配置末尾设置 `FINAL,Proxy` |

## 推荐加载顺序

各客户端均按规则顺序处理命中项。建议 VoWiFi、中国 AI、其他 AI 依次放在前面，确保中国 AI 优先直连，并让 AI 服务优先命中 AI 规则：

1. `VoWiFi`
2. `AI-CN`（直连）
3. `AI`（按客户端策略设置）
4. `BiliBili`、`Bahamut`、`Steam`、`Nintendo`、`PayPal`、`PikPak`、`X`、`YouTube`、`Spotify`、`GitHub`、`Disney`、`TikTok`、`Telegram`
5. `Game`、`Apple`、`Microsoft`、`Meta`、`Google`
6. `ChinaDomain`、`ChinaIP`
7. 最后由客户端配置中的兜底规则处理未命中流量

AI 分类分为 `AI-CN` 和 `AI`：前者建议直连，后者策略由客户端配置指定。AI 规则与 Google、X、Meta、Microsoft 等大类即使存在域名重叠也无需从大类中排除，按上述顺序即可优先命中 AI 规则。X 分类包含 Grok，Gemini 也会被 Google 分类覆盖。Meta 覆盖 Instagram，Microsoft 覆盖 OneDrive 且包含 GitHub 相关域名，所以 `GitHub` 必须放在 `Microsoft` 前面，否则 GitHub 流量会被 Microsoft 规则先命中；同理 `YouTube` 放在 `Google` 前面。`Game` 覆盖 Blizzard、EA、Epic、UBI 和 Xbox；Steam 与 Nintendo 保留独立规则并放在 `Game` 前。`AppleCN` 应放在 `Apple` 前面，让中国 Apple 域名先匹配。

兜底规则会接住未命中以上规则的流量；若希望这些流量走代理，可在客户端配置末尾设置代理兜底规则。无需额外维护全球规则集。

## 客户端使用方式

每个平台目录中的 README 都列出该平台的全部规则集链接、客户端格式和使用示例：

- [Quantumult X 使用说明](QuantumultX/README.md)
- [小火箭使用说明](Shadowrocket/README.md)
- [Clash 使用说明](Clash/README.md)

三个客户端使用相同的规则源。QX 文件包含分类默认策略，导入时可通过「策略偏好」或 `force-policy` 覆盖；小火箭在 `RULE-SET` 引用中指定策略；Clash 在主配置中通过 `RULE-SET` 指定策略。

## 免责声明

本仓库中的脚本及规则整理结果仅供个人学习、研究和配置参考，不保证准确、完整、持续可用或适用于特定用途。规则效果可能受上游数据、网络环境和客户端实现影响，使用者应自行判断并承担使用相关内容所产生的责任。

仓库聚合或转换的第三方数据仍归相应权利人所有。本项目不代表上游项目或相关服务，也不主张拥有第三方数据的权利。使用者应遵守所在地法律法规及相关服务条款，并尊重第三方的知识产权、隐私和其他合法权益；不得将本仓库用于违法活动或侵害他人权益。

如权利人认为仓库内容涉及其合法权益，请通过 GitHub Issue 提供具体文件或规则链接及权属证明。维护者核实后会尽快处理。

## 自动更新与本地构建

GitHub Actions 每日 UTC 05:17（北京时间 13:17）同步 MetaCubeX `meta` / `geo-lite` 数据，并生成 Quantumult X、小火箭和 Clash 三种格式；推送、PR 和手动触发时也会构建和校验。定时或手动运行发现上游快照及规则有变化时，会自动提交更新。

每个上游规则集独立下载、解析和校验。若某个规则集抓取失败、返回空内容、格式无法识别，或规则数比上次快照骤降超过 30%，本次会跳过该规则集并保留上次有效的上游快照和 QX 文件；其他正常规则集仍会继续更新并提交。跳过的规则集及原因会列在 Actions 运行摘要中，工作流会以失败状态结束，便于 GitHub 发送异常通知。

本地同步、构建和校验：

```bash
python3 scripts/sync_upstream.py
python3 scripts/build.py
python3 scripts/validate.py
```

校验会检查 QX、小火箭和 Clash 三种输出与共享源一致：QX 每行带分类默认策略（IP 规则为策略在前、`no-resolve` 在后），小火箭和 Clash 不带策略名；同时检查无重复项、IPv4 / IPv6 CIDR 有效，并检查 VoWiFi 的 MCC 460 排除条件及服务分类之间的域名重叠。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。

本仓库在规则分类清单与整理思路上，部分参考了 [Repcz/Tool](https://github.com/Repcz/Tool/tree/X)；具体规则由本仓库基于 MetaCubeX 上游数据生成和维护。
