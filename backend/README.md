# 🧠 OpenMeetingAI – Backend

This is the **backend API** for the OpenMeetingAI project – an open-source meeting intelligence tool.

Current status: **Step 1 – Local audio transcription (no DB, no speakers, no summaries yet).**

---

## 🚀 Tech Stack (Backend)

- **Language:** Python (recommended: `3.10` or `3.11`)
- **Framework:** Django + Django REST Framework
- **AI / ML:** Local **Whisper** (`openai-whisper`) running on CPU (via PyTorch)
- **Config:** `python-dotenv` for environment variables
- **No external AI APIs** – everything runs locally.

---

## 📁 Project Structure

```text
openmeetingai-backend/
├─ manage.py
├─ requirements.txt
├─ .env                 # environment variables (optional for now)
├─ openmeetingai/
│  ├─ __init__.py
│  ├─ settings.py
│  ├─ urls.py
│  └─ ...
└─ meetings/
   ├─ __init__.py
   ├─ views.py          # /api/transcribe/ endpoint
   ├─ transcriber.py    # Whisper transcription logic
   └─ urls.py
