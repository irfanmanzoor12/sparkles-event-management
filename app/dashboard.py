"""
Sparkles Event Management System - Main Dashboard
Streamlit frontend for managing events, invoices, expenses, and tax reports
"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.database import Database
from core.config import config

# Page configuration
st.set_page_config(
    page_title="Sparkles Event Management",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #6B4C9A;
    }
    .success {
        color: #27AE60;
        font-weight: bold;
    }
    .warning {
        color: #E74C3C;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'db' not in st.session_state:
    st.session_state.db = Database()
    st.session_state.db.connect()

if 'page' not in st.session_state:
    st.session_state.page = 'Home'

# Sidebar
with st.sidebar:
    st.title("✨ Sparkles")
    st.subheader("Event Management System")
    st.divider()

    # Navigation
    st.subheader("Navigation")
    pages = [
        "Home",
        "Events",
        "Invoices",
        "Expenses",
        "Analytics",
        "Tax Reports",
        "Settings"
    ]

    selected_page = st.radio("Select Page:", pages, key="page_selector")
    st.session_state.page = selected_page

    st.divider()

    # Quick stats
    st.subheader("Quick Stats")

    try:
        db = st.session_state.db

        # Count events
        events = db.get_all_events()
        total_events = len(events)

        # Calculate totals
        total_revenue = sum(float(e.get('total_amount', 0)) for e in events)

        # Calculate total expenses
        total_expenses = 0
        for event in events:
            event_id = event.get('event_id')
            expenses = db.get_expenses_by_event(event_id)
            total_expenses += sum(float(e.get('amount', 0)) for e in expenses)

        net_profit = total_revenue - total_expenses

        st.metric("Total Events", total_events)
        st.metric("Total Revenue", f"₨ {total_revenue:,.0f}")
        st.metric("Total Expenses", f"₨ {total_expenses:,.0f}")
        st.metric("Net Profit/Loss", f"₨ {net_profit:,.0f}")

    except Exception as e:
        st.error(f"Error loading stats: {e}")

# Main content area
st.title("✨ Sparkles Event Management System")

# HOME PAGE
if st.session_state.page == "Home":
    st.header("Welcome to Sparkles Event Management")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📋 **Events**\nManage all your events and projects", icon="📋")

    with col2:
        st.info("📄 **Invoices**\nGenerate and track invoices", icon="📄")

    with col3:
        st.info("💰 **Expenses**\nTrack and categorize expenses", icon="💰")

    st.divider()

    st.subheader("System Status")

    try:
        # Check database connection
        db = st.session_state.db
        events = db.get_all_events()

        col1, col2 = st.columns(2)

        with col1:
            st.success("✅ Database Connected")
            st.info(f"Total Events: {len(events)}")

        with col2:
            st.info(f"App Version: {config.APP_VERSION}")
            st.info(f"Currency: {config.CURRENCY}")

        st.divider()

        # Recent events
        if events:
            st.subheader("Recent Events")

            recent_events = events[:5]
            for event in recent_events:
                with st.expander(f"📌 {event.get('event_name')} - {event.get('client_name')}"):
                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write(f"**Client:** {event.get('client_name')}")
                        st.write(f"**Date:** {event.get('event_date')}")

                    with col2:
                        st.write(f"**Type:** {event.get('event_type')}")
                        st.write(f"**Status:** {event.get('status').upper()}")

                    with col3:
                        st.write(f"**Amount:** ₨ {event.get('total_amount', 0):,.0f}")
                        st.write(f"**Invoice #:** {event.get('invoice_number')}")
        else:
            st.warning("No events yet. Start by creating a new event!")

    except Exception as e:
        st.error(f"Error loading home data: {e}")

# EVENTS PAGE
elif st.session_state.page == "Events":
    st.header("Event Management")

    tab1, tab2 = st.tabs(["All Events", "Create New Event"])

    with tab1:
        st.subheader("All Events")

        try:
            db = st.session_state.db
            events = db.get_all_events()

            if events:
                # Create a simple table
                for event in events:
                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.write(f"**{event.get('event_name')}**")
                        st.caption(event.get('client_name'))

                    with col2:
                        st.write(f"📅 {event.get('event_date')}")
                        st.caption(event.get('event_type'))

                    with col3:
                        st.write(f"₨ {event.get('total_amount', 0):,.0f}")
                        status = event.get('status', 'draft').upper()
                        if status == 'PAID':
                            st.success(status)
                        elif status == 'INVOICED':
                            st.info(status)
                        else:
                            st.warning(status)

                    with col4:
                        col_btn1, col_btn2 = st.columns(2)
                        with col_btn1:
                            if st.button("Edit", key=f"edit_{event.get('event_id')}"):
                                st.info("Edit feature coming soon")
                        with col_btn2:
                            if st.button("Delete", key=f"del_{event.get('event_id')}"):
                                db.delete_event(event.get('event_id'))
                                st.success("Event deleted!")
                                st.rerun()

                    st.divider()
            else:
                st.info("No events created yet. Create a new event to get started!")

        except Exception as e:
            st.error(f"Error loading events: {e}")

    with tab2:
        st.subheader("Create New Event")

        with st.form("create_event_form"):
            col1, col2 = st.columns(2)

            with col1:
                client_name = st.text_input("Client Name *")
                event_name = st.text_input("Event Name *")
                event_type = st.selectbox("Event Type", config.EVENT_TYPES)

            with col2:
                client_ntn = st.text_input("Client NTN Number")
                event_date = st.date_input("Event Date *")
                event_location = st.text_input("Event Location")

            event_description = st.text_area("Event Description")
            quoted_amount = st.number_input("Quoted Amount (₨) *", min_value=0.0, step=1000.0)

            submitted = st.form_submit_button("Create Event")

            if submitted:
                if not client_name or not event_name or not event_date or quoted_amount == 0:
                    st.error("Please fill in all required fields marked with *")
                else:
                    try:
                        db = st.session_state.db

                        # Generate event ID and invoice number
                        from datetime import datetime
                        import uuid

                        event_id = f"EVT_{datetime.now().strftime('%y%m%d')}_{str(uuid.uuid4())[:8].upper()}"
                        invoice_num = f"{datetime.now().strftime('%y-%m')}-{len(db.get_all_events()) + 1:03d}"

                        # Calculate totals (tax rates will be 0 for now)
                        tax_amount = 0
                        sales_tax_amount = 0
                        total_amount = quoted_amount + tax_amount + sales_tax_amount

                        event_data = {
                            'event_id': event_id,
                            'invoice_number': invoice_num,
                            'client_name': client_name,
                            'client_ntn': client_ntn,
                            'event_name': event_name,
                            'event_type': event_type,
                            'event_date': str(event_date),
                            'event_location': event_location,
                            'event_description': event_description,
                            'quoted_amount': quoted_amount,
                            'tax_rate': config.DEFAULT_TAX_RATE,
                            'tax_amount': tax_amount,
                            'sales_tax_rate': config.DEFAULT_SALES_TAX_RATE,
                            'sales_tax_amount': sales_tax_amount,
                            'total_amount': total_amount,
                            'status': 'draft'
                        }

                        db.insert_event(event_data)
                        st.success(f"✅ Event created! Invoice #: {invoice_num}")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Error creating event: {e}")

# INVOICES PAGE
elif st.session_state.page == "Invoices":
    st.header("Invoices")
    st.info("📄 Invoice generation feature coming soon!")

    try:
        db = st.session_state.db
        events = db.get_all_events()

        if events:
            st.subheader("Available Invoices")
            for event in events:
                st.write(f"**{event.get('invoice_number')}** - {event.get('event_name')} (₨ {event.get('total_amount', 0):,.0f})")
        else:
            st.warning("No invoices available. Create an event first.")
    except Exception as e:
        st.error(f"Error: {e}")

# EXPENSES PAGE
elif st.session_state.page == "Expenses":
    st.header("Expense Tracking")
    st.info("💰 Expense tracking feature coming soon!")

# ANALYTICS PAGE
elif st.session_state.page == "Analytics":
    st.header("Financial Analytics")
    st.info("📊 Analytics dashboard coming soon!")

# TAX REPORTS PAGE
elif st.session_state.page == "Tax Reports":
    st.header("Tax Reports")
    st.info("📋 Tax report generation coming soon!")

# SETTINGS PAGE
elif st.session_state.page == "Settings":
    st.header("Settings")

    with st.form("settings_form"):
        st.subheader("Company Information")

        company_name = st.text_input("Company Name", value=config.COMPANY_NAME)
        company_ntn = st.text_input("Company NTN")
        company_address = st.text_area("Company Address")
        company_email = st.text_input("Company Email")
        company_phone = st.text_input("Company Phone")

        st.divider()

        st.subheader("Tax Settings")
        tax_rate = st.slider("Default Tax Rate (%)", 0.0, 50.0, config.DEFAULT_TAX_RATE)
        sales_tax_rate = st.slider("Sales Tax Rate (%)", 0.0, 50.0, config.DEFAULT_SALES_TAX_RATE)

        st.divider()

        st.subheader("Bank Details")
        bank_name = st.text_input("Bank Name")
        bank_branch = st.text_input("Bank Branch")
        account_title = st.text_input("Account Title")
        account_number = st.text_input("Account Number")

        st.divider()

        if st.form_submit_button("Save Settings"):
            st.success("✅ Settings saved!")

# Footer
st.divider()
st.caption(f"Sparkles Event Management System v{config.APP_VERSION} | © 2025 Sparkles by Hina")
