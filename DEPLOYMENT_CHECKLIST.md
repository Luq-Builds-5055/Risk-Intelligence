# Deployment Checklist

## Repository configuration

The project is at the repository root:

- Repository: `Luq-Builds-5055/anthropic-risk-intelligence`
- Branch: `main`
- Streamlit entry point: `app.py`
- Dependencies: `requirements.txt`
- Python runtime: 3.12
- Theme/server configuration: `.streamlit/config.toml`

## Deploy the app

1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Select **Create app**.
3. Repository: `Luq-Builds-5055/anthropic-risk-intelligence`
4. Branch: `main`
5. Main file path: `app.py`
6. Under **Advanced settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   ```

7. Choose Python 3.12 if prompted and deploy.
8. Open the generated public Streamlit URL in a private/incognito browser.

Get the Gemini API key from https://aistudio.google.com/apikey. Do not commit the key or a `.streamlit/secrets.toml` file.

## Live acceptance tests

- [ ] Public app URL opens in an incognito browser.
- [ ] Gemini model connection succeeds.
- [ ] PDF, DOCX, TXT, MD, CSV and HTML upload pathways work.
- [ ] At least one public web link can be retrieved.
- [ ] SWOT, Value Chain and VRIO can be generated.
- [ ] PESTEL and Porter's Five Forces can be generated.
- [ ] A risk register is generated from completed analyses.
- [ ] Inherent and residual risk maps render.
- [ ] Editing likelihood/impact updates the risk map.
- [ ] CSV, Excel and JSON exports are usable.
- [ ] User guide and limitations are available.

## Genuine screenshots for the assignment

The screenshot previews supplied with the original downloadable package are illustrative UI previews, not proof of a live Gemini session. After deploying, capture real browser screenshots showing:

1. Source Library populated with uploaded and web sources.
2. Completed internal analysis with source references.
3. Completed external analysis with source references.
4. Generated 5 × 5 risk map with actual risk points.
5. Editable risk register with ownership and treatment plans.
6. Successful register or analysis export.

## Responsible use

Use public, non-confidential materials for the assignment demonstration. Validate sources, dates, AI-generated findings, risk scores and control effectiveness. Scanned PDFs are not OCR processed, and web retrieval is limited to pages that return accessible content. The app does not persist session data and does not provide authentication or a formal audit trail.
