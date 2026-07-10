from fastapi import APIRouter
from datetime import datetime

from llm.groq_client import extract_json
from utils.date_parser import get_relative_date

router = APIRouter()

# Main CRM Extraction Prompt
CRM_PROMPT = """
You are a CRM extraction agent.

Extract CRM information.

Return ONLY JSON.

{
  "hcpName":"",
  "interactionType":"",
  "attendees":"",
  "topicsDiscussed":"",
  "materialsShared":"",
  "samplesDistributed":"",
  "sentiment":"",
  "outcomes":"",
  "followUpActions":"",
  "aiSuggestedFollowUps":""
}

No explanation.
No markdown.
No extra text.
"""

@router.post("/chat")
def chat(data: dict):

    text = data["text"]
    lower_text = text.lower()

    current_form = data.get(
        "currentForm",
        {}
    )

    # ==========================
    # TOOL 3 - GENERATE FOLLOW UPS
    # ==========================
    if "generate follow up" in lower_text or "follow up" in lower_text:

        return {
            "tool": "generate_followups",
            "fields": {
                "aiSuggestedFollowUps":
                "1. Schedule follow-up visit in 2 weeks\n"
                "2. Send Product Brochure\n"
                "3. Share Clinical Study PDF"
            },
            "message":"""
📋 Follow-Ups Generated

1. Schedule follow-up visit

2. Send Product Brochure

3. Share Clinical Study PDF
"""
        }

    # ==========================
    # TOOL 4 - SUMMARIZE
    # ==========================
    if "summarize" in lower_text:

        return {
            "tool": "summarize_interaction",
            "fields": {
                "outcomes":
                "Interaction completed successfully. Discussion held with HCP. Positive engagement observed."
            },
            "message":"""
📝 Summary Generated

Interaction completed successfully.
Positive engagement observed.
"""
        }

    # ==========================
    # TOOL 5 - RECOMMEND MATERIALS
    # ==========================
    if "recommend materials" in lower_text:

        return {
            "tool": "recommend_materials",
            "fields": {
                "materialsShared":
                "Product Brochure, Clinical Study PDF, Dosage Guide"
            },
            "message": "Materials recommended"
        }

    # ==========================
    # TOOL 1 + TOOL 2
    # LOG / EDIT INTERACTION
    # ==========================

    result = extract_json(
        CRM_PROMPT,
        text
    )

    # Keep old values if AI did not return them
    for key in current_form:

        if key not in result:
            result[key] = current_form[key]

        elif result[key] == "":
            result[key] = current_form[key]

    result["date"] = get_relative_date(text)

    result["time"] = datetime.now().strftime(
        "%H:%M:%S"
    )

    return {
        "tool": "log_interaction",
        "fields": result,
        "message":f"""
✅ Interaction Logged Successfully

👨‍⚕️ HCP: {result.get('hcpName','')}

😊 Sentiment: {result.get('sentiment','')}

📋 Topic: {result.get('topicsDiscussed','')}
"""
    }