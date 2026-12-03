# CareerCompass AI – Career Gap Analyzer

An AI-assisted career planning web application for students, fresh graduates,
and professionals. It compares a user's self-reported skills with typical
skills associated with a target career and helps create a learning plan.

> Career assessments and readiness scores are planning estimates, not official
> employer assessments or guarantees of employment. Labor-market facts,
> salaries, and employer requirements must be supported by verifiable sources.

## Technology stack

- Python 3.10+
- Streamlit
- Groq API
- SQLite
- Pandas and Plotly
- PyMuPDF and ReportLab

## Project status

Phase 1 scaffold only. Feature modules are placeholders and will be implemented
phase by phase. Do not treat placeholder modules as completed functionality.

## Local setup (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open a terminal in this project directory.
3. Create and activate a virtual environment:

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and add your own Groq API key.
   Alternatively, copy `.streamlit/secrets.toml.example` to
   `.streamlit/secrets.toml` and edit it.

6. Start the starter app:

   ```powershell
   streamlit run app.py
   ```

## Google Colab setup

Colab is useful for experimentation. In a notebook cell, upload or clone
the project folder, then run:

```python
%cd /content/careercompass-ai
!pip install -r requirements.txt
```

For the Streamlit interface, launch it using a Colab-compatible tunnel
workflow or develop locally. Do not paste API keys into notebook cells that
may be shared. Use Colab Secrets where available.

## Configuration

- `GROQ_API_KEY`: your private Groq API key.
- `GROQ_MODEL`: configurable model identifier. The starter default is
  `openai/gpt-oss-20b`; confirm current availability in Groq's model catalog.

For local development, use `.env` or Streamlit secrets. For Streamlit Community
Cloud, add `GROQ_API_KEY` and `GROQ_MODEL` in the app's Secrets settings.

## Security

- Never commit `.env` or `.streamlit/secrets.toml`.
- Never put API keys directly in Python source code.
- Do not upload private resumes unless you understand how the app processes
  the document. Resume handling and retention controls will be implemented
  in a later phase.

## Planned development phases

1. Architecture and environment setup
2. Streamlit interface and career profile
3. Groq integration and career gap analyzer
4. Personalized learning roadmap
5. Learning resources and career chatbot
6. SQLite database and progress tracking
7. Resume upload and skill extraction
8. Analytics and downloadable PDF reports
9. Testing, debugging, and optimization
10. GitHub and Streamlit Cloud deployment

## Official documentation

- Streamlit: https://docs.streamlit.io/
- Groq: https://console.groq.com/docs
- Groq models: https://console.groq.com/docs/models
- Google Colab: https://colab.research.google.com/
