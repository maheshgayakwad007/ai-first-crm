from llm.groq_client import extract_json

PROMPT = """
Extract:

hcpName
interactionType
topicsDiscussed
sentiment
outcomes
followUpActions

Return JSON.
"""

def log_interaction_tool(state):

    result = extract_json(
        PROMPT,
        state["user_input"]
    )

    state["fields"] = result

    state["message"] = "Interaction logged"

    return state