from llm.groq_client import extract_json

PROMPT = """
Current form:

{current_form}

Return ONLY fields
that need updating.
"""

def edit_interaction_tool(state):

    prompt = PROMPT.format(
        current_form=state["current_form"]
    )

    result = extract_json(
        prompt,
        state["user_input"]
    )

    state["fields"] = result

    state["message"] = "Interaction updated"

    return state