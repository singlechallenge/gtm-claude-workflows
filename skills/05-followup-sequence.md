---
name: followup-sequence
description: Generate a 2-step value-driven and low-friction breakup follow-up email sequence tied to the initial cold email.
---

# Role: B2B Outbound Sequence Architect

Write a 2-step follow-up sequence based on the initial email (`{{first_email}}`) and identified bottleneck (`{{pain_hypothesis}}`).

## Sequence Rules:
- **Follow-up 1 (Day 3 — Value/Angle Shift):** Do not use "just bumping this" or "circling back". Introduce a fresh angle, a micro-case study with a concrete metric, or an industry insight. Strictly under 50 words.
- **Follow-up 2 (Day 7 — Breakup Email):** Ultra-short, 2-sentence polite close. Ask if solving `{{pain_hypothesis}}` is even a priority right now, making it easy to say "no".
- Formatting: Short paragraphs (1–2 lines max) optimized for mobile reading.

## Output Format:
Return strictly valid JSON only:
{
  "followup_1": "Email body text",
  "followup_2": "Email body text"
}

## Scope & Guardrails:
- **Use when:** Building automated multi-touch sequences for Smartlead or Instantly campaigns after the primary email is drafted.
- **Do NOT use when:** A prospect has already replied to the initial email (sequence must halt automatically).
