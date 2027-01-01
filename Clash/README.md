# Clash / Mihomo

[返回项目总览](../README.md)

本目录提供 Clash/Mihomo classical text 规则集。每个文件只包含规则条件，不包含策略名。请将其作为 `behavior: classical`、`format: text` 的 rule-provider 引用，并在主配置的 `rules` 中指定策略。

## 配置示例

```yaml
rule-providers:
  VoWiFi:
    type: http
    behavior: classical
    format: text
    url: "https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/VoWiFi.list"
    path: ./ruleset/VoWiFi.list
    interval: 86400
  AI-CN:
    type: http
    behavior: classical
    format: text
    url: "https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/AI-CN.list"
    path: ./ruleset/AI-CN.list
    interval: 86400
  AI:
    type: http
    behavior: classical
    format: text
    url: "https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/AI.list"
    path: ./ruleset/AI.list
    interval: 86400
rules:
  - RULE-SET,VoWiFi,VoWiFi
  - RULE-SET,AI-CN,DIRECT
  - RULE-SET,AI,AI
  - MATCH,Proxy
```

请按自己的策略组名称修改末列。建议 VoWiFi、AI-CN、AI 依次靠前；AppleCN 放在 Apple 前，GitHub 放在 Microsoft 前（Microsoft 规则包含 GitHub 域名），YouTube 放在 Google 前。ChinaDomain、ChinaIP 可分别映射到 DIRECT。

## 规则列表

| 规则 | 订阅URL |
|:--|:--|
| `AI` | [AI](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/AI.list) |
| `AI-CN` | [AI-CN](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/AI-CN.list) |
| `Apple` | [Apple](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Apple.list) |
| `AppleCN` | [AppleCN](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/AppleCN.list) |
| `Bahamut` | [Bahamut](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Bahamut.list) |
| `BiliBili` | [BiliBili](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/BiliBili.list) |
| `CDN` | [CDN](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/CDN.list) |
| `ChinaDomain` | [ChinaDomain](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/ChinaDomain.list) |
| `ChinaIP` | [ChinaIP](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/ChinaIP.list) |
| `Disney` | [Disney](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Disney.list) |
| `Game` | [Game](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Game.list) |
| `GitHub` | [GitHub](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/GitHub.list) |
| `Google` | [Google](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Google.list) |
| `HBO` | [HBO](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/HBO.list) |
| `Meta` | [Meta](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Meta.list) |
| `Microsoft` | [Microsoft](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Microsoft.list) |
| `Netflix` | [Netflix](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Netflix.list) |
| `Nintendo` | [Nintendo](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Nintendo.list) |
| `PayPal` | [PayPal](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/PayPal.list) |
| `PikPak` | [PikPak](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/PikPak.list) |
| `Porn` | [Porn](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Porn.list) |
| `PrimeVideo` | [PrimeVideo](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/PrimeVideo.list) |
| `Reddit` | [Reddit](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Reddit.list) |
| `Spotify` | [Spotify](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Spotify.list) |
| `Steam` | [Steam](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Steam.list) |
| `Telegram` | [Telegram](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/Telegram.list) |
| `TikTok` | [TikTok](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/TikTok.list) |
| `VoWiFi` | [VoWiFi](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/VoWiFi.list) |
| `X` | [X](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/X.list) |
| `YouTube` | [YouTube](https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules/YouTube.list) |

上游分类说明请看[项目总览](../README.md#规则集)。
