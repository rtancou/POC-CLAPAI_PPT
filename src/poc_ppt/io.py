"""Carga el input inicial (input.json, input.md o fallback)."""

from __future__ import annotations

import json
from pathlib import Path


_FALLBACK_TABLE = """\
| Nº Slide | Título | Contenido | Notas para el presentador | Visual sugerido |
|---|---|---|---|---|
| 1 | IA en nuestra organización | - Diagnóstico inicial<br>- Madurez digital | Presentar el contexto | Diagrama de madurez |
"""


def load_input(base_dir: str | Path = ".") -> dict:
    """Lee el input externo y devuelve el dict inicial del estado del grafo.

    Orden de prioridad:
    1. ``input.json``  → dict con clave ``parsed_slides``
    2. ``input.md``    → texto Markdown, clave ``raw_text``
    3. Fallback hardcoded (tabla Markdown mínima)
    """
    base = Path(base_dir)

    json_path = base / "input.json"
    if json_path.exists():
        data = json.loads(json_path.read_text(encoding="utf-8"))
        if "parsed_slides" in data:
            print(f"Leyendo input desde {json_path}")
            return {"parsed_slides": data["parsed_slides"]}

    md_path = base / "input.md"
    if md_path.exists():
        print(f"Leyendo input desde {md_path}")
        return {"raw_text": md_path.read_text(encoding="utf-8")}

    print("No se encontró input externo, usando fallback por defecto.")
    return {"raw_text": _FALLBACK_TABLE}
