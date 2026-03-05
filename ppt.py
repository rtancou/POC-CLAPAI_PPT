"""Wrapper de compatibilidad – punto de entrada heredado.

El código principal vive en src/poc_ppt/.
Para ejecutar: python ppt.py  o  generate-ppt (tras pip install -e .)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from poc_ppt.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
