from typing import Dict, Any
from langgraph.graph import StateGraph, END

# Placeholder graph showing how an agentic flow could be extended

class AgentState(dict):
    pass


def build_migrator_graph():
    g = StateGraph(AgentState)

    def start(state: AgentState):
        state["step"] = "transform"
        return state

    def transform(state: AgentState):
        state["step"] = "done"
        return state

    g.add_node("start", start)
    g.add_node("transform", transform)
    g.add_edge("start", "transform")
    g.add_edge("transform", END)
    g.set_entry_point("start")
    return g.compile()
