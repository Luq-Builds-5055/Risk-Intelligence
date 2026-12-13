# User Guide — Strategic Risk Intelligence

## Purpose
This academic prototype helps a risk team collect source material, run strategic analyses of Anthropic, identify preliminary enterprise risks, assess risk exposure and export a working risk register.

## 1. Connect Gemini
For local use, provide a Gemini API key through the password field in the sidebar or the `GEMINI_API_KEY` environment variable. For Streamlit Community Cloud, add `GEMINI_API_KEY` under app **Secrets**. Never place the key in application code or GitHub.

## 2. Add sources
Open **Source Library**.
- Upload PDF, DOCX, TXT, Markdown, CSV or HTML documents (20 MB per file).
- Add full public web URLs, one URL per line (up to eight at a time).
- Inspect extracted text and source IDs (S01, S02, etc.).
- Remove sources that are irrelevant or poorly extracted.

Suggested Anthropic starting sources include its company overview, research pages, Responsible Scaling Policy and news page. Add independent regulator, competitor, customer, market, academic and reputable news sources to balance company-published information.

## 3. Internal analysis
Open **Internal Analysis** and choose:
- **SWOT:** strengths, weaknesses, opportunities and threats.
- **Value Chain:** primary and support activities.
- **VRIO:** value, rarity, imitability and organisational support of strategic resources/capabilities.

Generate the analysis. Review each finding, the evidence description, source IDs and confidence. No source ID means the point needs validation as an assumption or information gap.

## 4. External analysis
Open **External Analysis** and choose:
- **PESTEL:** political, economic, social, technological, environmental and legal factors.
- **Porter's Five Forces:** rivalry, entrants, suppliers, buyers and substitutes.

Review the industry boundary, source basis and information gaps. Legal issues must be checked against current rules in the relevant jurisdiction.

## 5. Generate the risk register
Return to **Overview** after at least one analysis is generated. Select **Generate risk register**. Alternatively, use the register-generation control on the Risk Register page when there is no register yet. The AI produces risk events, causes, consequences, source links, existing controls, inherent/residual scores, treatment actions, owners and key risk indicators.

## 6. Review the risk map
Open **Risk Map** and switch between inherent and residual views. Each risk is shown at its likelihood-versus-impact intersection. The score is likelihood × impact.

Default likelihood: 1 Rare, 2 Unlikely, 3 Possible, 4 Likely, 5 Almost certain.
Default impact: 1 Insignificant, 2 Minor, 3 Moderate, 4 Major, 5 Severe.
Bands: 1–4 Low, 5–9 Moderate, 10–16 High, 17–25 Critical.

## 7. Edit and export
Open **Risk Register** and edit risk text, ownership, treatments and scores. The risk map uses the current edited values. Open **Exports & Guide** to download the source library and analyses as JSON, the register as CSV, and an Excel workbook.

## Limitations and responsible use
1. The app analyses only content successfully extracted from uploaded files and supplied URLs. It does not search the entire web or independently verify facts.
2. Websites may block retrieval or require JavaScript/login. Scanned PDFs are not OCR processed; complex charts and tables can extract poorly.
3. Gemini can produce inaccurate, incomplete or fabricated findings. Open original sources and verify important claims.
4. Source IDs help trace findings but do not prove a statement. Assess source authority, date, independence and relevance.
5. Risk likelihood, impact, controls and residual scores require risk-owner judgement. Default scales are illustrative and must be calibrated to risk appetite.
6. Session data is held in memory, not a persistent database. There is no formal audit trail.
7. Authentication, user roles and production-grade security controls are not included. Do not upload confidential, restricted or personal information.
8. Gemini API usage may incur charges and is subject to Google's availability, terms and quota limits.

**This is academic decision-support software, not a substitute for professional risk assessment, legal advice, audit or management approval.**
