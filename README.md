# CareerCompass AI – Career Gap Analyzer

A modular Streamlit application for career profile creation and future AI-powered skill-gap planning.

## Phase 2 features
- Streamlit dashboard and sidebar navigation
- Career profile form
- Current skills selection plus custom skills
- Education, experience, interests, learning style, and weekly study hours
- SQLite profile persistence

**Not yet implemented:** Groq analysis, roadmap generation, chatbot, resource recommendations, resume parsing, progress tracking, analytics, and PDF report. These are planned for later phases.

## Requirements
- Python 3.10+
- pip

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown by Streamlit, usually http://localhost:8501.

## Google Colab
Use Colab for Python experimentation. For the Streamlit interface, run locally or deploy to Streamlit Community Cloud; Colab requires a separate tunnel to expose a web app.

## Database
`careercompass.db` is created automatically. It is excluded from Git.

## Secrets
Never commit API keys or `.streamlit/secrets.toml`. Add secrets through Streamlit Cloud settings when the Groq integration is implemented.

## Disclaimer
AI-generated career guidance is an estimate, not an official employer assessment or a guarantee of employment.
