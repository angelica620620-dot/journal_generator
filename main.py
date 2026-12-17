from datetime import date
from pathlib import Path
from reportlab.pdfgen import canvas

from core.geometry import PAGE_WIDTH, PAGE_HEIGHT
from layouts.daily import draw_daily_page


Path("output").mkdir(exist_ok=True)

c = canvas.Canvas(
    "output/test_daily.pdf",
    pagesize=(PAGE_WIDTH, PAGE_HEIGHT)
)

draw_daily_page(c, date(2027, 1, 7))

c.showPage()
c.save()