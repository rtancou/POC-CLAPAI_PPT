"""Agente 2 – Adapter: normaliza los slides parseados al modelo SlideData."""

from poc_ppt.config import DEFAULT_LAYOUT
from poc_ppt.models import AgentState, SlideData


def agent_2_adapter(state: AgentState) -> dict:
    """Convierte cada dict de `parsed_slides` a una instancia de `SlideData`."""
    print("Agente 2: Adaptando y normalizando slides...")

    raw_slides: list = state.get("parsed_slides", [])
    adapted: list[SlideData] = []

    for i, raw in enumerate(raw_slides, start=1):
        adapted.append(
            SlideData(
                slide_number=raw.get("slide_number", i),
                title=raw.get("title", f"Slide {i}"),
                body_text=raw.get("body_text", []),
                notes=raw.get("notes", ""),
                visual=raw.get("visual", ""),
                image_url=raw.get("image_url", ""),
                insert_image=raw.get("insert_image", False),
                layout=raw.get("layout", DEFAULT_LAYOUT),
            )
        )

    print(f"  → {len(adapted)} slides adaptados.")
    return {"adapted_slides": adapted}
