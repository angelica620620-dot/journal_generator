from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from pathlib import Path

from core.geometry import (
    PAGE_WIDTH,
    PAGE_HEIGHT,
    MARGIN_LEFT,
    MARGIN_BOTTOM,
    CONTENT_WIDTH,
    CONTENT_HEIGHT
)

from core.drawing import draw_grid


# Create output directory
Path("output").mkdir(exist_ok=True)

# Create PDF
c = canvas.Canvas(
    "output/test.pdf",
    pagesize=(PAGE_WIDTH, PAGE_HEIGHT)
)

# Draw grid
draw_grid(
    c,
    x=MARGIN_LEFT,
    y=MARGIN_BOTTOM,
    width=CONTENT_WIDTH,
    height=CONTENT_HEIGHT,
    spacing=5.5 * mm
)

# Finalize document
c.showPage()
c.save()