"""Initialize Database for Sparkles Event Management System"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.database import Database
from core.config import config

def init_database():
    """Initialize the database with schema"""
    print("=" * 60)
    print("Sparkles Event Management System - Database Initialization")
    print("=" * 60)

    db = Database()
    db.connect()

    try:
        db.init_database()
        print("\n✓ Database initialized successfully!")
        print(f"✓ Database location: {config.DATABASE_PATH}")
        print("\nDirectory structure created:")
        print(f"  ✓ Invoices: {config.INVOICE_STORAGE_PATH}")
        print(f"  ✓ Receipts: {config.RECEIPT_STORAGE_PATH}")
        print(f"  ✓ Reports: {config.REPORT_STORAGE_PATH}")
        print(f"  ✓ Exports: {config.EXPORT_STORAGE_PATH}")

        print("\nDefault Configuration:")
        print(f"  ✓ Company Name: {config.COMPANY_NAME}")
        print(f"  ✓ Currency: {config.CURRENCY}")
        print(f"  ✓ Default Tax Rate: {config.DEFAULT_TAX_RATE}%")
        print(f"  ✓ Default Sales Tax Rate: {config.DEFAULT_SALES_TAX_RATE}%")

        print("\nEvent Categories:")
        for event_type in config.EVENT_TYPES:
            print(f"  ✓ {event_type}")

        print("\nExpense Categories:")
        for category in config.EXPENSE_CATEGORIES:
            print(f"  ✓ {category}")

        print("\n" + "=" * 60)
        print("Database is ready to use!")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error initializing database: {e}")
        sys.exit(1)

    finally:
        db.disconnect()

if __name__ == "__main__":
    init_database()
