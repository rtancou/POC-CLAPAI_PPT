"""Punto de entrada CLI para generar la presentación."""

from __future__ import annotations

import argparse
from pathlib import Path

from poc_ppt.config import DEFAULT_OUTPUT
from poc_ppt.graph import build_app
from poc_ppt.io import load_input


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Genera una presentación PowerPoint con IA")
    parser.add_argument(
        "--input-dir",
        default=".",
        help="Directorio donde buscar input.json / input.md (default: .)",
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"Ruta del archivo .pptx de salida (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    initial_state = load_input(args.input_dir)
    initial_state["ppt_filepath"] = args.output

    app = build_app()
    result = app.invoke(initial_state)

    print("\n--- Resultado ---")
    print(f"Archivo:  {result.get('ppt_filepath')}")
    print(f"Estado:   {result.get('review_status')}")
    print(f"Detalle:  {result.get('review_comments')}")


if __name__ == "__main__":
    main()
