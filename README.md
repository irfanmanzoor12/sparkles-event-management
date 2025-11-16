# Sparkles Event Management System (SEMS)

An agentic system for automating event organization, invoicing, expense tracking, and tax reporting.

**Business:** Sparkles by Hina
**Status:** Under Development (Phase 1)

## Quick Start

### Prerequisites
- Python 3.9+
- OpenAI API key (or local Ollama for free LLM)
- Git

### Installation

```bash
# Clone repository
git clone https://github.com/irfanmanzoor12/sparkles-event-management.git
cd sparkles-event-management

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Streamlit dashboard
streamlit run app/dashboard.py
```

### Configuration

1. Create `.env` file:
```
OPENAI_API_KEY=your_api_key_here
DATABASE_PATH=./data/events.db
INVOICE_STORAGE_PATH=./invoices/
```

2. Run initialization:
```bash
python scripts/init_db.py
```

## Project Structure

```
sparkles-event-management/
├── SYSTEM_SPECIFICATION.md      # Complete system specification
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore rules
│
├── app/
│   ├── __init__.py
│   ├── dashboard.py             # Streamlit main app
│   ├── pages/
│   │   ├── home.py
│   │   ├── events.py
│   │   ├── invoices.py
│   │   ├── expenses.py
│   │   ├── analytics.py
│   │   ├── tax_reports.py
│   │   └── settings.py
│   │
│   └── components/
│       ├── sidebar.py
│       ├── event_form.py
│       ├── expense_form.py
│       └── alerts.py
│
├── agents/
│   ├── __init__.py
│   ├── data_extraction_agent.py    # Data Extraction Agent
│   ├── invoice_generation_agent.py # Invoice Generation Agent
│   ├── expense_tracking_agent.py   # Expense Tracking Agent
│   ├── budget_analysis_agent.py    # Budget Analysis Agent
│   └── tax_report_agent.py         # Tax Report Generation Agent
│
├── core/
│   ├── __init__.py
│   ├── database.py                 # SQLite database manager
│   ├── models.py                   # Data models (Event, Expense, etc.)
│   └── config.py                   # Configuration management
│
├── utils/
│   ├── __init__.py
│   ├── invoice_generator.py        # Word/PDF generation
│   ├── validators.py               # Input validation
│   ├── formatters.py               # Data formatting
│   └── file_manager.py             # File operations
│
├── scripts/
│   ├── init_db.py                  # Initialize database
│   ├── sample_data.py              # Generate test data
│   └── backup_db.py                # Database backup utility
│
├── tests/
│   ├── __init__.py
│   ├── test_agents.py
│   ├── test_database.py
│   └── test_invoice_generation.py
│
├── data/
│   ├── events.db                   # SQLite database (git ignored)
│   └── templates/
│       └── invoice_template.docx   # Invoice template
│
├── invoices/                       # Generated invoices (git ignored)
├── receipts/                       # Expense receipts (git ignored)
├── reports/                        # Tax reports (git ignored)
└── exports/                        # Data exports (git ignored)
```

## Technology Stack

- **Backend:** Python 3.9+
- **Agents:** OpenAI Agents SDK, ChainKit
- **Frontend:** Streamlit
- **Database:** SQLite
- **Document Generation:** python-docx, ReportLab
- **Deployment:** Vercel + Streamlit Cloud

## Features

### Phase 1 (Current)
- [x] System specification
- [ ] Project setup
- [ ] Database schema
- [ ] Data Extraction Agent
- [ ] Invoice Generation Agent
- [ ] Basic Streamlit dashboard

### Phase 2
- [ ] Expense Tracking Agent
- [ ] Budget Analysis Agent
- [ ] Financial analytics dashboard

### Phase 3
- [ ] Tax Report Generation Agent
- [ ] Year-end reporting
- [ ] Export functionality

### Phase 4+
- [ ] WhatsApp integration
- [ ] Email automation
- [ ] Multi-user support
- [ ] Cloud deployment

## Deployment

### Vercel Deployment
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel
```

### Streamlit Cloud Deployment
1. Push to GitHub
2. Go to https://streamlit.io/cloud
3. Connect GitHub repo
4. Deploy automatically

## Configuration & Settings

All configuration is in `core/config.py`:
- Company details
- Tax rates
- Expense categories
- Invoice template settings
- API keys (via environment variables)

## Database

SQLite database with tables:
- `events` - Event/project records
- `expenses` - Expense tracking
- `company_settings` - Configuration

See `SYSTEM_SPECIFICATION.md` for full schema.

## API Endpoints (Vercel Serverless)

```
POST /api/events/create          - Create new event
GET  /api/events/{id}            - Get event details
POST /api/invoices/generate      - Generate invoice
POST /api/expenses/add           - Add expense
GET  /api/reports/financial      - Get financial report
GET  /api/reports/tax            - Generate tax report
```

## Contributing

1. Create a branch: `git checkout -b feature/your-feature`
2. Make changes
3. Test locally: `pytest`
4. Push: `git push origin feature/your-feature`
5. Create Pull Request on GitHub

## License

Private Project - Sparkles by Hina

## Support

For issues or questions, contact: irfanmanzoor12@github.com

## Roadmap

**November 2025:** Phase 1 foundation
**December 2025:** Phase 2 expense tracking
**January 2026:** Phase 3 tax reporting
**February 2026:** Live deployment

---

**Last Updated:** November 16, 2025
**Version:** 1.0-dev
**Status:** Under Development
