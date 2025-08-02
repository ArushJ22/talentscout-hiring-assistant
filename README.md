# TalentScout Hiring Assistant Chatbot

## Overview
An intelligent chatbot for initial candidate screening, built with Streamlit and LLM prompt engineering. It collects candidate info, tech stack, and generates tailored technical questions.

## Installation
1. Clone the repo or unzip the source files.
2. Install dependencies:
   ```bash
   pip install streamlit openai
   ```
3. Run the app:
   ```bash
   streamlit run main.py
   ```

## Usage
- Open the app in your browser.
- Enter candidate details and tech stack.
- Answer technical questions.
- End the conversation when done.

## Technical Details
- **Frontend:** Streamlit
- **LLM:** OpenAI API (or similar, see `prompts/`)
- **Structure:**
  - `main.py`: App logic
  - `prompts/`: Prompt templates
  - `utils/`: Data handling
  - `components/`: UI widgets

## Prompt Design
See `prompts/question_prompt.txt` for technical question generation template.

## Data Privacy
Candidate data is simulated and stored locally for demo purposes. No real personal data is used.

## Challenges & Solutions
- Context management handled via Streamlit session state.
- Fallback and exit logic for robust user experience.


## Cloud Deployment
### Streamlit Cloud
1. Push your repo to GitHub.
2. Go to [Streamlit Cloud](https://streamlit.io/cloud) and connect your repo.
3. Set `GEMINI_API_KEY` in the secrets.
4. Click Deploy.

### Google Cloud Run
1. Containerize your app with a Dockerfile.
2. Push to Google Cloud Run.
3. Set environment variable `GEMINI_API_KEY`.
4. Access your deployed app via the provided URL.
