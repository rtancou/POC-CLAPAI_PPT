"""Construye y compila el StateGraph de LangGraph."""

from langgraph.graph import END, StateGraph

from poc_ppt.agents.adapter import agent_2_adapter
from poc_ppt.agents.builder import agent_3_ppt_builder
from poc_ppt.agents.extractor import agent_1_extractor
from poc_ppt.agents.reviewer import agent_4_reviewer
from poc_ppt.models import AgentState


def build_app():
    """Crea y compila el grafo de agentes."""
    workflow = StateGraph(AgentState)

    workflow.add_node("extractor", agent_1_extractor)
    workflow.add_node("adapter", agent_2_adapter)
    workflow.add_node("builder", agent_3_ppt_builder)
    workflow.add_node("reviewer", agent_4_reviewer)

    workflow.set_entry_point("extractor")
    workflow.add_edge("extractor", "adapter")
    workflow.add_edge("adapter", "builder")
    workflow.add_edge("builder", "reviewer")
    workflow.add_edge("reviewer", END)

    return workflow.compile()
