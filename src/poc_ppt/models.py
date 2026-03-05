"""Modelos de datos del estado del grafo y de las diapositivas."""

from typing import Any, Dict, List

from pydantic import BaseModel
from typing_extensions import TypedDict


class SlideData(BaseModel):
    slide_number: int
    title: str
    body_text: List[str]
    notes: str
    visual: str = ""
    image_url: str = ""
    insert_image: bool = False
    layout: str = "title_and_content"


class AgentState(TypedDict, total=False):
    raw_text: str
    parsed_slides: List[Dict[str, Any]]
    adapted_slides: List[Any]          # List[SlideData] tras el adapter
    ppt_filepath: str
    review_status: str
    review_comments: str
