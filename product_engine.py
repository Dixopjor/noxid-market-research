
import csv
from pathlib import Path
from datetime import datetime

PRODUCTS = [
    ("Baby & Parenting", "Baby milestone cards", "Digital printable", 7.99),
    ("Baby & Parenting", "Baby daily routine planner", "Digital planner", 5.99),
    ("Moms", "New mom organization planner", "Digital planner", 8.99),
    ("Moms", "Family meal planning bundle", "Printable bundle", 6.99),
    ("Women", "Self-care planner", "Digital planner", 7.99),
    ("Women", "Personal goal-setting workbook", "Digital workbook", 8.99),
    ("Home", "Home cleaning checklist bundle", "Printable bundle", 5.99),
    ("Home", "Home organization planner", "Digital planner", 7.99),
    ("Weddings", "Wedding planning checklist", "Printable", 6.99),
    ("Weddings", "Wedding budget planner", "Digital spreadsheet", 8.99),
    ("Kids", "Kids activity worksheets", "Printable bundle", 5.99),
    ("Kids", "Chore chart collection", "Printable bundle", 4.99),
    ("Wall Art", "Minimalist motivational wall art", "Digital download", 4.99),
    ("Wall Art", "Nursery wall art collection", "Digital download", 6.99),
    ("Business", "Small business expense tracker", "Digital spreadsheet", 9.99),
    ("Business", "Social media content planner", "Digital planner", 8.99),
    ("Holidays", "Christmas planning bundle", "Printable bundle", 7.99),
    ("Holidays", "Halloween party planner", "Printable", 5.99),
    ("Hobbies", "Gardening journal", "Digital journal", 6.99),
    ("Hobbies", "Reading tracker and book journal", "Digital journal", 5.99),
]

def create_product_catalog():
    output_file = Path("product_catalog.csv")

    columns = [
        "product_id",
        "category",
        "product_name",
        "product_type",
        "suggested_price",
        "status",
        "research_notes",
        "created_at",
    ]

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

        for number, product in enumerate(PRODUCTS, start=1):
            category, name, product_type, price = product

            writer.writerow({
                "product_id": f"DP-{number:04d}",
                "category": category,
                "product_name": name,
                "product_type": product_type,
                "suggested_price": price,
                "status": "IDEA",
                "research_notes": "",
                "created_at": datetime.now().strftime("%Y-%m-%d"),
            })

    print("=" * 45)
    print("DIGITAL PRODUCT ENGINE")
    print("=" * 45)
    print(f"Products created: {len(PRODUCTS)}")
    print(f"Catalog saved to: {output_file.resolve()}")
    print("Status: SUCCESS")

if __name__ == "__main__":
    create_product_catalog()