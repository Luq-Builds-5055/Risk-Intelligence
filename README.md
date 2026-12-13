# Anthropic Risk Intelligence

AI-assisted strategic analysis and enterprise risk assessment prototype focused on Anthropic.

## Features

- Upload PDF, DOCX, TXT, Markdown, CSV and HTML files.
- Retrieve text from publicly accessible web pages.
- Internal analysis: SWOT, Value Chain and VRIO.
- External analysis: PESTEL and Porter's Five Forces.
- Generate a preliminary risk register using Google Gemini.
- Visualise inherent and residual risks on a 5 × 5 likelihood/impact matrix.
- Edit the risk register and export CSV, Excel and JSON.
- Includes illustrative walkthrough data.

## Deploy to Streamlit Community Cloud

1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Select **Create app**.
3. Repository: `Luq-Builds-5055/anthropic-risk-intelligence`
4. Branch: `main`
5. Main file path: `app.py`
6. In **Advanced settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   ```

7. Choose Python 3.12 if prompted and deploy.

Never commit API keys or secrets to this repository. See `DEPLOYMENT_CHECKLIST.md` and `USER_GUIDE.md`.

## Local setup

Use Python 3.12, install packages from `requirements.txt`, set `GEMINI_API_KEY` as an environment variable and run:

```bash
streamlit run app.py
```

## Risk scoring

Likelihood and impact are each scored 1–5. Score = likelihood × impact. Illustrative bands: 1–4 Low, 5–9 Moderate, 10–16 High and 17–25 Critical. Calibrate the scales to the organisation's risk appetite.

## Important limitations

The app analyses successfully extracted documents and URLs that the user supplies; it does not independently search the entire web. Scanned PDFs are not OCR processed. AI output may be inaccurate. Source references aid traceability but do not prove claims. Risk scores and controls require human validation. Session data is not persisted, and this prototype has no login, role-based access control or formal audit trail. Do not upload confidential or personal information.

This is academic decision-support software, not a substitute for risk-owner judgement, legal advice, audit or management approval.

## Application source layout

`app.py` is the Streamlit startup loader. It reconstructs and executes the compressed Python implementation from `app_source.part01.b64` through `app_source.part05.b64` at startup. Keep all five parts alongside `app.py` when deploying; the offline test in `tests/smoke_test.py` checks their contents and demo-risk scoring.
