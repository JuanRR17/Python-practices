from fpdf import FPDF

name = input("Name: ")

pdf = FPDF(orientation="P", unit="mm", format="A4")

pdf.add_page()

pdf.set_font("helvetica", size=24)

pdf.cell(0, 10, "CS50 Shirtificate", align="C")

pdf.image("shirtificate.png", x=10, y=50, w=190)

pdf.set_y(120)

pdf.set_text_color(255, 255, 255)

pdf.cell(0, 10, f"{name} took CS50", align="C")

pdf.output("shirtificate.pdf")