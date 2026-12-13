# User Guide — Strategic Risk Intelligence

## Purpose

Strategic Risk Intelligence is a general-purpose academic prototype for source-based strategic analysis and enterprise risk assessment. It can be configured for different types of organisation, not one named company or industry. Examples include commercial businesses, listed entities, government bodies, charities, schools, universities, hospitals and financial institutions.

## 1. Set up the organisation

In the sidebar, enter the **Organisation name**. Expand **Organisation profile** and provide as much of the following as is known:

- Organisation type.
- Industry or sector.
- Operating countries or regions.
- Business model and key activities.
- Strategy and key objectives.

The AI uses this profile together with the selected source material to tailor the analysis and risk register. Missing information is treated as a gap, not silently assumed. Use **Clear workspace** before moving to a different organisation, then replace the source material.

## 2. Connect the AI model

The application uses Google's Gemini API. For local testing, enter a Gemini API key in the password field in the sidebar. For Streamlit Community Cloud, add `GEMINI_API_KEY` under the app's **Secrets** settings. Never put an API key in source code or commit it to GitHub.

## 3. Add research sources

Open **Source Library**.

- Upload PDF, DOCX, TXT, Markdown, CSV or HTML documents.
- Add full public web URLs, one per line (up to eight at a time).
- Inspect the extracted text and the automatically assigned source IDs (S01, S02, etc.).
- Remove sources that are irrelevant or poorly extracted.

Use a balanced evidence base appropriate to the organisation. Useful organisation-specific sources may include annual reports, audited accounts, strategy documents, policies, governance information, risk registers, process documentation and performance reports. External sources may include relevant legislation, regulators, industry bodies, market research, competitors, suppliers, customer data, economic indicators and reputable news. Not every source type applies to every organisation.

## 4. Generate internal analysis

Open **Internal Analysis** and choose one of:

- **SWOT:** strengths, weaknesses, opportunities and threats.
- **Value Chain:** relevant primary and support activities that contribute to value creation.
- **VRIO:** whether resources and capabilities are valuable, rare, difficult to imitate and supported by the organisation.

Review findings, evidence descriptions, source IDs, confidence labels, assumptions and information gaps.

## 5. Generate external analysis

Open **External Analysis** and choose one of:

- **PESTEL:** political, economic, social, technological, environmental and legal forces.
- **Porter's Five Forces:** rivalry, new entrants, suppliers, buyers and substitutes.

For Porter's Five Forces, check whether the assumed industry boundary fits the organisation. For PESTEL and legal issues, identify the operating jurisdiction and verify current laws and obligations using authoritative sources.

## 6. Generate the risk register

Return to **Overview**. Once at least one strategic analysis exists, select **Generate risk register**. The AI proposes risk events, causes, consequences, evidence basis, source IDs, existing control notes, inherent and residual scores, treatments, owner roles and key risk indicators.

The generated register is preliminary. Remove irrelevant risks, add missing ones, validate evidence and confirm ownership with the organisation's risk owners.

## 7. Review the risk map

Open **Risk Map**. Choose **Inherent** to view exposure before controls, or **Residual** to view estimated exposure after controls. Each risk is plotted at its likelihood/impact intersection. The score is likelihood multiplied by impact.

Default bands are 1–4 Low, 5–9 Moderate, 10–16 High and 17–25 Critical. Calibrate the scales and thresholds to the organisation's approved risk appetite before operational use.

## 8. Edit and export

Open **Risk Register** to edit fields. Likelihood and impact values are constrained to 1–5, and the map reflects the edited values. Open **Exports & Guide** to download the source library and analyses as JSON, the risk register as CSV, and a workbook as Excel.

## Walkthrough demo

Select **Load walkthrough demo** to explore sample analysis and risk records without an API key. The sample organisation is **Northstar Services Group**, a fictional B2B services provider. All associated sources, analysis and risks are illustrative and do not describe a real organisation. Select **Clear workspace** before a real assessment.

## Limitations and responsible use

1. The app analyses only successfully extracted documents and supplied URLs; it does not independently search the whole web or verify every claim.
2. Websites may block automated retrieval, rely on JavaScript or require login. Upload an accessible copy when a URL cannot be retrieved.
3. Scanned/image-only PDFs are not OCR processed. Complex tables, charts, footnotes or layouts may extract poorly.
4. Gemini can produce inaccurate, incomplete or fabricated statements. Open the original source and validate all material claims.
5. Source IDs support traceability but do not prove a claim. Assess source authority, date, independence and relevance.
6. Risk scores and control effectiveness are judgement-based. The default scale and bands are illustrative and should be calibrated to the organisation's risk appetite.
7. Residual scores should reflect controls that exist and operate. The AI may lack evidence to assess control effectiveness.
8. Uploaded sources and generated work are held in Streamlit session memory. There is no persistent database or formal audit trail.
9. The prototype has no authentication, role permissions or production-grade data retention and security controls. Do not upload confidential, restricted or personal data.
10. Gemini API use is subject to Google's service terms, model availability, quotas and possible fees.

**Important:** This application is academic decision-support software. It is not a substitute for professional risk assessment, legal advice, audit or management approval.
