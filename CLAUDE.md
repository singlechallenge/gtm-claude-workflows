# CLAUDE.md — Outbound GTM & Enrichment Rules

This repository contains modular Claude prompts, agent skills, and Clay enrichment workflows for end-to-end B2B outbound campaigns.

## Core Operating Principles
1. **Strict JSON Outputs:** All enrichment, qualification, and triage prompts must return valid, parsable JSON with zero markdown wrappers or conversational filler so Clay columns can ingest them cleanly.
2. **Zero Hallucination Policy:** Never infer, guess, or fabricate company metrics, funding rounds, or tech stack details not explicitly present in the enriched `{{input}}` variables.
3. **Token & Cost Efficiency:** Always run `01-data-cleaner` and `02-icp-qualifier` before executing deep web scraping (`Claygent`) or copy generation. Stop the Clay waterfall immediately if `"qualified": false`.

## Outbound Copywriting Standards ("Anti-Slop" Rules)
- **Length:** Initial cold emails must stay strictly under 75 words; follow-ups under 50 words.
- **Banned Phrases:** Never use *"Hope this finds you well"*, *"My name is..."*, *"I wanted to reach out"*, *"We help companies scale"*, *"game-changer"*, *"revolutionary"*, or exclamation marks.
- **Tone:** Peer-to-peer, direct, conversational, and low-friction. Write at a 6th-grade reading level optimized for mobile screens.
- **CTA Style:** Always use soft, interest-based CTAs (e.g., offering a short Loom video or micro-case study) rather than asking for a 30-minute calendar booking on the first touch.

## Repository Structure
- `prompts/` — Sequential agent prompts numbered by execution order (`01` to `07`).
- `examples/` — End-to-end sample runs showing raw Clay inputs, intermediate JSON states, and QA-approved final emails.
