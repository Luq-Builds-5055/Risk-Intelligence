# Strategic Risk Intelligence

A general-purpose AI-assisted strategic analysis and enterprise risk assessment application. It supports assessments of different organisation types, including companies, public-sector bodies, non-profits, educational institutions, healthcare providers and financial institutions.

## Features

- Enter an organisation name and profile (type, sector, operating geography, business model and strategic objectives).
- Upload PDF, DOCX, TXT, Markdown, CSV and HTML files.
- Retrieve text from publicly accessible web pages supplied by the user.
- Generate internal analyses: SWOT, Value Chain and VRIO.
- Generate external analyses: PESTEL and Porter's Five Forces.
- Convert completed analyses into an organisation-specific preliminary risk register using Google Gemini.
- Plot inherent and residual likelihood-versus-impact exposure on a 5 × 5 risk matrix.
- Edit risk records and export CSV, Excel and JSON.
- Load a clearly labelled fictional services-organisation demo to explore the interface.

## Repository and deployment

- GitHub repository: `Luq-Builds-5055/Risk-Intelligence`
- Branch: `main`
- Streamlit entry point: `app.py`

The user has confirmed that the Streamlit Community Cloud deployment succeeded. Updates pushed to the connected branch should be picked up by the deployment according to its settings.

For a fresh deployment, select repository `Luq-Builds-5055/Risk-Intelligence`, branch `main`, and main file path `app.py`. Add `GEMINI_API_KEY` in Streamlit app Secrets:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never commit API keys, Streamlit secrets or confidential documents to GitHub.

## Run locally

Use Python 3.12 for the configured runtime:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Set the `GEMINI_API_KEY` environment variable and run:

```bash
streamlit run app.py
```

## How to use it

1. Enter the organisation's name in the sidebar.
2. Expand **Organisation profile** and provide the type, sector, geography, business model and strategic objectives where known.
3. Upload organisation-specific material and independent external sources.
4. Generate SWOT, Value Chain or VRIO, followed by PESTEL or Porter's Five Forces.
5. Generate the risk register, review inherent and residual exposure on the risk map, edit the register and export it.

Use **Clear workspace** before starting an assessment of a different organisation. The application does not automatically verify that previously uploaded sources belong to the newly selected organisation.

## Risk scoring

- Likelihood: 1 Rare, 2 Unlikely, 3 Possible, 4 Likely, 5 Almost certain.
- Impact: 1 Insignificant, 2 Minor, 3 Moderate, 4 Major, 5 Severe.
- Score = likelihood × impact.
- 1–4 Low; 5–9 Moderate; 10–16 High; 17–25 Critical.

These thresholds are illustrative and must be calibrated to each organisation's risk appetite and assessment methodology.

## Demo data

The built-in walkthrough uses **Northstar Services Group**, a fictional mid-sized B2B services provider created solely to demonstrate the interface. It is not evidence about a real organisation or a pre-assessed client. Clear the workspace before conducting a real assessment.

## Limitations and responsible use

- The app analyses successfully extracted files and URLs supplied by the user; it does not independently search the whole web.
- Website retrieval may fail when content is blocked, requires JavaScript or needs authentication.
- Scanned PDFs are not OCR processed. Complex tables, diagrams and footnotes may extract inaccurately.
- AI findings can be inaccurate or incomplete. Source IDs support traceability but do not verify claims.
- The risk register is a preliminary decision-support output. Risk scoring, control effectiveness and treatment decisions require review by accountable stakeholders.
- Session data is not persisted. The prototype has no authentication, role-based access control or formal audit trail. Do not upload confidential or personal data.
- Google Gemini API use may incur charges and is subject to the selected model's availability, quota and terms.

This is an academic decision-support prototype, not a substitute for professional risk-owner judgement, legal advice, audit or management approval.

## Source bundle

The Streamlit entry point loads the application from six compressed source parts stored beside `app.py`. Keep all six parts in the repository root when deploying. The offline smoke test reconstructs the source and checks core risk scoring and demo data.
