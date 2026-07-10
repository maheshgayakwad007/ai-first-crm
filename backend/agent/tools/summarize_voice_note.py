def summarize_voice_note_tool(state):

    state["fields"] = {
        "topicsDiscussed":"Summary",
        "outcomes":"Outcome"
    }

    state["message"] = "Voice note summarized"

    return state