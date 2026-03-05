import os
import sys
from pathlib import Path

# Permite correr pytest con o sin instalación del paquete
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from poc_ppt.graph import build_app


_SAMPLE_SLIDES = [
    {
        "slide_number": 1,
        "title": "Test Slide",
        "body_text": ["Punto A", "Punto B"],
        "notes": "Nota de prueba.",
        "visual": "",
        "image_url": "",
        "insert_image": False,
        "layout": "title_and_content",
    }
]


def test_ppt_generation(tmp_path):
    output = str(tmp_path / "test_output.pptx")
    app = build_app()
    result = app.invoke({"parsed_slides": _SAMPLE_SLIDES, "ppt_filepath": output})

    assert result.get("ppt_filepath") == output
    assert os.path.exists(output)
    assert os.path.getsize(output) > 0
    assert "Aprobado" in result.get("review_status", "")


def test_ppt_multi_slide(tmp_path):
    output = str(tmp_path / "multi.pptx")
    slides = [
        {
            "slide_number": i,
            "title": f"Slide {i}",
            "body_text": [f"Bullet {i}"],
            "notes": "",
            "visual": "",
            "image_url": "",
            "insert_image": False,
            "layout": "title_text_image",
        }
        for i in range(1, 4)
    ]
    app = build_app()
    result = app.invoke({"parsed_slides": slides, "ppt_filepath": output})

    assert "Aprobado" in result.get("review_status", "")

    from pptx import Presentation
    prs = Presentation(output)
    assert len(prs.slides) == 3
