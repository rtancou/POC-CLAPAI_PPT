"""Agente 4 – Reviewer: valida que el archivo .pptx se haya generado correctamente."""

from pathlib import Path

from poc_ppt.models import AgentState


def agent_4_reviewer(state: AgentState) -> dict:
    """Comprueba que el archivo exista y tenga tamaño > 0."""
    print("Agente 4: Revisando el archivo generado...")

    filepath = state.get("ppt_filepath", "")
    path = Path(filepath)

    if not path.exists():
        return {"review_status": "Rechazado", "review_comments": f"Archivo no encontrado: {filepath}"}

    size = path.stat().st_size
    if size == 0:
        return {"review_status": "Rechazado", "review_comments": "El archivo está vacío."}

    from pptx import Presentation

    prs = Presentation(filepath)
    n_slides = len(prs.slides)
    expected = len(state.get("adapted_slides", []))

    if expected and n_slides != expected:
        return {
            "review_status": "Advertencia",
            "review_comments": f"Se esperaban {expected} slides pero se encontraron {n_slides}.",
        }

    print(f"  → {n_slides} slide(s) verificados. Tamaño: {size / 1024:.1f} KB — Aprobado")
    return {
        "review_status": "Aprobado",
        "review_comments": f"{n_slides} slide(s) generados correctamente.",
    }
