# Sparkles by Hina - Event Organization Agentic System
## System Specification Document (Spec Kit Plus)

**Project Name:** Sparkles Event Management System (SEMS)
**Organization:** Sparkles by Hina
**Date:** November 2025
**Version:** 1.0

---

## 1. EXECUTIVE SUMMARY

**Problem Statement:**
Sparkles by Hina is an event organizer handling multiple event types (weddings, corporate events, parties, etc.). Currently:
- No invoices generated at time of event booking
- No budget tracking or expense management
- No real-time profit/loss visibility
- At year-end, only bank statements available for tax accountant (incomplete records)
- Manual, repetitive, error-prone processes

**Solution:**
An agentic system that automatically:
1. Captures event details when bookings are made
2. Generates professional invoices (Word + PDF) in company format
3. Tracks all expenses and categorizes them
4. Calculates real-time profit/loss per event
5. Compiles tax-ready reports at year-end with complete documentation

**Expected Outcomes:**
- ✅ Invoices created within minutes of event booking
- ✅ Complete financial visibility for each event
- ✅ Tax reports ready for accountant (not just bank statements)
- ✅ 80% reduction in manual paperwork
- ✅ Clear understanding of profitable vs unprofitable events

---

## 2. SYSTEM OVERVIEW

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                          │
│        Streamlit Dashboard (Web-based, simple, free)             │
├─────────────────────────────────────────────────────────────────┤
│                    AGENT ORCHESTRATION LAYER                     │
│   OpenAI Agents SDK + ChainKit (Multi-agent coordination)        │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐   │
│  │  Data Extraction │  │    Invoice Gen   │  │   Expense    │   │
│  │      Agent       │  │      Agent       │  │    Tracking  │   │
│  │                  │  │                  │  │     Agent    │   │
│  └──────────────────┘  └──────────────────┘  └──────────────┘   │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐                     │
│  │  Budget Analysis │  │   Tax Report     │                     │
│  │      Agent       │  │   Generation     │                     │
│  │                  │  │      Agent       │                     │
│  └──────────────────┘  └──────────────────┘                     │
├─────────────────────────────────────────────────────────────────┤
│                    DATA PERSISTENCE LAYER                        │
│             SQLite Database + File Storage                       │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐   │
│  │   Events DB      │  │   Invoices       │  │  Tax Reports │   │
│  │   (local .db)    │  │   (Word/PDF)     │  │   (PDF/Excel)│   │
│  └──────────────────┘  └──────────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Data Flow

```
Event Booking Input
    ↓ (Streamlit Form)
    ↓
Data Extraction Agent
    ├─ Validates event details
    ├─ Assigns invoice number
    └─ Stores in SQLite → "events" table
    ↓
Invoice Generation Agent
    ├─ Retrieves event data from database
    ├─ Applies invoice template
    ├─ Calculates: subtotal, tax, sales tax, total
    └─ Generates: .docx + .pdf files → Local storage
    ↓
User Reviews & Approves in Dashboard
    ↓
Payment & Expense Tracking
    ├─ Record expenses as incurred
    ├─ Categorize: venue, catering, decoration, transport, etc.
    └─ Update SQLite → "expenses" table
    ↓
Budget Analysis Agent (Continuous)
    ├─ Calculates: Revenue - Expenses = Net Profit/Loss
    ├─ Sends alerts if trending toward loss
    └─ Updates dashboard with real-time metrics
    ↓
Year-End Tax Report Agent
    ├─ Queries all events, invoices, expenses, payments
    ├─ Compiles: Monthly/quarterly breakdown
    ├─ Generates: Tax-ready PDF report
    └─ Ready for accountant (complete documentation)
```

---

## 3. FUNCTIONAL REQUIREMENTS

### 3.1 Agent Specifications

#### **Agent 1: Data Extraction Agent**

**Purpose:** Capture event details from various sources and structure them

**Inputs:**
- Event booking details (from dashboard form)
- Event type (wedding, corporate, party, etc.)
- Client name, contact, NTN number
- Event date, location
- Services description
- Quoted amount

**Processing:**
- Validate all required fields
- Auto-generate invoice number (format: YY-MM-XXX, e.g., 25-11-001)
- Assign unique event ID
- Check for duplicate bookings

**Outputs:**
- Structured event record
- Invoice number
- Stored in SQLite → `events` table
- Status: "Draft"

**Failure Handling:**
- Flag missing required fields
- Alert if duplicate detected
- Store in "draft" status for manual review

---

#### **Agent 2: Invoice Generation Agent**

**Purpose:** Create professional invoices in company format

**Inputs:**
- Event data from SQLite
- Company logo (if available)
- Invoice template format (based on Sparkles by Hina's existing invoice)
- Tax rate (configurable, default: 0% initially)
- Sales tax rate (configurable, default: 0% initially)

**Processing:**
- Load event details from database
- Apply invoice template with:
  - Client details (Name, NTN, Address)
  - Company details (Name, NTN, Address, Bank details)
  - Invoice number & date
  - Project/Event name & description
  - Services breakdown
  - Amount, Tax amount, Sales tax amount, Total
  - Payment instructions
  - Notes (if any)
- Generate Word (.docx) file
- Convert to PDF

**Outputs:**
- Invoice Word file: `INV_25-11-001_ClientName.docx`
- Invoice PDF file: `INV_25-11-001_ClientName.pdf`
- Stored in: `/invoices/` folder
- SQLite update: Status = "Invoiced"

**Constraints:**
- No external API calls (use python-docx for Word generation)
- No cost to generate (uses free Python libraries)
- Template must match Sparkles by Hina's invoice format

---

#### **Agent 3: Expense Tracking Agent**

**Purpose:** Record and categorize all project expenses

**Inputs:**
- Expense details (date, category, amount, description)
- Receipt files (optional)
- Event ID (which event this expense belongs to)
- Payment method (cash, cheque, bank transfer)

**Processing:**
- Validate expense entry
- Categorize: Venue, Catering, Decoration, Transport, Staffing, Equipment, Other
- Link to specific event
- Store receipt file (if uploaded)
- Update running total for event

**Outputs:**
- Expense record stored in SQLite → `expenses` table
- Updated expense total in `events` table
- Receipt filed in `/receipts/` folder

**Database Schema:**
```
expenses table:
  - expense_id (unique)
  - event_id (foreign key)
  - expense_date
  - category
  - amount
  - description
  - payment_method
  - receipt_file_path
  - created_at
```

---

#### **Agent 4: Budget Analysis Agent**

**Purpose:** Calculate profit/loss and provide real-time financial insights

**Inputs:**
- Event ID
- Query SQLite: event revenue, expenses, payments

**Processing:**
- Calculate: Total Revenue (invoiced amount)
- Calculate: Total Expenses (sum of all expenses for event)
- Calculate: Net Profit/Loss = Revenue - Expenses
- Calculate: Profit Margin % = (Net Profit / Revenue) * 100
- Check if trending toward loss
- Generate alerts if profit margin < threshold (configurable, default: 10%)

**Outputs:**
- Per-event financial summary:
  ```json
  {
    "event_id": "EVT_25_001",
    "event_name": "Smith Wedding",
    "revenue": 500000,
    "total_expenses": 450000,
    "net_profit": 50000,
    "profit_margin_percent": 10,
    "status": "profitable",
    "alerts": []
  }
  ```
- Dashboard displays: Revenue, Expenses, Net Profit, Profit Margin, Status
- Alert if expenses exceed 90% of revenue

---

#### **Agent 5: Tax Report Generation Agent**

**Purpose:** Compile year-end tax documentation for accountant

**Inputs:**
- Year (e.g., 2025)
- All events, invoices, expenses, payments for that year

**Processing:**
- Query SQLite for all records in year
- Group by month/quarter
- Calculate:
  - Total Income (sum of all invoiced amounts)
  - Total Expenses (sum of all expenses, grouped by category)
  - Net Profit/Loss
  - Tax liability (if tax rates provided)
- Generate report with:
  - Monthly breakdown
  - Expense category breakdown
  - List of all invoices (with amounts)
  - List of all expenses (with amounts)
  - Payment received status
  - Any discrepancies or missing documentation

**Outputs:**
- Tax Report PDF: `TAX_REPORT_2025.pdf`
- Summary Excel: `TAX_SUMMARY_2025.xlsx`
- Complete documentation for accountant

---

### 3.2 User Interface Requirements (Streamlit Dashboard)

**Dashboard Pages:**

1. **Home/Dashboard**
   - Summary cards: Total Events, Total Revenue, Total Expenses, Net Profit
   - Chart: Revenue vs Expenses trend
   - Recent events list
   - Alerts & notifications

2. **Events Management**
   - List all events with status (Draft, Invoiced, Paid)
   - Create new event form
   - Edit event details
   - Generate/view invoice
   - Delete event (with confirmation)

3. **Invoices**
   - List all invoices
   - Download invoice (Word/PDF)
   - Resend invoice
   - Track invoice status (sent, paid, pending)

4. **Expenses**
   - List expenses by event
   - Add new expense form
   - Upload receipt
   - Filter by category/date
   - Delete expense

5. **Financial Analytics**
   - Profit/loss per event
   - Profitability chart
   - Expense category breakdown (pie chart)
   - Monthly revenue trend

6. **Tax Reports**
   - Generate year-end report
   - Download tax report (PDF/Excel)
   - View monthly breakdown
   - Export for accountant

7. **Settings**
   - Company details (Name, NTN, Address, Bank details)
   - Invoice template customization
   - Tax rate configuration
   - Sales tax rate configuration
   - Currency selection

---

## 4. DATA SCHEMA

### 4.1 SQLite Database Tables

**Table: events**
```sql
CREATE TABLE events (
  event_id TEXT PRIMARY KEY,
  invoice_number TEXT UNIQUE,
  client_name TEXT NOT NULL,
  client_ntn TEXT,
  client_address TEXT,
  event_name TEXT NOT NULL,
  event_type TEXT,  -- wedding, corporate, party, etc.
  event_date DATE NOT NULL,
  event_location TEXT,
  event_description TEXT,
  quoted_amount REAL NOT NULL,
  tax_rate REAL DEFAULT 0,
  tax_amount REAL DEFAULT 0,
  sales_tax_rate REAL DEFAULT 0,
  sales_tax_amount REAL DEFAULT 0,
  total_amount REAL NOT NULL,
  services_breakdown TEXT,  -- JSON or text
  status TEXT DEFAULT 'draft',  -- draft, invoiced, paid
  payment_received REAL DEFAULT 0,
  payment_date DATE,
  invoice_file_path TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Table: expenses**
```sql
CREATE TABLE expenses (
  expense_id TEXT PRIMARY KEY,
  event_id TEXT NOT NULL,
  expense_date DATE NOT NULL,
  category TEXT NOT NULL,  -- venue, catering, decoration, transport, staffing, equipment, other
  amount REAL NOT NULL,
  description TEXT,
  payment_method TEXT,  -- cash, cheque, bank_transfer
  receipt_file_path TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (event_id) REFERENCES events(event_id)
);
```

**Table: company_settings**
```sql
CREATE TABLE company_settings (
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
);
```

---

## 5. TECHNICAL STACK

| Component | Technology | Cost | Notes |
|-----------|-----------|------|-------|
| Agent Framework | OpenAI Agents SDK | Free (if using local LLM) or Pay-per-use | Multi-agent orchestration |
| Agent Builder | OpenAI Agent Builder | Free | Visual agent creation |
| Workflow Orchestration | ChainKit | Free | Chain agent operations |
| Database | SQLite | Free | Built into Python |
| Frontend | Streamlit | Free | Web dashboard |
| Document Generation | python-docx | Free | Word file generation |
| PDF Generation | ReportLab/WeasyPrint | Free | PDF conversion |
| Language | Python 3.9+ | Free | Backend logic |
| LLM | Ollama (Local) or GPT-4o Mini | Free / ~$0.0001 per call | For data extraction/analysis |

---

## 6. IMPLEMENTATION PHASES

### Phase 1: Foundation (Week 1)
- [ ] Set up project structure
- [ ] Initialize SQLite database
- [ ] Create Streamlit app skeleton
- [ ] Set up OpenAI Agents SDK

### Phase 2: Core Agents (Week 2-3)
- [ ] Build Data Extraction Agent
- [ ] Build Invoice Generation Agent
- [ ] Test invoice generation with sample data

### Phase 3: Financial Tracking (Week 4)
- [ ] Build Expense Tracking Agent
- [ ] Build Budget Analysis Agent
- [ ] Create Streamlit UI for expenses

### Phase 4: Advanced Features (Week 5)
- [ ] Build Tax Report Generation Agent
- [ ] Complete Streamlit dashboard
- [ ] Add settings/configuration UI

### Phase 5: Testing & Deployment (Week 6)
- [ ] End-to-end testing
- [ ] Performance optimization
- [ ] User training
- [ ] Live deployment

---

## 7. SUCCESS CRITERIA

✅ **Functional:**
- [ ] Create 5+ events and generate invoices successfully
- [ ] Track expenses for at least 2 events
- [ ] Dashboard shows correct profit/loss calculations
- [ ] Tax report generated correctly for a month
- [ ] All invoices match database records

✅ **Non-Functional:**
- [ ] System loads invoices in < 5 seconds
- [ ] Dashboard responds in < 3 seconds
- [ ] SQLite database handles 1000+ records smoothly
- [ ] No data loss or corruption

✅ **User Experience:**
- [ ] Streamlit dashboard is intuitive
- [ ] Event creation takes < 2 minutes
- [ ] Invoice generation is 1-click
- [ ] User can find any invoice/expense quickly

---

## 8. ASSUMPTIONS & CONSTRAINTS

**Assumptions:**
- Your friend will input events via dashboard (no WhatsApp automation initially)
- Tax rates will be configured manually (not dynamic)
- No multi-user/team access needed (single user: business owner)
- Invoices use the format from "Sparkles by Hina" existing template

**Constraints:**
- Limited OpenAI API credits → Use free/local LLMs where possible
- Windows-based setup (C:\Users\Irfan\Desktop\cloude\)
- No complex integrations initially (WhatsApp/email can be added later)

**Out of Scope (Phase 2+):**
- WhatsApp Business API integration
- Email automation
- Multi-user authentication
- Cloud deployment
- Real-time notifications

---

## 9. RISKS & MITIGATION

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Invoice template mismatch | Low | Start with simple template, iterate |
| Data loss in SQLite | High | Regular backups, export to CSV |
| Incorrect tax calculations | High | Validate with accountant, add error checks |
| User adoption | Medium | Simple UI, good documentation, training |
| API cost overruns | Medium | Use local LLMs, cache responses |

---

## 10. NEXT STEPS

1. **Approve this specification**
2. **Clarify any requirements** (especially invoice format details)
3. **Begin Phase 1: Foundation**
4. **Weekly check-ins** to validate progress

---

## APPENDIX: INVOICE TEMPLATE REFERENCE

Based on provided sample (Diamond Foam TVC Invoice):

```
┌─────────────────────────────────────┐
│     SPARKLES BY HINA LOGO           │
│                                      │
│     SALES TAX INVOICE                │
├─────────────────────────────────────┤
│ CLIENT NAME: [Client Name]    INV# XX-YYYY-ZZZ
│ NTN: [Client NTN]             Date: DD-MM-YYYY
│ ADDRESS: [Full Address]
│
│ PROJECT/EVENT: [Event Name]
│ ATTN: [Contact Person]
│
├─────────────────────────────────────┤
│ SERVICES BREAKDOWN:                 │
│ [Service 1]         Amount          │
│ [Service 2]         Amount          │
│ [Service 3]         Amount          │
│ ...                                  │
├─────────────────────────────────────┤
│ TOTAL COST:         [Amount]        │
│ ADD: Tax [X]%:      [Tax Amount]    │
│ ADD: Sales Tax [Y]%:[ST Amount]     │
├─────────────────────────────────────┤
│ TOTAL INVOICED:     [Total Amount]  │
│                                      │
│ PAYMENT DETAILS:                     │
│ Bank: [Bank Name]                    │
│ Branch: [Branch]                     │
│ Account: [Account Number]            │
│ IBAN: [IBAN]                         │
│                                      │
│ FOR: SPARKLES BY HINA               │
│ ___________________                  │
│ Authorized Signatory                │
└─────────────────────────────────────┘
```

---

**Specification Approved By:** _________________
**Date:** _________________
**Version:** 1.0
**Status:** Ready for Implementation

