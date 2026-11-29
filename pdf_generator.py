from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf(invoice):
    output_folder = Path(__file__).parent / "generated_invoices"
    output_folder.mkdir(exist_ok=True)

    filename = f"{invoice['invoice_number']}.pdf"
    output_path = output_folder / filename

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "InvoiceTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#183153"),
        fontSize=24,
        spaceAfter=12
    )

    story = []

    story.append(Paragraph("INVOICE", title_style))
    story.append(Paragraph(
        f"<b>Invoice Number:</b> {escape(invoice['invoice_number'])}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"<b>Invoice Date:</b> {escape(invoice['created_date'])}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"<b>Due Date:</b> {escape(invoice['due_date'])}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 15))

    story.append(Paragraph("<b>Bill To</b>", styles["Heading2"]))
    story.append(Paragraph(
        f"Customer: {escape(invoice['customer'])}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"Phone: {escape(invoice['phone'])}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 20))

    table_data = [
        ["Product / Service", "Quantity", "Unit Price", "Total"]
    ]

    for item in invoice["items"]:
        total = item["quantity"] * item["price"]

        table_data.append([
            Paragraph(escape(item["name"]), styles["Normal"]),
            str(item["quantity"]),
            f"Rs. {item['price']:.2f}",
            f"Rs. {total:.2f}"
        ])

    table = Table(
        table_data,
        colWidths=[75 * mm, 25 * mm, 35 * mm, 35 * mm]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(table)
    story.append(Spacer(1, 20))

    summary_data = [
        ["Subtotal", f"Rs. {invoice['subtotal']:.2f}"],
        [
            f"Tax ({invoice['tax_percentage']}%)",
            f"Rs. {invoice['tax_amount']:.2f}"
        ],
        ["Grand Total", f"Rs. {invoice['grand_total']:.2f}"],
        ["Payment Status", invoice["payment_status"]]
    ]

    summary = Table(
        summary_data,
        colWidths=[90 * mm, 80 * mm],
        hAlign="RIGHT"
    )

    summary.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("BACKGROUND", (0, 2), (-1, 2), colors.HexColor("#E8EEF5")),
        ("FONTNAME", (0, 2), (-1, 2), "Helvetica-Bold")
    ]))

    story.append(summary)
    story.append(Spacer(1, 30))

    story.append(Paragraph(
        "Thank you for your business!",
        styles["Italic"]
    ))

    document.build(story)

    print(f"\nPDF invoice generated: {output_path}")

    return output_path
