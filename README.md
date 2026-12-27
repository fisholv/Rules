# Rules

这是一个用于 Quantumult X 的分流规则仓库。仓库手动维护 VoWiFi 规则，并将 MetaCubeX `meta-rules-dat` 的部分 GeoSite / GeoIP 数据转换为 QX 格式。

## 规则集

| QX 规则文件 | 上游来源 | 说明 |
| --- | --- | --- |
| VoWiFi | 手动维护 | 包含 Ultra Mobile 所用 T-Mobile 网络的 ePDG 域名；排除 MCC 460。 |
| Google | `google` | Gemini 和其他 Google 服务归入此规则。 |
| GPT | `openai` | OpenAI / ChatGPT。 |
| Claude | `anthropic` | Claude 和 Anthropic 服务。 |
| Bilibili | `bilibili` | 哔哩哔哩。 |
| Apple | `apple` | Apple 服务。 |
| Microsoft | `microsoft` | Microsoft 服务。 |
| Steam | `steam` | Steam。 |
| PayPal | `paypal` | PayPal。 |
| X | `x` | 上游分类包含 Grok 相关域名。 |
| YouTube | `youtube` | YouTube。 |
| Spotify | `spotify` | Spotify。 |
| GitHub | `github` | GitHub。 |
| Disney | `disney` | Disney。 |
| TikTok | `tiktok` | TikTok。 |
| Telegram | `telegram` | Telegram。 |
| Meta | `meta` | 包含 `meta.ai`、`muse.ai` 等 Muse 相关域名。 |
| ChinaFull | `geo/geosite/cn.list` | 中国完整版域名规则，策略为 `direct`。 |
| ChinaLite | `geo-lite/geosite/cn.list` | 中国精简版域名规则，策略为 `direct`。 |
| ChinaIPFull | `geo/geoip/cn.list` | 中国完整版 IPv4 / IPv6 网段，策略为 `direct`。 |
| ChinaIPLite | `geo-lite/geoip/cn.list` | 中国精简版 IPv4 / IPv6 网段，策略为 `direct`。 |
| ChinaCombinedFull | 中国完整版域名 + IP | 合并版，策略为 `direct`。 |
| ChinaCombinedLite | 中国精简版域名 + IP | 合并版，策略为 `direct`。 |
| GlobalDomainFull | `geo/geosite/geolocation-!cn.list` | 全球完整版域名规则，策略为 `Proxy`。 |
| GlobalDomainLite | `geo-lite/geosite/proxy.list` | 全球精简代理域名集合；范围小于 GlobalDomainFull，策略为 `Proxy`。 |
| GlobalIPFull | `geo/geoip/<country-code>.list`（排除 `cn.list`） | 汇总上游国家代码 GeoIP 网段，并无损合并相邻/包含网段，策略为 `Proxy`。 |
| GlobalFull | GlobalDomainFull + GlobalIPFull | 全球域名与 IP 合并完整版，策略为 `Proxy`。 |

上游规则快照保存在 `source/upstream/`，生成的 QX 规则文件保存在 `QuantumultX/Rules/`。上游没有全球精简版 GeoIP 汇总，因此不生成 `GlobalIPLite` 或全球合并精简版；需要精简全球域名规则时可单独使用 `GlobalDomainLite`。

## QX 规则优先级

部分分类会共用基础设施域名。例如 Microsoft 可能包含 Azure 托管域名，Google 与 YouTube 有重叠，X 分类也包含 Grok。QX 按顺序匹配规则，建议先放 VoWiFi 和具体服务，再放平台分类，最后放中国直连规则与全球规则。

建议顺序：

1. VoWiFi
2. GPT、Claude、Bilibili、Steam、PayPal、X、YouTube、Spotify、GitHub、Disney、TikTok、Telegram
3. Apple、Microsoft、Meta、Google
4. 中国规则：从 `ChinaFull` / `ChinaLite` 与 `ChinaIPFull` / `ChinaIPLite` 中各选一份，或改用一个 `ChinaCombinedFull` / `ChinaCombinedLite`
5. 全球规则：可选 `GlobalDomainFull` / `GlobalDomainLite`；如需全球 IP 规则，加载 `GlobalIPFull`，也可用 `GlobalFull` 一份同时覆盖全球域名和 IP

Gemini 归入 Google，Muse 归入 Meta，Grok 归入 X，不单独生成规则集。每组完整版与精简版是独立选项，不要同时加载同一组的完整版和精简版。全球 IP 规则按国家代码汇总上游完整 GeoIP 列表并排除中国；生成时会对相邻和包含的 CIDR 做无损合并，保持地址并集不变。未被上游分类的地址仍由最终规则处理。通常可在 `[filter_local]` 最后使用 `FINAL,Proxy`。

上游“lite”是数据分支名称，不保证每个分类的条数一定少于完整源。例如 ChinaIPLite 当前可能比 ChinaIPFull 包含更多 CIDR；生成脚本会按上游实际数据维护，不会自行删减网段。

## Quantumult X 配置

将需要使用的文件添加到 `[filter_remote]`，并按上面的优先顺序排列。例如：

```ini
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GPT.list, tag=GPT, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Claude.list, tag=Claude, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaCombinedLite.list, tag=ChinaCombinedLite, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GlobalFull.list, tag=GlobalFull, update-interval=86400, opt-parser=false, enabled=true
```

每个规则文件中的规则都使用对应分类的策略名。请在 `[policy]` 中添加同名策略；如果要改策略名，请修改 `scripts/common.py` 中对应分类的 `policy` 值后重新构建。

## 免责声明

本仓库提供的脚本和规则整理结果仅供个人学习、研究及配置参考，不承诺规则的准确性、完整性、持续可用性或适用于特定用途。规则会因上游数据变化、网络环境和客户端实现而产生不同结果，使用者应自行检查并承担使用相关内容所产生的责任。

本仓库聚合或转换的第三方数据仍归相应权利人所有。本项目不代表上游项目或相关服务，也不主张对第三方数据享有权利。使用者应遵守所在地法律法规、相关服务条款，并尊重第三方的知识产权、隐私及其他合法权益；不得将本仓库用于违法活动或侵害他人权益。

如权利人认为本仓库中的内容涉及其合法权益，请提供具体文件或规则链接及权属证明，通过 GitHub Issue 联系维护者。维护者核实后会尽快处理相关内容。

本声明参考了 [Repcz/Tool](https://github.com/Repcz/Tool/tree/X) 的公开声明原则，并根据本仓库内容重新编写。

## 自动更新

GitHub Actions 会从 MetaCubeX `meta` 和 `geo-lite` 分支同步服务分类、中国域名与 IP、全球域名分类，并汇总 `geo/geoip/` 中除中国外的国家代码列表生成 GlobalIPFull。同步后生成 QX 规则并执行校验。工作流在推送、拉取请求和手动触发时运行，并于每日 UTC 22:30（北京时间次日 06:30）定时运行。定时与手动运行会在上游快照或生成文件变化时自动提交；拉取请求运行只构建和校验，不推送提交。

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
- IPv4 / IPv6 CIDR 正确转换，并带 `no-resolve`；
- 中国合并规则与全球合并完整版同时包含域名和 IP；
- 生成文件与规范化后的源规则一致，且没有重复规则；
- VoWiFi 规则不包含 MCC 460，也不包含过宽的 3GPP 后缀；
- 报告分类之间的域名重叠，供检查规则加载顺序。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。
