from llm.groq_client import extract_json

ROUTER_PROMPT = """
Choose one tool:

log_interaction
edit_interaction
suggest_followups
recommend_materials
summarize_voice_note

Return:

{
 "tool":"tool_name"
}
"""

def route_intent(state):

    result = extract_json(
        ROUTER_PROMPT,
        state["user_input"]
    )

    state["tool_name"] = result["tool"]

    return state