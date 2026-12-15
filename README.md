# Course Content Simplification Agent

**AICTE 2026 – Problem Statement No. 19**  
**Technology requirement in the statement:** IBM Cloud Lite services / IBM Granite.

## Project overview
This Streamlit prototype accepts PDF/TXT course notes or pasted text. A learner selects a proficiency level (Beginner, Intermediate, Advanced), a response language, and a task. The application sends the selected material to IBM watsonx.ai and displays an explanation, summary, revision questions, or an answer to a question.

## Features
- PDF and TXT upload (selectable text only; scanned PDFs need OCR, not included).
- Paste-text input.
- Three learning levels.
- English, Telugu, and Hindi output selection.
- Simplification, summary, revision-question, and question-answer tasks.
- Download generated output as TXT.
- IBM IAM token retrieval and watsonx.ai Text Chat API call.

## Architecture
1. User uploads/pastes course material.
2. `document_processor.py` extracts PDF text.
3. `app.py` collects learning level, language, and task.
4. `granite_service.py` authenticates with IBM IAM and calls the watsonx.ai Text Chat API.
5. The response is displayed and can be downloaded.

## Requirements
- Python 3.10 or newer recommended.
- IBM Cloud account with access to watsonx.ai / a compatible IBM Granite model.
- watsonx.ai project ID, API key, and regional service URL.

**Important:** Availability of particular models and free-tier quotas can vary by region and account. Confirm that the selected Granite model is available in your watsonx.ai project before running the app.

## Setup (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```
Open `.env` and fill in your own values. Do not share your API key or commit `.env`.

Example regional URL:
`https://us-south.ml.cloud.ibm.com`

Set `WATSONX_MODEL_ID` to a Granite model ID available in your project.

## Run
```bash
streamlit run app.py
```

## Test checklist
- [ ] App opens in browser.
- [ ] Paste a short paragraph and generate a simplification.
- [ ] Upload a text-based PDF and preview extracted text.
- [ ] Test Beginner and Advanced levels.
- [ ] Confirm IBM Granite model response.
- [ ] Save genuine screenshots in `screenshots/`.

## Current prototype limitations
- PDF extraction supports selectable text; scanned-image PDFs are not OCR processed.
- Text is sent as a bounded context excerpt (up to 18,000 characters); this version is not a full RAG/vector-search implementation.
- Output quality and language accuracy should be reviewed by a learner or instructor.
- No performance metrics are claimed until tests are run and recorded.

## Suggested future improvements
- Add embeddings and a vector database for retrieval-augmented generation.
- Add OCR for scanned notes.
- Add citation/page references to answers.
- Add teacher/admin controls and feedback-based evaluation.
- Evaluate response quality across subjects and learner levels.

## Security
Keep `.env` private. Never publish API keys, passwords, access tokens, or personal student information.
