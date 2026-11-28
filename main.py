
from datetime import datetime
import traceback

import product_engine
import research_engine


def start_system():
    print("=" * 50)
    print("       AI BUSINESS AUTOMATION SYSTEM")
    print("=" * 50)
    print(f"System started: {datetime.now()}")
    print("Status: Initializing")
    print("=" * 50)

    try:
        print("\n[1/2] Creating product catalog...")
        product_engine.create_product_catalog()

        print("\n[2/2] Running product research...")
        research_engine.rank_products()

        print("\n" + "=" * 50)
        print("SYSTEM EXECUTION COMPLETE")
        print("=" * 50)

    except Exception:
        print("\nSYSTEM ERROR:")
        traceback.print_exc()


if __name__ == "__main__":
    start_system()