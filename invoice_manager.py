from datetime import datetime
from storage import load_invoices, save_invoices


class InvoiceManager:

    def __init__(self):
        self.invoices = load_invoices()

    def generate_id(self):
        if not self.invoices:
            return 1

        return max(invoice["id"] for invoice in self.invoices) + 1

    def create_invoice(
        self, customer, phone, items, tax_percentage, due_date
    ):
        subtotal = sum(
            item["quantity"] * item["price"]
            for item in items
        )

        tax_amount = subtotal * tax_percentage / 100
        grand_total = subtotal + tax_amount

        invoice_id = self.generate_id()

        invoice = {
            "id": invoice_id,
            "invoice_number": f"INV-{invoice_id:04d}",
            "customer": customer,
            "phone": phone,
            "items": items,
            "subtotal": round(subtotal, 2),
            "tax_percentage": tax_percentage,
            "tax_amount": round(tax_amount, 2),
            "grand_total": round(grand_total, 2),
            "created_date": datetime.now().strftime("%Y-%m-%d"),
            "due_date": due_date,
            "payment_status": "Unpaid"
        }

        self.invoices.append(invoice)
        save_invoices(self.invoices)

        print("\nInvoice created successfully!")
        print(f"Invoice Number: {invoice['invoice_number']}")
        print(f"Grand Total: ₹{grand_total:.2f}")

        return invoice

    def view_invoices(self, records=None):
        if records is None:
            records = self.invoices

        if not records:
            print("\nNo invoices found.")
            return

        for invoice in records:
            print("\n" + "=" * 50)
            print(f"Invoice Number : {invoice['invoice_number']}")
            print(f"Customer       : {invoice['customer']}")
            print(f"Phone          : {invoice['phone']}")
            print(f"Created Date   : {invoice['created_date']}")
            print(f"Due Date       : {invoice['due_date']}")
            print(f"Subtotal       : ₹{invoice['subtotal']:.2f}")
            print(f"Tax            : ₹{invoice['tax_amount']:.2f}")
            print(f"Grand Total    : ₹{invoice['grand_total']:.2f}")
            print(f"Payment Status : {invoice['payment_status']}")

            print("\nItems:")

            for item in invoice["items"]:
                print(
                    f"{item['name']} | "
                    f"{item['quantity']} x ₹{item['price']:.2f}"
                )

    def search_invoice(self, keyword):
        keyword = keyword.lower()

        results = [
            invoice for invoice in self.invoices
            if keyword in invoice["customer"].lower()
            or keyword in invoice["invoice_number"].lower()
            or keyword in invoice["phone"].lower()
        ]

        self.view_invoices(results)

    def filter_status(self, status):
        results = [
            invoice for invoice in self.invoices
            if invoice["payment_status"].lower() == status.lower()
        ]

        self.view_invoices(results)

    def update_payment_status(self, invoice_id, status):
        invoice = self.find_invoice(invoice_id)

        if not invoice:
            print("\nInvoice not found.")
            return

        if status not in ["Paid", "Unpaid", "Partially Paid"]:
            print("\nInvalid payment status.")
            return

        invoice["payment_status"] = status
        save_invoices(self.invoices)

        print("\nPayment status updated successfully!")

    def find_invoice(self, invoice_id):
        for invoice in self.invoices:
            if invoice["id"] == invoice_id:
                return invoice

        return None

    def delete_invoice(self, invoice_id):
        invoice = self.find_invoice(invoice_id)

        if not invoice:
            print("\nInvoice not found.")
            return

        self.invoices.remove(invoice)
        save_invoices(self.invoices)

        print("\nInvoice deleted successfully!")

    def show_statistics(self):
        total = len(self.invoices)

        if total == 0:
            print("\nNo invoice records available.")
            return

        paid = sum(
            invoice["grand_total"]
            for invoice in self.invoices
            if invoice["payment_status"] == "Paid"
        )

        unpaid = sum(
            invoice["grand_total"]
            for invoice in self.invoices
            if invoice["payment_status"] == "Unpaid"
        )

        print("\n========== INVOICE STATISTICS ==========")
        print(f"Total Invoices : {total}")
        print(f"Total Revenue  : ₹{sum(i['grand_total'] for i in self.invoices):.2f}")
        print(f"Paid Amount    : ₹{paid:.2f}")
        print(f"Unpaid Amount  : ₹{unpaid:.2f}")
