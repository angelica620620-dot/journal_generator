
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A5

# Define page dimensions
page_width, page_height = A5

# Create PDF document
c = canvas.Canvas(
    "output/test.pdf",
    pagesize=(page_width, page_height)
)

# Draw text
c.drawString(30, page_height - 30, "Journal Prototype")

# Finalize page
c.showPage()

# Save PDF
c.save()
