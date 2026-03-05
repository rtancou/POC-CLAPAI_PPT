"""Agente 3 – Builder: construye el archivo .pptx a partir de los slides adaptados."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

from poc_ppt.config import DEFAULT_OUTPUT, DEFAULT_STYLE
from poc_ppt.models import AgentState, SlideData

# ---------------------------------------------------------------------------
# Helpers de formato
# ---------------------------------------------------------------------------

_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
_DARK_BLUE = RGBColor(0x00, 0x33, 0x66)
_LIGHT_BLUE = RGBColor(0xCC, 0xE5, 0xFF)
_DARK_TEXT = RGBColor(0x1A, 0x1A, 0x2E)


def _set_font(run, size_pt: int, bold: bool = False, color: RGBColor = _DARK_TEXT):
    run.font.size = Pt(size_pt)
    run.font.name = DEFAULT_STYLE["font_name"]
    run.font.bold = bold
    if color:
        run.font.color.rgb = color


def _add_title_box(slide, title_text: str):
    txBox = slide.shapes.add_textbox(Inches(0.4), Inches(0.2), Inches(9.2), Inches(1.0))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title_text
    _set_font(run, DEFAULT_STYLE["title_size"], bold=True, color=_DARK_BLUE)


def _add_body_box(slide, bullets: list[str], top_inches: float = 1.4, height_inches: float = 3.5):
    txBox = slide.shapes.add_textbox(Inches(0.4), Inches(top_inches), Inches(6.0), Inches(height_inches))
    tf = txBox.text_frame
    tf.word_wrap = True
    for idx, bullet in enumerate(bullets[:DEFAULT_STYLE["max_bullets"]]):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = f"• {bullet}"
        _set_font(run, DEFAULT_STYLE["body_size"])


def _add_visual_box(slide, visual_text: str):
    txBox = slide.shapes.add_textbox(Inches(6.6), Inches(1.4), Inches(2.9), Inches(3.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = f"[{visual_text}]" if visual_text else "[Placeholder visual]"
    _set_font(run, 14, color=_DARK_BLUE)
    txBox.fill.solid()
    txBox.fill.fore_color.rgb = _LIGHT_BLUE


def _add_footer(slide, slide_number: int):
    footer = slide.shapes.add_textbox(Inches(0.2), Inches(6.8), Inches(9.6), Inches(0.3))
    tf = footer.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = f"POC – Generado automáticamente | Slide {slide_number}"
    _set_font(run, 9, color=RGBColor(0x99, 0x99, 0x99))


def _add_notes(slide, notes_text: str):
    if not notes_text:
        return
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text
    for para in tf.paragraphs:
        for run in para.runs:
            run.font.size = Pt(DEFAULT_STYLE["notes_size"])
            run.font.name = DEFAULT_STYLE["font_name"]


# ---------------------------------------------------------------------------
# Construcción de cada slide según layout
# ---------------------------------------------------------------------------

def _build_slide(prs: Presentation, slide_data: SlideData):
    layout_name = slide_data.layout.lower()

    # Seleccionar layout de pptx
    if layout_name == "title_and_content":
        layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(layout)
        # Placeholder 0 = título, placeholder 1 = contenido
        try:
            slide.placeholders[0].text = slide_data.title
            tf = slide.placeholders[1].text_frame
            for idx, bullet in enumerate(slide_data.body_text[:DEFAULT_STYLE["max_bullets"]]):
                p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
                run = p.add_run()
                run.text = bullet
                _set_font(run, DEFAULT_STYLE["body_size"])
        except (KeyError, IndexError):
            pass

    elif layout_name == "title_only":
        layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(layout)
        try:
            slide.placeholders[0].text = slide_data.title
        except (KeyError, IndexError):
            pass

    else:
        # title_text_image y blank → todo manual con textboxes
        layout = prs.slide_layouts[6]  # blank
        slide = prs.slides.add_slide(layout)
        _add_title_box(slide, slide_data.title)

        if slide_data.body_text:
            _add_body_box(slide, slide_data.body_text)

        if layout_name == "title_text_image":
            # Insertar imagen real sólo si se solicita explícitamente
            if slide_data.insert_image and slide_data.image_url.startswith("http"):
                try:
                    import urllib.request
                    import tempfile, os
                    suffix = Path(slide_data.image_url).suffix or ".png"
                    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                        urllib.request.urlretrieve(slide_data.image_url, tmp.name)
                        slide.shapes.add_picture(tmp.name, Inches(6.6), Inches(1.4), Inches(2.9), Inches(3.5))
                    os.unlink(tmp.name)
                except Exception as exc:
                    print(f"  ⚠️  No se pudo insertar imagen: {exc}")
                    _add_visual_box(slide, slide_data.visual)
            else:
                _add_visual_box(slide, slide_data.visual)

    _add_footer(slide, slide_data.slide_number)
    _add_notes(slide, slide_data.notes)


# ---------------------------------------------------------------------------
# Agente principal
# ---------------------------------------------------------------------------

def agent_3_ppt_builder(state: AgentState) -> dict:
    """Construye el archivo .pptx iterando sobre los slides adaptados."""
    print("Agente 3: Construyendo presentación PowerPoint...")

    slides: list[SlideData] = state.get("adapted_slides", [])
    output_path = state.get("ppt_filepath") or DEFAULT_OUTPUT

    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    for slide_data in slides:
        _build_slide(prs, slide_data)

    prs.save(output_path)
    print(f"  → Presentación guardada en: {output_path}")
    return {"ppt_filepath": output_path}
