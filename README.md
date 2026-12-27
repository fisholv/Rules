<div align="center">

# Quantumult X Rules

**为 Quantumult X 整理的分流规则：手动维护 VoWiFi，其余分类由 MetaCubeX 上游数据自动生成。**

[![Build and validate rules](https://github.com/fisholv/Rules/actions/workflows/build.yml/badge.svg)](https://github.com/fisholv/Rules/actions/workflows/build.yml)


</div>

## 目录

- [规则集](#规则集)
- [怎么选](#怎么选)
- [推荐加载顺序](#推荐加载顺序)
- [配置示例](#配置示例)
- [免责声明](#免责声明)
- [自动更新与本地构建](#自动更新与本地构建)

## 规则集

### VoWiFi

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `VoWiFi` | 手动维护 | Ultra Mobile / T-Mobile 的 ePDG 域名；排除 MCC 460，避免匹配中国大陆运营商。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list) |

### CN规则

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `ChinaDomain` | mihomo `geo/geosite/cn` | 中国域名规则，建议策略设为 `direct`。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaDomain.list) |
| `ChinaIP` | mihomo `geo/geoip/cn` | 中国 IPv4 / IPv6 规则，建议策略设为 `direct`。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaIP.list) |

### 常用服务

| 规则 | 上游分类 | 内容 | 订阅URL |
|:--|:--|:--|:--|
| `AI` | `category-ai-!cn` | 非中国 AI 服务及相关工具；策略由 QX 配置指定。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list) |
| `AI-CN` | `category-ai-cn` | 中国 AI 服务；建议策略设为 `direct`。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list) |
| `Apple` | `apple` | Apple 服务基础分类。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Apple.list) |
| `AppleCN` | `apple@cn` | 中国 Apple 域名；应放在 `Apple` 前。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AppleCN.list) |
| `Bahamut` | `bahamut` | 游戏服务分类；上游 `Game` 未覆盖，单独保留。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Bahamut.list) |
| `Bilibili` | `bilibili` | 哔哩哔哩。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Bilibili.list) |
| `CDN` | `category-cdn-!cn` | 上游非中国 CDN 分类。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/CDN.list) |
| `Disney` | `disney` | Disney。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Disney.list) |
| `Game` | `category-games` | 上游游戏分类。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Game.list) |
| `GitHub` | `github` | GitHub。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GitHub.list) |
| `Google` | `google` | Google 服务，包含 Gemini。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Google.list) |
| `HBO` | `hbo` | HBO。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/HBO.list) |
| `Meta` | `meta` | Meta 服务，覆盖 Instagram、Facebook 和 Muse 相关域名。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Meta.list) |
| `Microsoft` | `microsoft` | Microsoft 服务，覆盖 OneDrive。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Microsoft.list) |
| `Netflix` | `netflix` | Netflix。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Netflix.list) |
| `Nintendo` | `nintendo` | Nintendo 游戏服务。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Nintendo.list) |
| `PayPal` | `paypal` | PayPal。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/PayPal.list) |
| `Porn` | `category-porn` | 上游成人内容分类。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Porn.list) |
| `PrimeVideo` | `primevideo` | Prime Video。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/PrimeVideo.list) |
| `Reddit` | `reddit` | Reddit。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Reddit.list) |
| `Spotify` | `spotify` | Spotify。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Spotify.list) |
| `Steam` | `steam` | Steam。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Steam.list) |
| `Telegram` | `telegram` | Telegram。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Telegram.list) |
| `TikTok` | `tiktok` | TikTok。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/TikTok.list) |
| `X` | `x` | X 服务，包含 Grok 相关域名。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/X.list) |
| `YouTube` | `youtube` | YouTube。 | [订阅](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/YouTube.list) |

规则源快照位于 `source/upstream/`，生成的 QX 文件位于 [`QuantumultX/Rules`](https://github.com/fisholv/Rules/tree/main/QuantumultX/Rules)。

## 怎么选

| 需求 | 建议选择 |
|:--|:--|
| 中国域名和 IP 都要直连 | `ChinaDomain` 与 `ChinaIP` 分别加载 |
| 未命中前面规则的流量走代理 | 在配置末尾设置 `FINAL,Proxy` |

## 推荐加载顺序

Quantumult X 按规则顺序匹配。VoWiFi、中国 AI、其他 AI 依次放在前面，确保中国 AI 优先直连，并让 AI 服务优先命中 AI 规则：

1. `VoWiFi`
2. `AI-CN`（直连）
3. `AI`（按 QX 策略设置）
4. `Bilibili`、`Bahamut`、`Steam`、`Nintendo`、`PayPal`、`X`、`YouTube`、`Spotify`、`GitHub`、`Disney`、`TikTok`、`Telegram`
5. `Game`、`Apple`、`Microsoft`、`Meta`、`Google`
6. `ChinaDomain`、`ChinaIP`
7. 最后由 `[filter_local]` 中的 `FINAL,Proxy` 处理未命中流量

AI 分类分为 `AI-CN` 和 `AI`：前者建议直连，后者策略由 QX 配置指定。请按 `VoWiFi`、`AI-CN`、`AI` 的顺序加载。AI 规则与 Google、X、Meta、Microsoft 等大类即使存在域名重叠也无需从大类中排除，AI 规则排在前面即可优先命中。X 分类包含 Grok，Gemini 也会被 Google 分类覆盖；这些重叠不影响 AI 规则优先匹配。Meta 分类覆盖 Instagram、Facebook 和 Muse，Microsoft 分类覆盖 OneDrive。AppleMedia 与 AppleServers 都被 Apple 规则覆盖，因此仓库只保留 Apple 和 AppleCN。Cloudflare、Oracle、WeChat 不再单独维护。 `Game` 覆盖 Blizzard、EA、Epic、UBI 和 Xbox 分类，因此这些规则不单独生成；Steam 与 Nintendo 保留独立规则并应放在 `Game` 前。`AppleCN` 应放在 `Apple` 前面，让中国 Apple 域名先匹配。

兜底规则会接住未命中以上规则的流量；若希望这些流量走代理，可在 `[filter_local]` 最后设置 `FINAL,Proxy`。无需额外维护全球规则集。

## 配置示例

将选用的规则 URL 加入 `[filter_remote]`。下面示例使用 VoWiFi、AI、中国域名/IP 规则和 Apple 区域拆分；按需增删服务规则：

```ini
[filter_remote]
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, force-policy=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list, tag=AI-CN, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list, tag=AI, force-policy=AI, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AppleCN.list, tag=AppleCN, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Apple.list, tag=Apple, force-policy=Apple, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaDomain.list, tag=ChinaDomain, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaIP.list, tag=ChinaIP, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
```

在 `[filter_local]` 最后添加兜底规则：

```ini
[filter_local]
FINAL,Proxy
```

规则文件不写死策略名；请在每条远程资源 URL 上用 `force-policy` 指定策略，并确保策略名与你的 `[policy]` 配置一致。

## 免责声明

本仓库中的脚本及规则整理结果仅供个人学习、研究和配置参考，不保证准确、完整、持续可用或适用于特定用途。规则效果可能受上游数据、网络环境和客户端实现影响，使用者应自行判断并承担使用相关内容所产生的责任。

仓库聚合或转换的第三方数据仍归相应权利人所有。本项目不代表上游项目或相关服务，也不主张拥有第三方数据的权利。使用者应遵守所在地法律法规及相关服务条款，并尊重第三方的知识产权、隐私和其他合法权益；不得将本仓库用于违法活动或侵害他人权益。

如权利人认为仓库内容涉及其合法权益，请通过 GitHub Issue 提供具体文件或规则链接及权属证明。维护者核实后会尽快处理。

## 自动更新与本地构建

GitHub Actions 每日 UTC 22:30（北京时间次日 06:30）同步 MetaCubeX `meta` / `geo-lite` 数据并生成规则；推送、PR 和手动触发时也会构建和校验。定时或手动运行发现上游快照及规则有变化时，会自动提交更新。

每个上游规则集独立下载、解析和校验。若某个规则集抓取失败、返回空内容、格式无法识别，或规则数比上次快照骤降超过 30%，本次会跳过该规则集并保留上次有效的上游快照和 QX 文件；其他正常规则集仍会继续更新并提交。跳过的规则集及原因会列在 Actions 运行摘要中，工作流会以失败状态结束，便于 GitHub 发送异常通知。

本地完整同步、构建和校验：

```bash
python3 scripts/sync_upstream.py
python3 scripts/build.py
python3 scripts/validate.py
```

校验会检查无策略名的 QX 规则格式、重复项、IPv4 / IPv6 CIDR、VoWiFi 的 MCC 460 排除条件，并报告服务分类之间的域名重叠。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。

本仓库在规则分类清单与整理思路上，部分参考了 [Repcz/Tool](https://github.com/Repcz/Tool/tree/X)；具体规则由本仓库基于 MetaCubeX 上游数据生成和维护。
