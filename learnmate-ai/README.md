# LearnMate AI — SDG 4: Quality Education

**Live application:** https://artinevase-sdg-final-project-learnmate-aiapp-v6oc6x.streamlit.app/

LearnMate AI is a Streamlit learning-support prototype with learner profiles, topic notes, guided tutoring, practice quizzes, answer feedback and progress analytics.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Select repository `artinevase/SDG-final-project`.
2. Select branch `main`.
3. Set **Main file path** to `learnmate-ai/app.py`.
4. Deploy.

## Optional live AI tutoring

Without a key, the guided tutor uses the curated topic library. To enable open-ended tutoring, add these values under **App settings → Secrets** in Streamlit Community Cloud (do not commit secrets to GitHub):

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_MODEL = "gpt-4o-mini"
```

The app calls an OpenAI-compatible Chat Completions endpoint when a key is available. API usage may incur charges according to the provider's terms.

## Current prototype scope and limitations

- Learner profiles are prototype profiles, not authenticated accounts.
- SQLite stores profile, quiz-attempt and tutor-chat records locally.
- Streamlit Community Cloud's local filesystem is not a durable production database; stored records may be lost after restarts or redeployments.
- Do not enter sensitive personal information.
- Quiz questions and topic notes are curated demo content; verify academic material with trusted course resources.

## Repository structure

```text
learnmate-ai/
├── .streamlit/config.toml
├── app.py
├── data/                 # runtime SQLite database (not committed)
├── .gitignore
├── README.md
└── requirements.txt
```