# Worked Example: End-to-End Pipeline Run

This walkthrough demonstrates how a single raw row from **Clay** moves through all 7 Claude skills to produce a QA-approved outbound sequence and handle an incoming reply.

---

## 0. Raw Input Data (Enriched via Clay Waterfall)
* **First Name:** `Marcus`
* **Raw Title:** `Vice President of Global Revenue Operations & Enablement`
* **Raw Company Name:** `Veloce Cloud Technologies, Inc.`
* **Firmographics:** `B2B SaaS | 140 employees | Series B`
* **Company Summary:** `Veloce Cloud provides automated cloud cost optimization software for mid-market engineering teams.`
* **Recent Signals (Clay Job Enrichment):** `Posted 4 new job openings for "Enterprise Account Executive" in the last 14 days.`
* **Our Value Prop:** `We build automated Clay + Claude outbound engines that book 15+ qualified enterprise demos/month without hiring extra SDRs.`

---

## Step 1: `01-data-cleaner` Output
```json
{
  "clean_company": "Veloce Cloud",
  "clean_title": "VP of RevOps",
  "department": "RevOps"
}
```

## Step 2: `02-icp-qualifier` Output
```json
{
  "qualified": true,
  "reason": "B2B SaaS company with 140 employees selling software to engineering teams."
}
```

## Step 3: `03-icp-researcher` Output
```json
{
  "fit_score": 9,
  "trigger_event": "Hiring 4 new Enterprise Account Executives over the past two weeks",
  "pain_hypothesis": "Ramping 4 new enterprise reps simultaneously requires immediate top-of-funnel pipeline so they don't miss Q1/Q2 quota."
}
```

## Step 4: `04-cold-email-writer` Output (Initial Draft)
> Subject: enterprise pipeline for veloce cloud
>
> Hi Marcus,
>
> Saw Veloce Cloud is actively hiring 4 new Enterprise AEs right now.
>
> Ramping four enterprise reps at once usually puts heavy pressure on top-of-funnel pipeline before their outbound sequences even start converting.
>
> We build automated signal-based outbound engines that feed new AEs qualified enterprise meetings from day one. Worth sending over a 90-second video showing how we set this up for a similar Series B DevOps team?

## Step 5: `05-followup-sequence` Output
```json
{
  "followup_1": "Marcus — quick context on my last note. For a Series B cloud tool scaling their AE team from 5 to 10 reps, our signal-based workflow added 18 qualified enterprise demos in 45 days without adding SDR headcount. Open to seeing the exact Clay workflow?",
  "followup_2": "Hi Marcus, assuming pipeline coverage for the new enterprise reps is already locked in for this quarter, so I'll close the loop here. Let me know if timing shifts later this year."
}
```

## Step 6: `06-qa-checker` Output
```json
{
  "status": "PASS",
  "issues_found": [],
  "final_email": "Hi Marcus,\n\nSaw Veloce Cloud is actively hiring 4 new Enterprise AEs right now.\n\nRamping four enterprise reps at once usually puts heavy pressure on top-of-funnel pipeline before their outbound sequences even start converting.\n\nWe build automated signal-based outbound engines that feed new AEs qualified enterprise meetings from day one. Worth sending over a 90-second video showing how we set this up for a similar Series B DevOps team?"
}
```

## Step 7: `07-reply-classifier` (Simulated Webhook Response)
**Incoming Prospect Reply:** *"Hey, good timing actually. Send over the 90-sec video—I'm looping in Sarah (sarah@velocecloud.io) who owns our outbound stack."*

```json
{
  "category": "REFERRAL",
  "extracted_info": "Sarah (sarah@velocecloud.io) - Outbound stack owner",
  "suggested_next_step": "Send the 90-second Loom video to Marcus and CC Sarah; create a new lead record for Sarah in CRM."
}
```
