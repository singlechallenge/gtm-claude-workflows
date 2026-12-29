# GTM Engineering & AI Outbound Engine (Clay + Claude + n8n)

An end-to-end **Go-To-Market (GTM) automation, enrichment, and outbound infrastructure** built with **Clay**, **Claude (Anthropic)**, **n8n**, **Python**, and **SQL**. 

Designed to automate lead normalization, strict ICP scoring, signal-based research, peer-to-peer copywriting, automated QA, real-time webhook triage, and cohort pipeline analytics at scale.

---

## System Architecture & Data Flow

Data flows across Clay enrichment waterfalls, chained Claude skills, and event-driven webhooks before syncing with your sending sequencer and CRM:

```mermaid
graph LR
    A[Raw Lead / PLG Signup<br/>Clay / Segment] --> B[01. Data Cleaner<br/>Normalize Name & Title]
    B --> C[02. ICP Qualifier<br/>Fit Gatekeeper]
    C -->|Disqualified| D[Stop Waterfall<br/>Save Credits]
    C -->|Qualified| E[03. ICP Researcher<br/>Extract Buying Trigger]
    E --> F[04. Cold Email Writer<br/>75-Word Peer Copy]
    F --> G[05. Follow-up Architect<br/>2-Step Sequence]
    G --> H[06. QA & Deliverability<br/>Anti-Slop & Fact Audit]
    H -->|PASS| I[Sequencer & CRM<br/>Smartlead / HubSpot]
    I -->|Webhook Reply| J[Python FastAPI + 07. Triage<br/>Slack & CRM Routing]
```

---

## Repository Structure

```text
gtm-claude-workflows/
├── CLAUDE.md                                 # Global agent guardrails, JSON rules & anti-slop standards
├── README.md                                 # Architecture overview & setup guide
├── skills/                                   # Modular Claude Skills executed sequentially in Clay/API
│   ├── 01-data-cleaner.md                    # Strips legal suffixes & simplifies bloated titles
│   ├── 02-icp-qualifier.md                   # Filters out non-ICP accounts early
│   ├── 03-icp-researcher.md                  # Extracts hiring, funding & tech-stack triggers
│   ├── 04-cold-email-writer.md               # Generates <75-word plain-text peer emails
│   ├── 05-followup-sequence.md               # Builds 2-step value & breakup follow-ups
│   ├── 06-qa-checker.md                      # Audits drafts for spam words, length & hallucinations
│   └── 07-reply-classifier.md                # Classifies incoming replies & routes next steps
├── scripts/
│   └── webhook_triage.py                     # FastAPI webhook handler connecting Smartlead -> Claude -> Slack
├── workflows/
│   └── n8n-plg-enrichment-router.json        # Exported n8n workflow (Segment -> Clay -> HubSpot SQL routing)
├── sql/
│   └── pipeline_cohort_health.sql            # Weekly cohort conversion & pipeline velocity SQL query
└── examples/
    └── sample-run.md                         # End-to-end worked example from raw Clay row to final email
```

---

## Core Components

### 1. Modular Claude Skills (`/skills`)
Each skill is structured with YAML metadata, strict JSON output schemas, and explicit `# Scope & Guardrails` to prevent hallucinations and wasted enrichment credits:
* **Pre-Enrichment Gatekeeping (`01`–`02`):** Normalizes raw LinkedIn strings (`"Acme Corp, Inc."` -> `"Acme"`) and halts the Clay waterfall immediately if an account falls outside ICP parameters.
* **Signal-Based Copy Engine (`03`–`05`):** Maps verified buying triggers (e.g., active hiring, tech stack shifts) to operational bottlenecks and drafts mobile-optimized, zero-fluff sequences.
* **Automated Deliverability QA (`06`):** Acts as a pre-flight linter before sequencer export, blocking spam triggers, robotic phrasing, or unsupported claims.

### 2. Event-Driven Automation (`/scripts` & `/workflows`)
* **Python Webhook Router (`scripts/webhook_triage.py`):** A lightweight FastAPI service that ingests reply webhooks from Smartlead/Instantly, runs `07-reply-classifier.md` via the Anthropic SDK, and alerts reps in Slack on `INTERESTED` or `REFERRAL` replies.
* **n8n PLG & Outbound Router (`workflows/n8n-plg-enrichment-router.json`):** Importable n8n workflow that captures product signups via Segment, triggers a Clay enrichment waterfall, and upserts high-fit leads (`icp_fit_score >= 7`) into HubSpot as SQLs.

### 3. Pipeline & Cohort Analytics (`/sql`)
* **Cohort Health Query (`sql/pipeline_cohort_health.sql`):** Tracks weekly lead-to-SQL conversion rates, average days-to-demo (pipeline velocity), and closed-won revenue across outbound and PLG acquisition channels.

---

## Quick Start

1. **Clay Setup:** Import target accounts into Clay, map enriched columns to the `{{variables}}` in `/skills/01`–`06`, and set conditional runs (`"qualified": true` and `"status": "PASS"`).
2. **n8n Workflow:** Open your n8n instance, click **Import from File**, and select `workflows/n8n-plg-enrichment-router.json`.
3. **Python Webhook Service:**
   ```bash
   pip install fastapi uvicorn anthropic httpx
   export ANTHROPIC_API_KEY="your_api_key"
   export SLACK_WEBHOOK_URL="your_slack_webhook"
   uvicorn scripts.webhook_triage:app --reload
   ```
4. **Worked Example:** Inspect [`examples/sample-run.md`](examples/sample-run.md) to see a full step-by-step payload trace.
