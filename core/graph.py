from langgraph.graph import StateGraph
from core.state import GraphState

from nodes.planner_node import planner_node
from nodes.guard_node import guard_node
from nodes.structured_node import structured_node
from nodes.rag_node import rag_node
from nodes.formatter_node import formatter_node


def build_graph():

    builder = StateGraph(GraphState)

    builder.add_node("planner", planner_node)
    builder.add_node("guard", guard_node)
    builder.add_node("structured", structured_node)
    builder.add_node("rag", rag_node)
    builder.add_node("formatter", formatter_node)

    builder.set_entry_point("planner")

    builder.add_edge("planner", "guard")

    # Conditional routing
    builder.add_conditional_edges(
        "guard",
        lambda state:
            "stop" if state.get("valid") is False
            else state["route"],
        {
            "structured": "structured",
            "rag": "rag",
            "stop": "formatter"
        }
    )

    builder.add_edge("structured", "formatter")
    builder.add_edge("rag", "formatter")

    return builder.compile()
