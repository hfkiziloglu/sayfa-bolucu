from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def create_grid_pdf(rows, cols, filename="a4_grid_inner.pdf"):
    page_width, page_height = A4
    c = canvas.Canvas(filename, pagesize=A4)

    # Hücre boyutları
    col_width = page_width / cols
    row_height = page_height / rows

    # Dikey iç çizgiler (1. sütundan son sütuna kadar)
    for i in range(1, cols):  
        x = i * col_width
        c.line(x, 0, x, page_height)

    # Yatay iç çizgiler (1. satırdan son satıra kadar)
    for j in range(1, rows):
        y = j * row_height
        c.line(0, y, page_width, y)

    c.showPage()
    c.save()
    print(f"PDF oluşturuldu: {filename}")

# rows ve cols değerlerini belirleyin
rows = 5
cols = 4
create_grid_pdf(rows, cols, f"{cols}x{rows}.pdf")
