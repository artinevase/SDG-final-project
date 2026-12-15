# SDG Final Project — LearnMate AI

**LearnMate AI** is a personalized learning-support web application aligned with **United Nations Sustainable Development Goal 4: Quality Education**.

**Live application:** https://artinevase-sdg-final-project-learnmate-aiapp-v6oc6x.streamlit.app/

The Streamlit application source code is in the [learnmate-ai/](./learnmate-ai/) directory.

## Run the application

```bash
cd learnmate-ai
pip install -r requirements.txt
streamlit run app.py
```

## Deploy with Streamlit Community Cloud

- **Repository:** `artinevase/SDG-final-project`
- **Branch:** `main`
- **Main file path:** `learnmate-ai/app.py`

The app has a guided offline mode. Optional open-ended tutoring can be enabled by adding an OpenAI-compatible API key in Streamlit Cloud **App settings → Secrets**. Do not commit API keys to GitHub.

See [learnmate-ai/README.md](./learnmate-ai/README.md) for setup instructions, optional AI configuration, repository layout and prototype limitations.

## Main capabilities

- Learner profile and subject selection
- Guided tutor with optional live AI integration
- Topic-wise study notes
- Practice quizzes and answer explanations
- Quiz history and progress dashboard

## Prototype notes

Profiles are not authenticated accounts. SQLite data on Streamlit Community Cloud is not guaranteed to persist across restarts or redeployments. Do not enter sensitive personal information.