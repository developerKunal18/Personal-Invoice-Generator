
# Personal Invoice Generator

A Python-based invoice management application that creates customer invoices, calculates totals and taxes, tracks payments, and generates professional PDF invoices.

## Features

- Create customer invoices.
- Add multiple products and services.
- Automatically calculate subtotal.
- Calculate tax percentage.
- Calculate grand total.
- Generate unique invoice numbers.
- Generate PDF invoices.
- Search invoices.
- View paid and unpaid invoices.
- Update payment status.
- Delete invoices.
- View invoice statistics.
- Store records using JSON.

## Technologies Used

- Python
- JSON
- ReportLab
- File Handling
- Object-Oriented Programming

## Project Structure

```text
Personal_Invoice_Generator/
│
├── main.py
├── invoice_manager.py
├── storage.py
├── pdf_generator.py
├── invoices.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Personal_Invoice_Generator.git
```

### 2. Open the project folder

```bash
cd Personal_Invoice_Generator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

## Sample Invoice

```text
Invoice Number: INV-0001
Customer: Rahul Sharma
Phone: 9876543210

Product: Laptop
Quantity: 1
Unit Price: Rs. 45000

Product: Mouse
Quantity: 2
Unit Price: Rs. 500

Subtotal: Rs. 46000
Tax: 18%
Tax Amount: Rs. 8280
Grand Total: Rs. 54280
Payment Status: Unpaid
```

## How to Use

1. Run the application.
2. Select Create Invoice.
3. Enter customer details.
4. Add products or services.
5. Enter quantity and unit price.
6. Enter the tax percentage.
7. Enter the due date.
8. The application calculates the invoice total.
9. A PDF invoice is generated automatically.
10. Manage payment status from the main menu.

## PDF Output

Generated invoices are saved inside:

```text
generated_invoices/
```

## Learning Objectives

- Understand Python OOP.
- Implement CRUD operations.
- Work with JSON files.
- Perform mathematical calculations.
- Generate PDF documents.
- Use external Python libraries.
- Handle file paths and exceptions.

## Future Improvements

- Add company logo and business details.
- Support GST CGST and SGST calculations.
- Add invoice discounts.
- Add customer management.
- Export invoice reports to Excel.
- Build a graphical interface using Tkinter.
- Develop a Django web version.

## Important Note

This is an educational invoice generator. Its percentage-based tax calculation is not a complete GST-compliant billing system. Verify applicable tax rules before using invoices for actual business transactions.

## Author

Python Developer

## License

Created for educational and learning purposes.
