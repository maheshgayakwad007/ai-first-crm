def suggest_followups_tool(state):

    state["fields"] = {
        "aiSuggestedFollowUps":[
            "Schedule meeting",
            "Share brochure"
        ]
    }

    state["message"] = "Followups generated"

    return state