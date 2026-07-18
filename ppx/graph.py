from langgraph.graph import StateGraph, END

from ppx.state import PPxState

from ppx.nodes.classifier import classify
from ppx.nodes.scorer import score
from ppx.nodes.confidence import calculate_confidence
from ppx.nodes.owasp import map_owasp
from ppx.nodes.recommendation import recommend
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
    "confidence",
    calculate_confidence
)

builder.add_node(
    "owasp",
    map_owasp
)

builder.add_node(
    "recommendation",
    recommend
)

builder.add_node(
    "report",
    generate_report
)


builder.set_entry_point(
    "classify"
)

builder.add_edge(
    "classify",
    "score"
)

builder.add_edge(
    "score",
    "confidence"
)

builder.add_edge(
    "confidence",
    "owasp"
)

builder.add_edge(
    "owasp",
    "recommendation"
)

builder.add_edge(
    "recommendation",
    "report"
)

builder.add_edge(
    "report",
    END
)

graph = builder.compile()
