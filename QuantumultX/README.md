# Quantumult X

[返回项目总览](../README.md)

本目录提供 Quantumult X 格式的规则文件。规则文件不包含代理策略名，请在 Quantumult X 配置中使用 `force-policy` 指定策略。

## 订阅方式

可将下方单条规则链接加入配置的 `[filter_remote]`。策略名由 `force-policy` 设置，例如：

```ini
[filter_remote]
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, force-policy=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list, tag=AI-CN, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list, tag=AI, force-policy=AI, update-interval=86400, opt-parser=false, enabled=true
```

请按自己的策略组名称修改 `force-policy`。建议先加载 VoWiFi，再加载 AI-CN、AI；AppleCN 放在 Apple 前。中国规则可按需设为 direct。

## 规则列表

| 规则 | 订阅URL |
|:--|:--|
| `AI` | [AI](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list) |
| `AI-CN` | [AI-CN](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list) |
| `Apple` | [Apple](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Apple.list) |
| `AppleCN` | [AppleCN](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AppleCN.list) |
| `Bahamut` | [Bahamut](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Bahamut.list) |
| `Bilibili` | [Bilibili](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Bilibili.list) |
| `CDN` | [CDN](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/CDN.list) |
| `ChinaDomain` | [ChinaDomain](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaDomain.list) |
| `ChinaIP` | [ChinaIP](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaIP.list) |
| `Disney` | [Disney](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Disney.list) |
| `Game` | [Game](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Game.list) |
| `GitHub` | [GitHub](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GitHub.list) |
| `Google` | [Google](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Google.list) |
| `HBO` | [HBO](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/HBO.list) |
| `Meta` | [Meta](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Meta.list) |
| `Microsoft` | [Microsoft](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Microsoft.list) |
| `Netflix` | [Netflix](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Netflix.list) |
| `Nintendo` | [Nintendo](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Nintendo.list) |
| `PayPal` | [PayPal](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/PayPal.list) |
| `Porn` | [Porn](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Porn.list) |
| `PrimeVideo` | [PrimeVideo](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/PrimeVideo.list) |
| `Reddit` | [Reddit](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Reddit.list) |
| `Spotify` | [Spotify](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Spotify.list) |
| `Steam` | [Steam](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Steam.list) |
| `Telegram` | [Telegram](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Telegram.list) |
| `TikTok` | [TikTok](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/TikTok.list) |
| `VoWiFi` | [VoWiFi](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list) |
| `X` | [X](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/X.list) |
| `YouTube` | [YouTube](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/YouTube.list) |

规则集由共享源生成。具体规则内容及上游分类说明请看[项目总览](../README.md#规则集)。
