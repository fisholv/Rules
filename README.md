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
| ChinaFull | `geo/geosite/cn.list` | 完整版中国域名分类，策略为 `direct`。 |
| ChinaLite | `geo-lite/geosite/cn.list` | 精简版中国域名分类，策略为 `direct`。 |
| ChinaIPFull | `geo/geoip/cn.list` | 完整版中国 IPv4 / IPv6 网段，策略为 `direct`。 |
| ChinaIPLite | `geo-lite/geoip/cn.list` | 精简版中国 IPv4 / IPv6 网段，策略为 `direct`。 |
| OverseasFull | `geo/geosite/geolocation-!cn.list` | 完整版非中国域名分类，策略为 `Proxy`。 |
| OverseasLite | `geo-lite/geosite/proxy.list` | 精简代理域名集合，策略为 `Proxy`；覆盖范围小于 OverseasFull。 |

上游规则快照保存在 `source/upstream/`，生成的 QX 规则文件保存在 `QuantumultX/Rules/`。

## QX 规则优先级

部分上游分类会共用基础设施域名。例如，Microsoft 分类包含其他服务使用的 Azure 托管域名，Google 与 YouTube 有重叠，X 分类也包含 Grok。Quantumult X 按顺序匹配规则，因此建议先加载 VoWiFi 和具体服务规则，再加载平台分类，最后加载中国域名和 IP 直连兜底。

建议顺序：

1. VoWiFi
2. GPT、Claude、Bilibili、Steam、PayPal、X、YouTube、Spotify、GitHub、Disney、TikTok、Telegram
3. Apple、Microsoft、Meta、Google
4. ChinaFull 或 ChinaLite
5. ChinaIPFull 或 ChinaIPLite
6. OverseasFull 或 OverseasLite

Gemini 归入 Google，Muse 归入 Meta，Grok 归入 X，不单独生成规则集。

完整/精简规则都是独立可选项：通常选择一份中国域名、一份中国 IP 和一份海外域名规则即可，不要同时加载同一类的完整版与精简版。未命中已加载规则的流量最终由 QX 的 `FINAL,Proxy` 兜底。

当前构建后，ChinaFull 约 108,222 条域名规则，ChinaLite 约 6,458 条；OverseasFull 约 26,730 条，OverseasLite 约 5,030 条。上游没有与完整 `geolocation-!cn` 同范围的精简海外分类；`geo-lite/geosite/proxy` 是代理用途的域名集合，并不覆盖所有非中国域名。若想要更完整的海外域名匹配，选择 OverseasFull；若只需要代理用途的精简集合，选择 OverseasLite。另需留意，ChinaIPLite 当前约 7,513 条 CIDR，反而多于 ChinaIPFull 的约 5,404 条；“lite”表示上游精简数据分支，不保证每个分类都比完整源更少条目。海外 IP 兜底由 `FINAL,Proxy` 承担，不维护“所有非中国 IP”的反向网段列表。

## Quantumult X 配置

将需要使用的文件添加到 `[filter_remote]`，并按上面的优先顺序排列。例如：

```ini
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GPT.list, tag=GPT, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Claude.list, tag=Claude, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaLite.list, tag=ChinaLite, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/ChinaIPLite.list, tag=ChinaIPLite, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/OverseasFull.list, tag=OverseasFull, update-interval=86400, opt-parser=false, enabled=true
```

每个规则文件中的规则都使用对应分类的策略名。请在 `[policy]` 中添加同名策略；如果要改策略名，请修改 `scripts/common.py` 中对应分类的 `policy` 值后重新构建。

请在 `[filter_local]` 的最后添加海外兜底。这里的 `Proxy` 替换为你实际使用的代理策略名：

```ini
[filter_local]
FINAL,Proxy
```

## 自动更新

GitHub Actions 会从 MetaCubeX 的 `meta` 和 `geo-lite` 数据目录下载服务、China、ChinaIP 和 Overseas 分类，将它们规范化为仓库源规则格式，生成 QX 规则并执行校验。工作流会在推送、拉取请求、手动触发时运行，并于每日 UTC 22:30（北京时间次日 06:30）定时运行。定时和手动运行会在上游快照或生成文件发生变化时自动提交；拉取请求运行只构建和校验，不会推送提交。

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
- ChinaIP 同时正确转换 IPv4 / IPv6 CIDR，并带 `no-resolve`；
- 完整版与精简版中国和海外分类分别生成，且上游分类来源标注明确；
- 生成文件与规范化后的源规则一致，且没有重复规则；
- VoWiFi 规则不包含 MCC 460，也不包含过宽的 3GPP 后缀；
- 报告分类之间的域名重叠，供检查规则加载顺序。

上游项目：[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)。
