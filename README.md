# ChillGuard AI
**AI-Powered Beverage Cooler Risk Prediction & Maintenance Management System**

> *Independent FMCG-inspired portfolio project. ChillGuard AI is not an official PepsiCo application and does not reproduce PepsiCo's confidential systems, branding, or internal workflows. AI risk outputs are experimental anomaly-based risk estimates on simulated sensor data.*

---

## Key Differentiating Contributions
1. **AI-Based Abnormal-Pattern Detection**: Scikit-learn Isolation Forest combined with transparent configurable rules (`NORMAL`, `WARNING`, `HIGH`).
2. **Multi-Cooler Risk Prioritization**: Ranks outlets and beverage coolers by live experimental anomaly posture.
3. **Complaint & Service Request Tracking**: Links smart alerts and store complaints to a tracked 6-state lifecycle (`OPEN` → `ACKNOWLEDGED` → `ASSIGNED` → `IN_PROGRESS` → `RESOLVED` → `CLOSED`).
4. **Corrective-Action Recommendation Engine**: Explainable recommendations traceable to recorded telemetry packets and rules.
5. **Integrated Maintenance Closure & Analytics**: Interactive Plotly dashboards, role-scoped KPIs, CSV exports, Voice Assistant, and Chat Assistant.

---

## Project Structure
```text
Chillguard/
├── app.py                        # Streamlit entrypoint (Landing + M1-M9 Shell + Assistants)
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment configuration template
├── config/
│   └── settings.py               # App config, RBAC matrix, demo operating limits
├── database/
│   ├── schema_oracle.sql         # Oracle AI Database 26ai Free DDL (9 tables + indexes)
│   ├── schema_sqlite.sql         # Clearly labelled DEMO MODE SQLite fallback schema
│   ├── connection.py             # Dual backend manager (Oracle / DEMO MODE SQLite)
│   ├── init_db.py                # Schema initializer
│   ├── seed_data.py              # Reproducible demo seeder (5 outlets, 10 coolers, 4 roles)
│   └── repositories.py           # Parameterized SQL CRUD layer
├── ai_engine/
│   ├── features.py               # 7 telemetry features for Isolation Forest
│   ├── anomaly_model.py          # Isolation Forest pipeline + transparent rules
│   └── recommender.py            # Traceable recommendation generator
├── simulator/
│   └── sensor_simulator.py       # Reproducible cooler telemetry & fault scenario generator
├── services/
│   ├── auth_service.py           # Authentication & strict backend RBAC enforcement
│   ├── outlet_service.py         # M2 Retail Outlet CRUD
│   ├── cooler_service.py         # M3 Cooler CRUD
│   ├── monitoring_service.py     # M4/M5/M6/M8 telemetry, AI scoring, alerts, recommendations
│   ├── maintenance_service.py    # M7 complaint & maintenance workflow
│   ├── analytics_service.py      # M9 KPIs, Plotly datasets, CSV export
│   ├── chat_service.py           # Deterministic rule-based ChillGuard AI Assistant
│   └── voice_service.py          # Role-aware ChillGuard Voice Assistant intent handler
├── frontend/
│   ├── styles.py                 # Dark navy glassmorphism CSS, @keyframes, prefers-reduced-motion
│   ├── components.py             # KPI count-up cards, breadcrumbs, pagination, confirmation dialogs
│   ├── landing.py                # Animated SVG landing page + live seeded stats
│   ├── voice_chat_widgets.py     # Floating Voice (Web Speech API + fallback) & Chat widgets
│   └── pages/                    # Modular pages m1_auth.py .. m9_analytics.py
├── assets/
│   ├── logo.svg
│   └── screenshots/
└── tests/
    └── test_chillguard.py        # Functional pytest suite
```

---

## Windows Setup Instructions

### 1. Create and Activate Virtual Environment
```powershell
cd D:\PROJRCT1\Chillguard
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure Environment (`.env`)
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```

#### Option A: Oracle AI Database 26ai Free (Production / Primary Target)
1. Ensure Oracle AI Database 26ai Free is running locally (default DSN `localhost:1521/FREEPDB1`).
2. Create a schema user (e.g., `chillguard`) with `CREATE SESSION`, `CREATE TABLE`, `CREATE SEQUENCE`, and tablespace quota.
3. Update `.env`:
   ```env
   CHILLGUARD_DB_MODE=oracle
   ORACLE_USER=chillguard
   ORACLE_PASSWORD=your_secure_password
   ORACLE_DSN=localhost:1521/FREEPDB1
   ```
4. Initialize and seed the Oracle database:
   ```powershell
   python -m database.seed_data
   ```

#### Option B: Clearly Labelled DEMO MODE (Local SQLite Fallback)
If Oracle AI Database 26ai Free is not installed or unreachable, keep `CHILLGUARD_DB_MODE=auto` (or set `CHILLGUARD_DB_MODE=demo_sqlite`). The application will display an explicit **`[DEMO MODE]`** banner indicating SQLite fallback is active (never pretending SQLite is Oracle).

### 3. Run the Application
```powershell
.\.venv\Scripts\streamlit.exe run app.py
```
Open `http://localhost:8501` in Microsoft Edge or Google Chrome (recommended for Web Speech API voice recognition and speech synthesis).

### 4. Run Automated Tests
```powershell
.\.venv\Scripts\pytest.exe -v
```

---

## Demo Accounts (4 Roles)
| Role | Username | Password | Scope |
|---|---|---|---|
| **ADMIN** | `admin` | `Admin@123` | Full access across all modules, users, outlets, coolers, settings |
| **TERRITORY_SALES_EXECUTIVE** | `sales_north` | `Sales@123` | Assigned territory (`North Metro`), risk prioritization, reviews & dispatch |
| **RETAILER** | `retailer_1` | `Retail@123` | Own outlets (`OUT01`, `OUT05`), sensor view, complaints & closure |
| **MAINTENANCE_TECHNICIAN** | `tech_1` | `Tech@123` | Assigned tasks, inspection updates, repair completion & history |

---

## Known Limitations & Disclosures
- **Web Speech API Support**: Browser-based speech-to-text (`SpeechRecognition` / `webkitSpeechRecognition`) works best in Chromium browsers (Chrome / Edge) with microphone permission granted. In unsupported browsers or headless environments, ChillGuard Voice Assistant displays a clear notice and provides a working text command fallback.
- **Operating Thresholds**: Simulated operating limits are sample demo defaults. Production deployments must configure thresholds from cooler manufacturer specifications and corporate quality policies.
- **AI Risk Estimates**: Isolation Forest + rule classifications are experimental anomaly-based risk estimates on simulated telemetry, not proven predictions of physical hardware failure.
