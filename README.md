# OpenMeetingAI 🎙️🤖

> ⚠️ This project is currently **under active development**. Features, architecture, and documentation are evolving rapidly. Expect breaking changes until the first stable release.

---

## 📌 Overview
OpenMeetingAI is an open-source meeting intelligence assistant designed to capture, analyze, and summarize in-person meetings.  
It combines **AI-powered transcription, speaker recognition, and summarization** to help teams stay aligned and productive.

---

## ✨ Planned Features
- 🎧 **Start/Stop Recording** – Capture meetings with a single click.
- 🗣️ **Speaker Diarization & Recognition** – Automatically classify speakers, with editable names (e.g., Speaker 1 → Harold).
- 📝 **Meeting Summaries** – Generate concise summaries and highlight key decisions.
- 🔄 **Persistent Speaker Profiles** – Save voice mappings for future meetings.
- 📂 **Transcript Archive** – Store and search past meetings with PostgreSQL.

---

## 🛠 Tech Stack
- **Frontend**: Angular (latest version)
- **Backend**: FastAPI + TensorFlow / PyTorch / Keras
- **Database**: PostgreSQL  
  ⚠️ *Recommendation*: Install PostgreSQL natively (e.g., pgAdmin or official installer) instead of Docker for better performance and persistence.
- **Containerization**: Docker & Docker Compose (excluding PostgreSQL)

---

## 🚀 Roadmap
1. **Phase 1**: Audio recording + transcription  
2. **Phase 2**: Speaker diarization + editable mapping  
3. **Phase 3**: Summarization engine  
4. **Phase 4**: Persistent speaker memory (PostgreSQL)  
5. **Phase 5**: Dockerize backend/frontend, exclude DB  

---

## 📂 Project Status
- ✅ Repository initialized  
- 🚧 Core architecture design in progress  
- 🔜 First MVP prototype coming soon  

---

## 🤝 Contributing
Contributions are welcome! Since the project is still in its early stages:
- Open issues for feature requests or bug reports.
- Submit pull requests for improvements.
- Join discussions to shape the roadmap.

---

## 📄 License
This project is licensed under the **MIT License** – see the [LICENSE](./LICENSE) file for details.

---

## 🙌 Acknowledgements
OpenMeetingAI is built to make meetings smarter, searchable, and more productive.  
Whether you’re a small team or a large organization, this project helps you **capture knowledge, reduce redundancy, and focus on decisions that matter**.

