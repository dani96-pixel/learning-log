# shirtificate.py
"""Generates a CS50 shirtificate PDF with the user's name."""

from fpdf import FPDF


def main() -> None:
    name = input("Name: ")

    pdf = FPDF(orientation="P", format="A4")
    pdf.add_page()

    pdf.set_font("helvetica", "B", 30)
    pdf.cell(0, 20, "CS50 Shirtificate", align="C")

    pdf.image("shirtificate.png", x=15, y=60, w=180)

    pdf.set_font("helvetica", "B", 25)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(15, 120)
    pdf.cell(180, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
