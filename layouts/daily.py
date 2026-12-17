from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

from core.geometry import (
    PAGE_WIDTH,
    PAGE_HEIGHT,
    MARGIN_LEFT,
    MARGIN_RIGHT,
    MARGIN_TOP,
    MARGIN_BOTTOM,
    CONTENT_WIDTH,
    CONTENT_HEIGHT
)

from core.style import (
    GRID_SPACING,
    GRID_COLOR,
    GRID_LINE_WIDTH,
    PAPER_COLOR,
    TEXT_COLOR,
    HEADER_FONT,
    HEADER_SIZE,
    LABEL_FONT,
    LABEL_SIZE
)

from core.drawing import draw_grid


def draw_daily_page(c, date):

    # Page background
    c.setFillColor(HexColor(PAPER_COLOR))
    c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT,
           stroke=0, fill=1)

    # Header geometry
    header_height = 15 * mm
    header_top = PAGE_HEIGHT - MARGIN_TOP

    # Month and year
    c.setFillColor(HexColor(TEXT_COLOR))
    c.setFont(LABEL_FONT, LABEL_SIZE)

    c.drawString(
        MARGIN_LEFT,
        header_top - LABEL_SIZE,
        date.strftime("%B %Y").upper()
    )

    # Day and date
    c.setFont(HEADER_FONT, HEADER_SIZE)

    c.drawString(
        MARGIN_LEFT,
        header_top - 34,
        date.strftime("%d %A")
    )

    # Grid geometry
    grid_height = CONTENT_HEIGHT - header_height

    nx = int(CONTENT_WIDTH / GRID_SPACING)
    ny = int(grid_height / GRID_SPACING)

    grid_width = nx * GRID_SPACING
    grid_height = ny * GRID_SPACING

    grid_x = (PAGE_WIDTH - grid_width) / 2
    grid_y = MARGIN_BOTTOM

    # Draw writing grid
    draw_grid(
        c,
        x=grid_x,
        y=grid_y,
        width=grid_width,
        height=grid_height,
        spacing=GRID_SPACING,
        color=GRID_COLOR,
        line_width=GRID_LINE_WIDTH
    )