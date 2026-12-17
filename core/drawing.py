from reportlab.lib.colors import HexColor


def draw_grid(c, x, y, width, height, spacing,
              color="#D6D6D6", line_width=0.3):

    c.saveState()

    c.setStrokeColor(HexColor(color))
    c.setLineWidth(line_width)

    # Number of grid intervals
    nx = int(width / spacing + 1e-9)
    ny = int(height / spacing + 1e-9)

    # Vertical lines
    for i in range(nx + 1):
        xi = x + i * spacing
        c.line(xi, y, xi, y + ny * spacing)

    # Horizontal lines
    for j in range(ny + 1):
        yj = y + j * spacing
        c.line(x, yj, x + nx * spacing, yj)

    c.restoreState()