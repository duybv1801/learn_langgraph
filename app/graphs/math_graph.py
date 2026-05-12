from langgraph.graph import StateGraph, START

from app.state.state import MessagesState
from app.nodes.cal_model_node import llm_call
from app.nodes.cal_tool_node import tool_node
from app.graphs.end_logic import (
    should_continue
)


def build_graph():

    graph = StateGraph(MessagesState)

    graph.add_node("llm_call", llm_call)
    graph.add_node("tool_node", tool_node)

    graph.add_edge(START, "llm_call")

    graph.add_conditional_edges(
        "llm_call",
        should_continue
    )

    graph.add_edge(
        "tool_node",
        "llm_call"
    )

    return graph.compile()