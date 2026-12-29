import os
import json
import httpx
from fastapi import FastAPI, Request, HTTPException
from anthropic import Anthropic

app = FastAPI(title="GTM Outbound Reply Router")
anthropic = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def load_skill_prompt(skill_path: str) -> str:
    """Reads the system prompt directly from the /skills directory."""
    with open(skill_path, "r", encoding="utf-8") as f:
        return f.read()

@app.post("/webhooks/smartlead-reply")
async def handle_smartlead_reply(request: Request):
    payload = await request.json()
    lead_email = payload.get("lead_email")
    reply_text = payload.get("reply_body")

    if not reply_text:
        raise HTTPException(status_code=400, detail="Missing reply_body in payload")

    # 1. Load your existing 07-reply-classifier skill
    system_prompt = load_skill_prompt("../skills/07-reply-classifier.md")

    # 2. Classify reply via Claude API
    response = anthropic.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=300,
        system=system_prompt,
        messages=[{"role": "user", "content": f"Lead Reply Text:\n{reply_text}"}]
    )

    triage_result = json.loads(response.content[0].text)

    # 3. Route high-intent replies to Slack
    if triage_result.get("category") in ["INTERESTED", "REFERRAL"] and SLACK_WEBHOOK_URL:
        slack_msg = {
            "text": (
                f"*New {triage_result['category']} Reply* from `{lead_email}`\n"
                f"*Extracted Info:* {triage_result.get('extracted_info')}\n"
                f"*Next Step:* {triage_result.get('suggested_next_step')}"
            )
        }
        async with httpx.AsyncClient() as client:
            await client.post(SLACK_WEBHOOK_URL, json=slack_msg)

    return {"status": "processed", "triage": triage_result}
