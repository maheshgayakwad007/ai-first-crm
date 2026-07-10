# pyrefly: ignore [missing-import]
from langgraph.graph import StateGraph, END

from agent.state import CRMState
from agent.router import route_intent

from agent.tools.log_interaction import log_interaction_tool
from agent.tools.edit_interaction import edit_interaction_tool
from agent.tools.suggest_followups import suggest_followups_tool
from agent.tools.recommend_materials import recommend_materials_tool
from agent.tools.summarize_voice_note import summarize_voice_note_tool

builder = StateGraph(CRMState)

builder.add_node(
    "route_intent",
    route_intent
)

builder.add_node(
    "log_interaction",
    log_interaction_tool
)

builder.add_node(
    "edit_interaction",
    edit_interaction_tool
)

builder.add_node(
    "suggest_followups",
    suggest_followups_tool
)

builder.add_node(
    "recommend_materials",
    recommend_materials_tool
)

builder.add_node(
    "summarize_voice_note",
    summarize_voice_note_tool
)

builder.set_entry_point(
    "route_intent"
)

builder.add_conditional_edges(
    "route_intent",
    lambda s: s["tool_name"],
    {
        "log_interaction":"log_interaction",
        "edit_interaction":"edit_interaction",
        "suggest_followups":"suggest_followups",
        "recommend_materials":"recommend_materials",
        "summarize_voice_note":"summarize_voice_note"
    }
)

builder.add_edge(
    "log_interaction",
    END
)

builder.add_edge(
    "edit_interaction",
    END
)

builder.add_edge(
    "suggest_followups",
    END
)

builder.add_edge(
    "recommend_materials",
    END
)

builder.add_edge(
    "summarize_voice_note",
    END
)

crm_graph = builder.compile()