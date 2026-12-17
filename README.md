# OSINT Spokesperson & Key Person Profiler

An ethical, **passive-first ($0, no API keys required)** AI agent workspace for researching and profiling **spokespersons, executives, public figures, and key persons**, as well as passive **domain/IP infrastructure**.

Built for **Antigravity** (`.agents/skills/` and `.agents/plugins/`) and easily adaptable to **Claude Code** or **Cursor**.

> **Ethics & Privacy Notice:** This project is strictly **passive-first** and limited to publicly available information. It prohibits active port scanning, credential/paywall bypass, doxxing, and collection of non-public PII (personal mobile numbers, home addresses, national ID/NIK, or leaked/breached data). Generated `dossiers/` are excluded via `.gitignore` by default.

---

## What Is Included

### 1. Agent Skills (`.agents/skills/`)
- **`spokesperson-profiler`** *(Custom core skill)* — End-to-end OSINT workflow supporting:
  - **Person Mode (`person`):** Name-collision disambiguation (*Excluded Collisions*), digital identity & published PR/business contact mapping, education verification (including Indonesia **PDDikti**, `.ac.id` repositories, **SINTA / Garuda / Google Scholar**), chronological **Career Map**, corporate due diligence (**IDX**, **AHU**, **LPSE/Inaproc**, **PSE Kominfo**, **Mahkamah Agung & SIPP**), **Wayback Machine** historical checks, **Two-Source Rule** with `[A]`–`[D]` Confidence Grading, automatic domain/IP pivot, and automatic PDF export.
  - **Infrastructure Mode (`infra`):** Passive RDAP/WHOIS, DNS, IP/ASN/hosting lookup, `crt.sh` Certificate Transparency, and historical Wayback checks.
  - **Helper Scripts:**
    - `scripts/export_dossier_pdf.py` — Converts Markdown dossiers into styled executive PDFs using ReportLab (colored `[A]`–`[D]` badges, tables, clickable links).
    - `scripts/parse_nip_asn.py` — Deterministic 18-digit Indonesian ASN/PNS NIP parser for publicly published official IDs.
- **`antislop-copywriting`** — Editorial polish to remove AI-writing clichés while enforcing zero fabrication.
- **`account-research`** & **`call-prep`** — Enterprise account research and executive meeting/interview briefing standards.
- **`meeting-insights-analyzer`** — Transcript-based communication style analysis (`.txt`, `.md`, `.vtt`, `.srt`) with timestamped quotes.

### 2. MCP Plugins (`.agents/plugins/`)
- **`openosint`** — Passive OSINT engine (`OPENOSINT_ALLOW_ACTIVE=0`): `dorks`, `rdap`, `whois`, `dns`, `ip`, `github`, `gdelt`, and entity correlation graph.
- **`wayback-machine`** — Internet Archive CDX search, historical snapshot retrieval, and page change comparison (`npx -y mcp-wayback-machine`, no API key required).
- **`linkedin-mcp`** *(Optional)* — Structured LinkedIn person & company profile retrieval via a local authenticated browser session (`uvx --python 3.12 mcp-server-linkedin@latest`).

---

## Quick Start (Windows / PowerShell)

### 1. Clone and Install Dependencies
```powershell
git clone <your-repo-url>
cd osint-profile
python -m venv .venv
.\.venv\Scripts\pip.exe install -r requirements.txt
```
*(Requires Python 3.11+ and Node.js 18+ for `npx`.)*

### 2. Configure Local MCP Plugins
Copy the example MCP config templates and replace `<ABSOLUTE_PATH_TO_REPO>` with your local folder path:

```powershell
Copy-Item .agents\plugins\openosint\mcp_config.example.json .agents\plugins\openosint\mcp_config.json
Copy-Item .agents\plugins\linkedin-mcp\mcp_config.example.json .agents\plugins\linkedin-mcp\mcp_config.json
```
*(The `wayback-machine` plugin config uses `npx.cmd` and works out of the box.)*

### 3. Optional: One-Time LinkedIn Login
If you want to enable `linkedin-mcp` for structured LinkedIn education & career history:
```powershell
.\.venv\Scripts\uvx.exe --python 3.12 mcp-server-linkedin@latest --chrome-path "C:\Program Files\Google\Chrome\Application\chrome.exe" --login
```
*(Or use `--import-from-browser chrome` to import an existing Chrome LinkedIn session. Session data is stored locally in `~/.linkedin-mcp/profile` and never committed.)*

---

## Usage

Open this folder as a workspace in **Antigravity** (or copy `.agents/skills/*` to `~/.claude/skills/` for Claude Code) and run:

```markdown
Gunakan skill `spokesperson-profiler`, buatkan dossier lengkap untuk:
- Nama: <Full Name>
- Konteks/Afiliasi: <Company / Role / Industry>

Manfaatkan OpenOSINT, Wayback Machine MCP, dan LinkedIn MCP (jika aktif), terapkan `antislop-copywriting`, lakukan auto-pivot domain/IP organisasinya, lalu otomatis export ke PDF.
```

Generated reports are saved automatically to:
- `dossiers/<slug>-<YYYY-MM-DD>.md`
- `dossiers/<slug>-<YYYY-MM-DD>.pdf`

---

## Upstream Credits & Licenses

This repository builds on and adapts methodologies from the following open-source projects:

| Project | Repository | License | Role in This Project |
| :--- | :--- | :--- | :--- |
| **OpenOSINT** | https://github.com/OpenOSINT/OpenOSINT | MIT | Installed MCP server & passive CLI engine |
| **LinkedIn MCP Server** | https://github.com/stickerdaniel/linkedin-mcp-server | MIT | Optional LinkedIn MCP plugin |
| **MCP Wayback Machine** | https://github.com/Mearman/mcp-wayback-machine | MIT | Wayback Machine MCP plugin |
| **Anti-Slop** | https://github.com/miqdadbadjuber/anti-slop | MIT | Installed `antislop-copywriting` editorial skill |
| **Anthropic Knowledge Work Plugins** | https://github.com/anthropics/knowledge-work-plugins | Apache-2.0 | Installed `account-research` & `call-prep` skills |
| **Composio Awesome Claude Skills** | https://github.com/ComposioHQ/awesome-claude-skills | MIT | Installed `meeting-insights-analyzer` skill |
| **UseOSINT/Skills** | https://github.com/UseOSINT/Skills | MIT | Adapted methodology (`find-anyone`, `x-ray-a-company`, `hunt-a-handle`, passive recon) |
| **smixs/osint-skill** | https://github.com/smixs/osint-skill | MIT | Adapted methodology (phased dossier, Career Map, `[A]`–`[D]` grading) |
| **Claude-OSINT** | https://github.com/elementalsouls/Claude-OSINT | MIT | Adapted passive Google Dorking patterns |
| **aditzeb/osint-toolkit** | https://github.com/aditzeb/osint-toolkit | MIT | Adapted Indonesian public registry dorks & 18-digit NIP ASN parser (`parse_nip_asn.py`) |

---

## Disclaimer

For legitimate research, media briefing, due diligence, and educational purposes only. Users are responsible for complying with applicable data protection laws (including Indonesia's UU PDP) and platform terms of service.
