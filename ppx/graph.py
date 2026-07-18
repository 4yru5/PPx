from langgraph.graph import StateGraph, END

from ppx.state import PPxState

from ppx.nodes.classifier import classify
from ppx.nodes.scorer import score
from ppx.nodes.report import generate_report


builder = StateGraph(PPxState)

builder.add_node(
    "classify",
    classify
)
builder.add_node(
    "score",
    score
)
builder.add_node(
    "report",
    generate_report
)
builder.set_entry_point("classify")

builder.add_edge(
    "classify",
    "score"
)
builder.add_edge(
    "score",
    "report"
)
builder.add_edge(
    "report",
    END
)

graph = builder.compile()
