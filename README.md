# Rules

Personal routing rules for Quantumult X. This repository keeps a manually maintained VoWiFi list and converts selected MetaCubeX GeoSite lists into QX rules.

## Rule sets

| QX list | MetaCubeX GeoSite source | Notes |
| --- | --- | --- |
| VoWiFi | Maintained locally | Includes Ultra Mobile's T-Mobile ePDG domain; excludes MCC 460. |
| Google | `google` | Also covers Gemini and Google services. |
| GPT | `openai` | OpenAI / ChatGPT. |
| Claude | `anthropic` | Claude and Anthropic services. |
| Bilibili | `bilibili` | |
| Apple | `apple` | |
| Microsoft | `microsoft` | |
| Steam | `steam` | |
| PayPal | `paypal` | |
| X | `x` | Includes Grok domains from upstream. |
| YouTube | `youtube` | |
| Spotify | `spotify` | |
| GitHub | `github` | |
| Disney | `disney` | |
| TikTok | `tiktok` | |
| Telegram | `telegram` | |
| Meta | `meta` | Includes Muse domains such as `meta.ai` and `muse.ai`. |

Upstream source snapshots are stored in `source/upstream/`. The generated QX lists are under `QuantumultX/Rules/`.

## QX rule priority

Some upstream categories share infrastructure domains. For example, Microsoft includes Azure-hosted endpoints used by other services, Google overlaps with YouTube, and X includes Grok. Quantumult X uses the first matching rule, so place the VoWiFi list first, then specific service lists, then broad platform lists. A practical order is:

1. VoWiFi
2. GPT, Claude, Bilibili, Steam, PayPal, X, YouTube, Spotify, GitHub, Disney, TikTok, Telegram
3. Apple, Microsoft, Meta, Google

Gemini follows Google, Muse follows Meta, and Grok follows X by design. These are not separate rule sets.

## Quantumult X setup

Add each desired file under `[filter_remote]`, in the priority order above. Example:

```ini
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/VoWiFi.list, tag=VoWiFi, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/GPT.list, tag=GPT, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/fisholv/Rules/main/QuantumultX/Rules/Claude.list, tag=Claude, update-interval=86400, opt-parser=false, enabled=true
```

Each rule file contains its category's policy name. Add matching policies to `[policy]`, or edit the category `policy` value in `scripts/common.py` and rebuild.

## Update process

GitHub Actions downloads the selected `.list` files from MetaCubeX's `meta` branch, normalizes them into the repository's canonical source format, builds QX lists, and validates the result. The workflow runs on pushes, pull requests, manual dispatch, and daily at 22:30 UTC. Scheduled and manual runs commit changed upstream snapshots and generated files; pull request runs only build and validate.

If any upstream fetch or parsing step fails, the sync script leaves all existing snapshots untouched. New upstream entry formats fail validation rather than being silently dropped.

## Local build and acceptance checks

```bash
python3 scripts/sync_upstream.py
python3 scripts/build.py
python3 scripts/validate.py
```

Acceptance checks cover:

- all configured upstream categories have non-empty source snapshots;
- every generated QX line uses a supported type and the configured policy;
- generated files exactly match normalized source data and contain no duplicate rules;
- VoWiFi still excludes MCC 460 and broad 3GPP suffixes;
- cross-category overlaps are reported for review, not silently treated as missing data.

Upstream project: [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat).
