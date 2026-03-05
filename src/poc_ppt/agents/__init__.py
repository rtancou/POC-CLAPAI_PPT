"""Agentes del pipeline de generación de PPT."""

from poc_ppt.agents.extractor import agent_1_extractor
from poc_ppt.agents.adapter import agent_2_adapter
from poc_ppt.agents.builder import agent_3_ppt_builder
from poc_ppt.agents.reviewer import agent_4_reviewer

__all__ = [
    "agent_1_extractor",
    "agent_2_adapter",
    "agent_3_ppt_builder",
    "agent_4_reviewer",
]
