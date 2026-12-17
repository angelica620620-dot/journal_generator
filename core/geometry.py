from reportlab.lib.pagesizes import B5
from reportlab.lib.units import mm

# Page dimensions
PAGE_WIDTH, PAGE_HEIGHT = 455, 588

# Page margins
MARGIN_LEFT = 5 * mm
MARGIN_RIGHT = 5 * mm
MARGIN_TOP = 5 * mm
MARGIN_BOTTOM = 5 * mm

# Usable page dimensions
CONTENT_WIDTH = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
CONTENT_HEIGHT = PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM