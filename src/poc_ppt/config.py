"""Estilos y constantes globales de la presentación."""

DEFAULT_STYLE: dict = {
    "font_name": "Calibri",
    "title_size": 36,
    "body_size": 20,
    "notes_size": 12,
    "max_bullets": 5,
}

# Layouts soportados (valor del campo `layout` en input.json)
LAYOUTS = {
    "title_and_content",  # título + cuerpo con viñetas (usa placeholder del template)
    "title_only",         # solo título (usa placeholder del template)
    "title_text_image",   # título + texto izquierda + placeholder imagen derecha (textboxes)
    "blank",              # slide en blanco con textboxes manuales
}

DEFAULT_LAYOUT = "title_and_content"
DEFAULT_OUTPUT = "presentacion_generada.pptx"
