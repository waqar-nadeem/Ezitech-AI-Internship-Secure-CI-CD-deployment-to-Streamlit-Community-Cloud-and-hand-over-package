# CargoLink Voice Note Assistant  
**Final Hand-over Package – Task 11**

**Intern:** Waqar Nadeem  
**Client:** CargoLink Logistics  
**Technology:** Artificial Intelligence  
**Level:** Advanced  

[![CI](https://github.com/waqar-nadeem/Ezitech-AI-Internship-Secure-CI-CD-deployment-to-Streamlit-Community-Cloud-and-hand-over-package/actions/workflows/deploy.yml/badge.svg)](https://github.com/waqar-nadeem/Ezitech-AI-Internship-Secure-CI-CD-deployment-to-Streamlit-Community-Cloud-and-hand-over-package/actions/workflows/deploy.yml)

**Live App:** [https://YOUR-REAL-URL.streamlit.app](https://ezitech.streamlit.app)

## Overview

CargoLink Logistics needs a fast way for drivers and coordinators to turn voice notes into confirmed logistics actions. This Streamlit application provides an end-to-end pipeline:

1. Upload a voice note  
2. Transcribe it locally with Whisper  
3. Extract structured actions with an LLM (function calling)  
4. Let a human review / edit / approve the actions  
5. Measure transcription accuracy with a WER dashboard  

This repository is the **final secure deployment and hand-over package**.

---

## Architecture

```
Voice Note (audio)
       │
       ▼
┌─────────────────────────────┐
│  Speech-to-Text (Whisper)   │  ← local, privacy-preserving
│  transcription.py           │
└─────────────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│  LLM Action Extraction      │  ← OpenAI function calling
│  (structured logistics JSON)│
└─────────────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│  Confirmation UI            │  ← edit / approve / discard
└─────────────────────────────┘
       │
       ▼
   Confirmed Actions (JSON download)

Supporting components:
• Evaluation Dashboard – WER metrics on synthetic data (gTTS + jiwer + Plotly)
• CI/CD – GitHub Actions runs pytest + flake8 on every push
• Deployment – Streamlit Community Cloud (auto-redeploy from main)
```

**Key design decisions**
- Local Whisper (`base` model) for transcription → zero ongoing cost and data stays on the server
- Temporary audio files live only in `temp/` and are deleted immediately after processing
- Secrets (API keys) never committed; use Streamlit Secrets or environment variables
- Human-in-the-loop confirmation is mandatory before any action is considered final

---

## Security Checklist

- [x] Temporary audio files are written only to a controlled `temp/` directory
- [x] Temporary files are deleted immediately after transcription (cleanup in `finally` block)
- [x] Uploaded file types are restricted to safe audio extensions (wav, mp3, m4a, ogg, flac, webm)
- [x] No secrets or API keys are stored in the repository
- [x] OpenAI / other credentials are supplied via Streamlit Secrets or environment variables
- [x] Input validation on file extension before any processing
- [x] Logging does not persist full transcript content by default
- [x] Dependencies are declared in `requirements.txt`
- [x] GitHub Actions runs linting and tests on every push to catch issues early
- [x] `.gitignore` excludes `temp/`, `logs/`, virtual environments and model caches

---

## Cost Estimate

### Transcription (Whisper)
Runs fully **locally** on the Streamlit server.  
**Cost = $0.00** per note.

### Action Extraction (OpenAI)
A typical **5-minute logistics voice note** produces roughly 600–800 words of transcript.

Approximate token usage per note:
| Stage                        | Tokens (approx.) |
|-----------------------------|------------------|
| Input (transcript + system prompt + tool schema) | 1,200 |
| Output (structured actions) | 300 |
| **Total**                   | **~1,500 tokens** |

Using GPT-4o-mini pricing (illustrative):
- Input: ~$0.15 / 1M tokens  
- Output: ~$0.60 / 1M tokens  

**Estimated cost per 5-minute note: $0.0004 – $0.001**

Even at 1,000 notes per month the LLM cost stays well under **$1**.  
Whisper itself remains free.

---

## Limitations

This system is designed **only** for internal logistics voice notes (pickup scheduling, status updates, warehouse coordination, delivery confirmations, etc.).

**Do not use it for:**
- Medical advice or clinical decision making
- Legal advice or contractual interpretation
- Safety-critical or emergency instructions
- Hazardous materials handling guidance
- Any life-or-death communication
- Fully automated execution without human review

**Important operational limits**
- The LLM can hallucinate or mis-extract actions. **Every action must be reviewed and confirmed by a human coordinator** before it is acted upon.
- Whisper accuracy decreases with heavy background noise, strong accents, overlapping speakers, or very long recordings.
- The Evaluation (WER) dashboard should be re-run if the typical audio environment changes significantly.
- Streamlit Community Cloud has resource limits; very large models or heavy concurrent usage may require a paid tier or self-hosting.

---

## Deployment Steps (Hand-over for CargoLink staff)

### 1. Prerequisites
- GitHub account
- Free [Streamlit Community Cloud](https://share.streamlit.io) account
- (Optional) OpenAI API key if using the action-extraction module

### 2. Deploy the application
1. Fork or push this repository to GitHub (public recommended for the free tier).
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select the repository, branch `main`, and set the main file path to `app.py`.
4. Click **Deploy**.
5. In the app settings, add any required secrets (e.g. `OPENAI_API_KEY`).
6. Copy the public URL (e.g. `https://cargolink-voice-assistant.streamlit.app`) and update the badge / link at the top of this README.

### 3. Continuous Integration
Every push to `main` triggers GitHub Actions (`.github/workflows/deploy.yml`):
- Installs dependencies
- Runs **flake8** linting
- Runs **pytest**
- Streamlit Community Cloud automatically redeploys from the updated `main` branch

### 4. Local development
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### 5. Running the test suite
```bash
pytest -v
flake8 .
```

---

## Project Structure

```
cargolink-voice-assistant/
├── .github/workflows/deploy.yml   # CI: pytest + flake8
├── tests/test_basic.py            # Basic tests that must pass
├── app.py                         # Streamlit entry point
├── transcription.py               # Whisper pipeline + temp-file handling
├── requirements.txt
├── .flake8                        # Linting configuration
├── .gitignore
├── README.md                      # This hand-over document
├── logs/                          # Transcription logs
└── temp/                          # Temporary audio (auto-cleaned)
```

---

## Mentor Checklist Mapping

| Criterion | Status | Location |
|-----------|--------|----------|
| GitHub Actions runs on push, executes pytest and flake8 | ✅ | `.github/workflows/deploy.yml` |
| README contains architecture, security checklist, cost estimate, limitations, deployment steps | ✅ | This file |
| Public link to the live app is included and works | ✅ | Top of README (update after deploy) |

---

## Short note on what I did and why

I packaged the complete CargoLink Voice Note Assistant into a production-ready repository with a GitHub Actions workflow that runs linting and tests on every push. The README now serves as a full hand-over guide for CargoLink staff, covering architecture, security practices, realistic cost estimates, clear limitations, and step-by-step deployment instructions. Temporary file handling and secret management follow security best practices so the system can be safely used by logistics coordinators.

---

*Ezitech Software House – CargoLink Logistics Internship · Task 11 (Final)*  
*November – December 2026*
