# Rules

这是一个用于 Quantumult X 的个人分流规则仓库。仓库手动维护 VoWiFi 规则，并将 MetaCubeX 的部分 GeoSite 规则转换为 QX 格式。

## 规则集

| QX 规则文件 | MetaCubeX GeoSite 来源 | 说明 |
| --- | --- | --- |
| VoWiFi | 手动维护 | 包含 Ultra Mobile 所用 T-Mobile 网络的 ePDG 域名；排除 MCC 460。 |
| Google | `google` | Gemini 和其他 Google 服务也归入此规则。 |
| GPT | `openai` | OpenAI / ChatGPT。 |
| Claude | `anthropic` | Claude 和 Anthropic 服务。 |
| Bilibili | `bilibili` | 哔哩哔哩。 |
| Apple | `apple` | |
| Microsoft | `microsoft` | |
| Steam | `steam` | |
| PayPal | `paypal` | |
| X | `x` | 上游分类包含 Grok 相关域名。 |
| YouTube | `youtube` | |
| Spotify | `spotify` | |
| GitHub | `github` | |
| Disney | `disney` | |
| TikTok | `tiktok` | |
| Telegram | `telegram` | |
| Meta | `meta` | 包含 `meta.ai`、`muse.ai` 等 Muse 相关域名。 |

上游规则快照保存在 `source/upstream/`，生成的 QX 规则文件保存在 `QuantumultX/Rules/`。

## QX 规则优先级

部分上游分类会共用基础设施域名。例如，Microsoft 分类包含其他服务使用的 Azure 托管域名，Google 与 YouTube 有重叠，X 分类也包含 Grok。Quantumult X 按顺序匹配规则，因此建议先加载 VoWiFi，再加载具体服务规则，最后加载范围较广的平台规则。

建议顺序：

1. VoWiFi
2. GPT、Claude、Bilibili、Steam、PayPal、X、YouTube、Spotify、GitHub、Disney、TikTok、Telegram
3. Apple、Microsoft、Meta、Google

Gemini 归入 Google，Muse 归入 Meta，Grok 归入 X，不单独生成规则集。

## Quantumult X 配置

将需要使用的文件添加到 `[filter_remote]`，并按上面的优先顺序排列。例如：

```ini
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GPT.list, tag=GPT, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Claude.list, tag=Claude, update-interval=86400, opt-parser=false, enabled=true
```

每个规则文件中的规则都使用对应分类的策略名。请在 `[policy]` 中添加同名策略；如果要改策略名，请修改 `scripts/common.py` 中对应分类的 `policy` 值后重新构建。

## 自动更新

GitHub Actions 会从 MetaCubeX 的 `meta` 分支下载所选 `.list` 文件，将其规范化为仓库源规则格式，生成 QX 规则并执行校验。工作流会在推送、拉取请求、手动触发时运行，并于每日 UTC 22:30（北京时间次日 06:30）定时运行。定时和手动运行会在上游快照或生成文件发生变化时自动提交；拉取请求运行只构建和校验，不会推送提交。

如果任意上游文件下载或解析失败，同步脚本不会只更新一部分快照。遇到无法识别的新条目格式时，构建会报错，不会静默丢弃条目。

## 本地构建与验收

```bash
python3 scripts/sync_upstream.py
python3 scripts/build.py
python3 scripts/validate.py
```

验收检查包括：

- 所有已配置的上游分类都有非空源规则快照；
- 每条生成的 QX 规则使用受支持的类型和对应策略名；
- 生成文件与规范化后的源规则一致，且没有重复规则；
- VoWiFi 规则不包含 MCC 460，也不包含过宽的 3GPP 后缀；
- 报告分类之间的域名重叠，供检查规则加载顺序。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。
