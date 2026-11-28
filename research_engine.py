import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent

INPUT_FILE = BASE_DIR / "product_research_queue.csv"
OUTPUT_FILE = BASE_DIR / "product_opportunity_ranked.csv"

WEIGHTS = {
    "demand_score": 0.35,
    "competition_score": 0.25,
    "profit_score": 0.25,
    "buyer_intent_score": 0.15
}


def calculate_score(product):
    scores = {}

    for field in WEIGHTS:
        try:
            value = float(product.get(field, ""))
        except (ValueError, TypeError):
            return None

        if not 1 <= value <= 10:
            return None

        scores[field] = value

    total = sum(
        scores[field] * weight
        for field, weight in WEIGHTS.items()
    )

    return round(total * 10, 1)


def rank_products():
    if not INPUT_FILE.exists():
        print("ERROR: Research queue not found.")
        return

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        products = list(reader)
        fields = list(reader.fieldnames or [])

    for column in ["opportunity_score", "research_status"]:
        if column not in fields:
            fields.append(column)      

    if not products:
        print("ERROR: No products found.")
        return

    for product in products:
        product["opportunity_score"] = calculate_score(product)

        if product["opportunity_score"] is None:
            product["research_status"] = "NOT RESEARCHED"
        else:
            product["research_status"] = "SCORED"

    products.sort(
        key=lambda p: (
            p["opportunity_score"] is not None,
            p["opportunity_score"] or 0
        ),
        reverse=True
    )

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(products)

    scored = sum(
        p["opportunity_score"] is not None
        for p in products
    )

    print("=" * 45)
    print("PRODUCT OPPORTUNITY SCORING ENGINE")
    print("=" * 45)
    print(f"Products analyzed: {len(products)}")
    print(f"Products scored: {scored}")
    print(f"Awaiting research: {len(products) - scored}")
    print(f"Results saved: {OUTPUT_FILE}")
    print("Status: SUCCESS")
    print("=" * 45)


if __name__ == "__main__":
    rank_products()