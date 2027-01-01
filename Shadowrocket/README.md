# Shadowrocket（小火箭）

[返回项目总览](../README.md)

本目录提供 Shadowrocket 可用的规则条件列表。列表文件只包含匹配条件，不写代理策略。请在配置的 `[Rule]` 中通过 `RULE-SET` 为每个订阅指定策略。

## 使用示例

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/VoWiFi.list,VoWiFi
RULE-SET,https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AI-CN.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AI.list,AI
RULE-SET,https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AppleCN.list,AppleCN
RULE-SET,https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Apple.list,Apple
FINAL,Proxy
```

策略名按本机配置修改。建议 VoWiFi 在前，AI-CN 在 AI 前，AppleCN 在 Apple 前，GitHub 在 Microsoft 前（Microsoft 规则包含 GitHub 域名），YouTube 在 Google 前。ChinaDomain 和 ChinaIP 可分别设置为 DIRECT。

## 规则列表

| 规则 | 订阅URL |
|:--|:--|
| `AI` | [AI](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AI.list) |
| `AI-CN` | [AI-CN](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AI-CN.list) |
| `Apple` | [Apple](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Apple.list) |
| `AppleCN` | [AppleCN](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/AppleCN.list) |
| `Bahamut` | [Bahamut](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Bahamut.list) |
| `BiliBili` | [BiliBili](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/BiliBili.list) |
| `CDN` | [CDN](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/CDN.list) |
| `ChinaDomain` | [ChinaDomain](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/ChinaDomain.list) |
| `ChinaIP` | [ChinaIP](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/ChinaIP.list) |
| `Disney` | [Disney](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Disney.list) |
| `Game` | [Game](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Game.list) |
| `GitHub` | [GitHub](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/GitHub.list) |
| `Google` | [Google](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Google.list) |
| `HBO` | [HBO](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/HBO.list) |
| `Meta` | [Meta](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Meta.list) |
| `Microsoft` | [Microsoft](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Microsoft.list) |
| `Netflix` | [Netflix](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Netflix.list) |
| `Nintendo` | [Nintendo](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Nintendo.list) |
| `PayPal` | [PayPal](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/PayPal.list) |
| `PikPak` | [PikPak](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/PikPak.list) |
| `Porn` | [Porn](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Porn.list) |
| `PrimeVideo` | [PrimeVideo](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/PrimeVideo.list) |
| `Reddit` | [Reddit](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Reddit.list) |
| `Spotify` | [Spotify](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Spotify.list) |
| `Steam` | [Steam](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Steam.list) |
| `Telegram` | [Telegram](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/Telegram.list) |
| `TikTok` | [TikTok](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/TikTok.list) |
| `VoWiFi` | [VoWiFi](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/VoWiFi.list) |
| `X` | [X](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/X.list) |
| `YouTube` | [YouTube](https://raw.githubusercontent.com/fisholv/Rules/main/Shadowrocket/Rules/YouTube.list) |

规则集由共享源生成。上游分类说明请看[项目总览](../README.md#规则集)。
