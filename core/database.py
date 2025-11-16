"""Database Management for Sparkles Event Management System"""

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any
import json
from .config import config

class Database:
    """SQLite Database Manager"""

    def __init__(self, db_path: str = None):
        """Initialize database connection"""
        self.db_path = db_path or str(config.DATABASE_PATH)
        self.connection = None

    def connect(self):
        """Create database connection"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            print(f"Connected to database: {self.db_path}")
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            raise

    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("Database connection closed")

    def execute(self, query: str, params: tuple = None) -> sqlite3.Cursor:
        """Execute a database query"""
        if not self.connection:
            self.connect()
        cursor = self.connection.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor

    def commit(self):
        """Commit database changes"""
        if self.connection:
            self.connection.commit()

    def rollback(self):
        """Rollback database changes"""
        if self.connection:
            self.connection.rollback()

    def init_database(self):
        """Initialize database schema"""
        print("Initializing database...")

        # Events Table
        self.execute("""
        CREATE TABLE IF NOT EXISTS events (
            event_id TEXT PRIMARY KEY,
            invoice_number TEXT UNIQUE,
            client_name TEXT NOT NULL,
            client_ntn TEXT,
            client_address TEXT,
            event_name TEXT NOT NULL,
            event_type TEXT,
            event_date DATE NOT NULL,
            event_location TEXT,
            event_description TEXT,
            quoted_amount REAL NOT NULL,
            tax_rate REAL DEFAULT 0,
            tax_amount REAL DEFAULT 0,
            sales_tax_rate REAL DEFAULT 0,
            sales_tax_amount REAL DEFAULT 0,
            total_amount REAL NOT NULL,
            services_breakdown TEXT,
            status TEXT DEFAULT 'draft',
            payment_received REAL DEFAULT 0,
            payment_date DATE,
            invoice_file_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # Expenses Table
        self.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            expense_id TEXT PRIMARY KEY,
            event_id TEXT NOT NULL,
            expense_date DATE NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            payment_method TEXT,
            receipt_file_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events(event_id)
        )
        """)

        # Company Settings Table
        self.execute("""
        CREATE TABLE IF NOT EXISTS company_settings (
            setting_id INTEGER PRIMARY KEY,
            company_name TEXT,
            company_ntn TEXT,
            company_sntn TEXT,
            company_address TEXT,
            company_email TEXT,
            company_phone TEXT,
            bank_name TEXT,
            bank_branch TEXT,
            account_title TEXT,
            account_number TEXT,
            ifsc_code TEXT,
            currency TEXT DEFAULT 'PKR',
            default_tax_rate REAL DEFAULT 0,
            default_sales_tax_rate REAL DEFAULT 0,
            logo_path TEXT,
            invoice_note TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.commit()
        print("Database initialized successfully")

    def insert_event(self, event_data: Dict[str, Any]) -> str:
        """Insert new event"""
        query = """
        INSERT INTO events (
            event_id, invoice_number, client_name, client_ntn, client_address,
            event_name, event_type, event_date, event_location, event_description,
            quoted_amount, tax_rate, tax_amount, sales_tax_rate, sales_tax_amount,
            total_amount, services_breakdown, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            event_data.get('event_id'),
            event_data.get('invoice_number'),
            event_data.get('client_name'),
            event_data.get('client_ntn'),
            event_data.get('client_address'),
            event_data.get('event_name'),
            event_data.get('event_type'),
            event_data.get('event_date'),
            event_data.get('event_location'),
            event_data.get('event_description'),
            event_data.get('quoted_amount'),
            event_data.get('tax_rate', 0),
            event_data.get('tax_amount', 0),
            event_data.get('sales_tax_rate', 0),
            event_data.get('sales_tax_amount', 0),
            event_data.get('total_amount'),
            json.dumps(event_data.get('services_breakdown', {})),
            event_data.get('status', 'draft')
        )
        self.execute(query, params)
        self.commit()
        return event_data.get('event_id')

    def get_event(self, event_id: str) -> Dict:
        """Get event by ID"""
        cursor = self.execute("SELECT * FROM events WHERE event_id = ?", (event_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None

    def get_all_events(self) -> List[Dict]:
        """Get all events"""
        cursor = self.execute("SELECT * FROM events ORDER BY created_at DESC")
        return [dict(row) for row in cursor.fetchall()]

    def get_events_by_status(self, status: str) -> List[Dict]:
        """Get events by status"""
        cursor = self.execute("SELECT * FROM events WHERE status = ? ORDER BY created_at DESC", (status,))
        return [dict(row) for row in cursor.fetchall()]

    def update_event(self, event_id: str, update_data: Dict[str, Any]):
        """Update event"""
        update_data['updated_at'] = datetime.now().isoformat()

        set_clause = ", ".join([f"{k} = ?" for k in update_data.keys()])
        params = list(update_data.values()) + [event_id]

        query = f"UPDATE events SET {set_clause} WHERE event_id = ?"
        self.execute(query, tuple(params))
        self.commit()

    def insert_expense(self, expense_data: Dict[str, Any]) -> str:
        """Insert new expense"""
        query = """
        INSERT INTO expenses (
            expense_id, event_id, expense_date, category, amount,
            description, payment_method, receipt_file_path
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            expense_data.get('expense_id'),
            expense_data.get('event_id'),
            expense_data.get('expense_date'),
            expense_data.get('category'),
            expense_data.get('amount'),
            expense_data.get('description'),
            expense_data.get('payment_method'),
            expense_data.get('receipt_file_path')
        )
        self.execute(query, params)
        self.commit()
        return expense_data.get('expense_id')

    def get_expenses_by_event(self, event_id: str) -> List[Dict]:
        """Get all expenses for an event"""
        cursor = self.execute(
            "SELECT * FROM expenses WHERE event_id = ? ORDER BY expense_date DESC",
            (event_id,)
        )
        return [dict(row) for row in cursor.fetchall()]

    def get_total_expenses_by_event(self, event_id: str) -> float:
        """Get total expenses for an event"""
        cursor = self.execute(
            "SELECT SUM(amount) as total FROM expenses WHERE event_id = ?",
            (event_id,)
        )
        row = cursor.fetchone()
        return row['total'] or 0.0 if row else 0.0

    def delete_event(self, event_id: str):
        """Delete event and related expenses"""
        # Delete expenses first (foreign key)
        self.execute("DELETE FROM expenses WHERE event_id = ?", (event_id,))
        # Delete event
        self.execute("DELETE FROM events WHERE event_id = ?", (event_id,))
        self.commit()

    def delete_expense(self, expense_id: str):
        """Delete expense"""
        self.execute("DELETE FROM expenses WHERE expense_id = ?", (expense_id,))
        self.commit()

    def save_company_settings(self, settings: Dict[str, Any]):
        """Save company settings"""
        # Check if settings already exist
        cursor = self.execute("SELECT setting_id FROM company_settings LIMIT 1")
        if cursor.fetchone():
            # Update existing
            set_clause = ", ".join([f"{k} = ?" for k in settings.keys()])
            params = list(settings.values()) + [1]
            query = f"UPDATE company_settings SET {set_clause} WHERE setting_id = 1"
            self.execute(query, tuple(params))
        else:
            # Insert new
            settings['setting_id'] = 1
            keys = ", ".join(settings.keys())
            placeholders = ", ".join(["?" for _ in settings.values()])
            query = f"INSERT INTO company_settings ({keys}) VALUES ({placeholders})"
            self.execute(query, tuple(settings.values()))

        self.commit()

    def get_company_settings(self) -> Dict:
        """Get company settings"""
        cursor = self.execute("SELECT * FROM company_settings LIMIT 1")
        row = cursor.fetchone()
        return dict(row) if row else {}

# Create database instance
db = Database()
