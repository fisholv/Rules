# Quantumult X

[返回项目总览](../README.md)

本目录提供 Quantumult X 格式的规则文件。每条规则带有该分类的默认策略，导入时可在「策略偏好」中覆盖；规则行格式符合 QX 远程分流资源要求。

## 订阅方式

可在 QX「设置 → 分流 → 资源」中添加规则链接。配置文件写法如下；`tag` 可省略，`force-policy` 可按需要覆盖文件内默认策略：

```ini
[filter_remote]
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, force-policy=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list, tag=AI-CN, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list, tag=AI, force-policy=AI, update-interval=86400, opt-parser=false, enabled=true
```

请按自己的策略组名称修改 `force-policy`。在界面导入时，开启「策略偏好」会覆盖规则行中的默认策略。建议先加载 VoWiFi，再加载 AI-CN、AI；AppleCN 放在 Apple 前，GitHub 放在 Microsoft 前（Microsoft 规则包含 GitHub 域名），YouTube 放在 Google 前。中国规则默认使用 direct。

## 规则列表

| 规则 | 订阅URL |
|:--|:--|
| `AI` | [AI](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI.list) |
| `AI-CN` | [AI-CN](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AI-CN.list) |
| `Apple` | [Apple](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Apple.list) |
| `AppleCN` | [AppleCN](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/AppleCN.list) |
| `Bahamut` | [Bahamut](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Bahamut.list) |
| `BiliBili` | [BiliBili](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/BiliBili.list) |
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
| `PikPak` | [PikPak](https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/PikPak.list) |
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
