"""Configuration Management for Sparkles Event Management System"""

import os
from pathlib import Path

# Load environment variables if available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not installed, use environment variables directly

class Config:
    """Application Configuration"""

    # App Settings
    APP_NAME = "Sparkles Event Management System"
    APP_VERSION = "1.0.0-dev"
    DEBUG = os.getenv("DEBUG", "False") == "True"

    # Database
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"
    DATA_DIR.mkdir(exist_ok=True)
    DATABASE_PATH = os.getenv("DATABASE_PATH", str(DATA_DIR / "events.db"))

    # File Storage
    INVOICE_STORAGE_PATH = BASE_DIR / "invoices"
    RECEIPT_STORAGE_PATH = BASE_DIR / "receipts"
    REPORT_STORAGE_PATH = BASE_DIR / "reports"
    EXPORT_STORAGE_PATH = BASE_DIR / "exports"

    # Create directories if they don't exist
    INVOICE_STORAGE_PATH.mkdir(exist_ok=True)
    RECEIPT_STORAGE_PATH.mkdir(exist_ok=True)
    REPORT_STORAGE_PATH.mkdir(exist_ok=True)
    EXPORT_STORAGE_PATH.mkdir(exist_ok=True)

    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # Default Company Settings
    COMPANY_NAME = "Sparkles by Hina"
    COMPANY_NTN = ""  # Will be set in settings page
    COMPANY_SNTN = ""
    COMPANY_ADDRESS = ""
    COMPANY_EMAIL = ""
    COMPANY_PHONE = ""

    # Bank Details
    BANK_NAME = ""
    BANK_BRANCH = ""
    ACCOUNT_TITLE = ""
    ACCOUNT_NUMBER = ""
    IFSC_CODE = ""

    # Tax Settings
    DEFAULT_TAX_RATE = 0.0  # Default 0%, will be configured in settings
    DEFAULT_SALES_TAX_RATE = 0.0
    CURRENCY = "PKR"

    # Invoice Settings
    INVOICE_NOTE = "APPLICABLE TAXES ARE INCLUDED IN THE INVOICE."
    INVOICE_LOGO_PATH = None

    # Expense Categories
    EXPENSE_CATEGORIES = [
        "Venue",
        "Catering",
        "Decoration",
        "Transport",
        "Staffing",
        "Equipment",
        "Other"
    ]

    # Event Types
    EVENT_TYPES = [
        "Wedding",
        "Corporate Event",
        "Birthday Party",
        "Anniversary",
        "Engagement",
        "Mehndi",
        "Walima",
        "Baraat",
        "Other"
    ]

    # Payment Methods
    PAYMENT_METHODS = [
        "Bank Transfer",
        "Cash",
        "Cheque",
        "Credit Card",
        "Other"
    ]

    # Budget Alert Threshold (trigger alert if profit margin below this)
    PROFIT_MARGIN_ALERT_THRESHOLD = 10.0  # 10%

    # Pagination
    ITEMS_PER_PAGE = 10

    @classmethod
    def get_all_settings(cls):
        """Return all configuration settings as dictionary"""
        return {
            "app_name": cls.APP_NAME,
            "app_version": cls.APP_VERSION,
            "database_path": cls.DATABASE_PATH,
            "company_name": cls.COMPANY_NAME,
            "currency": cls.CURRENCY,
            "default_tax_rate": cls.DEFAULT_TAX_RATE,
            "default_sales_tax_rate": cls.DEFAULT_SALES_TAX_RATE,
            "expense_categories": cls.EXPENSE_CATEGORIES,
            "event_types": cls.EVENT_TYPES,
            "payment_methods": cls.PAYMENT_METHODS,
            "profit_margin_alert_threshold": cls.PROFIT_MARGIN_ALERT_THRESHOLD,
        }


# Create default config instance
config = Config()
