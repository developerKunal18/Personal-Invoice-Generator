from datetime import datetime

from invoice_manager import InvoiceManager
from pdf_generator import generate_pdf

manager = InvoiceManager()

def get_valid_date(prompt):
    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")

def get_positive_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))

            if value < 0 or (value == 0 and not allow_zero):
                print("Enter a valid positive number.")
                continue

            return value

        except ValueError:
            print("Please enter a valid number.")

def add_invoice():
    print("\n========== CREATE INVOICE ==========")

    customer = input("Customer name: ").strip()
    phone = input("Customer phone: ").strip()

    if not customer or not phone:
        print("Customer name and phone are required.")
        return

    items = []

    while True:
        print("\nAdd Product / Service")

        name = input("Product name: ").strip()

        if not name:
            print("Product name cannot be empty.")
            continue

        quantity = get_positive_number("Quantity: ")
        price = get_positive_number("Unit price: ", allow_zero=True)

        items.append({
            "name": name,
            "quantity": quantity,
            "price": price
        })

        more = input("Add another item? (yes/no): ").strip().lower()

        if more != "yes":
            break

    tax_percentage = get_positive_number(
        "Tax percentage (enter 0 if none): ",
        allow_zero=True
    )

    due_date = get_valid_date("Due date (YYYY-MM-DD): ")

    invoice = manager.create_invoice(
        customer,
        phone,
        items,
        tax_percentage,
        due_date
    )

    generate_pdf(invoice)

def update_status():
    try:
        invoice_id = int(input("Enter invoice ID: "))
    except ValueError:
        print("Invalid invoice ID.")
        return

    print("\n1. Paid")
    print("2. Unpaid")
    print("3. Partially Paid")

    choice = input("Select payment status: ").strip()

    statuses = {
        "1": "Paid",
        "2": "Unpaid",
        "3": "Partially Paid"
    }

    if choice not in statuses:
        print("Invalid selection.")
        return

    manager.update_payment_status(invoice_id, statuses[choice])

def search_invoice():
    keyword = input("Enter customer name, phone, or invoice number: ").strip()

    if keyword:
        manager.search_invoice(keyword)
    else:
        print("Search keyword cannot be empty.")

def delete_invoice():
    try:
        invoice_id = int(input("Enter invoice ID: "))
    except ValueError:
        print("Invalid invoice ID.")
        return

    confirm = input(
        "Are you sure you want to delete this invoice? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        manager.delete_invoice(invoice_id)
    else:
        print("Deletion cancelled.")

def export_invoice():
    try:
        invoice_id = int(input("Enter invoice ID: "))
    except ValueError:
        print("Invalid invoice ID.")
        return

    invoice = manager.find_invoice(invoice_id)

    if invoice:
        generate_pdf(invoice)
    else:
        print("Invoice not found.")

def main():
    while True:
        print("\n" + "=" * 45)
        print("          PERSONAL INVOICE GENERATOR")
        print("=" * 45)

        print("1. Create Invoice")
        print("2. View All Invoices")
        print("3. Search Invoice")
        print("4. View Paid Invoices")
        print("5. View Unpaid Invoices")
        print("6. Update Payment Status")
        print("7. Generate PDF Invoice")
        print("8. Delete Invoice")
        print("9. Invoice Statistics")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_invoice()

        elif choice == "2":
            manager.view_invoices()

        elif choice == "3":
            search_invoice()

        elif choice == "4":
            manager.filter_status("Paid")

        elif choice == "5":
            manager.filter_status("Unpaid")

        elif choice == "6":
            update_status()

        elif choice == "7":
            export_invoice()

        elif choice == "8":
            delete_invoice()

        elif choice == "9":
            manager.show_statistics()

        elif choice == "10":
            print("\nThank you for using Personal Invoice Generator!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
