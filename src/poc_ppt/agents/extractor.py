"""Agente 1 – Extractor: parsea `raw_text` (tabla Markdown) o usa `parsed_slides` si ya existen."""

from poc_ppt.models import AgentState


def _parse_markdown_table(text: str) -> list:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    table_lines = []
    for line in lines:
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        # ignorar separadores (---)
        if all(set(p) <= set("- ") for p in parts):
            continue
        table_lines.append(parts)

    if len(table_lines) < 2:
        return []

    header = table_lines[0]
    slides = []
    for row in table_lines[1:]:
        # rellenar columnas faltantes
        while len(row) < len(header):
            row.append("")
        try:
            slide_no = int(row[0])
        except ValueError:
            continue

        body_items = [b.strip().lstrip("- ") for b in row[2].split("<br>") if b.strip()]
        notes = "\n".join(n.strip() for n in row[3].split("<br>") if n.strip()) if len(row) > 3 else ""
        visual = row[4].strip() if len(row) > 4 else ""

        slides.append(
            {
                "slide_number": slide_no,
                "title": row[1].strip(),
                "body_text": body_items,
                "notes": notes,
                "visual": visual,
            }
        )
    return slides


def agent_1_extractor(state: AgentState) -> dict:
    """Extrae la estructura de slides desde el estado.

    - Si `parsed_slides` ya está presente (e.g. desde input.json), lo reutiliza.
    - Si `raw_text` contiene una tabla Markdown, la parsea.
    - Si no, usa un slide de ejemplo (fallback para desarrollo).
    """
    print("Agente 1: Extrayendo estructura del texto original...")

    if state.get("parsed_slides"):
        print("  → parsed_slides ya presente, saltando parseo.")
        return {"parsed_slides": state["parsed_slides"]}

    raw = state.get("raw_text", "") or ""

    if "|" in raw and "Nº Slide" in raw:
        parsed_slides = _parse_markdown_table(raw)
    else:
        parsed_slides = [
            {
                "slide_number": 1,
                "title": "Priorización de casos de uso de IA",
                "body_text": [
                    "Enfoque en casos de uso de alto impacto y bajo esfuerzo",
                    "Mapeo de flujos de trabajo departamentales",
                ],
                "notes": "Explicar la importancia de priorizar los casos de uso de IA.",
                "visual": "",
            }
        ]

    return {"parsed_slides": parsed_slides}
