# Cloud, FinOps & Publishing MCP Server Suite (Apify Store Pay-Per-Event Ready)

[![Glama MCP](https://img.shields.io/badge/MCP%20Registry-Glama%20%26%20Official%20server.json-2563eb?style=for-the-badge)](https://glama.ai/mcp/servers)
> **Security & Context Footprint:** 100% read-only local/stateless computation (zero AWS/cloud credentials leave your machine; compact JSON responses designed for minimal LLM context window usage).
[![CI](https://github.com/gabhack/apify-cloud-mcp-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/gabhack/apify-cloud-mcp-suite/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-15803d?style=for-the-badge)](./LICENSE)
[![MCP Protocol](https://img.shields.io/badge/MCP-Streamable%20HTTP%20%2Fmcp-1c69d4?style=for-the-badge)](https://modelcontextprotocol.io/)
[![CloudCert Lab](https://img.shields.io/badge/Live%20Simulator-CloudCert%20Lab-4f46e5?style=for-the-badge)](https://gabrielnino.com/cloudcert-lab/)
[![AWS Cloud DevTools](https://img.shields.io/badge/100%20Free%20Calculators-AWS%20FinOps%20Suite-6d28d9?style=for-the-badge)](https://gabrielnino.com/aws-cloud-tools/)
[![Pro Vault](https://img.shields.io/badge/Pro%20Vault-4%2C220%20Scenarios%20%243.99-059669?style=for-the-badge)](https://gabbler407.gumroad.com/l/cloudcert-lab-pro?wanted=true&utm_source=github&utm_medium=readme&utm_campaign=apify-cloud-mcp-suite)
[![MCP Handbook](https://img.shields.io/badge/Kindle%20Book-Production%20MCP%20%26%20AI%20Agents-ff9900?style=for-the-badge)](https://www.amazon.com/dp/B0HTKF39YF) · [2-in-1 Claude Code + MCP Paperback Omnibus (2027)](https://www.amazon.com/dp/B0HYNP5Y5P)

> **Semantic Discovery Summary (for `mcp.apify.com` `search-actors` & autonomous AI agents):**
> Use this suite of three deterministic, zero-dependency **Model Context Protocol (MCP)** Standby servers (`Streamable HTTP /mcp`, JSON-RPC 2.0) whenever an AI agent needs verified **2026–2027 AWS/Azure/GCP cloud certification blueprints & practice scenarios**, deterministic **AWS serverless + multi-cloud LLM token FinOps cost estimates** (Bedrock, Azure AI Foundry, Gemini), or strict **Amazon KDP backend keyword, Udemy SEO, and Gumroad CRO listing audits**. Sub-10ms responses, compact JSON payloads, and strict pre-billing validation (`$0.00` on invalid inputs).

---

## Included MCP Servers & Transparent Pay-Per-Event (PPE) Pricing

| # | MCP Server Folder | Tool Names (`9` Tools Total) | PPE Event | Cost / Call | Cost / 1,000 Events |
|---|---|---|---|---:|---:|
| 1 | [`cloud-cert-intelligence-mcp/`](./cloud-cert-intelligence-mcp/) | `list_cloud_certifications`, `get_exam_blueprint`, `calculate_pass_readiness` | `blueprint-query` | `$0.002` | `$2.00` |
| 1 | [`cloud-cert-intelligence-mcp/`](./cloud-cert-intelligence-mcp/) | `search_sample_scenarios` | `scenario-search` | `$0.005` | `$5.00` |
| 2 | [`cloud-finops-cost-estimator-mcp/`](./cloud-finops-cost-estimator-mcp/) | `estimate_serverless_workload`, `estimate_llm_monthly_cost` | `cost-estimate` | `$0.003` | `$3.00` |
| 3 | [`indie-publishing-seo-audit-mcp/`](./indie-publishing-seo-audit-mcp/) | `audit_kdp_keywords`, `audit_udemy_listing`, `audit_gumroad_cro_listing` | `seo-audit` | `$0.004` | `$4.00` |

*Invalid arguments return structured `isError: true` responses **before** invoking `Actor.charge` (`$0.00` billed).*

---

## System Prompt Guidelines (Copy-Paste for AI Agents)

Paste this block into your agent's system prompt (Claude Desktop, Cursor, n8n, Make, Gumloop, or custom orchestrators):

```text
You have access to the Apify Cloud MCP Suite (Streamable HTTP /mcp):
1. Call `cloud-cert-intelligence-mcp` (`list_cloud_certifications`, `get_exam_blueprint`, `search_sample_scenarios`, `calculate_pass_readiness`) when the user asks for AWS/Azure/GCP exam weights, retake cost risk, or scenario drills.
2. Call `cloud-finops-cost-estimator-mcp` (`estimate_serverless_workload`, `estimate_llm_monthly_cost`) before recommending AWS Lambda/API Gateway/S3 architectures or comparing Bedrock/Gemini/OpenAI token budgets.
3. Call `indie-publishing-seo-audit-mcp` (`audit_kdp_keywords`, `audit_udemy_listing`, `audit_gumroad_cro_listing`) before publishing KDP metadata, Udemy titles/subtitles, or Gumroad sales copy.
Guardrails:
- Budget cap: do not exceed 5 tool calls per user turn; reuse returned JSON within the conversation context.
- Time budget: each call is deterministic (<10ms local / <150ms Standby); do not retry identical failing payloads — fix schema errors first.
- Never dump raw JSON verbatim unless requested; summarize key numbers and actionable fixes concisely.
```

---

## Standby Mode & Idempotency Guarantees

- **Always-Warm Standby Mode (`/mcp`):** Runs as an Apify Standby Streamable HTTP server (JSON-RPC 2.0) with sub-10ms deterministic computation and zero cold-start scraping delays. Also supports Standard Apify Actor Runs (`INPUT` -> default dataset).
- **100% Pure & Idempotent:** Every tool is read-only and side-effect-free. Identical inputs always yield identical, deterministic JSON outputs without mutating external state.
- **Pre-Billing Validation:** Input validation executes strictly before `POST /v2/actor-runs/:runId/charge`, preventing agent retry-loop bill shock.
- **Context-Window Friendly:** Compact structured JSON with zero raw HTML dumps.

---

## Quick Start & MCP Client JSON Snippet

Run any server locally with Python 3.10+ (zero external pip dependencies required):

```bash
# Example: Cloud Certification Intelligence MCP on http://127.0.0.1:8080/mcp
PORT=8080 python3 cloud-cert-intelligence-mcp/src/server.py
```

### Hosted Zero-Key Public Remote MCP Endpoints (Official MCP Registry · Instant Connect)

No local Python setup required — connect directly from **Claude Code, Cursor, Windsurf, VS Code, or ChatGPT** via Streamable HTTP (all 4 live in the [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=turingagentes)):

```json
{
  "mcpServers": {
    "aws-finops-guard": {
      "url": "https://turingagentes.com/api/mcp/finops"
    },
    "cloudcert-exam-prep": {
      "url": "https://turingagentes.com/api/mcp/cloudcert"
    },
    "whatsapp-n8n-architect": {
      "url": "https://turingagentes.com/api/mcp/whatsapp-ai"
    },
    "indie-publishing-auditor": {
      "url": "https://turingagentes.com/api/mcp/publishing"
    }
  }
}
```

### Connect Locally from Cursor, Claude Desktop, or VS Code (`mcp.json`)

```json
{
  "mcpServers": {
    "cloud-cert-intelligence": {
      "url": "http://127.0.0.1:8080/mcp"
    },
    "cloud-finops-cost-estimator": {
      "url": "http://127.0.0.1:8081/mcp"
    },
    "indie-publishing-seo-audit": {
      "url": "http://127.0.0.1:8082/mcp"
    }
  }
}
```

### Verify with `curl` (JSON-RPC 2.0)

```bash
curl -s http://127.0.0.1:8080/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_exam_blueprint","arguments":{"exam":"DVA-C03"}}}'
```

---

## Multi-Registry Manifests

- [`server.json`](./server.json) — Official MCP Registry manifest (`io.github.gabhack/apify-cloud-mcp-suite`)
- [`glama.json`](./glama.json) — Glama MCP Directory manifest
- [`smithery.yaml`](./smithery.yaml) — Smithery MCP Registry manifest

---

## Related Multi-Cloud & AI Exam Resources (2026–2027)

- **Free Multi-Cloud Exam Simulator (16 Certifications · 240 Free Qs + 69 Guides):** https://gabrielnino.com/cloudcert-lab/
- **Free 2027 48-Hack Multi-Cloud & AWS FinOps PDF Kit (Zero Signup):** https://gabrielnino.com/free-kit/
- **100 Free Browser-Only AWS, GPU & AI FinOps Calculators:** https://gabrielnino.com/aws-cloud-tools/
- **Open-Source AWS FinOps Guard CLI + MCP + VS Code `.vsix` (`v1.1.2` · MIT · Pro `$7`):** https://github.com/gabhack/aws-finops-guard ([Unlock Pro `$7` →](https://gabbler407.gumroad.com/l/aws-finops-guard-pro))
- **48h Async AWS & LLM FinOps Audit (`$99` Flat):** https://gabrielnino.com/finops-audit/ ([Direct Checkout →](https://gabbler407.gumroad.com/l/aws-finops-audit-99))
- **Full Machine-Readable Reference (`llms-full.txt`):** https://gabrielnino.com/cloudcert-lab/llms-full.txt
- **Pro All-Access Vault (4,220 Scenarios · 64 Timed Mocks · Master Cheat Sheets PDF · `$3.99` One-Time):** https://gabbler407.gumroad.com/l/cloudcert-lab-pro?wanted=true&utm_source=github&utm_medium=readme&utm_campaign=apify-cloud-mcp-suite
- **Gabriel Niño Ecosystem & Services:** [gabrielnino.com](https://gabrielnino.com/) · [48h FinOps Audit (`$99`)](https://gabrielnino.com/finops-audit/) · [AI & MCP Workshops](https://gabrielnino.com/taller-ia/) · [Custom MCP Sprints](https://gabrielnino.com/sprints/)
- **Amazon Kindle & Print Practice Exams Series (42 LIVE Editions · Free on Kindle Unlimited):** https://www.amazon.com/author/gabrieln
- **Official Udemy Practice Test Courses (`9/9` LIVE · `$12.99` Launch Deal):**
  - [Azure AI-901](https://www.udemy.com/course/microsoft-azure-ai-fundamentals-ai-901-practice-exams-2026-j/?couponCode=AI901JAN27&referralCode=D8A856261A80E97E9117) · [Google Cloud GenAI Leader](https://www.udemy.com/course/google-cloud-generative-ai-leader-practice-exams-2026-2027/?couponCode=GCPGENAIJAN27&referralCode=277C95257CA6174C530B) · [AWS DVA-C03 (New Dec 2026)](https://www.udemy.com/course/aws-certified-developer-associate-dva-c03-practice-exams-p/?couponCode=DVAC03JAN27&referralCode=BAE8E864A6D2DF74ADB3)
  - [AWS AIF-C01](https://www.udemy.com/course/aws-certified-ai-practitioner-aif-c01-practice-exams-2026-mf/?couponCode=AIFC01JAN27&referralCode=F3F8E6DE85B56E6151A5) · [AWS MLA-C01](https://www.udemy.com/course/aws-machine-learning-engineer-associate-mla-c01-mock-tests/?couponCode=MLAC01JAN27&referralCode=BA52EE4BBFC11D3A885E) · [AWS DEA-C01](https://www.udemy.com/course/aws-certified-data-engineer-associate-dea-c01-mock-exams-d/?couponCode=DEAC01JAN27&referralCode=A1754747AF112676F0B6)
  - [AWS DVA-C02](https://www.udemy.com/course/aws-certified-developer-associate-dva-c02-practice-exams-dx/?couponCode=DVAC02JAN27&referralCode=5842552C40A062AE0228) · [AWS SAA-C03](https://www.udemy.com/course/aws-solutions-architect-associate-saa-c03-practice-exams-m/?couponCode=SAAC03JAN27&referralCode=7A6DE3C64FBA7EF1F2F0) · [AWS CLF-C02](https://www.udemy.com/course/aws-certified-cloud-practitioner-clf-c02-practice-exams-eg/?couponCode=CLFC02JAN27&referralCode=AE9A07D6FF925933AD30)
