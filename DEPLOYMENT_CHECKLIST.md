# Deployment and Live Validation Checklist

## Repository

- Repository: `Luq-Builds-5055/Risk-Intelligence`
- Branch: `main`
- Streamlit entry point: `app.py`
- Dependencies: `requirements.txt`
- Runtime: Python 3.12

The user has confirmed that the Streamlit deployment succeeded. After updates are pushed to the connected GitHub branch, confirm that Community Cloud has rebuilt the app and open the existing public URL.

## Secrets

The Streamlit app must have `GEMINI_API_KEY` configured under **App settings → Secrets**:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never commit the API key or a local `.streamlit/secrets.toml` file to GitHub.

## General-organisation acceptance tests

- [ ] App title, navigation and landing page load.
- [ ] Sidebar accepts an organisation name.
- [ ] Organisation profile accepts organisation type, industry, geography, business model and strategy.
- [ ] The app can be used for different organisation types, not only commercial businesses.
- [ ] Clear workspace removes the previous organisation's evidence, analyses and risk register.
- [ ] PDF, DOCX, TXT, Markdown, CSV and HTML upload pathways work.
- [ ] Public web-link retrieval works.
- [ ] SWOT, Value Chain and VRIO run with organisation profile context.
- [ ] PESTEL and Porter's Five Forces run with organisation profile context.
- [ ] The risk register is tailored to the selected organisation and supplied evidence.
- [ ] Inherent and residual 5 × 5 risk maps render.
- [ ] Editing the register updates the risk map.
- [ ] CSV, Excel and JSON exports work.
- [ ] The fictional Northstar walkthrough is clearly identified as demo data, not a real assessment.

## Screenshots for the assignment

Capture genuine screenshots from the deployed application showing:

1. Organisation profile configured for a selected entity.
2. Source Library populated with organisation-specific and independent sources.
3. Completed internal analysis with source references.
4. Completed external analysis with source references.
5. Generated risk map with actual risk markers.
6. Editable register with ownership and treatment actions.
7. Successful export.

Do not represent static UI previews or fictional demo data as evidence of a live Gemini assessment.

## Responsible use

Use public or approved materials. Validate sources, current laws, AI-generated findings, risk scoring, control effectiveness and risk ownership. The app does not persist session data and does not provide authentication, role-based access control or a formal audit trail.
