
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_test_pdf(path, content):
    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    c.drawString(72, height - 72, content)
    c.save()

if __name__ == '__main__':
    create_test_pdf('test.pdf', 'This is a test PDF file.')
