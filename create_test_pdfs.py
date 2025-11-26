import os
from fpdf import FPDF
from matplotlib.font_manager import findfont, FontProperties

# Находим пути к шрифтам
dejavu_sans_path = findfont(FontProperties(family='DejaVu Sans'))
dejavu_sans_bold_path = findfont(FontProperties(family='DejaVu Sans', weight='bold'))


# Создаем директорию для PDF-файлов
if not os.path.exists("test_pdfs"):
    os.makedirs("test_pdfs")

# 1. Создание simple.pdf
pdf = FPDF()
pdf.add_page()
pdf.add_font('DejaVu', '', dejavu_sans_path)
pdf.set_font('DejaVu', '', 12)
pdf.multi_cell(0, 10, 'This is a simple paragraph of text in a PDF document. It is here for testing purposes. А это простой абзац на русском языке.')
pdf.output("test_pdfs/simple.pdf")

# 2. Создание formatted.pdf
pdf = FPDF()
pdf.add_page()
pdf.add_font('DejaVu', '', dejavu_sans_path)
pdf.add_font('DejaVu', 'B', dejavu_sans_bold_path)
pdf.set_font('DejaVu', 'B', 16)
pdf.cell(0, 10, 'Heading Level 1 / Заголовок 1 уровня', new_x="LMARGIN", new_y="NEXT", align='C')

pdf.set_font('DejaVu', 'B', 14)
pdf.cell(0, 10, 'Heading Level 2 / Заголовок 2 уровня', new_x="LMARGIN", new_y="NEXT")

pdf.set_font('DejaVu', '', 12)
pdf.multi_cell(0, 10, 'This is a paragraph under the second heading. It contains some text to demonstrate formatting. Это абзац под вторым заголовком. Он содержит текст для демонстрации форматирования.')

pdf.ln(10)

# Маркированный список
pdf.set_font('DejaVu', '', 12)
pdf.cell(0, 10, 'A bulleted list:', new_x="LMARGIN", new_y="NEXT")
pdf.cell(10)
pdf.cell(0, 5, u'\u2022 Item 1', new_x="LMARGIN", new_y="NEXT")
pdf.cell(10)
pdf.cell(0, 5, u'\u2022 Item 2', new_x="LMARGIN", new_y="NEXT")
pdf.cell(10)
pdf.cell(0, 5, u'\u2022 Item 3', new_x="LMARGIN", new_y="NEXT")

pdf.ln(10)

# Нумерованный список
pdf.cell(0, 10, 'A numbered list:', new_x="LMARGIN", new_y="NEXT")
for i in range(1, 4):
    pdf.cell(10)
    pdf.cell(0, 5, f'{i}. Item {i}', new_x="LMARGIN", new_y="NEXT")

pdf.output("test_pdfs/formatted.pdf")

# 3. Создание with_image.pdf
# Сначала создадим простое изображение для вставки
from PIL import Image, ImageDraw, ImageFont

img = Image.new('RGB', (200, 30), color = (73, 109, 137))
d = ImageDraw.Draw(img)
# Для русского текста в PIL нужен шрифт
try:
    font = ImageFont.truetype(dejavu_sans_path, 15)
except IOError:
    font = ImageFont.load_default()
d.text((10,10), "Hello World / Привет, мир!", font=font, fill=(255,255,0))
img.save('test_pdfs/test_image.png')

pdf = FPDF()
pdf.add_page()
pdf.add_font('DejaVu', '', dejavu_sans_path)
pdf.set_font('DejaVu', '', 12)
pdf.cell(0, 10, 'This PDF contains text and an image. / Этот PDF содержит текст и изображение.', new_x="LMARGIN", new_y="NEXT")
pdf.image('test_pdfs/test_image.png', x = 10, y = 30, w = 100)
pdf.output("test_pdfs/with_image.pdf")

print("Successfully created 3 test PDF files in 'test_pdfs' directory.")