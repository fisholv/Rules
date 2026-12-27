# Rules

个人分流规则仓库。目前只维护 **VoWiFi / ePDG** 规则，并生成 Quantumult X 可用列表。

## 文件结构

```text
source/VoWiFi.list
QuantumultX/Rules/VoWiFi.list
scripts/build.py
scripts/validate.py
scripts/common.py
.github/workflows/build.yml
```

`source/VoWiFi.list` 是不带策略名的规范源；构建脚本会规范化、去重并生成 QX 规则。其他 AI、Google、Streaming 规则已从仓库移除。

## VoWiFi 规则说明

- 覆盖公开清单中的运营商 Wi-Fi Calling / ePDG 域名。
- 排除中国大陆运营商 MCC 460，避免中国移动相关 ePDG 命中这条规则。
- 包含美国 T-Mobile 网络的 ePDG 规则（MCC 310 / MNC 260，Ultra Mobile 使用该网络）。
- 不使用 `pub.3gppnetwork.org` 这种宽泛后缀，以免误匹配 MCC 460。
- 未加入无法核实的宽 IP 网段。

## Quantumult X 配置

把下面资源放到 `[filter_remote]` 靠前位置：

```ini
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
```

在 `[policy]` 中配置对应策略组；代理节点需支持 UDP：

```ini
static=VoWiFi, direct, 你的UDP节点
```

选择直连或 UDP 代理由你在 QX 的 VoWiFi 策略组中控制。规则只匹配 VoWiFi/ePDG 域名，不按 UDP 500/4500 端口全局分流。

## 本地构建与校验

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

校验会检查 QX 语法、重复项、源文件与生成文件一致性，以及 VoWiFi 规则中不存在 MCC 460 或过宽的 3GPP 后缀。
